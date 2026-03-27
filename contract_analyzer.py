import spacy

nlp = spacy.load("en_core_web_sm")

text = open("sample_contract.txt", "r", encoding="utf-8").read()
doc = nlp(text)

entities = [(ent.text, ent.label_) for ent in doc.ents]

clauses = {
    "payment_terms": "payment" in text.lower() or "fee" in text.lower(),
    "termination": "terminate" in text.lower() or "termination" in text.lower(),
    "confidentiality": "confidential" in text.lower(),
    "governing_law": "law" in text.lower() or "jurisdiction" in text.lower()
}

print("Entities Found:\n", entities)
print("\nDetected Clauses:\n", clauses)
