import datetime

def get_average_score(player):
    return sum(player['score']) / len(player['score'])

def get_age(player):
    current_year = datetime.datetime.now().year
    return current_year - player['birth_year']


virat = {
    'first_name': 'Virat',
    'last_name': 'Kohli',
    'country': 'India',
    'score': [],
    'birth_year': 1988,
}

virat['score'].append(37)
virat['score'].append(100)
virat['score'].append(23)

david = {
    'first_name': 'David',
    'last_name': 'Warner',
    'country': 'Australia',
    'score': [],
    'birth_year': 1985,
}

david['score'].append(37)
david['score'].append(23)
david['score'].append(85)

print(get_age(david))
print(get_average_score(david))


