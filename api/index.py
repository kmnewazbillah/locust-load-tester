from gevent import monkey
monkey.patch_all()

import os
from locust.env import Environment
from locustfile import WebsiteUser

# Create a Locust Environment with the user class
env = Environment(user_classes=[WebsiteUser])
env.create_local_runner()

# Create the Web UI
# Note: Vercel serverless functions are ephemeral. 
# Background tasks (load generation) will pause/die when the request completes.
# This setup allows viewing the UI and potentially triggering short tests.
web_ui = env.create_web_ui("127.0.0.1", 8089)

# Expose the Flask app for Vercel
app = web_ui.app

# Optional: Add a custom route to check status
@app.route("/vercel-status")
def vercel_status():
    return {"status": "running", "environment": "vercel-serverless"}
