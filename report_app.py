import streamlit as st, pandas as pd, plotly.graph_objects as go
from benford import df, get_cities, test_benford
from T1 import count_first_digits_population
from T3 import count_difference_cities, count_first_digits_difference_cities
from T4 import spatial_and_demographic_characteristics, count_first_digits_spatial_and_demographic_characteristics

st.set_page_config(page_title='Контрольна модульна робота №2', layout='wide')
st.title('Перевірка відповідності закону Бенфорда для європейських країн')

country = st.sidebar.selectbox('Країна', sorted(df['Country Name'].unique()))
st.sidebar.caption('Список європейських країн')

tab_country, tab_data, tab_all, tab_info = st.tabs(['Обрана країна', 'Дані та матриці', 'Усі країни', 'Інформація'])

with tab_country:
    cities = get_cities(country)
    st.header(f'{country}: {len(cities)} населених пунктів')
    if len(cities) < 100:
        st.warning('Для цієї країни було знайдено менше 100 населених пунктів.')

    st.subheader('Аналіз першої цифри населення')
    col1, col2 = st.columns([2, 1])
    with col1:
        counts = count_first_digits_population(country)
        chi2, crit, ans, table = test_benford(counts)
        fig = go.Figure()
        fig.add_bar(x=table.index, y=table['Фактично'], name='Фактично')
        fig.add_bar(x=table.index, y=table['Очікувано'], name='Очікувано')
        fig.update_layout(title='Аналіз першої цифри населення', xaxis_title='Перша цифра', yaxis_title='Кількість',
                        xaxis=dict(dtick=1), legend=dict(orientation='h'))
        st.plotly_chart(fig)
    with col2:
        st.dataframe(table.round(2))
    printed_ans = ans + ': ' + f'χ² = {chi2:.4f}, критичне значення = {crit:.4f}'
    if ans.startswith('Є відповідність'):
        st.success(printed_ans)
    elif ans.startswith('Не відповідає'):
        st.error(printed_ans)
    else:
        st.info(printed_ans)

    st.subheader('Аналіз різниць чисельності населення між парами міст')
    col1, col2 = st.columns([2, 1])
    with col1:
        counts = count_first_digits_difference_cities(country)
        chi2, crit, ans, table = test_benford(counts)
        fig = go.Figure()
        fig.add_bar(x=table.index, y=table['Фактично'], name='Фактично')
        fig.add_bar(x=table.index, y=table['Очікувано'], name='Очікувано')
        fig.update_layout(title='Аналіз різниць чисельності населення між парами міст', xaxis_title='Перша цифра', yaxis_title='Кількість',
                        xaxis=dict(dtick=1), legend=dict(orientation='h'))
        st.plotly_chart(fig)
    with col2:
        st.dataframe(table.round(2))
    printed_ans = ans + ': ' + f'χ² = {chi2:.4f}, критичне значення = {crit:.4f}'
    if ans.startswith('Є відповідність'):
        st.success(printed_ans)
    elif ans.startswith('Не відповідає'):
        st.error(printed_ans)
    else:
        st.info(printed_ans)
    

    st.subheader('Аналіз спільної просторово-демографічної характеристики міст')
    col1, col2 = st.columns([2, 1])
    with col1:
        counts = count_first_digits_spatial_and_demographic_characteristics(country)
        chi2, crit, ans, table = test_benford(counts)
        fig = go.Figure()
        fig.add_bar(x=table.index, y=table['Фактично'], name='Фактично')
        fig.add_bar(x=table.index, y=table['Очікувано'], name='Очікувано')
        fig.update_layout(title='Аналіз спільної просторово-демографічної характеристики міст', xaxis_title='Перша цифра', yaxis_title='Кількість',
                        xaxis=dict(dtick=1), legend=dict(orientation='h'))
        st.plotly_chart(fig)
    with col2:
        st.dataframe(table.round(2))
    printed_ans = ans + ': ' + f'χ² = {chi2:.4f}, критичне значення = {crit:.4f}'
    if ans.startswith('Є відповідність'):
        st.success(printed_ans)
    elif ans.startswith('Не відповідає'):
        st.error(printed_ans)
    else:
        st.info(printed_ans)

