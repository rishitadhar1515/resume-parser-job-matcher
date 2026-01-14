import spacy

nlp = spacy.load("en_core_web_sm")

def parse_resume(text):
    doc = nlp(text)
    entities = {
        "skills": [],
        "education": [],
        "experience": [],
        "organizations": []
    }

    for ent in doc.ents:
        if ent.label_ == "ORG":
            entities["organizations"].append(ent.text)
        elif ent.label_ in ["DATE", "TIME"]:
            entities["experience"].append(ent.text)

    return entities
