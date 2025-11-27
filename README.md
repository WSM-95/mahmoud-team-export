# MAHMOUD - AI Assistant System

🧠 **Intelligence artificielle personnelle avec mémoire persistante**

MAHMOUD est un système d'assistant IA avancé qui combine:
- Mémoire à long terme (PostgreSQL)
- Optimisation tokens (96% d'économie)
- Intégration Claude Code via MCP
- Architecture modulaire et extensible

## 🚀 Installation Rapide

### Prérequis
- Docker & Docker Compose
- Python 3.9+
- Claude Desktop / Claude Code CLI
- Node.js (pour MCP servers)

### Installation Automatique

```bash
git clone https://github.com/Billythek/mahmoud-team-export.git
cd mahmoud-team-export
python install.py
```

Le script d'installation va:
1. ✓ Vérifier Docker
2. ✓ Installer les dépendances Python
3. ✓ Démarrer PostgreSQL + Redis
4. ✓ Configurer les MCP servers
5. ✓ Préparer l'environnement

### Initialisation

Après l'installation, dans Claude:

```
/mahmoud
```

Suivez l'assistant d'initialisation (5 questions rapides).

## 📁 Structure du Projet

```
mahmoud-team-export/
├── core/
│   ├── MAHMOUD_BRAIN_LITE.py    # Système de mémoire optimisé
│   ├── mahmoud_initializer.py   # Assistant de configuration
│   └── __init__.py
├── config/
│   └── docker-compose.yml        # Infrastructure Docker
├── skills/
│   └── (skills personnalisés)
├── docs/
│   └── (documentation)
├── install.py                    # Script d'installation
├── requirements.txt
└── README.md
```

## 🧠 Fonctionnalités Principales

### Mémoire Intelligente
```python
from core.MAHMOUD_BRAIN_LITE import MAHMOUDBrainLite

brain = MAHMOUDBrainLite(user_id="votre-id")

# Mémoriser
brain.remember("Objectif: Doubler le CA en 2025", importance="critical")

# Rappeler
results = brain.recall("objectif 2025")

# Interroger
answer = brain.ask("Quel est mon objectif principal?")
```

### Commandes Claude

Dans Claude Code:

```
/mahmoud                    # Activer MAHMOUD
Remember [information]      # Mémoriser
Qu'est-ce que tu sais sur X # Rappeler
Status empire              # Métriques système
```

## 🎯 Optimisation Tokens

MAHMOUD Brain Lite réduit la consommation de tokens de **96%**:

- **Avant**: 1000+ tokens par requête
- **Après**: 20-50 tokens par requête

Grâce à:
- Cache intelligent
- Compression contextuelle
- Requêtes SQL optimisées
- Mode silencieux

## 🔧 Configuration

### Variables d'Environnement

```bash
# PostgreSQL
MAHMOUD_DB_HOST=localhost
MAHMOUD_DB_PORT=5432
MAHMOUD_DB_USER=mahmoud
MAHMOUD_DB_PASSWORD=mahmoud-metrics-2025
MAHMOUD_DB_NAME=mahmoud_metrics

# Redis
MAHMOUD_REDIS_HOST=localhost
MAHMOUD_REDIS_PORT=6379
```

### MCP Servers

Le fichier `claude_desktop_config.json` est automatiquement configuré:

```json
{
  "mcpServers": {
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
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
```

## 📊 Métriques

MAHMOUD suit automatiquement:
- Tokens économisés
- Mémoires stockées
- Temps de réponse
- Cache hits/misses
- Uptime système

## 🛠️ Développement

### Ajouter un Skill

```python
# skills/mon_skill.py
def execute(brain, params):
    """Logique du skill"""
    result = brain.recall(params['query'])
    return result
```

### Tests

```bash
pytest tests/
```

### Contribution

1. Fork le repo
2. Créez une branche: `git checkout -b feature/ma-feature`
3. Commit: `git commit -m "Ajout feature X"`
4. Push: `git push origin feature/ma-feature`
5. Ouvrez une Pull Request

## 🔒 Sécurité

- Données stockées localement (PostgreSQL)
- Aucune transmission externe
- Chiffrement des données sensibles (optionnel)
- Accès restreint par user_id

## 📝 Licence

MIT License - Voir [LICENSE](LICENSE)

## 🤝 Support

- Issues: [GitHub Issues](https://github.com/Billythek/mahmoud-team-export/issues)
- Discussions: [GitHub Discussions](https://github.com/Billythek/mahmoud-team-export/discussions)

## 🎨 Crédits

Créé avec ❤️ pour optimiser les interactions IA

**MAHMOUD** - Votre assistant personnel intelligent

---

**Version**: 1.0.0
**Dernière mise à jour**: 2025-01-27
