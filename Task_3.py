world_champions = {
    2002: 'Бразилия',
    2006: 'Италия',
    2010: 'Испания',
    2014: 'Германия',
    2018: 'Франция',
}

world_champions[2022] = 'Аргентина'
for k in world_champions:
    print(f' {k} - {world_champions[k]}')

country = 'Италия'

if country in world_champions.values():
    print(f'{country} cтановилась чемпионом мира по футболу в 21 веке!')
else:
    print(f'{Италия} не выигрывала чемпионат мира по футболу в 21 веке.')