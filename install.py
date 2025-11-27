#!/usr/bin/env python3
"""
MAHMOUD System Installer
Automated installation and configuration
"""

import os
import sys
import subprocess
import json
from pathlib import Path


def run_command(cmd, description):
    """Execute shell command with error handling"""
    print(f"\n⚙️  {description}...")
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        print(f"✓ {description} - OK")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} - FAILED")
        print(f"   Error: {e.stderr}")
        return False


def check_docker():
    """Check if Docker is installed and running"""
    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("VÉRIFICATION DOCKER")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    # Check Docker installed
    try:
        subprocess.run(
            ["docker", "--version"],
            check=True,
            capture_output=True
        )
        print("✓ Docker installé")
    except:
        print("✗ Docker non installé")
        print("\nInstallez Docker:")
        print("  https://docs.docker.com/get-docker/")
        return False

    # Check Docker running
    try:
        subprocess.run(
            ["docker", "ps"],
            check=True,
            capture_output=True
        )
        print("✓ Docker actif")
        return True
    except:
        print("✗ Docker non actif")
        print("\nDémarrez Docker puis relancez install.py")
        return False


def install_python_deps():
    """Install Python dependencies"""
    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("DÉPENDANCES PYTHON")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    requirements = [
        "psycopg[binary]>=3.1.0",
        "redis>=5.0.0",
        "python-dotenv>=1.0.0"
    ]

    for req in requirements:
        if not run_command(
            f"{sys.executable} -m pip install {req} -q",
            f"Installation {req.split('>=')[0]}"
        ):
            return False

    return True


def start_docker_services():
    """Start Docker containers"""
    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("SERVICES DOCKER")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    config_dir = Path(__file__).parent / "config"

    return run_command(
        f"cd {config_dir} && docker-compose up -d",
        "Démarrage PostgreSQL + Redis"
    )


def configure_mcp():
    """Configure MCP servers for Claude"""
    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("CONFIGURATION MCP")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    mcp_config = {
        "mcpServers": {
            "memory": {
                "command": "npx",
                "args": [
                    "-y",
                    "@modelcontextprotocol/server-memory"
                ]
            },
            "postgres": {
                "command": "npx",
                "args": [
                    "-y",
                    "@modelcontextprotocol/server-postgres",
                    "postgresql://mahmoud:mahmoud-metrics-2025@localhost:5432/mahmoud_metrics"
                ]
            }
        }
    }

    # Determine Claude config path
    home = Path.home()
    if sys.platform == "darwin":  # macOS
        config_path = home / "Library/Application Support/Claude/claude_desktop_config.json"
    elif sys.platform == "win32":  # Windows
        config_path = home / "AppData/Roaming/Claude/claude_desktop_config.json"
    else:  # Linux
        config_path = home / ".config/claude/claude_desktop_config.json"

    # Create config directory if needed
    config_path.parent.mkdir(parents=True, exist_ok=True)

    # Load existing config or create new
    if config_path.exists():
        with open(config_path, 'r') as f:
            existing_config = json.load(f)

        # Merge MCP servers
        if "mcpServers" not in existing_config:
            existing_config["mcpServers"] = {}

        existing_config["mcpServers"].update(mcp_config["mcpServers"])

        with open(config_path, 'w') as f:
            json.dump(existing_config, f, indent=2)
    else:
        with open(config_path, 'w') as f:
            json.dump(mcp_config, f, indent=2)

    print(f"✓ MCP configuré: {config_path}")
    print("\n⚠️  IMPORTANT: Redémarrez Claude Desktop pour activer MCP")

    return True


def main():
    """Main installation process"""
    print("""
═══════════════════════════════════════════════
  MAHMOUD - Installation Automatique
═══════════════════════════════════════════════

Ce script va installer et configurer:
- PostgreSQL (Docker)
- Redis (Docker)
- Dépendances Python
- MCP Servers pour Claude

Durée estimée: 2-3 minutes
""")

    input("Appuyez sur Entrée pour continuer...")

    # Check Docker
    if not check_docker():
        sys.exit(1)

    # Install Python dependencies
    if not install_python_deps():
        print("\n✗ Échec installation dépendances Python")
        sys.exit(1)

    # Start Docker services
    if not start_docker_services():
        print("\n✗ Échec démarrage services Docker")
        sys.exit(1)

    # Wait for PostgreSQL to be ready
    print("\n⏳ Attente démarrage PostgreSQL (10s)...")
    import time
    time.sleep(10)

    # Configure MCP
    configure_mcp()

    # Success
    print("""
═══════════════════════════════════════════════
  MAHMOUD - Installation Terminée
═══════════════════════════════════════════════

✓ Services Docker: Actifs
✓ Base de données: Prête
✓ MCP: Configuré
✓ Python: Dépendances installées

PROCHAINES ÉTAPES:

1. Redémarrez Claude Desktop

2. Dans Claude, lancez: /mahmoud

3. Suivez l'initialisation interactive

4. Profitez de MAHMOUD !

═══════════════════════════════════════════════
""")


if __name__ == "__main__":
    main()
