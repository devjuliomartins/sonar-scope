import os
import subprocess
from pathlib import Path

BASE_DIR = Path("workspace")
BASE_DIR.mkdir(exist_ok=True)


def run_cmd(cmd, cwd=None):
    result = subprocess.run(cmd, shell=True, cwd=cwd)
    if result.returncode != 0:
        raise Exception(f"Erro ao executar: {cmd}")


def clone_and_checkout(repo_url: str, version: str) -> Path:
    repo_name = repo_url.split("/")[-1].replace(".git", "")
    target_dir = BASE_DIR / f"{repo_name}_{version}"

    if not target_dir.exists():
        run_cmd(f"git clone {repo_url} {target_dir}")

    run_cmd(f"git checkout {version}", cwd=target_dir)
    return target_dir


def run_sonar_scanner(project_dir: Path, project_key: str):
    sonar_props = f"""
    sonar.projectKey={project_key}
    sonar.sources=.
    sonar.host.url=http://localhost:9000
    sonar.login=admin
    sonar.password=admin
    """

    (project_dir / "sonar-project.properties").write_text(sonar_props)

    run_cmd("sonar-scanner", cwd=project_dir)


if __name__ == "__main__":
    repo = input("Repo URL: ")
    version = input("Branch/Tag: ")

    path = clone_and_checkout(repo, version)
    run_sonar_scanner(path, f"analysis_{version}")