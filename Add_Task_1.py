types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}
tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}
def delete_doubles():
    uniq_set = set()
    for key in tickets:
        list_tickets = []
        for j in tickets[key]:
            if j not in uniq_set:
                list_tickets.append(j)
                uniq_set.add(j)
        tickets[key] = list_tickets

def relate():
    delete_doubles()
    tickets_by_type = {}
    for key in types:            
        tickets_by_type[types[key]] = tickets[key]


