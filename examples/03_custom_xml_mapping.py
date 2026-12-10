"""Map a custom (non-LS-UQ) dataclass tree to and from XML.

Shows the mini-library directly: a ``Family`` document holds ``Father`` and
``Mother``, a ``list[Child]``, and an optional ``pet`` that is a ``Dog``, a
``Cat`` or ``None``. It saves the document, loads it back, mutates the pet,
saves again, and prints the resulting XML.

Run from the repository root:

    python examples/03_custom_xml_mapping.py

Prerequisites: the base install (``lxml``); no geometry extra.
"""

import os
import tempfile
from dataclasses import dataclass, field

from pylsuq import load_xml, save_xml
from pylsuq.domelem import DomElem, xml_attr


@dataclass
class Child(DomElem):
    name: str = field(metadata=xml_attr())
    age: int = field(metadata=xml_attr())


@dataclass
class Parent:
    name: str = field(metadata=xml_attr())
    occupation: str | None = field(default=None, metadata=xml_attr())


@dataclass
class Father(DomElem, Parent):
    pass


@dataclass
class Mother(DomElem, Parent):
    pass


@dataclass
class Pet:
    name: str = field(metadata=xml_attr())


@dataclass
class Dog(DomElem, Pet):
    favorite_food: str = field(default="Bone", metadata=xml_attr(name="favoriteFood"))


@dataclass
class Cat(DomElem, Pet):
    fur_softness: float = field(default=0.5, metadata=xml_attr(name="furSoftness"))


@dataclass
class Family(DomElem, is_document=True):
    father: Father
    mother: Mother
    children: list[Child]
    pet: Dog | Cat | None = None


path = os.path.join(tempfile.gettempdir(), "pylsuq_03_custom_xml_mapping.xml")

family = Family(
    father=Father(name="Bob"),
    mother=Mother(name="Alice", occupation="Software Security Engineer"),
    children=[Child("Charlie", 7), Child("Dora", 11)],
)
save_xml(path, family)

loaded = load_xml(path)
print(f"saved to: {path}")
print(f"children loaded: {len(loaded.children)}")
print(f"pet loaded: {loaded.pet}")

loaded.pet = Cat("Ronja", fur_softness=0.999)
save_xml(path, loaded)

reloaded = load_xml(path)
print(f"pet after update: {type(reloaded.pet).__name__} named {reloaded.pet.name}")
with open(path) as handle:
    print(handle.read())
