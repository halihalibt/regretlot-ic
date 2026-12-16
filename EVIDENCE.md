# Stable Studionet deployment

[Contract](https://explorer-studio.genlayer.com/address/0xA232e118FA356C43CCd9E4199F2EE483e0FB5274) · Chain 61999 · RPC https://studio.genlayer.com/api

[Deployment](https://explorer-studio.genlayer.com/transactions/0x35688c1b1bba3405f034c42c32253ca716fad68e3372c282a4d9bc6a673316a1) reached FINALIZED / SUCCESS / MAJORITY_AGREE. Source readback matched contract.py byte for byte.

[Deployment receipt](evidence/deploy.json) · [Studio schema](evidence/schema.json)

The [legacy deployment envelope](evidence/rejection.json) was rejected before consensus with FeesDistributionMissing. The successful deployment used genlayer-js 2.2.1 with the Studio fee policy and faucet test tokens. Application value was zero.

Run `python3 test_state.py` for scripted model disagreement, storage isolation and immutability checks. These checks are offline.
