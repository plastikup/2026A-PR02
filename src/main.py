from interface.ui import ui
from model.train import train
from tools.exploration_graph import generate_exploration_graph

gray_bg, cyan, reset = '\x1b[100m', '\x1b[96m', '\x1b[0m'


def bootstrap():
	'''Display the initial menu selection screen'''

	print(f'{gray_bg}PR02A26 - Modèle de prédiction - Par Jialun Cao et Junyi Zhang{reset}')
	print(f'{cyan}Que souhaitez-vous faire?{reset}')
	print(f"{cyan}(1){reset} Entrainer l'IA;")
	print(f"{cyan}(2){reset} Ouvrir l'interface utilisateur;")
	print(f"{cyan}(3){reset} Générer le graphe d'exploration;")

	option = input(f'{cyan}Entrez le numéro, ou rien mettre pour 2: {reset}')

	if option == '1': train()
	elif option == '2' or option == '': ui()
	elif option == '3': generate_exploration_graph()

	print('exiting')


if __name__ == "__main__":
    bootstrap()
