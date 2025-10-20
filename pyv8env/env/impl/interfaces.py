# Auto-alias V8 interface classes from env.chrome to env.impl namespace
# Following the env.impl structure, provide interface class names without the V8 prefix
# so that `from pyv8env.env.impl import <Interface>` works for all generated interfaces.

from ..chrome import *  # brings in classes like V8Window, V8Document, etc.

# Create aliases without the leading 'V8' prefix for all imported V8 classes.
_glob = globals()
_aliases = []
for _name, _obj in list(_glob.items()):
    if _name.startswith("V8") and isinstance(_obj, type):
        _alias = _name[2:]
        # Only set alias if not already defined in this module
        if _alias not in _glob:
            _glob[_alias] = _obj
            _aliases.append(_alias)

# Limit star import from this module to non-prefixed aliases only
__all__ = tuple(_aliases)

del _name, _obj, _alias, _glob, _aliases
