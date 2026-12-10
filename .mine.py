
import gc
import time

# FPS BOOSTER 6.0
# BombSquad 1.8.11

if not globals().get("_FPS_BOOSTER_ACTIVE", False):

    _FPS_BOOSTER_ACTIVE = True

    _FPS_OLD_GC = gc.get_threshold()

    _FPS_NEW_GC = (
        max(_FPS_OLD_GC[0] + 1, int(_FPS_OLD_GC[0] * 1.20)),
        _FPS_OLD_GC[1],
        _FPS_OLD_GC[2]
    )

    gc.set_threshold(*_FPS_NEW_GC)

    _FPS_STATS = {
        "collections": 0,
        "slow": 0,
        "max_pause_ms": 0.0,
        "start": None
    }

    def _fps_gc_callback(phase, info):

        if phase == "start":
            _FPS_STATS["start"] = time.perf_counter()

        elif phase == "stop":

            start = _FPS_STATS["start"]

            if start is not None:

                pause = (
                    time.perf_counter() - start
                ) * 1000

                _FPS_STATS["collections"] += 1

                _FPS_STATS["max_pause_ms"] = max(
                    _FPS_STATS["max_pause_ms"],
                    pause
                )

                if pause >= 25:
                    _FPS_STATS["slow"] += 1

                _FPS_STATS["start"] = None

    if hasattr(gc, "callbacks"):
        gc.callbacks.append(_fps_gc_callback)

    print("FPS BOOSTER 6.0 ACTIVATED")
    print("Old GC:", _FPS_OLD_GC)
    print("New GC:", gc.get_threshold())

else:
    print("FPS BOOSTER 6.0 ALREADY ACTIVE")
