# Atlas · Explore the model · v03

Apri docs/index.html. La prima voce The map of the model apre 00 · Economy. La seconda voce Explore the model steps porta alle schede tematiche. Tutte le funzioni del precedente Atlas restano nel menu superiore.

## Due viste di insieme indipendenti

00 · Economy segue i beni da sinistra a destra. Le frecce tratteggiate verso i fornitori indicano gli ordini. La linea tratteggiata verso i consumi rappresenta la destinazione economica dei beni. Il codice stima la domanda privata e pubblica a livello aggregato. Le due linee arancioni riportano scorte e capitale alla produzione del periodo successivo.

00 · Algorithms & MPI segue il flusso di esecuzione. La prima riga va da sinistra a destra, la seconda in senso inverso. La linea arancione indica il passaggio al mese successivo. Scegli una delle due viste 00 con un clic. Le posizioni e i collegamenti sono indipendenti.

## Approfondimenti 01, 02, 03

In verticale segui il percorso di lettura. In orizzontale le frecce tratteggiate collegano economia, algoritmo e implementazione. Seleziona un nodo e usa Equations & notes o Python nella colonna laterale. Il menu superiore resta disponibile. Il cursore in 02 sposta i punti dei compratori sui nastri normalizzati. I pesi sono illustrativi. La scelta iniziale precede eventuali correzioni per il fornitore precedente.

Le mappe sono una rielaborazione delle tre mappe PRSM basata sul notebook annotato. La sequenza storica dei ghost viene ricordata nella terza mappa. I disegni di sfondo e gli appunti TO DO non sono stati importati. I testi richiedono revisione quando il modello cambia. Le schede, le equazioni e i parametri vengono letti dal normale generatore Atlas.

## Correzioni

1. Scegli Edit mode e seleziona un nodo. Trascinalo per spostarlo. Per testi, categoria, forma, colore, dimensioni e collegamenti usa Apply changes prima di cambiare selezione. Il campo Explanation vuoto usa la descrizione della scheda.
2. Usa + Node per un nuovo nodo. La scheda iniziale è clock. Scegli la scheda pertinente. Per collegarlo seleziona il nodo di origine, la destinazione e Add arrow. Una freccia implements unisce le spiegazioni dei due nodi. Usa sequence per una semplice successione.
3. Export YAML scarica tutte e cinque le mappe. Le modifiche applicate restano in memoria solo fino alla chiusura della pagina. Per riaprirle usa Import YAML. Puoi anche inviare il file a ChatGPT per ulteriori correzioni.
4. Per aggiornare stabilmente Atlas sostituisci atlas/modelEU27_maps.yaml con il file esportato e rigenera. Il normale generatore legge soltanto questo file. Il browser non modifica il repository.

Le frecce con gomiti usano coordinate intermedie fisse (via) modificabili nel file YAML. Se sposti molto un nodo, controlla il percorso delle frecce. Puoi importare il file v01 anche qui. In tal caso i tre approfondimenti sono sostituiti dai tuoi, con i loro contenuti e stili.

Il formato di scambio è YAML con un oggetto JSON completo su ogni riga preceduto da trattino e spazio. Mantieni questa convenzione per l’importazione nel browser. Le righe di commento non sopravvivono all’esportazione. Gli identificativi devono essere univoci e semplici, con lettere ASCII, cifre, trattini o underscore. Il generatore Python legge anche YAML a blocchi.

## Integrazione nel repository ejmmp

Copia in modelEU27/atlas i cinque file omonimi della cartella atlas del pacchetto. Conserva una copia dei due file esistenti buildDocumentation.py e template.html se hai modifiche locali. Sono nuovi buildMaps.py, explore.html e modelEU27_maps.yaml. Lascia invariati notebook, YAML della simulazione e i file cards.json, equations.txt e symbols.txt.

Dalla cartella modelEU27, con Python 3 e PyYAML disponibili, esegui

    python3 atlas/buildDocumentation.py

Controlla docs/index.html. Per pubblicare, includi i cinque file e docs/index.html nel commit con GitFiend. Il workflow già presente pubblica il singolo HTML. Nessuna modifica al workflow è necessaria.
