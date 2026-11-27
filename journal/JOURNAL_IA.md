- **11/02**: De l'IA (Gemini) a été utilisé pour conclure sur le type optimale d'algorithme à adopter pour notre modèle à entrainer. Les lignes générés ci-dessous ont été modifiés puis utilisés:
	```py
	clf = svm.SVC(gamma=0.001)
	clf.fit(data, digits.target)
	joblib.dump(clf, 'trained_model.pkl')
	```
- **11/05** L'IA (CoPilot) a été utilisé pour le déboguage des erreurs de FileNotFoundError dans le fichier scenes.py pour le chemin du fichier dataset.csv. La ligne ci-dessous a été recommandé par IA: 
	Ancient code:
	```py
	source = os.path.dirname(os.path.abspath(__file__))
	```
	Nouvelle code généré par IA:
	```py
	source = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
	```
- **11/10** Claude a été utilisé pour déboguer la section de l'ajustement de la taille de dessin à la taille de la fenetre original.
	Lieux: fonction "center_to_subject" dans le ficher predict.py.
	Code générer:
	```
	data = data.reshape(1, -1)

	et 
	
	return cv2.resize(Dessin_avec_Bord.astype(np.float32), (30, 30), interpolation=cv2.INTER_AREA)
	```
- **11/19**: L'IA de Google Search a été utilisé pour générer le code qui transforme un matplotlib graph vers une surface pygame.
- **11/19**: L'IA de Google Search a été utilisé pour générer le code qui ajoute des custom labels à l'axe des X du graphe d'exploration.
- **11/27**: Avec nos instructions sur quel genre de 8 unit tests nous souhaitons créer, Gemini a généré les unit tests pour le prediction pipeline. Jialun et moi avons validé que tout avait du sens et que tout fonctionnait
