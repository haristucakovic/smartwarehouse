# PROJECT: Smart Warehouse – Inventory & Order Management System

## 1. Context and objective

Implement a university research project for the Verification and Validation of Software (VVS) course at the Faculty of Electrical Engineering, University of Sarajevo.

Official research topic:

**Tema 16: Upravljanje verzijama – Automatska izolacija regresijskih defekata (Git Bisect), strategije grananja i AI Code Review.**

The project is being prepared by a team of three students for an early presentation on December 17, 2026.

The primary objective is to demonstrate:

- Automated regression defect isolation using Git Bisect.
- Binary search through Git commit history.
- Trunk-Based Development.
- Automated testing and branch protection.
- Resolution of merge conflicts using AI.
- Critical evaluation of AI Code Review.

Smart Warehouse is the System Under Test (SUT), not the primary research subject.

Implement a complete, functional, reproducible project while keeping the architecture simple enough for students to understand and defend.

Do not merely describe the implementation. Actually implement the project, execute tests, create Git commits incrementally, perform experiments where possible and collect genuine evidence.

## 2. Technical stack

Use:

- Python 3.12 or newer compatible installed version.
- Flask.
- Jinja2 templates.
- HTML5 and vanilla CSS.
- Minimal vanilla JavaScript, only where useful.
- Pytest.
- pytest-cov.
- Git.
- GitHub Actions.
- Trunk-Based Development.

Use an in-memory data store.

Do not introduce:

- React, Vue, Angular or other frontend frameworks.
- Node.js or npm dependencies.
- SQL databases.
- Docker.
- Authentication.
- External APIs.
- Cloud services.
- Paid dependencies.
- Unnecessary design patterns or enterprise abstractions.

Use a Python virtual environment. Ensure compatibility with Arch Linux and standard Linux environments.

Inspect the existing working directory and Git configuration before starting. Do not overwrite unrelated existing files or modify unrelated repositories.

## 3. Application requirements

Implement a small warehouse management system containing the following domain entities:

- Product.
- Inventory.
- OrderItem.
- Order.
- OrderStatus.
- OrderPriority.
- Warehouse.

Additional entities should only be introduced if they materially simplify the implementation.

### Product management

Implement:

- Product registration.
- Unique SKU identifiers.
- Product names and categories.
- Initial stock quantities.
- Optional low-stock thresholds.
- Validation of product data.
- Prevention of duplicate SKUs.

### Inventory management

Implement:

- Receiving stock.
- Available stock.
- Reserved stock.
- Physical stock remaining in the warehouse.
- Low-stock detection.
- Prevention of negative quantities.
- Prevention of reservations exceeding available stock.

Define stock quantities precisely:

- Available stock is immediately available for new orders.
- Reserved stock belongs to existing orders but has not yet been shipped.
- Physical stock equals available stock plus reserved stock.
- Shipped products are no longer physically present in the warehouse.

Reservation transfers quantities from available stock to reserved stock.

Shipment removes quantities from reserved stock.

Cancellation releases only quantities that have not yet been shipped.

Returns increase available stock.

Keep these invariants consistent throughout the project, except for the deliberately introduced experimental regression.

### Order management

Implement:

- Order creation with one or multiple products.
- Unique order identifiers.
- Normal and high-priority orders.
- Stock reservation.
- Full shipment.
- Partial shipment.
- Cancellation of unshipped quantities.
- Product returns.
- Order history.
- A simple priority-based processing queue.

Use a straightforward order state machine, for example:

- CREATED
- RESERVED
- PARTIALLY_SHIPPED
- SHIPPED
- CANCELLED
- PARTIALLY_CANCELLED
- PARTIALLY_RETURNED
- RETURNED

Adjust the exact states if necessary to keep their semantics consistent and understandable.

Prevent invalid transitions, duplicate cancellations, excessive shipments and returns exceeding shipped quantities.

Multi-product operations should validate all affected items before mutating inventory, preventing partial state updates when an operation fails.

### Reporting

Provide basic reports:

