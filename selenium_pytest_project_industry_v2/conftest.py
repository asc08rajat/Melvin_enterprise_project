
import pytest, os, traceback
from framework.logger import get_logger

log = get_logger()
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

def _derive_module_from_classname(classname: str) -> str:
    # classname like tests.app.<module>.<file>.<Class>
    parts = classname.split(".")
    if len(parts) >= 3 and parts[0] == "tests" and parts[1] == "app":
        return parts[2]
    return "UNKNOWN"

def _derive_classname(item) -> str:
    # Prefer fully qualified path derived from file + class name to ensure consistent "tests.app...."
    file_rel = os.path.relpath(str(item.fspath), PROJECT_ROOT).replace("\\", "/")
    # file_rel: tests/app/<module>/<file>.py
    m = item.cls.__name__ if item.cls else "UNKNOWN_CLASS"
    if file_rel.startswith("tests/"):
        mod_path = file_rel[:-3].replace("/", ".")  # drop .py
        return f"{mod_path}.{m}"
    return m

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when != "call" or not rep.failed:
        return

    classname = _derive_classname(item)
    file_rel = os.path.relpath(str(item.fspath), PROJECT_ROOT)
    module = _derive_module_from_classname(classname)

    # Reliable exception type from call.excinfo
    exc_type = "UNKNOWN_EXCEPTION"
    try:
        if call.excinfo and call.excinfo.type:
            exc_type = call.excinfo.type.__name__
    except Exception:
        pass

    log.error(
        '\n'
        f'classname="{classname}"\n'
        f'name="{item.name}"\n'
        f'file="{file_rel}"\n'
        f'module="{module}"\n'
        f'exception_type="{exc_type}"\n\n'
        + "".join(traceback.format_exception(call.excinfo.type, call.excinfo.value, call.excinfo.tb)) if call.excinfo else str(rep.longrepr)
    )
