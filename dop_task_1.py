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
def delete_dyble(tickets):
    mind={} #новый словарь
    for level, ticket_list in tickets.items(): #преобразуем ключ и значения словаря в переменные
        elements_tickets=[] #новый список для тикетов
        for ticket in ticket_list: #перебираем значения из списка словаря
            if ticket not in elements_tickets: #проверяем есть ли элемент из списка в новом списке
                elements_tickets.append(ticket) #добавляем элемент списка в новый список
        mind[level]=elements_tickets #заполняем новый словарь
    return mind #сохраняем словарь


def link_crit(types,tickets):
    new_slov={} #создаем пустой словарь
    used_tickets = [] #создаем пустой список
    for level in types.keys(): #перебираем уровень из словаря  types
        unique_tickets = [] #создаем пустой список уникальных тикетов
        for ticket in tickets[level]: #перебираем все тикеты тикеты текущего уровня
            if ticket not in used_tickets: #проверяем, что тикет не использовался ни в одной категории
                unique_tickets.append(ticket) #добавляем в список текущей категории
                used_tickets.append(ticket) #отмечаем тикет как занятый
        new_slov[types[level]]=unique_tickets
    return new_slov
        

   
    
