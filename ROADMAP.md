# Roadmap

## Setup
- [x] Repo, preamble, build, transcripts tool (from Brunton/Mehrling)
- [x] Pilot: lecture 1 written and compiled
- [x] Feedback di Alessio sul pilota: capitolo 1 approvato come modello per tutti (2026-11-21)

## Lezioni
- [x] L01 Introduction; logic of propositions and predicates
- [x] L02 Axioms of set theory
- [x] L03 Classification of sets
- [x] L04 Topological spaces: construction and purpose
- [x] L05 Topological spaces: some heavily used invariants
- [x] L06 Topological manifolds and manifold bundles
- [x] L07 Differentiable structures: definition and classification
- [x] L08 Tensor space theory I: over a field
- [x] L09 Differential structures: tangent vector spaces
- [x] L10 Construction of the tangent bundle
- [x] L11 Tensor space theory II: over a ring
- [x] L12 Grassmann algebra and de Rham cohomology
- [x] L13 Lie groups and their Lie algebras
- [x] L14 Classification of Lie algebras and Dynkin diagrams
- [x] L15 The Lie group SL(2,C) and its Lie algebra sl(2,C)
- [x] L16 Dynkin diagrams from Lie algebras, and vice versa
- [x] L17 Representation theory of Lie groups and Lie algebras
- [x] L18 Reconstruction of a Lie group from its algebra
- [x] L19 Principal fibre bundles
- [x] L20 Associated fibre bundles
- [x] L21 Connections and connection 1-forms
- [x] L22 Local representations of a connection: Yang-Mills fields
- [x] L23 Parallel transport
- [x] L24 Curvature and torsion on principal bundles
- [x] L25 Covariant derivatives
- [x] L26 Application: quantum mechanics on curved spaces
- [ ] L27 Application: spin structures
- [ ] L28 Application: kinematical and dynamical symmetries

## Idee

## Decisioni e cose provate
- Lezione 2 non ha sottotitoli YouTube: whisper locale. large-v3 su CPU va a ~0,25x tempo reale (~7 h a lezione), la GPU MX150 (2 GB) non regge large-v3: scelto distil-large-v3 su CPU (~velocità reale; la GPU non ha cuBLAS/memoria).

