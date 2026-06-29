# Frugal Testing Assignment Submission Draft

## Section A: Practical Automation

### Q1. Dynamic Canvas State Drifts
Google Drive Folder Link: [Replace with your Google Drive link]

Folder Contents:
- q1_canvas_mock.html
- main.py
- output.png
- workflow video

### Q2. Replay Attack Testing
Google Drive Folder Link: [Replace with your Google Drive link]

Folder Contents:
- q2_mock_api_server.py
- main.py
- workflow video

### Q3. Shadow DOM Strategy
Google Drive Folder Link: [Replace with your Google Drive link]

Folder Contents:
- q3_shadow_dom_strategy.html
- q3_shadow_dom_strategy_prompt.txt
- workflow video

## Section B: Written Answers

### Q4. Architectural Critique
The vulnerability is a false-trust loop. Agent A introduces a defect, Agent B treats the bug as a baseline because it validates against the flawed behavior, and Agent C signs off on the output without an independent contract check. Dependency mirroring amplifies this because every layer learns the same incorrect assumption, turning a local defect into a system-wide approval chain. A deterministic validation layer should enforce explicit, static specifications such as API contracts, state-transition rules, and security policies. These checks should run outside the agent loop and fail fast when runtime behavior diverges from the declared contract.

### Q5. Log File Analysis
The crash sequence begins with socket buffer saturation, which increases queueing delay and reduces throughput. As the event loop becomes congested, the V8 heap receives more objects than it can reclaim quickly, and garbage collection pressure rises. The engine then spends more time collecting memory than executing logic, eventually stalling and collapsing under memory pressure. Functional UI tests often pass because they run in low-concurrency conditions and do not exercise the production traffic pattern, so they miss the resource bottleneck entirely.

### Q6. AI Code Safety Review
A malicious actor can exploit loosely parameterized tenant filters by smuggling special characters, nested objects, or metadata into input fields. If the system concatenates these values into SQL or query logic, the attacker may escape the tenant boundary and access neighboring datasets. The safer system prompt should require structured parameters, explicit schema validation, no raw SQL or string concatenation, and a fixed output contract that always returns a typed object with validated tenant and filter fields.

### Q7. Flaky Test Review
The flakiness comes from timing assumptions that depend on CPU availability, virtual machine scheduling, and shared-core contention. In cloud runners, a test may pause unexpectedly, miss an expected state transition, or observe stale UI content because the test is waiting on a clock-based loop rather than a real event. The fix is to replace polling with explicit state observers, awaited events, and deterministic waits based on application-level signals rather than fixed sleep durations.

### Q8. Concurrency and Pool Leak Mechanics
The profiling strategy should start with request traces, thread dumps, and pool metrics under load. Compare active versus idle connections, wait time percentiles, and lock contention metrics to separate slow database locks from thread starvation. If wait times rise while active threads remain high and CPU stays low, the issue is likely database lock contention. If thread count saturates and new requests queue, the root cause is thread exhaustion or a bad thread-to-core ratio.

### Q9. Headless CSS Layout Failure
AUI framework can appear green because its assertions only verify that the page rendered without throwing obvious exceptions. If the layout engine crashes in a subpath that does not emit standard errors, the framework may still report success while the main interface is blank. A structural triage strategy should combine visual snapshots, DOM completeness checks, layout-tree metrics, and console telemetry extraction so that silent rendering failures are detected before deployment.

### Q10. Agentic Loop Safety
A strong guardrail is an external sandbox that limits agent write access to a designated patch area, requires approval for high-risk changes, and runs a deterministic compliance check before merge. Telemetry should include branch creation rate, patch size, execution-loop count, repeated failure patterns, and the rate of changed files per minute. These signals help detect a runaway agentic loop before it consumes compute budget or creates infrastructure drift.

### Q11. AST-Driven Test Selection
The framework should parse AST diffs to identify functions, classes, configuration points, and interfaces touched by a commit. It should map those changes to affected service paths, dependency edges, and integration contracts, then select the smallest relevant test subset. To avoid blind spots, it should also include adjacent integration tests for shared contracts and critical distributed boundaries that could be affected indirectly.

### Q12. Self-Healing Test Engine Failure
The engine failed because its similarity scoring overfit to local visual clues and ignored semantic risk. It equated a nearby red button with the intended confirmation element without validating the action context or destructive impact. A safer protocol should require a confidence threshold, a risk-weighted action model, and a confirmation step for destructive UI elements. Levenshtein distance can be used for label similarity, while graph-based DOM neighbor analysis can rank structural closeness and reduce false positives.

### Q13. MCP Sandboxing
The JSON schema should restrict the agent to read-only commands, a fixed log directory, and a maximum line window such as the trailing 150 lines. It should disallow command chaining, subshells, pipes, shell expansion, file mutations, and any path outside the approved directory. The safest design is a tool contract that returns structured log summaries rather than raw shell access.

### Q14. Asynchronous Log Ingestion
The architecture should use a broker such as Kafka or RabbitMQ to absorb the burst, place work into background worker pools, and persist payloads in object storage or a write-optimized database. The processing tier should apply backpressure, rate limiting, and batching so the LLM provider and the relational database are not overwhelmed. Idempotency keys and chunked retries should be used to make the pipeline resilient under load spikes.

### Q15. Distributed Tracing Triage
The failing component is the service that owns the checkout transaction boundary and is the last common ancestor of the 500 error span. Distributed correlation tokens let the tracing system associate downstream requests with the original transaction context across service boundaries. The triage sheet should ask the database team to reduce transaction isolation where possible, shorten lock windows, and avoid long-running row locks that create deadlocks or serialization failures.

