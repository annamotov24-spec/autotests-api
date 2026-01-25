from typing import TypedDict

from httpx import Response

from clients.api_client import APIClient


class GetExercisesDict(TypedDict):
    courseId: str
    """
     Структура запроса для получения списка заданий
      """
class CreateUpdateExerciseDict(TypedDict):
    title: str
    courseId: str
    maxScore: int
    minScore: int
    orderIndex: int
    description: str
    estimatedTime: str
    """
     Структура запроса для создания  и обновления заданий
      """

class ExercisesClient(APIClient):
    """
    Клиент для работы с /api/v1/exercises
    """

    def get_exercises_api(self, query: GetExercisesDict) -> Response:
        """
            Метод получения списка заданий.

            :param query :  словарь с courseId
            :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get("/api/v1/exercises", params=query)

    def get_exercise_api(self, exercise_id: str) -> Response:
        """
            Метод получения информации о задании.

            :param exercise_id : порядковый номер задания
            :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(f"/api/v1/exercises{exercise_id}")

    def create_exercise_api(self, request: CreateUpdateExerciseDict) -> Response:
        """
           Метод получения информации о задании.

           :param request :Словари с  title, courseId, maxScore, minScore,orderIndex,description,estimatedTime
           :return: Ответ от сервера в виде объекта httpx.Response
        """

        return self.post("api/v1/exercises", json=request)
    def update_exercise_api(self, exercise_id: str, request: CreateUpdateExerciseDict) -> Response:

        """
           Метод изменения задания.

           :param exercise_id : порядковый номер задания
           :param request: Словари с title,courseId, maxScore, minScore,orderIndex,description,estimatedTime
           :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.patch(f"/api/v1/exercises{exercise_id}",json=request)

    def delete_exercise_api(self, exercise_id: str) -> Response:
        """
           Метод удаления задания.

           :param exercise_id : порядковый номер задания
           :return: Ответ от сервера в виде объекта httpx.Response

        """
        return self.delete(f"/api/v1/exercises{exercise_id}")




