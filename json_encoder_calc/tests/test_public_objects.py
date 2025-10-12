import inspect

import numpy
from json_encoder_calc.public_enums import PublicEnums
from json_encoder_calc.public_objects import (
    encode_public_object, load_public_object, is_public_object, PublicObjects)
from json_encoder_calc.tests.dummy_objects import Dummy1, Dummy2
from json_encoder_calc.tests.dummy_enums import DummyEnum1


def test_singleton_behaviour():
    instance_1 = PublicObjects()
    instance_2 = PublicObjects()
    assert instance_1 is instance_2
    assert instance_1 is PublicObjects()

    instance_1.clear()
    assert len(instance_1.name_to_class_object) == 0
    assert len(instance_2.name_to_class_object) == 0

    instance_2.register_object(Dummy1)
    assert len(instance_1.name_to_class_object) == 1
    assert 'Dummy1' in instance_1
    assert len(instance_2.name_to_class_object) == 1
    assert 'Dummy1' in instance_2

    PublicObjects.clear()
    assert instance_1 is instance_2
    assert len(instance_1.name_to_class_object) == 0
    assert len(instance_2.name_to_class_object) == 0


def test_singleton_interference():
    # prepare public enums for test
    PublicEnums.clear()
    public_enums = PublicEnums()
    assert len(public_enums.name_to_class_object) == 0
    public_enums.register_enum(DummyEnum1)
    assert len(public_enums.name_to_class_object) == 1
    assert 'DummyEnum1' in public_enums

    # prepare public objects for test
    PublicObjects.clear()
    public_objects = PublicObjects()
    assert len(public_objects.name_to_class_object) == 0
    public_objects.register_object(Dummy1)
    assert len(public_objects.name_to_class_object) == 1
    assert 'Dummy1' in public_objects

    # validate instances of public enums and objects is not the same and that
    # registration in one does not interfere with the other (sanity check)
    assert public_objects is not public_enums
    assert 'Dummy1' not in public_enums
    assert 'DummyEnum1' not in public_objects

    # clear public enums and validate that public object did not change
    PublicEnums.clear()
    assert 'DummyEnum1' not in public_enums
    assert 'Dummy1' in public_objects

    # re-register enum, clear public object and validate public enums did not
    # change
    public_enums.register_enum(DummyEnum1)
    assert 'DummyEnum1' in public_enums
    PublicObjects.clear()
    assert 'Dummy1' not in public_objects
    assert 'DummyEnum1' in public_enums


def test_public_objects():
    # remove any registered objects to avoid interfering with test
    PublicObjects.clear()

    instance_1 = PublicObjects()

    # validate that there are no registered objects
    assert len(list(instance_1.values())) == 0
    assert len(instance_1.name_to_class_object) == 0

    # validate registration
    instance_1.register_object(Dummy1)
    assert 'Dummy1' in instance_1.name_to_class_object.keys()
    assert 'Dummy1' in instance_1
    assert inspect.isclass(instance_1['Dummy1'])

    # validate singleton behaviour
    instance_2 = PublicObjects()
    assert instance_1 is instance_2
    assert inspect.isclass(instance_2['Dummy1'])
    instance_2.register_object(Dummy2)
    assert inspect.isclass(instance_1['Dummy2'])


def test_is_encoded_public_object():
    # remove any registered objects to avoid interfering with test
    PublicObjects.clear()

    dummy_instance = Dummy1(1)
    assert not is_public_object(dummy_instance)
    PublicObjects().register_object(Dummy1)
    assert is_public_object(dummy_instance)


def test_encode_decode():
    PublicObjects.clear()
    PublicObjects.register_object(Dummy1)
    PublicObjects.register_object(Dummy2)

    dummy1_0 = Dummy1(value=0)
    memento = encode_public_object(dummy1_0)
    dummy1_1 = load_public_object(memento)
    assert dummy1_0 is not dummy1_1
    assert dummy1_1.value == 0
    assert dummy1_0.value == dummy1_1.value

    native_data = [0, 1, 2]
    numpy_data = numpy.array([3, 4])
    nested_native_data = [(6, 7), (8, 9)]
    dummy2_0 = Dummy2(
        number=2, name='dummy',
        native_data=native_data, numpy_data=numpy_data,
        nested_native_data=nested_native_data, custom_object=dummy1_0,
    )
    memento = encode_public_object(dummy2_0)
    dummy2_1 = load_public_object(memento)
    assert dummy2_0 is not dummy2_1
    assert dummy2_1.number == 2
    assert dummy2_1.name == 'dummy'
    assert numpy.array_equal(dummy2_1.native_data, native_data)
    assert numpy.array_equal(dummy2_1.numpy_data, numpy_data)
    assert numpy.array_equal(dummy2_1.nested_native_data, nested_native_data)
    assert dummy2_1.custom_object.value == dummy1_0.value
