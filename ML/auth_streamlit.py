# -*- coding: utf-8 -*-
"""
EventZilla — Authentification Streamlit via SQL Server.

Stratégie de connexion robuste pour environnement local :
  1. Tente SQL Server Authentication (login/password) sur plusieurs noms de serveur
     (ASUSRANIM, localhost, 127.0.0.1, .\SQLEXPRESS, etc.)
  2. Si tous les essais SQL Auth échouent → tente Windows Auth + validation AppUsers
     (utile quand Mixed Mode n'est pas activé sur le serveur)

Identifiants créés dans SSMS via Database/setup_roles_logins.sql
"""
from __future__ import annotations

import os

# ── Clés session_state Streamlit ────────────────────────────────
SESSION_KEYS = {
    "authenticated": "ez_authenticated",
    "login":         "ez_login",
    "role":          "ez_role",
    "full_name":     "ez_full_name",
    "email":         "ez_email",
}

# ── Configuration SQL Server ─────────────────────────────────────
_SQL_SERVER = os.environ.get("EVENTZILLA_SQL_SERVER", "ASUSRANIM")
_SQL_DB     = os.environ.get("EVENTZILLA_SQL_DW",     "DW_eventzella")
_SQL_DRIVER = os.environ.get("EVENTZILLA_SQL_DRIVER", "ODBC Driver 17 for SQL Server")

# Noms de serveur testés dans l'ordre — couvre la plupart des configs locales
_SERVER_CANDIDATES: tuple[str, ...] = (
    _SQL_SERVER,             # valeur configurée (ASUSRANIM)
    "localhost",             # alias loopback le plus fiable sous pyodbc
    "127.0.0.1",             # IP loopback explicite
    r".\SQLEXPRESS",         # instance Express par défaut
    r"localhost\SQLEXPRESS", # idem avec hostname
    r"(local)",              # alias SQL Server natif
)


def _build_sql_auth_uri(server: str, login: str, password: str) -> str:
    """URI SQLAlchemy avec SQL Server Authentication."""
    drv = _SQL_DRIVER.replace(" ", "+")
    return (
        f"mssql+pyodbc://{login}:{password}@{server}/{_SQL_DB}"
        f"?driver={drv}&TrustServerCertificate=yes&Connection+Timeout=6"
    )


def _build_win_auth_uri(server: str) -> str:
    """URI SQLAlchemy avec Windows Authentication (trusted_connection)."""
    drv = _SQL_DRIVER.replace(" ", "+")
    return (
        f"mssql+pyodbc://@{server}/{_SQL_DB}"
        f"?driver={drv}&trusted_connection=yes&TrustServerCertificate=yes"
        f"&Connection+Timeout=6"
    )


def _try_connect_sql_auth(login: str, password: str) -> tuple[object | None, str]:
    """
    Essaie SQL Server Authentication sur chaque candidat serveur.
    Retourne (engine_connecté, serveur_utilisé) ou (None, message_erreur).
    """
    from sqlalchemy import create_engine, text

    last_err = ""
    for server in _SERVER_CANDIDATES:
        try:
            eng = create_engine(
                _build_sql_auth_uri(server, login, password),
                pool_pre_ping=True, pool_size=1, max_overflow=0,
            )
            with eng.connect() as conn:
                conn.execute(text("SELECT 1"))   # test rapide
            return eng, server
        except Exception as exc:
            msg = str(exc)
            # Mauvais mot de passe → inutile de tester les autres serveurs
            if "Login failed" in msg or "28000" in msg:
                return None, "bad_credentials"
            last_err = msg

    return None, last_err


def _try_connect_win_auth() -> tuple[object | None, str]:
    """
    Essaie Windows Authentication sur chaque candidat serveur.
    Retourne (engine_connecté, serveur_utilisé) ou (None, message_erreur).
    """
    from sqlalchemy import create_engine, text

    last_err = ""
    for server in _SERVER_CANDIDATES:
        try:
            eng = create_engine(
                _build_win_auth_uri(server),
                pool_pre_ping=True, pool_size=1, max_overflow=0,
            )
            with eng.connect() as conn:
                conn.execute(text("SELECT 1"))
            return eng, server
        except Exception as exc:
            last_err = str(exc)

    return None, last_err


