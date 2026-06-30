import csv
def get_csv_data(file_path):
    data = []
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append(row)
    return data

list_data = get_csv_data('luma-test.csv')

print(list_data)

approved_list = []
for each in list_data:
    each_detail = {}
    if each['approval_status'] == 'approved':
        each_detail = {"name": each['name'], "email": each['email']}
        approved_list.append(each_detail)
        
# process this approved_list to google docs/unity-utils
print(approved_list)