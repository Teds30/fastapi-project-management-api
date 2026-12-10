from typing import TypeVar

from app.core.database import session_dependency
from app.shared.services.base_service import BaseService

ServiceT = TypeVar("ServiceT", bound=BaseService)


def get_service[ServiceT: BaseService](service_class: type[ServiceT]):
    def provide(session: session_dependency) -> ServiceT:
        return service_class(session)

    return provide