### Q16. Prompt Critique
The interaction degraded because each turn reset context and forced the model to reason from a weaker and less structured prompt. The model was asked to patch an earlier answer rather than operate from a complete specification. A better approach is a single few-shot prompt that defines the parsing objective, input constraints, output format, edge cases, and examples of valid and invalid regex behavior. That structure preserves context and improves reliability.

### Q17. Quality Engineering Blueprint
The team should allocate resources by risk and criticality. Unit and API tests should cover core logic and service contracts, security tests should focus on authentication and injection boundaries, contract tests should validate consumer expectations, visual regression tests should protect user-facing workflows, and load tests should target stress points. Each tier plays a different role: unit tests catch local defects, security tests prevent breaches, contract tests preserve compatibility, visual tests guard presentation, and load tests validate resilience.

### Q18. OpenAPI Boundary Exploitation
The mutation framework should generate boundary values for integers, strings, booleans, arrays, and nested objects, including null, empty, oversized, malformed, and type-conflicting payloads. It should test coercion bypasses, duplicate parameters, unexpected enums, deep nesting, and large numeric strings. The backend should validate types strictly, reject duplicate or ambiguous parameters, enforce schema constraints, and protect against recursive parsing or stack growth conditions.

### Q19. Automated Sign-Off Gate
An AI-native sign-off gate should aggregate test results, coverage, security scan outputs, and issue severity data into a weighted decision engine. It should mark a build as Go only when critical quality thresholds are met, and it should trigger rollback when coverage drops, critical vulnerabilities appear, or the defect trend worsens. The engine should be deterministic and auditable so it can explain why a deployment was approved or blocked.

### Q20. Closed-Loop Observability
Production logs, traces, and APM metrics should be linked back to automated test suites through correlation IDs, release tags, and service ownership metadata. A practical setup uses event streaming, a telemetry consumer, and a test prioritization engine that reads live production hotspots and scales targeted tests toward the most impacted user journeys. This creates a feedback loop where real-world behavior directly influences pre-deployment validation.

## Behavioral & Fit Evaluation

- Situation A: Choice i
- Situation B: Choice i
- Situation C: Choice i
- Situation D: Choice i

## Q21. Professional Technical Article

### Topic A: Architectural Chaos: Engineering Asynchronous Network Interception and Fault-Injection Frameworks inside Playwright CI/CD Pipelines

Modern CI/CD systems depend on stable end-to-end automation, but real-world applications are not stable. Network latency, browser repaint jitter, and third-party service degradation create nondeterministic conditions that break tests even when the product behaves correctly. In Playwright pipelines, automation engineers often respond by inserting arbitrary sleeps or loose assertions, which reduces signal quality and hides genuine product defects. A stronger approach is to build an explicit fault-injection and interception layer that simulates realistic network conditions while preserving deterministic observability.

The first design decision is whether interception should be centralized or embedded inside each test. A centralized layer is preferable for enterprise pipelines because it enforces consistency and can be reused across teams. The framework should expose a small contract: start a simulation, inject latency or corruption, observe the resulting UI state, and stop the scenario cleanly. In practice, this means routing requests through a proxy or using browser context hooks to modify network responses. The test harness can then verify whether the application degrades gracefully or produces a silent failure.

A second concern is the distinction between deterministic fault injection and flaky test behavior. A good framework should not simply slow every request by a fixed amount; instead, it should model jitter, burstiness, and partial failures. For example, the system can inject a Fibonacci-based delay curve, occasionally drop a packet, and corrupt a response field to test the client-side error boundary. This creates realistic conditions without depending on a live network. The core benefit is that the pipeline becomes a true reliability testbed rather than a collection of optimistic happy-path scripts.

The implementation should also include a strict evaluation model. Each injected scenario needs a clear expectation: does the UI show a visible error, preserve state, or recover automatically? Assertions should focus on business outcomes rather than raw implementation details. For instance, a payment page should not silently accept a malformed response; it should expose a controlled error state. This type of assertion makes the test more durable and more closely aligned with user experience.

There is also a governance trade-off. A fault-injection framework increases test complexity and may require more maintenance. However, the long-term payoff is significant because it catches race conditions and silent failures before they reach production. It also encourages teams to design more resilient systems, since the pipeline now actively tests degraded conditions. In that sense, the framework becomes both a testing tool and a design feedback mechanism.

The best CI/CD implementations combine three layers: observability, fault modeling, and deterministic assertions. Observability captures screenshots, console logs, and state snapshots. Fault modeling introduces controlled deviations such as latency spikes and response corruption. Deterministic assertions verify the expected system behavior. When these pieces work together, the pipeline becomes more trustworthy and the product becomes more resilient. That is the real value of a thoughtful asynchronous interception framework.

## Q22. Profile & Technical Portfolio Compilation

- Full Name: Your Full Name
- LinkedIn Profile Link: https://www.linkedin.com/in/your-profile
- Resume Download Link: https://drive.google.com/your-resume-link
- GitHub Profile: https://github.com/your-username
- LeetCode / HackerRank: https://leetcode.com/your-username
- Outstanding Projects: Add links to your deployed apps or repositories

## Q23. Video CV Presentation Outline

Use a 2 to 3 minute video with the following flow:
1. Introduce yourself and your interest in AI-native software engineering.
2. Explain one technical project where you solved an undocumented or unstable system problem.
3. Describe how you use generative AI responsibly without compromising code quality or security.
4. End by explaining how you would solve an ambiguous technical challenge from scratch without AI tools.
