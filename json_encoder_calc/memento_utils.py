import copy
from abc import ABC, abstractmethod
from typing import Dict, Any

OBJECT_CLASS_KEY = 'OBJECT_CLASS_KEY'
OBJECT_MEMENTO_KEY = 'OBJECT_MEMENTO_KEY'


class Singleton(object):
    # Source: https://www.python.org/download/releases/2.2/descrintro/#__new__
    def __new__(cls, *args, **kwargs):
        it = cls.__dict__.get("__it__")
        if it is not None:
            return it
        cls.__it__ = it = object.__new__(cls)
        it.init(*args, **kwargs)
        return it

    def init(self, *args, **kwargs):
        """
        In case the child object needs an __init__ step, it should overwrite
        init() and NOT __init__()
        """
        pass


class EncodableObject(ABC):
    @abstractmethod
    def create_encoded_memento(self) -> Dict[str, Any]:
        pass

    @classmethod
    @abstractmethod
    def load_encoded_memento(cls, memento: Dict[str, Any]) -> object:
        pass


def create_basic_encoded_object(object_instance: Any) -> Dict[str, Any]:
    class_name = type(object_instance).__name__
    attributes = copy.deepcopy(vars(object_instance))
    encoded_object = {OBJECT_CLASS_KEY: class_name, OBJECT_MEMENTO_KEY: attributes}
    return encoded_object


def format_object_memento(
    object_instance: Any,
    memento: Dict[str, Any],
) -> Dict[str, Any]:
    class_name = type(object_instance).__name__
    return {OBJECT_CLASS_KEY: class_name, OBJECT_MEMENTO_KEY: memento}


def is_default_encoded_object(obj: Any) -> bool:
    # Check if object has the expected encoded format
    expected_keys = [OBJECT_CLASS_KEY, OBJECT_MEMENTO_KEY]
    expected_keys.sort()
    try:
        keys = list(obj.keys())
        keys = sorted(keys)
        if keys == expected_keys:
            return True
    except AttributeError:
        return False
    return False
