def is_comprehensive_query(question):
    question = question.lower()
    keywords = ['all','entire','whole','total','list','every']
    for k in keywords:
        if k in question:
            return True
    return False