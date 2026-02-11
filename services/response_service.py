from repositories import response_repository


def create_response(name: str, description: str):

    if not name:
        raise ValueError("Name is required")

    return response_repository.create_response(
        name=name,
        description=description
    )


def get_all_responses():
    return response_repository.get_all_responses()


def delete_response(response_id: int):
    return response_repository.delete_response(response_id)
