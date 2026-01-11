from importlib import import_module
import sys as _sys

_module = import_module("apps.tender")
_sys.modules[__name__] = _module