- Number of registered products.
- Total available and reserved stock.
- Number of active orders.
- Low-stock products.
- Pending orders.
- Completed orders.

Calculate these values from actual application state. Do not hardcode dashboard statistics.

## 4. Frontend requirements

Create a simple but polished internal warehouse management interface suitable for screenshots and live demonstrations.

The application should look like conventional business administration software, not a generic AI-generated SaaS dashboard.

Use a restrained, professional visual style:

- Light background.
- Dark slate or navy navigation.
- Compact tables.
- Neutral gray borders.
- One muted accent color.
- Consistent spacing.
- Clear typography using system fonts.
- Modest corner radii.
- Status indicators with readable text.
- Desktop-first layout with reasonable responsiveness.

Avoid:

- Gradients.
- Glassmorphism.
- Excessive rounded cards.
- Decorative illustrations.
- Large marketing headings.
- Excessive shadows.
- Emoji icons.
- Unnecessary animations.
- Fake charts.
- Generic promotional text.
- Oversized dashboard components.

All interface controls must be functional.

Provide the following pages or views:

### Overview

Display a compact summary of warehouse inventory, active orders, low-stock warnings and recent order activity.

### Products and Inventory

Display a table with:

- SKU.
- Product name.
- Category.
- Available quantity.
- Reserved quantity.
- Physical quantity.
- Stock status.

Allow adding products and receiving stock.

### Orders

Display:

- Order ID.
- Products and quantities.
- Priority.
- Status.
- Creation order or timestamp.
- Available actions.

Allow users to create orders, reserve stock, perform partial or full shipments, cancel remaining quantities and process returns.

### Order details

Display the ordered, reserved, shipped, cancelled and returned quantities for each product.

This view must make the regression experiment easy to demonstrate visually.

### Demo data

Provide realistic, deterministic demonstration data for a small electronics warehouse containing monitors, keyboards, network equipment, SSDs and similar products.

Provide a clearly labelled reset-demo-data operation so the demonstration can be repeated without restarting or manually reconstructing data.

Do not allow demo reset behavior to interfere with automated tests.

Use English consistently throughout the application interface, source code and Git commit messages.

Use Bosnian for academic documentation and experiment explanations.

## 5. Suggested project structure

Use a structure similar to:

    smart-warehouse/
    ├── .github/
    │   └── workflows/
    │       └── ci.yml
    ├── warehouse/
    │   ├── __init__.py
    │   ├── models.py
    │   ├── inventory.py
    │   ├── orders.py
    │   ├── service.py
    │   └── demo_data.py
    ├── templates/
    │   ├── base.html
    │   ├── dashboard.html
    │   ├── inventory.html
    │   ├── orders.html
    │   └── order_details.html
    ├── static/
    │   ├── css/
    │   └── js/
    ├── tests/
    │   ├── test_inventory.py
    │   ├── test_orders.py
    │   ├── test_shipments.py
    │   ├── test_returns.py
    │   └── test_web.py
    ├── experiments/
    │   ├── bisect/
    │   ├── merge-conflict/
    │   └── ai-review/
    ├── docs/
    ├── app.py
    ├── requirements.txt
    ├── pytest.ini
    ├── .gitignore
    └── README.md

Adapt the structure when justified. Avoid creating files or abstractions without a clear purpose.

Separate business logic from Flask routes. The core warehouse logic must be testable independently of the web interface.

## 6. Code quality requirements

Keep the code straightforward, readable and suitable for a university project.

Use:

- Descriptive identifiers.
- Conventional Python formatting.
- Small methods with clear responsibilities.
- Type hints where useful.
- Dataclasses and enums where appropriate.
- Clear validation and exception handling.
- Deterministic behavior.
- Minimal dependencies.

Avoid:

- Overengineering.
- Excessive abstractions.
- Unnecessary dependency injection frameworks.
- Excessive comments and docstrings.
- Repetitive comments explaining obvious statements.
- Large functions containing unrelated responsibilities.
- Generated-looking boilerplate.

Comments should explain non-obvious business rules, invariants or implementation decisions.

Do not optimize for a particular number of lines at the expense of clarity.

