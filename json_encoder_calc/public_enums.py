from enum import Enum
from typing import Any, Dict, Type

from json_encoder_calc.memento_utils import Singleton


class PublicEnums(Singleton):
    name_to_class_object: Dict[str, Any] = {}

    @classmethod
    def register_enum(cls, new_object: Type[Enum]) -> None:
        cls.name_to_class_object[new_object.__name__] = new_object

    @classmethod
    def __contains__(cls, object_name: str) -> bool:
        return object_name in cls.name_to_class_object.keys()

    @classmethod
    def __getitem__(cls, object_name: str) -> Any:
        return cls.name_to_class_object[object_name]

    @classmethod
    def values(cls):
        return cls.name_to_class_object.values()

    @classmethod
    def clear(cls):
        cls.name_to_class_object = {}


def is_public_enum(obj: Any) -> bool:
    # Check if object is an encoded enum
    try:
        if '__enum__' in obj:
            _, name, member = obj.split('.')
            if name in PublicEnums():
                return True
    except TypeError:
        pass

    # Check if object is a python enum
    if type(obj) in PublicEnums().values():
        return True

    return False


def encode_enum(obj: PublicEnums):
    if not is_public_enum(obj):
        raise ValueError(f'Object {obj} is not known public enum')
    return f'__enum__.{obj}'


def decode_enum(d: Any):
    if '__enum__' in d:
        _, name, member = d.split('.')
        return getattr(PublicEnums()[name], member)
    else:
        return d
