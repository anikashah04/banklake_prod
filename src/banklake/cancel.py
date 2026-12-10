"""Cooperative stop for a pipeline run. The Stop button sets a flag; ingestion and the transformation engine look at it between tables
and stop cleanly, and any Spark job that is running is cancelled so the stop does not wait for a long query."""
import threading

_event = threading.Event()
sticky = False        # True while Run Entire Pipeline owns the run, so the stages it starts do not clear the flag


class Cancelled(Exception):
    """The user pressed Stop."""


def request() -> None:
    _event.set()
    try:                                       # cancel the Spark job that is running right now, if a session exists
        from pyspark import SparkContext  # noqa: PLC0415
        sc = SparkContext._active_spark_context
        if sc is not None:
            sc.cancelAllJobs()
    except Exception:  # noqa: BLE001 - the flag alone is enough to stop between tables
        pass


def reset() -> None:
    if not sticky:
        _event.clear()


def force_reset() -> None:
    _event.clear()


def is_set() -> bool:
    return _event.is_set()


def check() -> None:
    if _event.is_set():
        raise Cancelled("Stopped by the user.")
