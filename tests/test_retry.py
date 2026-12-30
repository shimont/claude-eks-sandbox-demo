from src.retry import call, delays


def test_delay_doubles():
    assert delays(4) == [1, 2, 4, 8]


def test_other_base():
    assert delays(3, base=0.5) == [0.5, 1, 2]


def test_call_tries_again():
    answers = [ConnectionError(), ConnectionError(), "ok"]
    waits = []

    def action():
        answer = answers.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return answer

    assert call(action, sleep=waits.append) == "ok"
    assert waits == [1, 2]


def test_delay_never_exceeds_cap():
    assert delays(8) == [1, 2, 4, 8, 16, 30, 30, 30]
