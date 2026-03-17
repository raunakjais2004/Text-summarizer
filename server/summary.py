import torch
from transformers import pipeline
def summery(text):
    summarizer = pipeline("summarization", model="t5-base", tokenizer="t5-base", framework="pt")
    # summarizer = pipeline("summarization", model="t5-11b", tokenizer="t5-11b", framework="pt")
    # summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    

    summary = summarizer(text, max_length=479, min_length=100, do_sample=False) 
    # summary = summarizer(text, max_length=779, min_length=30, do_sample=False) 
    # print(summary[0]["summary_text"])
    l = summary[0]["summary_text"].split(".")
    r=[]
    for i in l:
        x=i.strip().capitalize()
        r.append(x)
        z=". ".join(r)
        
    return z
    # return summary[0]["summary_text"].capitalize()