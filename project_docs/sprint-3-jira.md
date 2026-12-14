# Sprint 3 – Feature Implementation and Final Polish

**Project:** Golf Performance Tracker / Golf Tournament Tracker  
**Sprint goal:** Improve the tournament dashboard, strengthen validation and reliability, add automated regression tests, and prepare the application for a repeatable Cloud Run deployment.

## Proposed Jira stories and acceptance criteria

### GPT-31 – Improve tournament performance dashboard
**User story:** As a golfer, I want to see useful season statistics so I can quickly review my tournament performance.

**Acceptance criteria:**
- Dashboard shows the number of saved tournaments.
- Dashboard shows total strokes and average score to two decimal places.
- Dashboard shows the best recorded score.
- Empty history displays a clear empty state and does not cause a division-by-zero error.
- Statistics update after adding or deleting a tournament.

### GPT-32 – Strengthen tournament input validation
**User story:** As a user, I want invalid tournament entries rejected so that saved results remain consistent.

**Acceptance criteria:**
- Tournament name cannot be blank.
- Tournament name is limited to 80 characters.
- Score must be a whole number from 1 through 300.
- Invalid entries are not saved and a useful message is displayed.

### GPT-33 – Add automated regression tests
**User story:** As a developer, I want automated tests for the core routes so changes can be checked before release.

**Acceptance criteria:**
- Tests cover the empty dashboard, successful creation, statistics, invalid input, deletion, invalid delete indexes, and malformed JSON.
- Tests use temporary data and do not alter a developer's real tournament records.
- GitHub Actions runs tests on pull requests and pushes to `main`.

### GPT-34 – Containerize the Flask application
**User story:** As a developer, I want a Docker image so the application can run consistently in local and cloud environments.

**Acceptance criteria:**
- A Dockerfile installs production dependencies and starts the Flask application.
- The application listens on the `PORT` environment variable and defaults to port 8080.
- A `.dockerignore` excludes local environments and Git metadata.

### GPT-35 – Configure automated Cloud Run deployment
**User story:** As a developer, I want successful changes to `main` deployed to Cloud Run after tests pass.

**Acceptance criteria:**
- Deployment runs only after the test job passes.
- GitHub Actions authenticates with Workload Identity Federation, not a downloaded service-account key.
- Project, region, service name, and secret values are stored as GitHub Actions secrets.
- The deployed Cloud Run URL is opened and smoke-tested after deployment.

### GPT-36 – Finalize README and pdoc documentation
**User story:** As a reviewer, I want clear technical documentation so I can understand, install, test, and run the project.

**Acceptance criteria:**
- README explains features, architecture, setup, testing, Docker, deployment configuration, and known storage limitations.
- pdoc HTML documentation is regenerated from the final Python source.
- A pdoc screenshot is included as supporting evidence.

## Sprint review – completion record

The local finalization package adds a best-score dashboard statistic, a configurable Flask secret and JSON data path, additional input validation, automated pytest coverage, a Dockerfile, a Docker ignore file, and a GitHub Actions test/deploy workflow. The README has been rewritten to describe the actual application and the CI/CD setup.

**Not yet verified:** the tests could not be executed in the offline preparation environment because Flask was not installed and package downloads were unavailable. The workflow has not yet been run in the user's GitHub repository. Cloud Run deployment and its public URL still require the repository secrets and a successful GitHub Actions run. Mark these Jira stories Done only after verifying them in the repository and cloud environment.

## Sprint retrospective

### What went well
- The existing Flask application was retained rather than replaced.
- The final dashboard improvement builds on the original tournament history and scoring-average functionality.
- Test, container, and deployment configuration are grouped into a repeatable workflow.
- The README now includes practical setup and deployment instructions.

### What needs improvement
- Automated tests and the deployment workflow must be run in GitHub before claiming a successful release.
- JSON files on Cloud Run are not durable across instance replacement and are not shared across instances.
- pdoc output should be regenerated after the final Python changes.
- Jira issue statuses and time tracking must reflect work actually completed, not estimates entered after the fact.

### Action items
1. Push the changes on a feature branch and open a pull request.
2. Confirm all pytest checks pass in GitHub Actions.
3. Merge to `main` and verify the Cloud Run deployment job.
4. Open the public Cloud Run URL and test add, statistics, and delete behavior.
5. Regenerate pdoc and update its screenshot if needed.
6. Update Jira statuses and actual time spent, then publish the final Confluence documentation.
