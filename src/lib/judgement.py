from enum import IntEnum, auto


class Judgement(IntEnum):
	PERFECT = 0
	GREAT = auto()
	GOOD = auto()
	MISS = auto()

acc = {
	Judgement.MISS: 0,
	Judgement.GOOD: 50,
	Judgement.GREAT: 80,
	Judgement.PERFECT: 100,
}

combo = {
	Judgement.MISS: False,
	Judgement.GOOD: True,
	Judgement.GREAT: True,
	Judgement.PERFECT: True,
}
