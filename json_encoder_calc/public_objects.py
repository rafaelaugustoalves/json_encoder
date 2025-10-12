from typing import Any, Dict, Iterable, Type

from json_encoder_calc.memento_utils import (
    OBJECT_CLASS_KEY, OBJECT_MEMENTO_KEY, is_default_encoded_object, Singleton,
    EncodableObject, format_object_memento,
)


class PublicObjects(Singleton):
    name_to_class_object: Dict[str, Any] = {}
    # def init(self):
    #     self.name_to_class_object: Dict[str, Any] = {}

    @classmethod
    def register_object(cls, new_object: Type[EncodableObject]) -> None:
        cls.name_to_class_object[new_object.__name__] = new_object

    @classmethod
    def __contains__(cls, object_name: str) -> bool:
        return object_name in cls.name_to_class_object.keys()

    @classmethod
    def __getitem__(cls, object_name: str) -> EncodableObject:
        return cls.name_to_class_object[object_name]

    @classmethod
    def values(cls) -> Iterable[EncodableObject]:
        return cls.name_to_class_object.values()

    @classmethod
    def clear(cls):
        cls.name_to_class_object = {}


def is_encoded_public_object(obj: Any) -> bool:
    # Check if object has the expected encoded format
    if not is_default_encoded_object(obj):
        return False  # raise TypeError('Object is not default encoded')

    object_class = obj[OBJECT_CLASS_KEY]
    if object_class in PublicObjects():
        return True
    else:
        return False


def is_public_object(obj: object) -> bool:
    # We need to check only for instances, so it does not matter that this will
    # return 'type' for classes
    object_class = type(obj).__name__
    if object_class in PublicObjects():
        return True
    return False


def load_public_object(encoded_public_object: Dict[str, Any]) -> Any:
    object_class = encoded_public_object[OBJECT_CLASS_KEY]
    object_memento = encoded_public_object[OBJECT_MEMENTO_KEY]
    obj_class = PublicObjects()[object_class]
    object_instance = obj_class.load_encoded_memento(object_memento)
    return object_instance

def encode_public_object(obj: EncodableObject) -> Dict[str, Any]:
    if not is_public_object(obj):
        raise TypeError(f'Expect a public object, got {obj}')
    memento = obj.create_encoded_memento()
    return format_object_memento(obj, memento)
