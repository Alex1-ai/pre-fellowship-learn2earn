def clean_text(text):
    """
    Cleans the input text by removing
    punctuation and converting it to lowercase.
    """
    splitted_text = text.lower().split(',')
    cleaned_topics = []

    for topic in splitted_text:
        cleaned_topic = topic.strip()
        if cleaned_topic:
            cleaned_topics.append(cleaned_topic)



    print(cleaned_topics)



clean_text = clean_text('Python, loops, , strings ')