def _fetch_app_user(engine, login: str) -> dict | None:
    """Lit la ligne AppUsers pour ce login. Retourne None si absent/inactif."""
    from sqlalchemy import text

    with engine.connect() as conn:
        row = conn.execute(
            text("""
                SELECT login_name, role_name, full_name, email
                FROM   dbo.AppUsers
                WHERE  login_name = :login
                  AND  is_active  = 1
            """),
            {"login": login},
        ).fetchone()

    if row is None:
        return None
    return {
        "login":     row.login_name,
        "role":      row.role_name,
        "full_name": row.full_name,
        "email":     row.email,
    }


# ── Mots de passe de référence (fallback Windows Auth) ───────────
# Utilisés uniquement si SQL Server n'est pas en mode Mixed Authentication.
# Doit correspondre aux mots de passe créés dans setup_roles_logins.sql.
_FALLBACK_PASSWORDS: dict[str, str] = {
    "ranim_chikhrouhou": "Ranim@Marketing2025!",
    "naima_sarraj":      "Naima@Finance2025!",
    "anas_allam":        "Anas@CRM2025!",
}


def authenticate(login: str, password: str) -> tuple[bool, str, dict]:
    """
    Authentifie l'utilisateur avec une stratégie en 2 niveaux :

    Niveau 1 — SQL Server Authentication (recommandé) :
      Tente une vraie connexion SQL avec login/password sur plusieurs
      noms de serveur. Nécessite Mixed Mode activé dans SSMS.

    Niveau 2 — Fallback Windows Auth + validation locale :
      Si SQL Auth échoue à cause d'un problème réseau/TCP, tente
      Windows Auth (comme SSMS) et vérifie le mot de passe dans
      _FALLBACK_PASSWORDS, puis lit le rôle dans AppUsers.

    Retourne (succès, message_erreur, données_utilisateur).
    """
    login = login.strip()
    if not login or not password.strip():
        return False, "Veuillez saisir votre login et votre mot de passe.", {}

    # ── Niveau 1 : SQL Server Authentication ────────────────────
    engine, result = _try_connect_sql_auth(login, password)

    if engine is not None:
        user = _fetch_app_user(engine, login)
        if user is None:
            return (
                False,
                f"Connexion SQL réussie mais '{login}' est absent de dbo.AppUsers. "
                "Contactez l'administrateur.",
                {},
            )
        return True, "", user

    if result == "bad_credentials":
        return False, "Login ou mot de passe incorrect.", {}

    # ── Niveau 2 : Fallback Windows Auth ────────────────────────
    # Vérification locale du mot de passe avant d'ouvrir la connexion
    expected_pwd = _FALLBACK_PASSWORDS.get(login)
    if expected_pwd is None:
        return (
            False,
            f"Login '{login}' inconnu. Vérifiez que votre login SQL Server "
            "a bien été créé via setup_roles_logins.sql.",
            {},
        )
    if password.strip() != expected_pwd:
        return False, "Login ou mot de passe incorrect.", {}

    # Mot de passe local OK → connexion Windows Auth pour lire AppUsers
    win_engine, win_result = _try_connect_win_auth()
    if win_engine is None:
        # Aucune connexion possible — diagnostic complet
        return (
            False,
            (
                "Impossible de joindre SQL Server. Vérifiez :\n"
                "1. SQL Server Configuration Manager → TCP/IP activé\n"
                "2. Service 'SQL Server (MSSQLSERVER)' démarré\n"
                "3. Nom du serveur correct dans ml_paths.py "
                f"(actuellement : {_SQL_SERVER})"
            ),
            {},
        )

    user = _fetch_app_user(win_engine, login)
    if user is None:
        return (
            False,
            f"Connexion Windows OK mais '{login}' est absent de dbo.AppUsers.",
            {},
        )

    return True, "", user


# ── Utilitaires session ──────────────────────────────────────────
def logout(st_session) -> None:
    """Efface toutes les clés de session liées à l'authentification."""
    for key in SESSION_KEYS.values():
        st_session.pop(key, None)
    st_session.pop("nav_page", None)


def is_authenticated(st_session) -> bool:
    return bool(st_session.get(SESSION_KEYS["authenticated"], False))


def get_role(st_session) -> str:
    return st_session.get(SESSION_KEYS["role"], "")


def get_full_name(st_session) -> str:
    return st_session.get(SESSION_KEYS["full_name"], "")
