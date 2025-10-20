from tabulate import tabulate

data = [["Nombre", "Edad"], ["Ana", 30], ["Luis", 25]]
print(tabulate(data, headers="firstrow", tablefmt="grid"))