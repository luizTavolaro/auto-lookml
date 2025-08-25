
def dateField(lookml_group_label, lookml_col, dw_col, file, desc=''):
    table = '{TABLE}'

    header =      "dimension: "f'{lookml_col}_date'"{\n"
    type_ =       f"\ttype: date\n"
    datatype_ =   f"\tdatatype: date\n"
    sql =         f"\tsql: DATE(${table}.{dw_col});;\n"
    group_label = f'\tgroup_label: "{lookml_group_label}"\n'
    label =       f'\tlabel: "Data"\n'
    html =         '\thtml: {{ rendered_value | date: "%d/%m/%Y" }};;\n'
    desc =        f'\tdescription: "{desc}"\n'
    footer =      "}\n"

    file.write(header)
    file.write(type_)
    file.write(datatype_)
    file.write(sql)
    file.write(group_label)
    file.write(label)
    file.write(html)
    file.write(desc)
    file.write(footer)


def dateTimeField(lookml_group_label, lookml_col, dw_col, file, desc=''):
    table = '{TABLE}'

    header =      "dimension: "f'{lookml_col}_time'"{\n"
    type_ =       f"\ttype: date_time\n"
    datatype_ =   f"\tdatatype: datetime\n"
    sql =         f"\tsql: DATETIME(${table}.{dw_col});;\n"
    group_label = f'\tgroup_label: "{lookml_group_label}"\n'
    label =       f'\tlabel: "Data Hora"\n'
    html =         '\thtml: {{ rendered_value | date: "%d/%m/%Y %H:%M:%S" }};;\n'
    desc =        f'\tdescription: "{desc}"\n'
    footer =      "}\n"

    file.write(header)
    file.write(type_)
    file.write(datatype_)
    file.write(sql)
    file.write(group_label)
    file.write(label)
    file.write(html)
    file.write(desc)
    file.write(footer)

def yearField(lookml_group_label, lookml_col, dw_col, file, desc=''):
    table = '{TABLE}'

    header =      "dimension: "f'{lookml_col}_year'"{\n"
    type_ =       f"\ttype: number\n"
    sql =         f"\tsql: EXTRACT(YEAR FROM ${table}.{dw_col});;\n"
    group_label = f'\tgroup_label: "{lookml_group_label}"\n'
    label =       f'\tlabel: "Ano"\n'
    val_format =  f'\tvalue_format_name: id\n'
    desc =        f'\tdescription: "{desc}"\n'
    footer =      "}\n"

    file.write(header)
    file.write(type_)
    file.write(sql)
    file.write(group_label)
    file.write(label)
    file.write(desc)
    file.write(val_format)
    file.write(footer)


def monthField(lookml_group_label, lookml_col, dw_col, file, desc=''):
    table = '{TABLE}'

    header =      "dimension: "f'{lookml_col}_month'"{\n"
    type_ =       f"\ttype: number\n"
    sql =         f"\tsql: EXTRACT(MONTH FROM ${table}.{dw_col});;\n"
    group_label = f'\tgroup_label: "{lookml_group_label}"\n'
    label =       f'\tlabel: "Mês"\n'
    desc =        f'\tdescription: "{desc}"\n'
    footer =      "}\n"

    file.write(header)
    file.write(type_)
    file.write(sql)
    file.write(group_label)
    file.write(label)
    file.write(desc)
    file.write(footer)

