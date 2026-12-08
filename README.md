# My Databricks App

Streamlit app deployed to Databricks Apps, with GitHub as the source of truth.

## Files
- `app.py` – app code
- `app.yaml` – how Databricks starts the app
- `requirements.txt` – Python dependencies
- `.github/workflows/deploy.yml` – redeploys on every push to `main`

## One-time setup

1. **Push this project to GitHub**
   ```bash
   git init && git add . && git commit -m "Initial app"
   git branch -M main
   git remote add origin https://github.com/YOUR-ORG/my-databricks-app
   git push -u origin main
   ```

2. **Link GitHub in Databricks**: Settings > Linked accounts (GitHub app or PAT).

3. **Create the app in Databricks** (Compute > Apps > Create app > custom app),
   or with the CLI:
   ```bash
   databricks apps create my-databricks-app
   ```

4. **Attach the repo to the app**
   ```bash
   databricks apps create-update my-databricks-app \
     --json '{"update_mask": "git_repository", "git_repository": {"url": "https://github.com/YOUR-ORG/my-databricks-app", "provider": "gitHub"}}'
   ```
   For a private repo, add a Git credential for the app's service principal.

5. **First deploy**
   ```bash
   databricks apps deploy my-databricks-app \
     --json '{"git_source": {"branch": "main"}}'
   ```

6. **Automate with GitHub Actions**: in the repo, add secrets
   `DATABRICKS_HOST` (e.g. `https://<workspace>.cloud.databricks.com`) and
   `DATABRICKS_TOKEN` (PAT or OAuth token; a service principal is best).
   Update `APP_NAME` in the workflow if you used a different name.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
