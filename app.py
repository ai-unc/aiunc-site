from flask import Flask, abort, render_template

app = Flask(__name__)

PROJECTS = {
    "vision-skyjepa": {
        "name": "Vision-Based SkyJEPA",
        "kicker": "Fall 2026 · 01",
        "lead": "A latent world model for a quadrotor. The flight stack logs simulated trajectories, and the model predicts future motion in that latent space.",
        "who": "AI@UNC, with R.A.M. Engineering on the hardware side",
        "repo": "https://github.com/ai-unc/JEPA-drone",
        "repo_label": "GitHub · ai-unc/JEPA-drone",
        "body": "projects/vision-skyjepa.html",
    },
    "fly-connectome": {
        "name": "Fly Connectome Processor",
        "kicker": "Fall 2026 · 02",
        "lead": "A spiking network built from the male fruit fly’s real wiring, trained on one behavior with that wiring held fixed, then cut down to the neurons the behavior cannot spare.",
        "who": "Yusuf Kusibati, with ChipFab at R.A.M. Engineering",
        "repo": None,
        "repo_label": None,
        "body": "projects/fly-connectome.html",
    },
    "qec-discovery": {
        "name": "Quantum error correction",
        "kicker": "Fall 2026 · 03 · qec-discovery 0.1.0",
        "lead": "Searches for small Clifford encoder circuits that define stabilizer codes, then scores those codes under noise.",
        "who": "Arsh Noman and Mason Wang",
        "repo": "https://github.com/ai-unc/qec",
        "repo_label": "GitHub · ai-unc/qec",
        "body": "projects/qec-discovery.html",
    },
    "minecraft-agents": {
        "name": "Autonomous Minecraft agents",
        "kicker": "Fall 2026 · 04",
        "lead": "Agents for building, survival, and combat, trained from recorded gameplay rather than from a fixed list of tasks.",
        "who": "Aaron Wang and Kevin Peng",
        "repo": None,
        "repo_label": None,
        "body": "projects/minecraft-agents.html",
    },
    "infinite-policy": {
        "name": "Infinite policy-based reinforcement learning",
        "kicker": "Fall 2026 · 05",
        "lead": "A simulated economy where an agent pays for every step it takes, and has to earn its way toward a goal that does not run out.",
        "who": "Aaron Wang and Kevin Peng",
        "repo": None,
        "repo_label": None,
        "body": "projects/infinite-policy.html",
    },
}

@app.get("/")
def index():
    return render_template("index.html", title="AI@UNC")

@app.get("/projects")
def projects():
    return render_template("projects.html", title="Projects | AI@UNC")

@app.get("/projects/<slug>")
def project(slug):
    item = PROJECTS.get(slug)
    if item is None:
        abort(404)
    return render_template(
        "project.html",
        title=f"{item['name']} | AI@UNC",
        project=item,
    )

@app.get("/programs")
def programs():
    return render_template("programs.html", title="Programs | AI@UNC")

@app.get("/events")
def events():
    return render_template("404new.html", title="Events | AI@UNC")

@app.get("/contact")
def contact():
    return render_template("404new.html", title="Contact | AI@UNC")

@app.get("/join")
def join():
    return render_template("join.html", title="Join | AI@UNC")

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html", title="404 | AI@UNC"), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
