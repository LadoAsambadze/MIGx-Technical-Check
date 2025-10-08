from sqladmin.authentication import AuthenticationBackend
from starlette.requests import Request
from app.services.auth_service import AuthService


class AdminAuth(AuthenticationBackend):
    """
    Custom authentication backend for SQLAdmin panel.
    Uses the same AuthService used for the API.
    """

    def __init__(self, secret_key: str):
        super().__init__(secret_key=secret_key)

    async def login(self, request: Request) -> bool:
        form = await request.form()
        email = form.get("username")
        password = form.get("password")

        # Validate credentials
        user = AuthService.login_user_for_admin(email, password)
        if not user:
            return False

        # Store user info in session
        request.session.update({"user": user.email})
        return True

    async def logout(self, request: Request) -> bool:
        request.session.clear()
        return True

    async def authenticate(self, request: Request):
        # Called to check if user is authenticated
        if "user" in request.session:
            return True
        return False