with tab_data:
    st.subheader(f'Населені пункти обраної країни (перші {len(cities)} найбільших)')
    st.dataframe(get_cities(country)[['Settlement', 'Population', 'Latitude', 'Longitude']], hide_index=True)
    st.subheader('Матриця абсолютних різниць чисельності населення між парами міст')
    st.dataframe(count_difference_cities(country))
    st.subheader('Матриця спільної просторово-демографічної характеристики міст')
    st.dataframe(spatial_and_demographic_characteristics(country))

with tab_all:
    st.header('Порівняльний аналіз усіх європейських країн')
    
    rows = []
    for country in sorted(df['Country Name'].unique()):
        row = {'Країна': country, 'Кількість міст': int((df['Country Name'] == country).sum())}
        chi2, crit, ans, table = test_benford(count_first_digits_population(country))
       # row['Перша цифра населення - χ²'] = round(chi2, 2)
        if ans.startswith('Є'):
            row['Перша цифра населення'] = 'Відповідає'
        else: 
            row['Перша цифра населення'] = 'Не відповідає'
        chi2, crit, ans, table = test_benford(count_first_digits_difference_cities(country))
       # row['Аналіз різниць чисельності населення - χ²'] = round(chi2, 2)
        if ans.startswith('Є'):
            row['Різниця чисельності населення'] = 'Відповідає'
        else: 
            row['Різниця чисельності населення'] = 'Не відповідає'
        chi2, crit, ans, table = test_benford(count_first_digits_spatial_and_demographic_characteristics(country))
       # row['Аналіз спільної просторово-демографічної характеристики - χ²'] = round(chi2, 2)
        if ans.startswith('Є'):
            row['Cпільна просторово-демографічна характеристика'] = 'Відповідає'
        else: 
            row['Cпільна просторово-демографічна характеристика'] = 'Не відповідає'
        rows.append(row)

    res_df = pd.DataFrame(rows)
    st.subheader('Загальна статистика')
    population_match = (res_df['Перша цифра населення'] == 'Відповідає').sum()
    population_diff_match = (res_df['Різниця чисельності населення'] == 'Відповідає').sum()
    spatial_match = (res_df['Cпільна просторово-демографічна характеристика'] == 'Відповідає').sum()
    c1, c2 = st.columns(2)
    c3, c4, c5 = st.columns(3)
    c1.metric('Кількість країн', len(res_df))
    c2.metric('Кількість міст', res_df['Кількість міст'].sum())
    c3.metric('Перша цифра населення відповідає', f'{population_match} / {len(res_df)}')
    c4.metric('Різниця населення відповідає', f'{population_diff_match} / {len(res_df)}')
    c5.metric('Просторово-демографічна відповідає', f'{spatial_match} / {len(res_df)}')

    st.subheader('Таблиця результатів')
    st.dataframe(res_df, hide_index=True)