## 7. CRITICAL: Incremental Git development history

The official assignment requires a repository containing at least 20–30 meaningful commits, with a subtle regression introduced around the middle of development and retained until the end of the experimental history.

Create at least 30 meaningful commits in the initial linear development history.

This is a strict requirement.

Do not:

- Implement the entire application first and retroactively split it into commits.
- Create empty commits.
- Artificially alter commit timestamps.
- Invent author identities.
- Create meaningless formatting commits solely to increase the commit count.
- Rewrite history to fabricate a development process.
- Squash the experimental history.
- Introduce the regression through a runtime flag.

Develop the application incrementally.

For every development step:

1. Implement a coherent change.
2. Add or update appropriate tests.
3. Run the relevant test suite.
4. Inspect the Git diff.
5. Commit the actual change.
6. Continue to the next development step.

Use concise, natural English commit messages.

Follow approximately this sequence, adapting individual commits as necessary:

1. Initialize Python project structure.
2. Add product domain model.
3. Implement product validation.
4. Implement inventory storage.
5. Add stock receiving and lookup.
6. Introduce order models and statuses.
7. Implement order creation.
8. Implement stock reservation.
9. Implement partial and full shipment.
10. Implement correct cancellation of remaining quantities.
11. Add initial cancellation and shipment tests.
12. Introduce the experimental regression through a plausible change to cancellation logic.
13. Add order priority support.
14. Implement priority-based processing.
15. Add product return handling.
16. Add inventory reporting.
17. Add low-stock thresholds.
18. Improve input validation.
19. Add deterministic demonstration data.
20. Initialize Flask application.
21. Create base layout and navigation.
22. Implement dashboard.
23. Implement inventory view.
24. Add inventory management forms.
25. Implement orders view.
26. Add order creation interface.
27. Implement order detail view and actions.
28. Improve error messages and frontend styling.
29. Add further web integration tests.
30. Complete demo functionality and application setup documentation.

The sequence may be adjusted to maintain a functional repository at every meaningful development stage.

Commit 12 is illustrative; the regression must be introduced near the middle of the early development sequence, after the correct behavior has already existed.

Use a neutral, plausible commit message for the regression-introducing commit, rather than explicitly identifying it as a deliberately broken commit.

Document the deliberate introduction of the defect honestly in the research evidence after the experiment.

## 8. Deliberate regression scenario

The primary experimental defect concerns cancellation after partial shipment.

Define the following scenario:

- Initial available stock: 100 monitors.
- Customer orders 30 monitors.
- All 30 monitors are reserved.
- 20 monitors are shipped.
- The customer cancels the remaining order quantity.

Correct behavior:

- Available stock: 80.
- Reserved stock: 0.
- Physical stock: 80.
- Shipped quantity: 20.
- Cancelled quantity: 10.

Incorrect behavior:

- Available stock: 100.
- Reserved stock: 0.
- Physical stock: 100.
- Shipped quantity: 20.

The regression incorrectly restores the entire original ordered quantity instead of restoring only the remaining unshipped quantity.

This produces phantom inventory.

First implement the correct behavior.

Introduce the defect through an actual source-code change approximately at commit 12.

Ensure the defect remains present in every subsequent commit through the end of the 30-commit experimental history.

The existing test suite before the regression should cover ordinary cancellation without partial shipment, but should not yet contain the specific regression test that exposes this defect.

Do not remove or weaken existing tests to conceal the regression.

The experimental history should demonstrate a realistic test coverage gap.

Keep the relevant public Python interfaces compatible across the commits used in the Bisect experiment.

## 9. Automated testing

Write approximately 25–40 meaningful tests covering the core functionality.

Follow the course's unit testing conventions.

### AAA structure

Structure tests using:

- Arrange.
- Act.
- Assert.

Separate these stages visually where appropriate.

### Naming

Adapt Roy Osherove's naming convention to Python:

    test_method_scenario_expected_result

Examples:

    test_reserve_stock_insufficient_quantity_raises_error
    test_cancel_order_unshipped_order_releases_reservation
    test_ship_order_partial_quantity_updates_status

