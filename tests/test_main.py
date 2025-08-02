from pytest_bdd import scenarios, given, when, then, parsers
import importlib.util
import tempfile
import os

# Load the feature(s)
scenarios('../features/add_function.feature')

# Helper to dynamically load the function from a string
def load_function_from_source(source_code: str, func_name: str):
    # Write to temp file and import it
    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, "module_under_test.py")
        with open(path, "w", encoding="utf-8") as f:
            f.write(source_code)
        spec = importlib.util.spec_from_file_location("module_under_test", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return getattr(module, func_name)


@given(parsers.parse('the function "{source}"'))
def add_function(source):
    # assume function name is 'add' for this feature; extract it generically if needed
    func = load_function_from_source(source, "add")
    return func


@when(parsers.parse('I call add with {a:d} and {b:d}'))
def result(add_function, a, b):
    return add_function(a, b)


@then(parsers.parse('the result should be {expected:d}'))
def check_result(result, expected):
    assert result == expected
