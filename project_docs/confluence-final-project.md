# Golf Tournament Tracker – Final Project Documentation

## Project overview

Golf Tournament Tracker is a lightweight Flask web application that allows a golfer to record tournament results and review season scoring information. The project demonstrates a full development workflow: a working web application, source control, generated API documentation, automated tests, Docker packaging, and a GitHub Actions deployment pipeline targeting Google Cloud Run.

**Repository:** https://github.com/Alexnordstroem/Golf-tournament-tracker  
**Jira:** https://bmc-team-yykhhx9v.atlassian.net/jira/software/projects/GPT/summary  
**Confluence space:** https://golfperformancetracker.atlassian.net/wiki/external/OGQ0YzZkNmU1MzY4NGE0MWE0MWM0NWYyODRkODlkM2Y  
**Google Cloud Run URL:** Add the verified service URL after a successful deployment.

## Features

- Add a tournament name and final whole-number score.
- Automatically store the date of entry.
- Display tournament history with newest entries first.
- Calculate saved tournament count, total strokes, average score, and best score.
- Delete a tournament entry.
- Validate tournament names and score ranges.
- Display a responsive, server-rendered dashboard.

## Architecture and technology

The application uses Python and Flask for HTTP routes and application logic. Jinja renders the HTML template, and CSS provides the responsive presentation. Tournament records are serialized as JSON. The `app.py` module contains the data loading and saving functions and the home, add, and delete routes.

The repository includes pytest tests, a Dockerfile, and a GitHub Actions workflow. The workflow runs tests for pull requests and pushes to `main`; the deployment job runs only after tests pass on a push to `main`. Cloud authentication is configured to use Workload Identity Federation.

## Testing strategy

The automated test suite covers:
- Empty dashboard rendering and zero statistics.
- Successful tournament creation and saved fields.
- Total, average, and best-score calculations.
- Blank names, overlong names, non-integer scores, and scores outside 1–300.
- Successful deletion and invalid deletion indexes.
- Malformed JSON data handling.

The tests use temporary storage so they do not overwrite local tournament records.

**Release evidence to add:** link to the successful GitHub Actions run and a screenshot of the passing test summary.

## Containerization and deployment

The Dockerfile builds a Python 3.12 image, installs Flask dependencies, exposes port 8080, and starts the application. The app reads the port from the `PORT` environment variable.

The GitHub Actions deployment job authenticates to Google Cloud using Workload Identity Federation and deploys the source to Cloud Run. Repository secrets provide the provider resource, service account, project ID, region, service name, and Flask secret.

**Deployment evidence to add:** public Cloud Run URL and screenshot of a successful deployment workflow.

## Security and operational limitations

The Flask secret is read from the `SECRET_KEY` environment variable; a development-only fallback is provided for local runs. Production deployment must set a strong secret through a protected secret store.

Tournament data is currently stored in a local JSON file. Cloud Run's writable container filesystem is ephemeral and is not shared across instances. Therefore, the current storage approach is suitable for a lightweight demonstration, not durable production data. A managed database or durable shared storage is required before using the app for important or multi-user records.

## API documentation

Generated pdoc documentation is stored in the repository's `docs/` folder. The `pdoc_screenshot.png` image provides visual evidence of the generated documentation. Regenerate the pdoc output whenever the documented Python source changes.

## Sprint 3 review

The final development work focuses on a best-score statistic, stronger input validation, configurable runtime settings, automated regression tests, Docker packaging, CI/CD automation, and complete technical documentation.

The source changes and configuration are prepared in the final project package. Before marking the sprint complete, verify the tests in GitHub Actions, confirm that the Cloud Run deployment succeeds, smoke-test the public application, regenerate pdoc from the final source, and update Jira with the actual completion state and time spent.

## Sprint 3 retrospective

**What went well:** The original Flask application was retained, the dashboard was extended without changing its basic workflow, and the project now has a defined test/container/deployment path.

**What should improve:** The cloud deployment must be verified in the target Google Cloud project, the test suite must pass in GitHub Actions, and JSON storage should be replaced with a durable database for any real production use.

**Next steps:** Merge the verified changes, capture CI/CD evidence, publish the Cloud Run URL, update Jira statuses/time tracking, and attach final pdoc and application screenshots.

## Final submission checklist

- [ ] GitHub repository is public and includes code, branches, descriptive commits, tests, Dockerfile, workflow, pdoc docs, and README.
- [ ] GitHub Actions test job passes.
- [ ] Cloud Run deployment job passes and the public URL works.
- [ ] Jira project allows public viewing and Sprint 3 reflects actual work.
- [ ] Confluence space allows public viewing and this final documentation page is published.