def monthNameField(lookml_group_label, lookml_col, dw_col, file, desc=''):
    table = '{TABLE}'

    header =      "dimension: "f'{lookml_col}_monthname'"{\n"
    type_ =       f"\ttype: string\n"
    sql =         f"\tsql: \n"
    sql_1 =       f'\t\tCASE\n'
    sql_2 =       f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 1 THEN "Janeiro"\n'
    sql_3 =       f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 2 THEN "Fevereiro"\n'
    sql_4 =       f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 3 THEN "Março"\n'
    sql_5 =       f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 4 THEN "Abril"\n'
    sql_6 =       f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 5 THEN "Maio"\n'
    sql_7 =       f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 6 THEN "Junho"\n'
    sql_8 =       f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 7 THEN "Julho"\n'
    sql_9 =       f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 8 THEN "Agosto"\n'
    sql_10 =      f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 9 THEN "Setembro"\n'
    sql_11 =      f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 10 THEN "Outubro"\n'
    sql_12 =      f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 11 THEN "Novembro"\n'
    sql_13 =      f'\t\t\tWHEN EXTRACT(MONTH FROM ${table}.{dw_col}) = 12 THEN "Dezembro"\n'
    sql_14 =      f'\t\tEND;;\n'
    group_label = f'\tgroup_label: "{lookml_group_label}"\n'
    label =       f'\tlabel: "Nome do Mês"\n'
    order_by_field = f'\torder_by_field: {lookml_col}_month\n'
    desc =        f'\tdescription: "{desc}"\n'
    footer =      "}\n"

    file.write(header)
    file.write(type_)
    file.write(sql)
    file.write(sql_1)
    file.write(sql_2)
    file.write(sql_3)
    file.write(sql_4)
    file.write(sql_5)
    file.write(sql_6)
    file.write(sql_7)
    file.write(sql_8)
    file.write(sql_9)
    file.write(sql_10)
    file.write(sql_11)
    file.write(sql_12)
    file.write(sql_13)
    file.write(sql_14)
    file.write(group_label)
    file.write(label)
    file.write(order_by_field)
    file.write(desc)
    file.write(footer)


def weekField(lookml_group_label, lookml_col, dw_col, file, desc=''):
    table = '{TABLE}'

    header =      "dimension: "f'{lookml_col}_week'"{\n"
    type_ =       f"\ttype: date\n"
    datatype_ =   f"\tdatatype: date\n"
    sql =         f"\tsql: DATE_TRUNC(${table}.{dw_col}, WEEK);;\n"
    group_label = f'\tgroup_label: "{lookml_group_label}"\n'
    label =       f'\tlabel: "Semana"\n'
    html =         '\thtml: {{ rendered_value | date: "%d/%m/%Y" }};;\n'
    desc =        f'\tdescription: "{desc}"\n'
    footer =      "}\n"

    file.write(header)
    file.write(type_)
    file.write(datatype_)
    file.write(sql)
    file.write(group_label)
    file.write(label)
    file.write(html)
    file.write(desc)
    file.write(footer)


def dayOfWeekField(lookml_group_label, lookml_col, dw_col, file, desc=''):
    table = '{TABLE}'

    header =      "dimension: "f'{lookml_col}_dayofweek'"{\n"
    type_ =       f"\ttype: number\n"
    sql =         f"\tsql: EXTRACT(DAYOFWEEK FROM ${table}.{dw_col});;\n"
    group_label = f'\tgroup_label: "{lookml_group_label}"\n'
    label =       f'\tlabel: "Dia da Semana"\n'
    desc =        f'\tdescription: "{desc}"\n'
    footer =      "}\n"

    file.write(header)
    file.write(type_)
    file.write(sql)
    file.write(group_label)
    file.write(label)
    file.write(desc)
    file.write(footer)

