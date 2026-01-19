# Types of Probes

Probe Purpose Effect
StartupProbe Checks if the app has finished initialization/startup Blocks liveness & readiness until successful; prevents premature restarts
ReadinessProbe Checks if the pod can receive traffic Pod stays alive but is removed from Service endpoints if failing
LivenessProbe Checks if the pod is alive and healthy Pod is restarted if probe fails consecutively

# Probe Flow

## Timeline:

Container start
|
v
StartupProbe runs (blocks everything)
|
|--Fails → pod not ready, retries
|--Succeeds → Liveness & Readiness start
|
+--> LivenessProbe (runs periodically, may restart pod)
|
+--> ReadinessProbe (runs periodically, may remove/add pod from Service)

## Key points:

Startup must pass first before liveness/readiness runs

Liveness and readiness run in parallel after startup succeeds

Each probe has its own period, threshold, and timeout

## How Kubernetes evaluates probes

Liveness / Readiness:

probe interval = periodSeconds
consecutive failures = failureThreshold

Restart / remove traffic happens only after failureThreshold consecutive failures

Prevents pods from restarting or losing traffic due to brief hiccups

Default failureThreshold = 3 if not specified

Startup probe:

max startup time = failureThreshold × periodSeconds

Pod is killed if startup probe fails more than allowed time

Protects against pods stuck in startup

## Probe testing strategy

StartupProbe

Increase STARTUP_DELAY in FastAPI to simulate slow initialization

Observe kubectl describe pod events:

Startup probe failed: connection refused → app not listening yet

Startup probe failed: HTTP 500 → app running but initializing

Confirm pod transitions to Ready only after /health/startup returns 200

LivenessProbe

Modify /health/live to return 500 to simulate failure

Observe pod restarts after failureThreshold consecutive failures

Confirm via kubectl describe pod:

Liveness probe failed: ...

Container restarted

Restore 200 to stabilize pod

ReadinessProbe

Modify /health/ready to return 503 to simulate unready pod

Observe Service endpoints:

kubectl get endpoints <service-name> -n <namespace>

Pod disappears from endpoints after 3 consecutive failures

Returns after probe succeeds

Pod does not restart
