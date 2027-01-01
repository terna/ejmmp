# Aggiornare Atlas dopo una modifica a modelEU27

Il programma che esegui e che Atlas legge è **`modelEU27_annotated.ipynb`**. Salva questa guida nella cartella `modelEU27`, accanto a [AtlasLEGGIMI.md](AtlasLEGGIMI.md), che descrive la navigazione e l’editor delle mappe.

## Come chiedere a ChatGPT di aggiornare Atlas

Nella conversazione in cui è stato concordato il protocollo basta scrivere **«Aggiorna Atlas e le mappe secondo il protocollo concordato»**. Per una nuova conversazione, copia la richiesta completa qui sotto.

> **Aggiorna Atlas e le mappe di modelEU27.**
>
> Esamina `modelEU27_annotated.ipynb` e `modelEU27.yaml` nella cartella `modelEU27` del [repository terna/ejmmp](https://github.com/terna/ejmmp). Confrontali con i sorgenti della documentazione e con Atlas pubblicato su GitHub Pages. Se ti fornisco modifiche locali più recenti, usa quelle e indica quale versione hai esaminato.
>
> Aggiorna dove necessario le schede descrittive, le formule matematiche, la legenda dei simboli, la sequenza mensile e la documentazione MPI. Rivedi tutte e cinque le mappe, inclusi nodi, frecce, spiegazioni, collegamenti al codice, disegni tecnici ed esempi interattivi. Aggiorna le baseline solo per le sezioni che hai effettivamente verificato.
>
> Conserva lo stile grafico leggero, l’indipendenza delle due viste 00, l’apertura sulla mappa economica e le mie correzioni manuali compatibili con il codice aggiornato. Lascia invariati il programma di simulazione e i suoi parametri.
>
> Rigenera Atlas, verifica la coerenza complessiva e consegnami uno ZIP con i file da aggiornare, mantenendo la struttura delle cartelle del repository. Elenca le modifiche, i controlli eseguiti e le questioni aperte. Lascia a me il commit e la pubblicazione.

Se hai modificato il notebook senza fare push, indica la cartella locale accessibile a ChatGPT oppure allega i file aggiornati. Includi anche l’eventuale `modelEU27_maps.yaml` esportato dall’editor e non ancora inserito nel repository.

## Verifica automatica settimanale

L’attività **Verifica Atlas modelEU27** è programmata in ChatGPT **ogni lunedì alle 9:00, ora italiana**, a partire dal 4 gennaio 2027. Alla prima esecuzione stabilisce il punto di riferimento per i confronti successivi. La verifica riguarda il repository GitHub e il sito pubblicato. Le modifiche rimaste soltanto sul Mac diventano visibili alla verifica dopo il push.

Il rapporto in italiano confronta codice, parametri YAML, formule, aggregazioni e documentazione. Controlla anche il workflow GitHub Actions e la versione effettivamente pubblicata. La sezione **Mappe** riporta un esito per ciascuna vista.

| Vista | Controllo principale |
|---|---|
| 00 · Economy | Produzione, magazzini, ordini, consegne, investimenti per sostituzione o crescita e retroazioni |
| 00 · Algorithms & MPI | Ordine di esecuzione, memoria condivisa e comunicazioni tra rank |
| 01 · A month in EU27 | Corrispondenza tra le fasi mensili e gli eventi programmati nel codice |
| 02 · Choosing a supplier | Memoria del fornitore, selezione e funzionamento dei due nastri interattivi |
| 03 · Firms across MPI ranks | Accesso alle imprese di altri rank, aggiornamento delle scorte e sincronizzazione |

La verifica comprende anche nodi, direzione delle frecce, spiegazioni, rinvii al codice, leggibilità e navigazione. Il rapporto distingue i problemi confermati dai controlli rimasti incompleti e assegna alle correzioni una priorità alta, media o bassa.

**La verifica settimanale produce un rapporto.** Lascia invariati i file e il sito. Per far eseguire le correzioni, usa la richiesta qui sopra e indica le segnalazioni del rapporto da considerare. Per intervenire direttamente, segui la procedura qui sotto.

## Procedura abituale

1. **Salva il notebook** dopo la modifica. Se hai cambiato lo scenario, salva anche `modelEU27.yaml`. Mantieni le righe `# @DOC` e `# @END` che delimitano le parti documentate.
2. **Prova il programma** con uno scenario adatto alla modifica. Se hai cambiato le interazioni tra rank, includi una prova con più rank. La generazione di Atlas legge il codice salvato senza eseguire la simulazione.
3. **Rigenera Atlas** dal Terminale del Mac, con Python e PyYAML disponibili.

   ```bash
   cd /Users/pt/GitHub/ejmmp/modelEU27
   python3 atlas/buildDocumentation.py
   ```

4. **Leggi il riepilogo** nel Terminale. Se compaiono identificativi in `Review`, controlla le schede corrispondenti come indicato sotto. Se compare un errore, correggilo prima di proseguire. Il vecchio HTML potrebbe essere ancora presente.
5. **Aggiorna le spiegazioni e le mappe interessate**, poi ripeti il comando di generazione. Ogni esecuzione riscrive `docs/index.html`. Fai le correzioni nei sorgenti.
6. **Apri la copia locale** e controlla la parte modificata.

   ```bash
   open docs/index.html
   ```

7. **Pubblica con GitFiend** seguendo la lista in fondo alla guida.

## Come leggere il riepilogo

Alla verifica del 1° gennaio 2027, il generatore ha restituito questa riga.

```text
43 cards. Outside markers: ['def T', 'def Tc', 'def stop_execution'] Review: []
```

- **43 cards** è il numero attuale di schede. Può cambiare quando aggiungi o elimini sezioni.
- **Outside markers** elenca le definizioni di funzione trovate fuori dalle sezioni annotate. Le tre indicate erano già presenti. Se ne compare una nuova, valuta se documentarla. Altre istruzioni esterne ai marcatori possono sfuggire a questo controllo.
- **Review** elenca i blocchi il cui testo differisce dalla versione verificata. Anche un commento può generare una segnalazione. Se i blocchi sono annidati, può comparire anche il blocco esterno.

**`Review: []` non garantisce che tutto Atlas sia aggiornato.** Per esempio, un nuovo valore nel file YAML o un cambio nell’ordine delle operazioni può richiedere una revisione delle mappe anche se nessuna scheda è segnalata.

## Cosa aggiornare secondo la modifica

| Hai modificato | Cosa fare oltre alla rigenerazione |
|---|---|
| Solo il valore di un parametro in `modelEU27.yaml` | Controlla **YAML parameters** e i valori nelle schede. Il generatore rilegge il file. Rivedi eventuali esempi con numeri scritti a mano. |
| Una regola economica o un algoritmo | Rivedi titolo, sintesi e dettagli in `atlas/cards.json`, formule in `atlas/equations.txt` e definizioni in `atlas/symbols.txt`. |
| Il nome di una funzione o la posizione di un blocco | Atlas rilegge nomi, codice, celle e righe. Controlla i riferimenti testuali e conserva l’identificativo della scheda se il significato resta lo stesso. |
| Il nome o il significato di un parametro | Allinea notebook, `modelEU27.yaml`, elenco `params` delle schede, formule e testi. Verifica anche eventuali riferimenti espliciti in `atlas/template.html`. |
| La sequenza mensile | Controlla la lista `phase` in `atlas/template.html`, **Follow a month**, le due viste 00 e la mappa 01. |
| La scelta dei fornitori o la sincronizzazione MPI | Rivedi le mappe 02 e 03 pertinenti, **00 · Algorithms & MPI** e le conseguenze per **00 · Economy**. Se cambia il metodo dei nastri, verifica anche la funzione `tape()` in `atlas/explore.html`. |

### Esempio pratico per la scelta del fornitore

Se cambi la regola con cui un’impresa conserva il fornitore precedente, cerca nel notebook il blocco delimitato da `# @DOC matching` e `# @END matching`. Controlla anche le schede `probability` e `history`, anche se il loro codice è rimasto identico. Nella mappa 02 verifica che la descrizione della continuità del rapporto sia ancora corretta.

Per correggere una mappa, usa **Edit mode → Apply changes → Export YAML**. Salva il file esportato come `atlas/modelEU27_maps.yaml`, poi rigenera. Questo file descrive le mappe. Il file `modelEU27.yaml` nella cartella superiore governa la simulazione. Tienili distinti.

## Come chiudere una segnalazione Review

Dopo aver confrontato codice, spiegazione, equazioni e mappe, aggiorna il campo `baseline` **solo delle schede effettivamente controllate**. È l’impronta del testo del blocco che hai verificato. Il generatore non la aggiorna automaticamente.

Per ottenere le nuove impronte, incolla l’intero blocco nel Terminale dalla cartella `modelEU27`. Il comando usa lo stesso generatore, crea un HTML temporaneo e stampa le impronte delle sole schede segnalate. Lascia invariati i sorgenti e la pagina da pubblicare.

```bash
python3 - <<'PY'
import hashlib, runpy, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path("atlas").resolve()))
with tempfile.TemporaryDirectory() as tmp:
    sys.argv = ["atlas/buildDocumentation.py", "--out", str(Path(tmp) / "index.html")]
    result = runpy.run_path(sys.argv[0])
    for key, card in result["cards"].items():
        if card["review"]:
            body = "\n".join(card["lines"]).rstrip()
            print(key, hashlib.sha256(body.encode()).hexdigest())
PY
```

In `atlas/cards.json`, cerca la chiave della scheda, ad esempio `"matching"`. Sostituisci soltanto il valore tra virgolette del suo campo `"baseline"` con l’impronta stampata accanto a quella chiave. Rigenera e verifica che la segnalazione sia scomparsa. Se la revisione è ancora in corso, conserva l’avviso.

## Se aggiungi o elimini una sezione

Una nuova funzione può rientrare in una scheda esistente. Per dedicarle una scheda autonoma procedi così.

1. Racchiudi il codice nella stessa cella tra `# @DOC nuovo_id` e `# @END nuovo_id`, ciascuno su una riga separata. Usa un identificativo unico. Chiudi gli eventuali blocchi interni prima di quello esterno.
2. Aggiungi la chiave `nuovo_id` in `atlas/cards.json` seguendo una scheda esistente. Compila `group`, `title`, `desc`, `detail`, `refs` e `params`. Per la prima generazione usa `"baseline": ""` così la nuova scheda apparirà in `Review`.
3. Aggiungi in `atlas/equations.txt` una riga `@nuovo_id` seguita da almeno una riga di contenuto. Aggiungi gli eventuali simboli in `atlas/symbols.txt`. Collega la scheda alle mappe e alla sequenza mensile dove serve.
4. Rigenera, verifica e registra l’impronta come sopra.

Se elimini una sezione, rimuovi anche la relativa scheda e il blocco delle equazioni. Controlla i riferimenti `refs`, i collegamenti `card` delle mappe e le voci in `template.html`.

## Prima e dopo il push

- [ ] La generazione è terminata senza errori e ho esaminato le segnalazioni.
- [ ] In **The map of the model** ho verificato le viste interessate. In **Explore the model steps** ho aperto la scheda modificata e confrontato la spiegazione, le formule e il sorgente Python.
- [ ] In GitFiend ho incluso il notebook modificato, l’eventuale configurazione, i sorgenti Atlas aggiornati e **`modelEU27/docs/index.html`**. Ho escluso file accidentali come `.DS_Store`.
- [ ] Ho fatto commit e push sul ramo `main`. Il workflow attuale pubblica l’HTML già generato. Un push del solo notebook non rigenera Atlas.
- [ ] Su GitHub ho verificato il completamento di **Actions → Publish modelEU27 Atlas**. Ho riaperto [Atlas su GitHub Pages](https://terna.github.io/ejmmp/) e controllato la data di generazione e una modifica riconoscibile.
