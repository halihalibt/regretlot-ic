from pathlib import Path
# Execute the contract entry point with two independent, scripted model outputs.
# Only the storage and consensus boundaries are substituted.
from types import SimpleNamespace as NS
from unittest.mock import Mock


class Return:
    def __init__(self, value):
        self.calldata = value


def simulate(leader, validator):
    proposal = Return(leader())
    if not validator(proposal):
        raise RuntimeError("disagreement")
    return proposal.calldata


gl = NS(Contract=object, vm=NS(Return=Return, run_nondet_unsafe=simulate),
        public=NS(write=lambda f:f, view=lambda f:f),
        message=NS(sender_address='0xABC'), nondet=NS(exec_prompt=Mock()))
TreeMap = dict
exec(Path('contract.py').read_text().replace('from genlayer import *', ''))


def exercise(write, read, args, first, different, expected):
    gl.nondet.exec_prompt.side_effect = [first, different]
    try:
        write(*args)
    except RuntimeError as error:
        assert str(error) == "disagreement"
    else:
        raise AssertionError("different interpretations accepted")
    assert read('0xabc', args[0]) == ''
    gl.nondet.exec_prompt.side_effect = [first, first]
    assert write(*args) == expected
    assert json.loads(read('0xabc', args[0]))['state'] == expected
    assert read('0xdef', args[0]) == ''
    try:
        write(*args)
    except ValueError:
        pass
    else:
        raise AssertionError("overwrite allowed")

c = RegretLot()
c.decisions = {}
exercise(c.quote, c.decision, [3, ['around five'], [0,10], 1,1],
         {'bounds':[[]]}, {'bounds':[[5,5]]}, 'REVIEW')
exercise(c.quote, c.decision, [4, ['0 to 10', '2 to 8'], [0,10], 1,1],
         {'bounds':[[0,10],[2,8]]}, {'bounds':[[0,9],[2,8]]}, 'SOLVED')
assert json.loads(c.decision('0xabc',4))['optimal'] == [0,10]
