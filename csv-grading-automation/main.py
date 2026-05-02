import csv

path = "your_input_file.csv"

output = "your_output_file.csv"

with open (path) as file, \
    open(output, 'w', newline='', encoding='utf-8') as newfile:

    write = csv.writer(newfile, delimiter=';')
    read = csv.reader(file, delimiter=';')

    header = next(read)
    header.append("Status")
    write.writerow(header)

    for linha in read:
        if len(linha) < 2:
            continue
        nota = float(linha[1])
        linha.append("Pass" if nota >= 6 else "Fail")
        write.writerow(linha)
        print(linha)