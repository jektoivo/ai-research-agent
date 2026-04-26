from fetch import fetch_papers
from summarize import summarize_paper
from emailer import send_email

def run():
    queries = [
        "AI organizational learning",
        "machine learning knowledge management"
    ]

    all_papers = []
    for q in queries:
        all_papers.extend(fetch_papers(q, limit=3))

    summaries = []
    for p in all_papers:
        summary = summarize_paper(p)
        summaries.append(f"{p['title']}\n{summary}\n{p['url']}")

    email_content = "\n\n---\n\n".join(summaries)

    send_email(email_content)

if __name__ == "__main__":
    run()
