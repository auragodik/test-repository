data =  ("O!", "Megacom", "0705", "Beeline", "0550", "0770", "Katel", "0510", "Fonex", "0543")
designations = []
codes = []
for item in data:
    if item[0] in "0123456789":
        codes.append(item)
    else:
        designations.append(item)
operators = dict(zip(designations, codes))
for key in operators:
    operators[key] = {operators[key]}
for no_function in ['Katel', 'Fonex']:
    operators.pop(no_function, None)
operators["O!"].update({"0500", "0700"})
operators["Megacom"].update({"0555", "0999"})
operators["Beeline"].update({"0777", "0222"})
for name, codes in operators.items():
    print(f'{name} - {codes}')