with tab_info:
    st.header('Опис проєкту')
    with st.expander('Джерело та підготовка даних'):
        st.markdown('Для виконання роботи використано базу даних GeoNames. Дані отримано з архіву allCountries.zip, ' \
        'доступного за посиланням: https://download.geonames.org/export/dump/. Офіційний ресурс GeoNames: https://www.geonames.org.')
        st.markdown('Після завантаження архіву було виконано попередню обробку файлу allCountries.txt, у результаті якої відібрано ' \
        'населені пункти європейських країн. Для кожної країни залишено не більше 100 найбільших населених пунктів, ' \
        'упорядкованих за чисельністю населення у порядку спадання. Для автоматизації цього процесу створено окремий модуль підготовки даних. ' \
        'Результатом його роботи є файл Europes_Top100.csv, який містить такі характеристики: порядковий номер населеного пункту за ' \
        'чисельністю населення, назву населеного пункту, географічну широту, географічну довготу, код країни, назву країни ' \
        'та чисельність населення.')
        st.markdown('Таким чином, сформовано набір даних, який надалі використовується для проведення розрахунків та перевірки відповідності закону Бенфорда.')
    with st.expander('Структура програмного проєкту'):
        st.markdown('Проєкт складається з файлу з даними allCountries.txt, модуля попередньої обробки даних з цього файлу, ' \
        'файлу Europes_Top100.csv, модулів для виконання завдань (benford.py, T1.py, T3.py, T4.py) та модуля report_app.py для вебзастосунку.')
        st.markdown('Модуль обробки даних отримує файл allCountries.txt у якості вхідних даних, обробляє його, обираючи європейські країни, ' \
        'сортуючи населені пункти за чисельністю населення та формує підсумковий CSV-файл.')
        st.markdown('Модуль benford.py містить функції, які використовуються в подальших розрахунках: функція визначення першої цифри числа, ' \
        'функція отримання списку населених пунктів вибраної країни, функція підрахунку кількості появ кожної першої цифри від 1 до 9, ' \
        'а також функція перевірки відповідності закону Бенфорда за критерієм Пірсона.') 
        st.markdown('Модуль T1.py реалізує завдання T1, а саме підрахунок населених пунктів, в яких кількість населення починається на цифру від 1 до 9. ' \
        'Розрахунки виконуються окремо для кожної країни на основі її найбільших населених пунктів.')  
        st.markdown('Модуль T3.py призначений для виконання завдання T3 для аналізу різниць чисельності населення між парами міст. ' \
        'Спочатку формується квадратна матриця абсолютних різниць чисельності населення між усіма парами міст однієї країни. ' \
        'Оскільки отримана матриця є симетричною відносно головної діагоналі, для подальшого аналізу використовується лише верхній трикутник без головної діагоналі. ' \
        'Після цього визначається кількість появ кожної першої цифри серед отриманих різниць.')
        st.markdown('Модуль T4.py реалізує аналіз спільної просторово-демографічної характеристики міст у завданні T4. ' \
        'Для цього використовується чисельність населення, географічна широта та довгота кожного населеного пункту. ' \
        'Перед обчисленням відстаней виконується масштабування всіх трьох параметрів і їхні значення приводяться до діапазону від 0 до 1. ' \
        'Далі для кожної пари міст обчислюється евклідова відстань і у результаті формується квадратна матриця, на основі якої виконується ' \
        'підрахунок кількості появ кожної першої цифри.')
        st.markdown('Модуль report_app.py відповідає за оформлення результатів у вигляді вебзастосунку за допомогою бібліотеки Streamlit. ' \
        'Застосунок складається з чотирьох основних вкладок: \n' \
        ' - "Обрана країна" дозволяє вибрати країну та переглянути результати перевірки закону Бенфорда для трьох характеристик. ' \
        'Для кожного аналізу відображаються графік з фактичним та очікуваним розподілом перших цифр, відповідна таблиця та результат перевірки ' \
        'зі значенням критерію Пірсона і критичним значенням. \n ' \
        ' - "Дані та матриці" містить вихідні дані для вибраної країни: перелік населених пунктів, їхню чисельність населення та ' \
        'географічні координати. Також відображаються матриця абсолютних різниць чисельності населення між парами міст і ' \
        'матриця спільної просторово-демографічної характеристики. \n' \
        ' - "Усі країни" призначена для порівняльного аналізу результатів для усіх європейських країн із загальною статистикою ' \
        'та таблицею результатів, що дає змогу порівнювати отримані результати між країнами. \n ' \
        ' - "Інформація" містить опис джерела даних, процесу їх підготовки та структури програмного проєкту.')