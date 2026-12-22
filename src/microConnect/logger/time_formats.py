import time


def get_current_timestamp(seconds_stamp: int | None = None) -> str:
    lt = time.localtime(seconds_stamp)
    return f"{lt.tm_mday}.{lt.tm_mon}.{lt.tm_year} {str(lt.tm_hour).zfill(2)}:{str(lt.tm_min).zfill(2)}:{str(lt.tm_sec).zfill(2)}"
