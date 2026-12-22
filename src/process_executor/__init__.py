"""Reusable multiprocessing execution support."""

from .executor import ProcessExecutor
from .shared_context import SharedContext

__all__ = [
    "ProcessExecutor",
    "SharedContext",
]

# modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)
from .version import __version__ as __version__
