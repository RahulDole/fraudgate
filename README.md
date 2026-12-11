# FraudGate

Transaction risk scoring API.

    GET  /health   -> {"status": "ok", "build_sha": "..."}
    GET  /version  -> {"build_sha": "...", "threshold": ...}
    POST /score    -> {"risk_score": ..., "decision": "approve"|"review", "build_sha": "..."}

The Dockerfile takes a BUILD_SHA build argument, which the service reports back on
every response. The image is built by the pipeline, not on this machine.

You write .github/workflows/deploy-fraudgate.yml.
