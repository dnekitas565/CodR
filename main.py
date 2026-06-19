from fastapi import FastAPI, Request
import logging

app = FastAPI(title="AI Code Reviewer Webhook")
logging.basicConfig(level=logging.INFO)

@app.post("/webhook")
async def github_webhook(request: Request):
    """
    This endpoint catches events from GitHub when a PR is opened.
    """
    payload = await request.json()
    event_type = request.headers.get("X-GitHub-Event")

    logging.info(f"Received GitHub event: {event_type}")

    if event_type == "pull_request":
        action = payload.get("action")
        pr_number = payload.get("pull_request", {}).get("number")
        logging.info(f"Pull Request #{pr_number} was {action}")
        
        # TODO: Trigger the AI review pipeline here

    return {"status": "success"}