### Test quality

Tests must be:

- Independent.
- Deterministic.
- Repeatable.
- Fast.
- Automated.
- Based on meaningful assertions.

Use pytest parametrization for relevant data-driven scenarios.

Include equivalence partitioning and boundary value analysis for quantities:

- Negative quantity.
- Zero.
- One.
- Available quantity minus one.
- Exactly available quantity.
- Available quantity plus one.

Include valid and invalid order state transitions.

Include a small number of Flask integration tests for essential web routes and operations.

Measure actual line and branch coverage using pytest-cov.

Do not claim a mandatory coverage threshold from the assignment because none is specified for this topic.

Aim for useful coverage of business-critical paths rather than meaningless coverage inflation.

After the Bisect experiment, add the specific regression test to the regular test suite and fix the defect.

Never falsify test results or represent AI-generated tests as manually designed by students.

Record AI-assisted implementation and test generation honestly.

Provide a small set of test specifications for the students to independently review, manually design or validate before final submission.

## 10. Git Bisect experiment

Perform the actual experiment after completing the initial development history.

Preserve the defective history using a dedicated branch or tag.

Select a known-good commit after the correct partial-shipment cancellation functionality exists.

Do not use the initial repository commit as the good endpoint if that commit does not yet contain the functionality required by the regression test.

Select the final defective commit as the bad endpoint.

Record both actual commit hashes.

Create a dedicated deterministic regression test outside Git tracking.

The test must remain available while Git checks out historical commits.

Use an ignored or external test file, as required by the official assignment.

Verify that the regression test:

- Passes on the known-good endpoint.
- Fails for the expected inventory assertion on the known-bad endpoint.
- Does not fail because of missing modules, changing interfaces, dependency problems or unrelated errors.

Ensure the Python interpreter and dependencies remain available throughout historical checkouts.

Execute:

    git bisect start
    git bisect bad <bad-commit-hash>
    git bisect good <good-commit-hash>
    git bisect run <test-runner-command>

The test runner must distinguish between:

- Exit code 0: correct behavior.
- Exit code 1: confirmed regression.
- Exit code 125: the revision cannot be meaningfully tested.

Unexpected infrastructure or execution errors must not be silently classified as regression defects.

Capture:

- Actual Bisect terminal output.
- Actual tested commit hashes.
- Number of automatic test executions.
- Elapsed wall-clock time.
- Identified first bad commit.
- Relevant Git diff.
- Expected and actual inventory values.

Do not hardcode or fabricate results.

For additional research value, perform a sequential search across the same bounded commit range using the same regression test.

Record actual test execution counts and timings for both approaches.

Clearly distinguish endpoint verification from automatic search iterations.

Explain O(n) versus O(log n) without claiming that measured wall-clock performance is universally representative.

Execute `git bisect reset` after finishing the experiment.

Preserve the original history and experimental references.

Repair the defect in a subsequent commit and add the regression test to the regular test suite.

Confirm the corrected behavior.

## 11. Trunk-Based Development and GitHub Actions

Use a single primary `main` branch and short-lived feature branches.

Document the branching strategy.

Create a GitHub Actions workflow that:

- Runs on push and pull request events relevant to the project.
- Checks out the source code.
- Sets up the appropriate Python version.
- Installs dependencies.
- Executes the full Pytest suite.
- Reports coverage.
- Generates a JUnit XML report where practical.
- Preserves test artifacts even when tests fail.
- Fails the workflow when tests fail.

Do not use `continue-on-error` or otherwise bypass failures.

Configure protection of the `main` branch:

- Pull requests required before merging.
- Successful CI status checks required.
- Direct changes to the protected branch restricted.
- Force pushes disabled.

Only perform remote GitHub operations if an authorized repository and valid authentication are available.

Do not create or publish a public repository without explicit authorization.

If no remote exists, prepare the complete local repository and provide precise instructions for creating and connecting a GitHub repository.

If branch protection is unavailable due to account or repository restrictions, document the limitation and provide a compliant alternative or manual setup instructions.

