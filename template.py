import os
import logging
from pathlib import Path

project_name = "HousingAI"

logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s]: %(message)s:'
)

list_of_files = [

    # ================= BACKEND =================
    f"{project_name}/backend/__init__.py",
    f"{project_name}/backend/main.py",
    f"{project_name}/backend/requirements.txt",
    f"{project_name}/backend/setup.py",

    # Agent
    f"{project_name}/backend/agent/__init__.py",
    f"{project_name}/backend/agent/agent.py",
    f"{project_name}/backend/agent/tools.py",
    f"{project_name}/backend/agent/scorer.py",

    # Models
    f"{project_name}/backend/models/__init__.py",
    f"{project_name}/backend/models/schemas.py",

    # ================= FRONTEND =================
    f"{project_name}/frontend/package.json",
    f"{project_name}/frontend/vite.config.js",

    f"{project_name}/frontend/src/App.jsx",

    # Pages
    f"{project_name}/frontend/src/pages/PreferenceChat.jsx",
    f"{project_name}/frontend/src/pages/MapResults.jsx",
    f"{project_name}/frontend/src/pages/PropertyDetail.jsx",

    # Components
    f"{project_name}/frontend/src/components/ChatPanel.jsx",
    f"{project_name}/frontend/src/components/PropertyCard.jsx",
    f"{project_name}/frontend/src/components/PriceChart.jsx",
    f"{project_name}/frontend/src/components/GoogleMap.jsx",

    # ================= CI/CD =================
    f"{project_name}/.github/workflows/deploy.yml",

    # ================= ROOT =================
    f"{project_name}/README.md",
    f"{project_name}/.gitignore",
]

# ================= CREATE FILES =================
for filepath in list_of_files:

    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir}")

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
        logging.info(f"Creating file: {filepath}")

    else:
        logging.info(f"{filename} already exists")