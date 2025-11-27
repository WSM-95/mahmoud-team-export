"""
MAHMOUD System Initializer
Interactive setup for first-time configuration
"""

import psycopg
import hashlib
from datetime import datetime


def initialize_mahmoud():
    """
    Interactive initialization wizard for MAHMOUD system
    """
    print("""
═══════════════════════════════════════════════
  MAHMOUD - Initialisation Empire
═══════════════════════════════════════════════

Configuration de votre assistant personnel...
""")

    # Connect to database
    try:
        conn = psycopg.connect(
            "postgresql://mahmoud:mahmoud-metrics-2025@localhost:5432/mahmoud_metrics"
        )
        print("✓ Connexion base de données établie\n")
    except Exception as e:
        print(f"✗ Erreur connexion: {e}")
        print("\nAssurez-vous que Docker est lancé:")
        print("  cd config && docker-compose up -d")
        return

    # Question 1: User ID
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("1/5 - IDENTITÉ")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    user_name = input("Votre nom (ex: Jean Dupont): ").strip()
    user_id = hashlib.md5(user_name.encode()).hexdigest()[:12]

    # Question 2: System Name
    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("2/5 - NOM DU SYSTÈME")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("Exemples: MAHMOUD, ALFRED, JARVIS")
    system_name = input("Nom de votre assistant: ").strip() or "MAHMOUD"

    # Question 3: Business Domain
    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("3/5 - DOMAINE D'ACTIVITÉ")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("1. E-commerce")
    print("2. Tech/Software")
    print("3. Finance")
    print("4. Marketing")
    print("5. Autre")
    domain_choice = input("Votre choix (1-5): ").strip()
    domain_map = {
        "1": "ecommerce",
        "2": "tech",
        "3": "finance",
        "4": "marketing",
        "5": "general"
    }
    domain = domain_map.get(domain_choice, "general")

    # Question 4: Priorities
    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("4/5 - PRIORITÉS")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("Sélectionnez vos priorités (séparées par virgule):")
    print("1. Croissance revenue")
    print("2. Optimisation coûts")
    print("3. Productivité équipe")
    print("4. Innovation produit")
    priorities_input = input("Vos choix: ").strip()

    # Question 5: Goals
    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("5/5 - OBJECTIFS")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    goals = input("Objectif principal (ex: Doubler le CA en 2025): ").strip()

    # Save configuration
    print("\n\n⚙️  Enregistrement configuration...")

    cur = conn.cursor()

    # Create tables if not exist
    cur.execute("""
        CREATE TABLE IF NOT EXISTS mahmoud_memory (
            id TEXT PRIMARY KEY,
            user_id TEXT,
            content TEXT,
            importance TEXT,
            created_at TIMESTAMP,
            metadata JSONB
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS mahmoud_metrics (
            id SERIAL PRIMARY KEY,
            user_id TEXT,
            metric_type TEXT,
            value NUMERIC,
            timestamp TIMESTAMP,
            metadata JSONB
        )
    """)

    # Store configuration
    config_data = [
        ("user-id", user_id),
        ("user-name", user_name),
        ("mahmoud-system-name", system_name),
        ("business-domain", domain),
        ("priorities", priorities_input),
        ("main-goal", goals)
    ]

    for key, value in config_data:
        cur.execute(
            """
            INSERT INTO mahmoud_memory (id, user_id, content, importance, created_at)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (id) DO UPDATE SET content = EXCLUDED.content
            """,
            (key, user_id, value, "critical", datetime.now())
        )

    conn.commit()
    cur.close()
    conn.close()

    # Success message
    print(f"""
═══════════════════════════════════════════════
  {system_name} - Initialisation Terminée
═══════════════════════════════════════════════

✓ User ID: {user_id}
✓ Système: {system_name}
✓ Domaine: {domain}
✓ Configuration enregistrée

{system_name} est maintenant opérationnel.

PROCHAINES ÉTAPES:
1. Lancez: /mahmoud
2. Testez: "Status empire"
3. Mémorisez des informations: "Remember [chose]"

Bienvenue dans votre empire, {user_name}.
""")


if __name__ == "__main__":
    initialize_mahmoud()
