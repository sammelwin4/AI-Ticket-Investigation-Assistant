import json


def load_knowledge_base():
    """
    Load the knowledge base from JSON.
    """

    with open("data/knowledge_base.json", "r", encoding="utf-8") as file:
        return json.load(file)


def get_category_info(category):
    """
    Return information for a category.
    """

    kb = load_knowledge_base()

    return kb.get(category, kb["General"])