Do not claim branch protection has been configured unless it actually has been configured and verified.

After establishing branch protection, demonstrate:

1. A pull request containing a failing test or defective change.
2. A failed CI check that prevents merging.
3. A correction.
4. Successful CI execution.
5. Eligibility for merging.

Do not bypass protection to make the demonstration easier.

Do not fabricate GitHub Actions screenshots or execution logs.

## 12. Merge conflict experiment

After completing the Bisect experiment and fixing the main application, create two short-lived feature branches from the same stable base commit.

The official assignment requires conflicting modifications to the same function, where one branch adds validation and the other changes calculation logic.

Use a shared order reservation function or another suitable warehouse business method.

For example:

Branch A:

    feature/reservation-validation

Introduces a new reservation validation rule, such as enforcing a minimum remaining safety stock for normal-priority orders.

Branch B:

    feature/reservation-calculation

Changes the calculation of required or available reservation quantities, taking existing reservations or grouped order items into account.

Choose compatible business requirements that can coexist in the correctly merged solution.

Each branch must have independently meaningful behavior.

Test each branch separately.

Both branches must modify overlapping lines of the same function so a real Git merge conflict occurs.

Actually execute the merge operation.

Capture the original conflicted source code containing Git conflict markers:

    <<<<<<<
    =======
    >>>>>>>

Preserve:

- Common base commit.
- Both branch commit hashes.
- Both branch diffs.
- Git merge output.
- Original conflicted file.
- Independent test specifications for both features.

Create independent acceptance tests that verify both branches' intended behaviors in the merged implementation.

Keep these evaluation tests separate from the information provided to the experimental AI.

Use a separate experiment worktree or temporary integration branch so an unresolved conflict does not leave the primary working directory unusable.

CRITICAL: Do not resolve this conflict yourself and then represent your own resolution as the output of an independent AI experiment.

Prepare the actual conflict input and a standalone prompt for a fresh ChatGPT, Claude or Copilot session.

The prompt should contain:

- Relevant business requirements.
- Conflicted source code.
- Necessary contextual interfaces.
- A request to preserve both functionalities.

Do not include the expected merged implementation or hidden evaluation tests.

Save the exact prompt.

Stop before applying any independently generated AI answer that has not actually been obtained.

Provide instructions for inserting the raw AI response and subsequently applying and testing it.

Record whether:

- Both functionalities were preserved.
- One functionality was lost.
- New errors were introduced.
- Manual corrections were necessary.
- All relevant tests passed.

The AI result must be evaluated as received before any manual correction.

## 13. AI Code Review experiment

Prepare a separate Code Review experiment using an actual `git diff` before merging.

The reviewed changes should contain realistic reviewable issues and legitimate code changes.

Where useful, introduce one or two controlled defects on an experimental branch without merging defective code into main.

Record the ground truth separately before sending the diff to the AI.

Ground truth should include actual known issues and their expected consequences.

Prepare a standalone Code Review prompt requesting:

- Identification of functional defects.
- Identification of edge cases.
- Assessment of inventory invariants.
- Severity of findings.
- Explanation of consequences.
- Concrete correction suggestions.

Provide the real diff and sufficient context, but do not reveal the known defects or evaluation answers.

The actual review must be obtained in a fresh AI session independent of the implementation conversation.

Do not fabricate AI answers or prefill review findings as if they were generated independently.

After obtaining the real response, evaluate:

- Correct findings.
- Missed known defects.
- False positives.
- Severity assessment.
- Usefulness and correctness of suggested fixes.

Provide a comparison table template for recording actual results.

Do not claim statistical significance or general conclusions about AI models based on this limited experiment.

## 14. Research evidence and documentation

Create concise Bosnian-language documentation supporting the final research report.

Suggested documents:

    docs/
    ├── system-description.md
    ├── business-rules.md
    ├── test-design.md
    ├── branching-strategy.md
    ├── experiment-methodology.md
    ├── results.md
    ├── ai-usage.md
    ├── demonstration-guide.md
    └── evidence-checklist.md

