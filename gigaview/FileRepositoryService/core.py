import io
from functools import wraps

from minio import Minio
from minio.commonconfig import ENABLED
from minio.deleteobjects import DeleteObject
from minio.error import S3Error
from minio.lifecycleconfig import (
    Expiration,
    LifecycleConfig,
    Rule,
)
from minio.versioningconfig import SUSPENDED, VersioningConfig


def ensure_client(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        if self._is_expired():
            self._refresh_client()
        return func(self, *args, **kwargs)

    return wrapper


class S3ServiceClient:
    def __init__(self, storage_address: str, access_key: str, password: str):
        self.hello = "hello_world"

    def print(self):
        print(self.hello)
