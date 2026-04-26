from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summarize_paper(paper):
    prompt = f"""
Tiivistä tämä tutkimus:

Otsikko: {paper['title']}
Abstrakti: {paper['abstract']}

- Mitä tutkittiin?
- Keskeiset löydökset
- Miksi tärkeää organisaatioille?
"""

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content