def dayOfWeekNameField(lookml_group_label, lookml_col, dw_col, file, desc=''):
    table = '{TABLE}'

    header =         "dimension: "f'{lookml_col}_dayofweekname'"{\n"
    type_ =          f"\ttype: string\n"
    sql =            f"\tsql: \n"
    sql_1 =          f'\t\tCASE\n'
    sql_2 =          f'\t\t\tWHEN EXTRACT(DAYOFWEEK FROM ${table}.{dw_col}) = 1 THEN "Domingo"\n'
    sql_3 =          f'\t\t\tWHEN EXTRACT(DAYOFWEEK FROM ${table}.{dw_col}) = 2 THEN "Segunda"\n'
    sql_4 =          f'\t\t\tWHEN EXTRACT(DAYOFWEEK FROM ${table}.{dw_col}) = 3 THEN "Terça"\n'
    sql_5 =          f'\t\t\tWHEN EXTRACT(DAYOFWEEK FROM ${table}.{dw_col}) = 4 THEN "Quarta"\n'
    sql_6 =          f'\t\t\tWHEN EXTRACT(DAYOFWEEK FROM ${table}.{dw_col}) = 5 THEN "Quinta"\n'
    sql_7 =          f'\t\t\tWHEN EXTRACT(DAYOFWEEK FROM ${table}.{dw_col}) = 6 THEN "Sexta"\n'
    sql_8 =          f'\t\t\tWHEN EXTRACT(DAYOFWEEK FROM ${table}.{dw_col}) = 7 THEN "Sábado"\n'
    sql_14 =         f'\t\tEND;;\n'
    group_label =    f'\tgroup_label: "{lookml_group_label}"\n'
    label =          f'\tlabel: "Nome do Dia da Semana"\n'
    order_by_field = f'\torder_by_field: {lookml_col}_dayofweek\n'
    desc =        f'\tdescription: "{desc}"\n'
    footer =         "}\n"

    file.write(header)
    file.write(type_)
    file.write(sql)
    file.write(sql_1)
    file.write(sql_2)
    file.write(sql_3)
    file.write(sql_4)
    file.write(sql_5)
    file.write(sql_6)
    file.write(sql_7)
    file.write(sql_8)
    file.write(sql_14)
    file.write(group_label)
    file.write(label)
    file.write(order_by_field)
    file.write(desc)
    file.write(footer)


def quarterField(lookml_group_label, lookml_col, dw_col, file, desc=''):
    table = '{TABLE}'

    header =      "dimension: "f'{lookml_col}_quarter'"{\n"
    type_ =       f"\ttype: number\n"
    sql =         f"\tsql: EXTRACT(QUARTER FROM ${table}.{dw_col});;\n"
    group_label = f'\tgroup_label: "{lookml_group_label}"\n'
    label =       f'\tlabel: "Trimestre"\n'
    html =         '\thtml: T{{ rendered_value }};;\n'
    desc =        f'\tdescription: "{desc}"\n'
    footer =      "}\n"

    file.write(header)
    file.write(type_)
    file.write(sql)
    file.write(group_label)
    file.write(label)
    file.write(html)
    file.write(desc)
    file.write(footer)

def main(lookml_group_label, lookml_col, dw_col, desc=None):
    f = open("lookml.txt", "w")

    for i in range(len(lookml_group_label)):

        if desc == None:
            dateField(lookml_group_label[i], lookml_col[i], dw_col[i], f)
            dateTimeField(lookml_group_label[i], lookml_col[i], dw_col[i], f)
            yearField(lookml_group_label[i], lookml_col[i], dw_col[i], f)
            monthField(lookml_group_label[i], lookml_col[i], dw_col[i], f)
            monthNameField(lookml_group_label[i], lookml_col[i], dw_col[i], f)
            weekField(lookml_group_label[i], lookml_col[i], dw_col[i], f)
            dayOfWeekField(lookml_group_label[i], lookml_col[i], dw_col[i], f)
            dayOfWeekNameField(lookml_group_label[i], lookml_col[i], dw_col[i], f)
            quarterField(lookml_group_label[i], lookml_col[i], dw_col[i], f)

        else: 
            dateField(lookml_group_label[i], lookml_col[i], dw_col[i], f,  desc=desc[i])
            dateTimeField(lookml_group_label[i], lookml_col[i], dw_col[i], f,  desc=desc[i])
            yearField(lookml_group_label[i], lookml_col[i], dw_col[i], f,  desc=desc[i])
            monthField(lookml_group_label[i], lookml_col[i], dw_col[i], f,  desc=desc[i])
            monthNameField(lookml_group_label[i], lookml_col[i], dw_col[i], f,  desc=desc[i])
            weekField(lookml_group_label[i], lookml_col[i], dw_col[i], f, desc=desc[i])
            dayOfWeekField(lookml_group_label[i], lookml_col[i], dw_col[i], f,  desc=desc[i])
            dayOfWeekNameField(lookml_group_label[i], lookml_col[i], dw_col[i], f,  desc=desc[i])
            quarterField(lookml_group_label[i], lookml_col[i], dw_col[i], f,  desc=desc[i])


main(
[
    'Data do Título', 'Data da Promoção'
],

[
    'data_titulo', 'data_promocao'
],

[
    'dataTitulo', 'dataPromocao'
]
) 
