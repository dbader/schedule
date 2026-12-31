import pytest
from schedule import Scheduler, ScheduleValueError


def test_time_must_match_entire_field():
    scheduler = Scheduler()
    for unit, value in [("day", "13:45"), ("hour", "12:59"), ("minute", ":30")]:
        job = getattr(scheduler.every(), unit)
        with pytest.raises(ScheduleValueError):
            job.at(value + "\n")
        assert job.at(value) is job
