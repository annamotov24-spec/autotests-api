from typing import TypedDict

from httpx import Response

from clients.api_client import APIClient


class PublicUsersDict(TypedDict):
    """
    Структура запроса на создание юзера.
    """
    email: str
    password: str
    lastName: str
    firstName: str
    middleName: str


class PublicUsersClient(APIClient):
    """
    Клиент для создания юзера через /api/v1/users
    """

    def create_user_api(self, request: PublicUsersDict) -> Response:
        """
        Метод выполняет создание пользователя.

        :param request: Словарь с email, password, lastName, firstName, middleName.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post("/api/v1/users", json=request)
