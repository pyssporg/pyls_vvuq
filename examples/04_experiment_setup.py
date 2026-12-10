"""Build and round-trip an LS-UQ ExperimentSetup document.

Shows how to wire a ``Model``, an ``ExperimentSet`` with a forward-UQ
``ParameterSet`` and a setup name, save the document as XML under the system
temp directory, load it back through ``load_xml``, and print the resulting XML.

Run from the repository root:

    python examples/04_experiment_setup.py

Prerequisites: the base install (``lxml``).
"""

import os
import tempfile

from pylsuq import (
    ExperimentSet,
    ExperimentSetup,
    ForwardUncertaintyQuantification,
    Model,
    ParameterSet,
    load_xml,
    save_xml,
)

path = os.path.join(tempfile.gettempdir(), "pylsuq_04_experiment_setup.xml")

model = Model(name="Example model", file="Example.fmu")
experiment_set = ExperimentSet(ForwardUncertaintyQuantification(ParameterSet()))
setup = ExperimentSetup(model, experiment_set, name="Example setup")

save_xml(path, setup)
loaded = load_xml(path)

assert isinstance(loaded, ExperimentSetup)
assert loaded.name == "Example setup"
assert loaded.model.name == "Example model"
assert loaded.model.file == "Example.fmu"
assert isinstance(loaded.experiment_set.forward_uq.parameter_set, ParameterSet)

print(f"saved to: {path}")
print(f"model: {loaded.model.name} ({loaded.model.file})")
print(f"setup name: {loaded.name}")
with open(path) as handle:
    print(handle.read())
