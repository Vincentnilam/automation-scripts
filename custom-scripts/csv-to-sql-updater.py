# table,column,id,value
# HealthProviderOrganisation,HpiO,17,8003621234512345
# UPDATE hips.HealthProviderOrganisation
# SET HpiO = '8003629166712345'
# WHERE HealthProviderOrganisationId = 17;

import csv

def get_csv_data(file_path):
    data = []
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append(row)
    return data

list_data = get_csv_data('test.csv')
for row in list_data:
    table = row['table']
    column = row['column']
    id_value = row['id']
    value = row['value']
    
    sql_statement = f"UPDATE hips.{table}\nSET {column} = '{value}' \nWHERE {table}Id = '{id_value}'"
    print(sql_statement)