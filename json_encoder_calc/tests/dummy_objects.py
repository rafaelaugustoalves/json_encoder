from typing import Dict, Any, List, Tuple

from numpy.typing import NDArray

from json_encoder_calc.memento_utils import EncodableObject
from json_encoder_calc.public_objects import (
    encode_public_object, load_public_object)


class Dummy1(EncodableObject):
    def __init__(self, value: float):
        self.value = value

    def create_encoded_memento(self) -> Dict[str, Any]:
        return {'value': self.value}

    @classmethod
    def load_encoded_memento(cls, memento: Dict[str, Any]) -> 'Dummy1':
        return cls(value=memento['value'])


class Dummy2(EncodableObject):
    def __init__(
        self,
        number: int,
        name: str,
        native_data: List[int],
        numpy_data: NDArray,
        nested_native_data: List[Tuple[int, int]],
        custom_object: Dummy1,
    ):
        self.number = number
        self.name = name
        self.native_data = native_data
        self.numpy_data = numpy_data
        self.nested_native_data = nested_native_data
        self.custom_object = custom_object

    def create_encoded_memento(self) -> Dict[str, Any]:
        custom_object_memento = encode_public_object(self.custom_object)
        return {
            'number': self.number,
            'name': self.name,
            'native_data': self.native_data,
            'numpy_data': self.numpy_data,
            'nested_native_data': self.nested_native_data,
            'custom_object': custom_object_memento,
        }

    @classmethod
    def load_encoded_memento(cls, memento: Dict[str, Any]) -> 'Dummy2':
        memento['custom_object'] = load_public_object(memento['custom_object'])
        return cls(**memento)
