from llm.client import filter_relevant_links

url = "https://suncitysignageart.com/"

relevant_links = filter_relevant_links(url)
print(relevant_links)