Preserve evidence under:

    experiments/
    ├── bisect/
    ├── merge-conflict/
    └── ai-review/

Store actual:

- Terminal logs.
- Test execution outputs.
- Git commit hashes.
- Git diffs.
- Coverage reports.
- AI prompts.
- Raw AI responses, once available.
- Experiment results.
- Reproduction instructions.

Clearly distinguish measured results from expected results.

If browser automation is available, capture genuine screenshots of the running application.

Useful screenshots include:

- Warehouse overview.
- Inventory table.
- Order details.
- Correct stock after partial shipment and cancellation.
- Incorrect stock in the defective revision.
- Git Bisect terminal output.
- Merge conflict markers.
- Successful and failed GitHub Actions runs.
- Branch protection settings.

If screenshots cannot be captured, provide an exact checklist describing how students can obtain them.

Do not generate artificial screenshots as evidence.

Do not commit credentials, environment secrets, API keys, personal data or virtual environments.

The README should contain:

- Short project description.
- Setup commands.
- Application startup command.
- Test execution command.
- Coverage command.
- Git experiment reproduction commands.
- Description of relevant branches and tags.
- Link or reference to the documentation.

Keep the README practical and avoid promotional language.

## 15. Academic deliverables

The official final submission requires:

1. A research report in PDF format, recommended length 5–8 pages.
2. A presentation lasting a maximum of 12 minutes.
3. A precise contribution table for all three team members.
4. System and tool descriptions.
5. Detailed experimental methodology.
6. Manually designed test specifications and artifacts where applicable.
7. Exact AI prompts.
8. Comparative results and metrics.
9. Screenshots, logs and repository link.
10. Critical evaluation and conclusions.

Prepare the technical materials required for these deliverables, but do not invent student names, personal contributions, manually authored work or final conclusions for experiments that have not been completed.

The students will complete the final report and presentation using genuine experimental results.

## 16. Final repository state

At the end of implementation:

- The main application should be functional.
- The intentional regression should be fixed on the final stable version.
- The original defective history must remain available through experiment references.
- The complete regular test suite must pass.
- The frontend must be usable.
- All experimental artifacts must remain reproducible.
- Unfinished external AI experiments must be clearly identified.
- Remote configuration must not be claimed as complete unless verified.

Provide clear tags or branches for:

- Known-good historical revision.
- Defective experimental history.
- Stable corrected application.
- Merge conflict experiment.
- AI Code Review experiment.

Do not delete experimental branches or rewrite their history.

## 17. Execution strategy

Execute the work in this order:

1. Inspect the environment and repository.
2. Define the minimal architecture and business rules.
3. Implement the application incrementally with real commits.
4. Introduce the regression at the intended historical point.
5. Complete the experimental commit history and frontend.
6. Perform and document the actual Git Bisect experiment.
7. Fix the regression and extend the test suite.
8. Configure CI.
9. Prepare branch protection and remote setup.
10. Create and reproduce the merge conflict.
11. Prepare the independent AI experiment inputs.
12. Prepare the Code Review experiment.
13. Collect technical documentation and evidence.
14. Verify the final application.

Do not stop after producing a plan. Execute all locally achievable implementation and verification steps.

Do not get blocked by missing GitHub authentication or unavailable external AI tools. Complete all independent local work and clearly identify the remaining manual steps.

Prioritize the official research requirements over optional application features.

## 18. Final response

After execution, provide a concise but precise summary containing:

- Implemented functionality.
- Final project structure.
- Exact commands for running the application.
- Exact commands for executing tests.
- Actual test results.
- Actual coverage results.
- Number of meaningful commits.
- Actual Git Bisect results.
- Relevant commit hashes and experiment branches.
- Evidence file locations.
- CI status.
- Branch protection status.
- Remaining independent AI experiment steps.
- Remaining screenshots or manual actions.
- Known limitations.
- Any deviations from the official assignment and reasons.

Use Bosnian in the final response.

Do not claim that anything was implemented, executed, verified or measured unless it actually happened.

The final goal is a working, understandable and reproducible university research project, not an unnecessarily complex commercial warehouse application.
