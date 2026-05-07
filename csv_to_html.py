import csv

def csv_to_html_table(csv_file_path):
    html_string = ""
    html_string += "\n            <hr class='mb-4 hr_custom'>\n               <h2 class='text-center' id='Image'> Image </h2>"
    html_string += '\n                  <p>Voici une version graphique du fichier csv:</p>\n                    <img id="graph" src="pandas.png" alt="pandas graph" \>\n'
    html_string += "                    <hr class='mb-4 hr_custom'>\n                   <h2 class='text-center' id='Telechargements'>Téléchargements</h2>\n                 <p>Pour télécharger le fichier .csv du tableau ci-après, cliquez <a href='pandas.csv' download>ici</a>.</p>\n                   <p>Pour télécharger le fichier .json du tableau ci-après, cliquez <a href='pandas.json' download>ici</a>.</p>\n"
    html_string += "                   <hr class='mb-4 hr_custom'>\n                   <h2 class='text-center' id='Tableau'>Tableau contenant les données:</h2>\n<table  class='text-center' border=\"1\">\n"
    
    with open(csv_file_path, 'r', newline='') as csvfile:
        reader = csv.reader(csvfile)
        # Read header
        header = next(reader)
        html_string += "    <thead class='text-center'>\n        <tr>\n"
        for col_name in header:
            html_string += f"            <th>{col_name}</th>\n"
        html_string += "        </tr>\n    </thead>\n"
        # Read data rows
        html_string += "    <tbody class='text-center'>\n"
        for row in reader:
            html_string += "        <tr>\n"
            for cell in row:
                html_string += f"            <td>{cell}</td>\n"
            html_string += "        </tr>\n"
        html_string += "    </tbody>\n"
    html_string += "</table>"
    return html_string

# Example usage:
csv_file = 'pandas-1.csv'
html_output = csv_to_html_table(csv_file)

# print(html_output)

file = open("pandas.html", "r")
footer = open("footer.txt", "r")
with open("index.html", "a") as file:
    for line in html_output:
        file.write(str(line))
        
    for footerLine in footer:
        file.write(footerLine)
        
        
    footer.close()
file.close()
