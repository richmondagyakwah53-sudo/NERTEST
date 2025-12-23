from transformers import pipeline

# Load NER model only once
ner_pipeline = pipeline(
    "ner",
    model="dbmdz/bert-large-cased-finetuned-conll03-english",
    aggregation_strategy="simple"
)

def get_entities(text):
    results = ner_pipeline(text)
    entities = []

    for entity in results:
        entities.append({
            "word": entity["word"],
            "type": entity["entity_group"],
            "score": round(entity["score"], 2)
        })

    return entities
