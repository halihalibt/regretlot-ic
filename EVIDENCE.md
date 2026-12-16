# Stable Studionet

[Contract](https://explorer-studio.genlayer.com/address/0xA232e118FA356C43CCd9E4199F2EE483e0FB5274) · Chain 61999 · RPC https://studio.genlayer.com/api

The [source](contract.py) matched the deployed code byte for byte. SHA-256 `7326ea73fc354a2034f07c94fa51ed86fa4cba5fd14f1d6e400ed2c2761be4da`.

## Consensus

All three transactions below reached FINALIZED with SUCCESS leader execution and MAJORITY_AGREE in NORMAL mode. The denominator counts all recorded vote entries including idle validators.

| Transaction | Agree / entries |
| --- | --- |
| [deploy](https://explorer-studio.genlayer.com/transactions/0x35688c1b1bba3405f034c42c32253ca716fad68e3372c282a4d9bc6a673316a1) | 4/5 |
| [SOLVED](https://explorer-studio.genlayer.com/transactions/0xb490b56493828398e6b8b627711c0c630ec7919350a20fffe3e020b623a446b9) | 3/5 |
| [CONFLICT](https://explorer-studio.genlayer.com/transactions/0xb315382d7d7006611e312d2e7d1147d34bfb148b0ee35ccc47cdcb70becc5891) | 3/5 |

The reports intersect at 15–35 units. The optimal lot is 30. The second pair of exact reports conflicts at 12 versus 17.

[RPC receipts and finalized records](evidence/live.json) · [Contract schema](evidence/schema.json)

To inspect the records, use genlayer-js 2.2.1 with the studionet preset. Read `decision` with owner `0x4a2D7eab30F8c5718b5cC42bBb607653b8A4DE29` and the first argument in each [example](examples.json). Set transactionHashVariant to `latest-final`. Compare the decoded JSON with the corresponding record. The deployer and record owner are separate test addresses.

## Fee policy and rejection

The [earlier deployment receipt](evidence/rejection.json) reports FeesDistributionMissing before consensus with genlayer-js 1.1.8. The successful transactions used 2.2.1 with estimateTransactionFees, 300 time units each for leader and validator, zero configured rotations and no appeal. Protocol deposits used Studio faucet tokens. No application payment was attached.

## Offline checks

`python3 test_state.py` replaces storage and model calls with scripted responses. It checks independent disagreement rejection, sender isolation and immutable records. Only the RPC receipts above represent network consensus.