## Log
- 2026-12-12: capitoli 23-26 (cap. 26: meccanica quantistica da manuale su L^2, controllo cartesiano, coordinate polari dove P_r non e autoaggiunto, funzione d onda come sezione di un fibrato in C associato al frame bundle, P=-i nabla con omega_r fissato, primo tentativo e errore trovato dopo la pausa, relazioni di commutazione con la regola di Leibniz, varieta metrica e volume invariante, condizione 2 Re omega_j = d_j ln sqrt(det g) con dimostrazione, controllo in polari, dove vivono gli oggetti sul frame bundle; lapsus: i nelle relazioni di commutazione, segno del termine extra, fattore 2 nel controllo; cap. 25: due modi di costruire la derivata covariante, sezioni di P_F come funzioni equivarianti su P con dimostrazione completa nei due versi e verifica che non si perde informazione, equivarianza infinitesima, le tre proprieta richieste a nabla, D Phi = d Phi + omega Phi con dimostrazione, pull-back lungo una sezione locale e coordinate, scelta indipendente di connessione e azione lineare (fattore 2); lapsus: passi della dimostrazione, differenza di due connessioni; cap. 24: derivata esterna covariante, curvatura e equazione di struttura con dimostrazione nei tre casi, intensita di campo di Yang-Mills e tensore di Riemann, identita di Bianchi (dimostrazione aggiunta), forma di saldatura canonica sul frame bundle, torsione e sua identita di Bianchi; lapsus: segno meno in F, terminologia verticale/orizzontale; cap. 23: sollevamento orizzontale, ODE per la curva nel gruppo con dimostrazione aggiunta, forma matriciale, campo di Yang-Mills, esponenziale ordinato lungo il cammino, mappa di trasporto parallelo biiettiva, gruppo di olonomia, fibrati associati, idea della derivata covariante; lapsus: intervallo aperto/chiuso, segno dell ODE; esercizi in appendice A)
- 2026-11-29: tools/whisper*.py imports decode/transcribe from yt-transcripts/whisper_core.py; checked on a 30 s clip (distil-large-v3): output identical to the old script.
- 2026-11-29: raw captions/whisper output moved here from lecture-notes-schuller-courses/materials/raw (materials/transcripts/raw); transcripts.py reads only its own folder; outputs byte-identical.
- 2026-11-29: tools/transcripts.py imports the shared core from the private repo yt-transcripts (clone it next to this repo); regenerated transcripts and videos.tex byte-identical.
- 2026-11-23: capitoli 21-22 (cap. 22: sezione locale, campo di Yang-Mills sigma^*omega, trivializzazione locale, forma di Maurer-Cartan e calcolo per GL, frame bundle e coefficienti Gamma, mappa di gauge e legge di trasformazione (dimostrazione aggiunta, non fatta a lezione), caso GL e trasformazione dei simboli di Christoffel; lapsus segnalati: pull-back/push-forward, definizione di vettore, posizione degli indici; cap. 21: tre nozioni distinte (connessione, trasporto parallelo, derivata covariante), campi X^A e sottospazio verticale, connessione come scelta di sottospazi orizzontali, 1-forma di connessione, proprieta (a)(b)(c) con dimostrazione, lemma su Ad (aggiunto) e teorema inverso con dimostrazione, esercizi in appendice A)
- 2026-11-22: capitoli 11-20 (cap. 20: fibrato associato P_F e proiezione ben definita, tangente, tensori e densita come fibrati associati del fibrato dei sistemi di riferimento, mappe di fibrati associati, banalita, sezioni come funzioni equivarianti su P, restrizione ed estensione a sottogruppi chiusi, strutture di spin; lapsus segnalati: azione a sinistra senza inverso, equivarianza omessa nel teorema delle sezioni, peso della densita; cap. 19: azioni di gruppi di Lie, orbite, stabilizzatori, azioni libere, fibrato principale, fibrato dei sistemi di riferimento, mappe di fibrati principali e lemma di isomorfismo, banalita e sezioni con le due direzioni della dimostrazione, LS^2 non banale; lapsus segnalati: direzione di rho nel fibrato di spin, definizione di fibrato principale implicita; cap. 18: curve integrali e completezza (esempio della sfera), completezza dei campi invarianti a sinistra, mappa esponenziale e le sue proprieta (diffeomorfismo locale, suriettiva per gruppi compatti, cerchio, gruppi non compatti), algebra di Lorentz e parametrizzazione esponenziale, sottogruppi a un parametro, commutazione dell esponenziale con gli omomorfismi; lapsus segnalati: exp manda nel gruppo e non nell algebra, argomento di non iniettivita euristico, connessione nel caso compatto; cap. 17: rappresentazioni di algebre di Lie (definizione, spazio di rappresentazione), esempi (sl(2,C) su C^2, so(3) su R^3 e su C^2, banale, aggiunta), riducibili/irriducibili/fedeli, forma di Killing di una rappresentazione, operatore di Casimir, lemma di Schur, valore dim L/dim V verificato su vettore e spin con il fattore 2 chiarito in coursenote, rappresentazioni di gruppi di Lie (SO(2), Ad); lapsus segnalati: normalizzazione di so(3), 1/2(1/2+1), segno del Casimir; cap. 16: bracket di sl(2,C) dai campi invarianti, costanti di struttura, forma di Killing (K11=8, det -128) e semisemplicita, non compattezza, semplicita con dimostrazione pulita, sottoalgebra di Cartan, radici, gruppo di Weyl e diagramma A1, ricostruzione di A2 da diagramma (angolo 120, sei radici, dim 8) e relazioni di bracket via Jacobi; lapsus segnalati: tre vettori dipendenti nell argomento sugli ideali, conteggio dimensione, etichette radici; cap. 15: SL(2,C) come insieme e gruppo, topologia, tre carte U/V/W e varieta complessa di dimensione 3, mappe di transizione, inversione liscia, gruppo di Lie complesso, campi invarianti a sinistra come push-forward delle traslazioni, impostazione del commutatore; lapsus segnalati in coursenote: sottoinsiemi di dimensione bassa chiusi, carta W, risultato dell inversione, derivate della matrice jacobiana; cap. 14: algebre di Lie complesse, decomposizione di Levi, aggiunta e forma di Killing, sottoalgebra di Cartan, radici, gruppo di Weyl, matrice di Cartan, diagrammi di Dynkin e classificazione; cap. 13: gruppi di Lie, esempi, traslazioni a sinistra, campi invarianti a sinistra, algebre di Lie astratte, L(G) isomorfa a T_eG, algebra di Lie di un gruppo; cap. 12: forme differenziali, prodotto wedge, pull-back, algebra di Grassmann, commutatore di campi, derivata esterna con verifica per n=1, d^2=0, forme chiuse/esatte, lemma di Poincare, coomologia di de Rham, H^0; cap. 11: campi vettoriali, anelli e moduli su C^inf(M), lemma di Zorn e basi dei moduli su anelli di divisione, palla pelosa, moduli liberi/proiettivi, campi tensoriali; lapsus segnalati in coursenote: definizione di elemento massimale, pesi del wedge, segno (-1)^{i+j} in d, nucleo come sotto-modulo); corretti due Overfull nel cap. 5 (esempi 5.12 e 5.16: etichetta del primo \item finita sulla riga del titolo); capitoli 9-10 (cap. 10: spazio cotangente, gradiente, base duale dx^a, push-forward e pull-back, immersioni e embedding, teoremi di Whitney, fibrato tangente e sua struttura liscia; cap. 9: spazio tangente come derivazioni lungo curve, algebre e derivazioni, dim T_pM = dim M, componenti e cambio di carta; lapsus segnalati in coursenote); capitoli 7-8 (cap. 8: spazi tensoriali su un campo, basi di Hamel, componenti e cambio di base, determinante via forme top, appendice A.6; cap. 7: strutture differenziabili: atlanti C^k, teorema di Whitney, applicazioni tra varietà e buona definizione, diffeomorfismi, classificazione per dimensione; lapsus della lezione segnalati in coursenote); capitoli 4-6 (spazi topologici: topologie, convergenza, continuità, omeomorfismi; invarianti: separazione, compattezza, paracompattezza, partizioni dell'unità, connessione, gruppo fondamentale; varietà topologiche, fibrati, atlanti; errori della lezione segnalati in coursenote: Heine-Borel in spazi metrici generici, seno di 1/x, striscia di Möbius contro cilindro); capitolo 3 (classificazione degli insiemi: mappe, isomorfismo, relazioni di equivalenza, insiemi quoziente, costruzione di N, Z, Q); capitolo 2 (assiomi ZFC, prova formale dell'unicità del vuoto); trascrizioni di tutte le 28 lezioni pronte
- 2026-11-21: repo creato, capitolo 1 scritto e compilato (pilota)
