<!-- Convertido desde: MIT Lecture 6.S897 - Transformers (lec8).pdf (46 páginas) -->









# NLP 





1 

## Outline 

- Term spotting + handling negation, uncertainty 

- ML to expand terms 

- pre-NN ML to identify entities and relations 

- language models 

- Neural methods 

2 

## Electronic medical record phenotyping using the anchor and learn framework, using ED data 

- Identify “anchors” using domain expertise 

   - High PPV; not necessarily high sensitivity 

   - Conditionally dependent only on phenotype 

- Learn (using L2-regularized LR) to predict whether the anchor is present from the rest of the patient’s data 

   - Binning continuous variables using breaks found in a decision tree 

   - Narratives represented as bag-of-word + “significant bigrams” after negation detection 

   - Odd trick: censor text within 3 words of anchor to avoid dependence 

   - Estimate a calibration score 

- Build phenotype estimators from the anchors + chosen predictors 

   - Presence of anchor is assumed to indicate certain phenotype 

   - Other predictors are scaled by their calibration score from predicting anchors 

   - Supervision from judgments of ED docs 

Halpern, Y., Choi, Y., Horng, S., & Sontag, D. (2014). Using Anchors to Estimate Clinical State without Labeled Data. Presented at the 3 Proc. AMIA Symposium. 

## The Importance of Context 

- “Mr. Huntington was treated for Huntington’s Disease at Huntington Hospital, located on Huntington Avenue.” 

   - Huntington 

   - Huntington’s Disease 

   - Mr. Huntington’s Disease 

- “Atenalol was administered to Mr. Huntington.” 

   - vs. “Atenalol was considered for control of heart rate.” 

   - vs. “Atenalol was ineffective and therefore discontinued.” 

4 

## Building Models 

- Features of text from which models can be built 

   - words, parts of speech, capitalization, punctuation 

   - document section, conventional document structures 

   - identified patterns and thesaurus terms 

   - lexical context 

      - ➡ all of the above, for n-tuples of words surrounding target 

   - syntactic context 

      - ➡ all of the above, for words syntactically related to target 

      - E.g., “The lasix, started yesterday, reduced ascites ...” 



<!-- Start of picture text -->
 +---------------------------------Xp--------------------------------+<br>+-----------------Ss-----------------+<br>|  |<br>|  +----MXsp----+-------Xc-------+  |  |<br>+----Wd----+  +--Xd--+---MVpn---+  |  +-----Os-----+  |<br>|  |  |  |  |  |  |  |  |<br>LEFT-WALL lasix[?].n , started.v-d yesterday , reduced.v-d ascites[?].n .<br><!-- End of picture text -->

(Output from Link Grammar Parser, w/o special medical dictionary) 

Uzuner, Ö., Sibanda, T. C., Luo, Y., & Szolovits, P. (2008). A de-identifier for medical discharge summaries. Artificial Intelligence in Medicine, 42(1), 13– 5 35. http://doi.org/10.1016/j.artmed.2007.10.001 

## Parsing Can be Ambiguous 

- Prepositional phrase attachment 

- Part of speech 

   - e.g., white.n vs. white.a 

- Hope that there is enough redundancy to overcome such limitations 

Found 111 linkages (24 with no P.P. violations) 

Linkage 1, cost vector = (UNUSED=0 DIS=0 AND=0 LEN=22) 

+------------------------------------------------Xp-----------------------------------------------+ +------Wd------+ +--------Ost--------+ | | +---G--+ | +-------Dsu------+ +---Jp---+ +--------Jp--------+ | | +Xi+ +--Ss-+ | +----Ah---+---Ma--+-MVp-+ +-Dsu-+--Mp--+ +-----AN----+ | | | | | | | | | | | | | | | | | LEFT-WALL Mr.x . Blind is.v a 79-year-old white.n male.a with a history.n of diabetes.n mellitus[?].n . 

Constituent tree: 

(S (NP Mr . Blind) (VP is (NP a 79-year-old white (ADJP male (PP with 

(NP (NP a history) (PP of (NP diabetes mellitus))))))) 

.) 

6 

7 © Stanford. All rights reserved. This content is excluded from our Creative Commons license. For more information, see <u>https://ocw.mit.edu/help/faq-fair-use/</u> 

## Example of Features Available for Model 



Mr. Blind is a 79-year-old white white male with a history of diabetes mellitus, inferior myocardial infarction, who underwent open repair of his increased diverticulum 

- 263 266 "Mr." 

TUI: T060,T083,T047,T048,T116,T192,T081,T028,T078,T077; SP-POS: noun; SEM: _modifier,_disease,_procparam; CUI: C0024487,C0024943,C0025235,C0025362,C0026266,C0066563,C0311284,C0475209,C1384671, C1413973,C1417835,C1996908,C2347167,C2349188; lptok: 6; 

MeSH: C07.465.466,C10.292.300.800,C10.597.606.643,C14.280.484.461,C23.888.592.604.646,D12.776.826.750.530, 

- D12.776.930.682.530,E05.196.867.519,F01.700.687,F03.550.600,Z01.058.290.190.520; 

267 468 "Blind is a 79-year-old white white...hsandpot Center." sent: nil; 

267 272 "Blind" 

TUI: T062,T047,T170; SP-POS: verb,adj,noun; SEM: _disease; CUI: C0150108,C0456909,C1561605,C1561606; lptok: 1; MeSH: C10.597.751.941.162,C11.966.075,C23.888.592.763.941.162; 

273 277 "is a" TUI: T185,T169,T078; SEM: _modifier; CUI: C1278569,C1292718,C1705423; 

273 275 "is" SP-POS: aux,noun,adj; lptok: 2; 

276 277 "a" SP-POS: det,noun,adj; lptok: 3; 

- 278 289 "79-year-old" lptok: 4; 

290 295 "white" TUI: T098,T080; SP-POS: noun,adj; SEM: _modifier; CUI: C0007457,C0043157,C0220938; lptok: 5; 296 301 "white" TUI: T098,T080; SP-POS: noun,adj; SEM: _modifier; CUI: C0007457,C0043157,C0220938; lptok: 6; 302 306 "male" 

TUI: T032,T098,T080; SP-POS: adj,noun; SEM: _modifier,_bodyparam; CUI: C0024554,C0086582,C1706180,C1706428,C1706429; lptok: 7; 

- 307 311 "with" SP-POS: prep,conj; lptok: 8; 

312 313 "a" SP-POS: det,noun,adj; lptok: 9; 

314 342 "history of diabetes mellitus" TUI: T033; SEM: _finding; CUI: C0455488; 

8 

314 321 "history" TUI: T090,T170,T032,T033,T080,T077; SP-POS: noun; SEM: _modifier,_finding,_bodyparam;  CUI: C0019664,C0019665,C0262512,C0262926,C0332119,C1705255,C2004062; lptok: 10; MeSH: K01.400,Y27; 322 324 "of" SP-POS: prep; lptok: 11; 

325 333 "diabetes" TUI: T047; SP-POS: noun; SEM: _disease; CUI: C0011847,C0011849,C0011860; lptok: 12; MeSH: C18.452.394.750,C18.452.394.750.149,C19.246,C19.246.300; 

334 342 "mellitus" lptok: 13; 

342 343 "," lptok: 14; 

344 374 "inferior myocardial infarction" TUI: T047; SEM: _disease; CUI: C0340305; 

344 352 "inferior" TUI: T082,T054; SP-POS: noun,adj; SEM: _modifier; CUI: C0542339,C0678975; lptok: 15; 353 374 "myocardial infarction" TUI: T047; SEM: _disease; CUI: C0027051; MeSH: C14.280.647.500,C14.907.585.500; 353 363 "myocardial"  TUI: T024,T082; SP-POS: adj; SEM: _modifier; CUI: C0027061,C1522564; lptok: 16; MeSH: 

A02.633.580,A07.541.704,A10.690.552.750; 

364 374 "infarction"  TUI: T046; SP-POS: noun; SEM: _disease; CUI: C0021308; lptok: 17; MeSH: 

C23.550.513.355,C23.550.717.489; 

374 375 "," lptok: 18; 

376 379 "who" SP-POS: pron; lptok: 19; 

380 389 "underwent" SP-POS: verb; lptok: 20; 

390 401 "open repair" TUI: T061; SEM: _procedure; CUI: C0441613; 

390 394 "open" TUI: T082; SP-POS: adj,verb,adv; SEM: _modifier; CUI: C0175566,C1882151; lptok: 21; 

395 401 "repair"  TUI: T040,T169,T061,T052,T201; SP-POS: noun,verb; SEM: _finding,_procedure,_modifier,_bodyparam; CUI: C0043240,C0205340,C0374711,C1705181,C2359963; lptok: 22; MeSH: G16.100.856.891; 

402 404 "of" SP-POS: prep; lptok: 23; 

405 408 "his" SP-POS: noun,pron; lptok: 24; 

409 418 "increased" TUI: T081,T169; SP-POS: verb,adj; SEM: _modifier; CUI: C0205217,C0442805,C0442808; lptok: 25; 419 431 "diverticulum" TUI: T190,T170; SP-POS: noun; SEM: _disease; CUI: C0012817,C1546602; lptok: 26; MeSH: C23.300.415; 

9 

**11,146 annotations for this document of 1,518 tokens** 

## Learning Models 



- Given a target classification, build a machine learning model predicting that class 

   - support vector machines (SVM) 

   - classification trees 

   - naive Bayes or Bayesian networks 

   - artificial neural networks 

   - ... 

- class(word) = function (feature1, feature2, feature3, ...) 

   - sometimes, astronomically large (binary) feature set; SVM can deal with it 

      - f1 ... f100,000: whether the word is “a”, “aback”, “abacus”, ..., “zymotic” 

      - f100,001 ...: whether word’s POS is “noun”, “verb”, “adj”, ... 

      - f100,100 ...: whether the word maps to CUI “C0000001”, “C0000002”, ... 

      - f3,000,000 ...: same as above, but for 1<sup>st</sup> , 2<sup>nd</sup> , 3<sup>rd</sup> word to right/left 

      - f6,000,000 ...: {lp-link, word} for 1<sup>st</sup> , 2<sup>nd</sup> , 3<sup>rd</sup> link in parse to right/left 

      - ... 

10 

## Using this model for de-identification 

Courtesy of Elsevier, Inc., <u>https://www.sciencedirect.com.</u> Used with permission. 

Uzuner, Ö., Sibanda, T. C., Luo, Y., & Szolovits, P. (2008). A de-identifier for medical discharge summaries. Artificial Intelligence in Medicine, 42(1), 13–35. http://doi.org/10.1016/ <u>j.artmed.2007.10.001</u> 



11 

## Predicting early psychiatric readmission by LDA 

- Can we predict 30-day psych readmission? 

- Cohort: patients admitted to a psych inpatient ward between 1994-2012 with a principal diagnosis of major depression 

   - 470 of 4687 were readmitted within 30 days with a psych diagnosis; 2977 additionally were readmitted in 30 days with other diagnoses; 1240 not readmitted 

- Compare predictive models built using SVM from 

   - baseline clinical features 

      - age, gender, public health insurance, Charlson comorbidity index 

   - + common words from notes 

      - 1–1000 most informative words per patient, by TF-IDF 

      - top-1 used 3013 unique words, top-10 used 18 173, top-1000 use almost entire vocabulary (66 429/66 451 words) 

   - + 75 topics from LDA on notes 

Rumshisky, A., Ghassemi, M., Naumann, T., Szolovits, P., Castro, V. M., McCoy, T. H., & Perlis, R. H. (2016). Predicting early psychiatric readmission with natural language processing of narrative discharge summaries. 12 Translational Psychiatry, 6(10), e921–5. http://doi.org/10.1038/tp.2015.182 

LDA 

## Intuition: Documents are made of Topics 

- Every document is a mixture of topics 

- Every topic is a distribution over words 

- Every word is a draw from a topic 

© ACM. All rights reserved. This content is excluded from our Creative Commons license. For more information, see https://ocw.mit.edu/help/ <u>faq-fair-use/</u> 

13 

LDA slides courtesy of Dr. Marzyeh Ghassemi. Used with permission. 



<!-- Start of picture text -->
LDA<br><!-- End of picture text -->

## LDA – Latent Dirichlet Allocation 

   - We observe words, we infer everything else, with our assumed structure 

- _α_ is the number of times a topic is sampled in a <u>document</u> (prior) 

   - _η_ is the number of times words are sampled from a topic (prior) 

- © David Blei. All rights reserved. This content is excluded from our Creative Commons license. For more information, see <u>https://ocw.mit.edu/help/faq-fair-use/</u> 



<!-- Start of picture text -->
14<br><!-- End of picture text -->

LDA slides courtesy of Dr. Marzyeh Ghassemi. Used with permission. 

## Prediction of Suicide and Accidental Death After Discharge 

- Very large cohort: 845 417 discharges from two medical centers, 2005–2013 • 458 053 unique individuals 

- Imbalanced: 235 suicides, but all-cause mortality was 18% during 9 years 

- Censoring: median follow-up was 5.2 years 

- “Positive Valence” assessed using _curated list of 3000 terms_ found in discharge summaries 

   - “Valence, as used in psychology, especially in discussing emotions, means the intrinsic attractiveness/"good"-ness (positive valence) or averseness/"bad"-ness (negative valence) of an event, object, or situation.[1] The term also characterizes and categorizes specific emotions. For example, emotions popularly referred to as "negative", such as anger and fear, have negative valence. Joy has positive valence.” —Wikipedia 

McCoy, T. H., Jr, Castro, V. M., Roberson, A. M., Snapper, L. A., & Perlis, R. H. (2016). Improving Prediction of Suicide and Accidental Death After Discharge From General Hospitals With Natural Language Processing. 15 JAMA Psychiatry, 73(10), 1064–8. http://doi.org/10.1001/jamapsychiatry.2016.2172 

## Tensor Factorization for Unsupervised Exploitation of Text 

- Goals: 

- Identify patients with subtypes of lymphoma by analysis of their pathology notes 

- • Unsupervised approach 

   - Do the core “clusters” of patient descriptions correspond to known lymphoma types? 

   - Can we use these to help refine out understanding of the types? 

Luo, Y., Sohani, A. R., Hochberg, E. P., & Szolovits, P. (2014). Automatic lymphoma classification with 16 sentence subgraph mining from pathology reports. Journal of the American Medical Informatics Association, 21(5), amiajnl–2013–002443–832. http://doi.org/10.1136/amiajnl-2013-002443 

## Generalizing Matrix to Tensor 

- _N_ -dimensional data structure (N ≥ 3) 

- Example: patient and timed physiological measurements 



<!-- Start of picture text -->
90 min  SBP  DBP  Na  K  Cl  Glucose  Ca  Mg<br>60 min  David SBP  80 DBP  52 Na  146 K  6 Cl  113 Glucose  167 Ca  6.0 Mg 3.8<br>David Mary 77 12351 68144 140 5 3 112 108 166 119 5.8 9.1 3.5  2.2<br>30 min  SBP  DBP  Na  K  Cl  Glucose  Ca  Mg<br>MaryRobert 123 12768 66140 140 3 4.3108 108 119 1589.1 9.1 2.1  2.3<br>David 79 50 141 4.5 110 165 5.9 3.7<br>0 min  SBP  DBP  Na K  Cl  Glucose Ca Mg<br>RobertAndrea 127 13666 70140 1384.3 4.7108 110 158 115 9.1 9 2.5  1.7<br>Mary 123 68 140 3 108 119 9.1 2.2<br>David  78  49  143  4  111  162  5.8  3.5<br>Andrea 136 70 138 4.7 110 115 9 2.0<br>Robert 127 66 140 4.3 108 158 9.1 2.7<br>Mary  123  68  140  3  108  119  9.1  2.4<br>Andrea 136 70 138 4.7 110 115 9 1.9<br>Robert  127  66  140  4.3  108  158  9.2  2.4<br>Andrea  136  70  138  4.7  110  115  9  1.8<br><!-- End of picture text -->

17 

## Non-Negative Tensor Factorization 

#### • NMF extension to tensors of arbitrary order 

#### • Tucker model, a generalized form of spectral modeling 























18 

## Representation of Narrative Sentences 

**Feature representation is the key to both interpretability and** 19 **generalizability** 

## Representation of Narrative Sentences 

- “Immunostains show the large atypical cells are strongly positive for CD30 and negative for CD15, CD20, BOB1, OCT2 and CD3.” 

- The sentence tells relationships among procedures, cells, and immunologic factors 

- Feature choices 

   - Words 

- UMLS (Unified Medical Language System) concepts, e.g. LCA and CD45 

- • Can we do better? Relations? 

Graph representation is the universal language for modeling relationships among flexible number of concepts 

20 

## Representation of Narrative Sentences 

- “Immunostains show the large atypical cells are strongly positive for CD30 and negative for CD15, CD20, BOB1, OCT2 and CD3.” 



<!-- Start of picture text -->
Two Phase<br>Parsing<br>FSM<br><!-- End of picture text -->



The subgraphs encode relations among flexible number of concepts 





(Luo et al. 2013a) 

21 

## Multi-Mode Learning SANTF schematic view 



22 

## Unsupervised Learning – Clustering Results 

- Non-negative matrix factorization as baseline 

   - Traditional two-dimensional view 

   - Three matrix formulation baselines 

      - Patient by word 

      - Patient by subgraph 

      - Patient by subgraph and word 

- SANTF as target (Luo et al. 2014b) 

   - Patient by subgraph by word 

|Clinical|Narra|tive Tex|t|
|---|---|---|---|
|Lymphoma|All|Train|Test|
|DLBCL|589|305|284|
|Follicular|184|101|83|
|Hodgkin|124|65|59|



|Metrics|M|acro Avera|ge|M|icro Avera|ge|
|---|---|---|---|---|---|---|
|Methods|Precision|Recall|F-measure|Precision|Recall|F-measure|
|(1)NMFpt× wd|0.492|0.495|0.428|0.626|0.626|0.626|
|(2)NMFpt×sg|0.621|0.765|0.601|0.605|0.605|0.605|
|(3)NMFpt× [sg wd]|0.637|0.787|0.615|0.614|0.614|0.614|
|<br>(4) SANTFpt× sg × wd|**0.720**<sup>**1,2,3**</sup>|**0.849**<sup>**1,2,3**</sup>|**0.743**<sup>**1,2,3**</sup>|**0.751**<sup>**1,2,3**</sup>|**0.751**<sup>**1,2,3**</sup>|**0.751**<sup>**1,2,3**</sup>|



23 

## Language Modeling 

- Predict the next token given the ones before it 

   - In unigram model, P(token) is just estimated from frequency in corpus 

- Markov assumption simplifies model so 

   - P(token | stuff before) = P(token | previous token) [bigram model] 

   - P(tk | stuff before) = P(tk | tk-1, …, tk-n) [n-gram models] 

- Perplexity is an aggregate measure of the complexity of a corpus 

   - 2<sup>H(p)</sup> where H(p) is the entropy of the probability distribution 

   - intuitively, the number of likely ways to continue a text 

      - a perplexity of _k_ means that you are as surprised on average as you would have been if you had to guess between _k_ equiprobable choices at each step 

   - For example, we compared perplexity of dictated doctors’ notes (8.8) vs. that of doctor-patient conversations (73.1) 

      - What does that tell you about the difficulty of accurately transcribing speech for these applications? 

24 

## Statistical Models of Language Zipf's law 

- There are very few very frequent words 

- Most words have very low frequencies 

- The frequency of a word is inversely proportional to its rank 

- In the Brown corpus, the 10 top-ranked words make up 23% of total corpus size (Baroni, 2007) 

- 

25 

## N-gram models 

- Shakespeare as a Corpus 

   - N=884,647 tokens, V=29,066 

   - Shakespeare produced 300,000 bigram types out of V2= 844 million possible bigrams... 

      - So, 99.96% of the possible bigrams were never seen 

- Google released corpus of 1,024,980,267,229 (i.e., ~1T) words in 2006 

   - 13.6M unique words occurring at least 200 times 

   - 1.2B five-word sequences that occur at least 40 times 

|Number of tokens:|1,024,908,267,229|
|---|---|
|Number of sentences:|95,119,665,584|
|Number of unigrams:|13,588,391|
|Number of bigrams:|314,843,401|
|Number of trigrams:|977,069,902|
|Number of fourgrams:|1,313,818,354|
|Number of fivegrams:|1,176,470,663|



<u>https://ai.googleblog.com/2006/08/all</u> 26 -our-n-gram-are-belong-to-you.html 

© Google. All rights reserved. This content is excluded from our Creative Commons license. For more information, see <u>https://ocw.mit.edu/ help/faq-fair-use/</u> 

|ceramics|collectables|collectibles|55|
|---|---|---|---|
|ceramics|collectables|fine|130|
|ceramics|collected|by|52|
|ceramics|collectible|pottery|50|
|ceramics|collectibles|cooking|45|
|ceramics|collection|,|144|
|ceramics|collection|.|247|
|ceramics|collection|</S>|120|
|ceramics|collection|and|43|
|ceramics|collection|at|52|
|ceramics|collection|is|68|
|ceramics|collection|of|76|
|ceramics|collection|||59|
|ceramics|collections|,|66|
|ceramics|collections|.|60|
|ceramics|combined|with|46|
|ceramics|come|from|69|
|ceramics|comes|from|660|
|ceramics|community|,|109|
|ceramics|community|.|210|
|ceramics|community|for|61|
|ceramics|companies<br>|.|53|
|ceramics|~~27~~<br>companies|cpnsultants|173|



© Google. All rights reserved. This content is excluded from our Creative Commons license. For more information, see <u>https://ocw.mit.edu/ help/faq-fair-use/</u> 

|serve|as|the|incoming|92|
|---|---|---|---|---|
|serve|as|the|incubator|99|
|serve|as|the|independent|79|
|serve|as|the|index|223|
|serve|as|the|indication|72|
|serve|as|the|indicator|120|
|serve|as|the|indicators|45|
|serve|as|the|indispensable|111|
|serve|as|the|indispensible|40|
|serve|as|the|individual|234|
|serve|as|the|industrial|52|
|serve|as|the|industry|607|
|serve|as|the|info|42|
|serve|as|the|informal|102|
|serve|as|the|information|838|
|serve|as|the|informational|41|
|serve|as|the|infrastructure|500|
|serve|as|the|initial|5331|
|serve|as|the|initiating|125|
|serve|as|the|initiation|63|
|serve|as|the|initiator|81|
|serve|as|the|injector<br>|56|
|serve|as|the|~~28~~<br>inlet|41|



## Generating Sequences 

- This model can be turned around to generate random sentences that are like the sentences from which the model was derived. 

- Generally attributed to Claude Shannon. 

   - Sample a random bigram (<s>, w) according to its probability 

   - Now sample a random bigram (w, x) according to its probability 

   - Where the prefix w matches the suffix of the first. 

   - And so on until we randomly choose a (y, </s>) 

- Then string the words together 

<s> I I want want to to get get Chinese Chinese food food </s> 

Slide adapted from Anna Rumshisky 

29 

## Generating Shakespeare 

© source unknown. All rights reserved. This content is excluded from our Creative Commons license. For more information, see <u>https://ocw.mit.edu/ help/faq-fair-use/</u> 

30 

## Generating the _Wall Street Journal_ 



© source unknown. All rights reserved. This content is excluded from our Creative Commons license. For more information, see <u>https://ocw.mit.edu/help/faq-fair-use/</u> 

31 

## Distributional Semantics 

- Terms that appear in the same context of other words are (probably) semantically related 

- Every term is mapped to a high-dimensional vector (the embedding space) 

- Ever more sophisticated versions of embeddings, equivalent to matrix factorization 

   - Word2Vec 

   - GloVe 

   - Elmo 

   - Bert 

   - GPT 

© Mikolov et al. All rights reserved. This content is excluded from our Creative Commons license. For more information, see <u>https://ocw.mit.edu/help/faq-fair-use/</u> 

word2vec 

32 

## Feature extraction for phenotyping from semantic and knowledge resources (SEDFE) 

- Goal: “fully automated and robust unsupervised feature selection method that leverages only publicly available medical knowledge sources, instead of EHR data” 

   - Surrogate features derived from knowledge sources 

- Method: 

   - Retain only concepts that occur in at least 3 of 5 knowledge sources 

   - Choose top _k_ concepts whose embedding vectors are closest (by cos distance) to the embedding of the phenotype 

   - Define the phenotype as a linear combination of its related concepts, learn weights by least squares, and choose _k_ to minimize BIC 

- Build a word2vec skipgram model from . 5M Springer articles (2006-08) to yield 500-D vectors for each word 

- Sum vectors for each word in the defining strings for UMLS Concepts, weighted by IDF 

- For each disease in Wikipedia, Medscape eMedicine, Merck Manuals Professional Edition, Mayo Clinic Diseases and Conditions, and MedlinePlus Medical Encyclopedia use NER to find all concepts related to the phenotype 



Ning, W., Chan, S., Beam, A., Yu, M., Geva, A., Liao, K., et al. (2019). Feature extraction for phenotyping from semantic and knowledge resources. 33 _Journal of Biomedical Informatics_ , _91_ , 103122. <u>http://doi.org/10.1016/j.jbi.2019.103122</u> Courtesy of Elsevier, Inc., <u>https://www.sciencedirect.com. Used with permission.. Used with permission.</u> 

Courtesy of Elsevier, Inc., <u>https://www.sciencedirect.com. Used with permission.. Used with permission.</u> 

## Evaluating SEDFE 

- Used to create phenotypes for coronary artery disease (CAD), rheumatoid arthritis (RA), Crohn’s disease (CD), ulcerative colitis (UC), and pediatric pulmonary arterial hypertension (PAH) 



||AFEP|SAFE|SEDFE|
|---|---|---|---|
|Commonality           i|Applies NER to online arti      i|cles about the target phenotype to find an initial list of clinic|i     al concepts as candidate features|
|Feature<br>selection<br>method|Frequency control, then<br>threshold by rank<br>correlation with the NLP<br>feature representing the<br>target phenotype|Frequency control, majority voting, then use sparse<br>regression to predict the silver-standard labels derived<br>from surrogate features|Majority voting; Use concept<br>embedding to determine feature<br>relatedness; Use semantic<br>combination and the BIC to<br>determine the number of needed<br>features|
|Data<br>requirement|EHR data (hospital<br>dependent and not<br>sharable)|EHR data (hospital dependent and not sharable)|A biomedical corpus for training<br>word embedding (usually sharable)|
|Tuning<br>parameters|Threshold for the rank<br>correlation|(1) Upper and lower thresholds of the surrogate features<br>for creating the silver standard labels, which are affected<br>by the distribution of the features, and therefore<br>phenotype dependent; (2) The number of patients to<br>sample, which affects the number of selected features|The word embedding parameters,<br>which are not overly sensitive. The<br>embedding is done only once for all<br>phenotypes|



34 

Courtesy of Elsevier, Inc., https://www.sciencedirect.com. Used with permission. 



<!-- Start of picture text -->
Coronary Artery Disease<br>Crohn’s Disease<br>Pulmonary Essential Hypertension<br><!-- End of picture text -->

This is a test of the value of the labels selected, on supervised phenotypic tasks. 

Courtesy of Elsevier, Inc., <u>https://www.sciencedirect.com. Used with permission.</u> 

35 

## “Revolutionary Advances” in Embeddings 

- The year 2018 has been an inflection point for machine learning models handling text (or more accurately, Natural Language Processing or NLP for short). Our conceptual understanding of how best to represent words and sentences in a way that best captures underlying meanings and relationships is rapidly evolving. 

   - —Jay Alammar (http://jalammar.github.io/illustrated-bert/ — _good tutorial_ ) 

- Bidirectional LSTM applied to learn context-specific embeddings (ELMo) 

- Transformer architecture — focus on attention mechanism 

- Bidirectional Encoder Representations from Transformers (BERT) 

- Generative Pre-Training (GPT-2) — transformer with multi-task training, huge corpus, huge model 

36 

## Sequence-to-Sequence models 

- Natural application: machine translation 

   - But also usable for question-answer problems 

   - Equivalence and natural implication problems 

   - Conversion from text to some formal representation 

- One of a variety of RNN models 



#### **<mark>Translation</mark>** 

<mark>Image Captioning</mark> 

#### <mark>Vanilla NN</mark> 

<mark>Sentence Classif</mark> i <mark>cation</mark> 

<mark>Sequence Classif</mark> i <mark>cation</mark> 

- For translation, odd to encode entire meaning of source into one state! 

© source unknown. All rights reserved. This content is excluded from our Creative Commons license. 37 For more information, see <u>https://ocw.mit.edu/help/faq-fair-use/</u> 

Slide adapted from Anna Rumshisky 

## Attention tells where in the source to focus 

- Each decoder output word yt now depends on a weighted combination of all the input states, not just the last state. 

- The α’s are weights that define how much of each input state should be considered for each output. 

- Application: Automatic “alignment” of source and target languages in MT 



Bahdanau, D., Cho, K., & Bengio, Y. (2014, September 1). Neural Machine Translation by Jointly Learning to Align and Translate. _arXiv_ . © Bahdanau, Cho, and Bengio. All rights reserved. This content is excluded from our Creative Commons license. For more information, see https://ocw.mit.edu/help/faq-fair-use/ 

38 

## Transformer architecture 

- Details well explained at <u>https://jalammar.github.io/illustrated-transformer/</u> 

- Self-attention — vaguely reminiscent of CNNs 

- Multi-headed attention — like multiple convolution kernels in CNN 

- Key-value pairs passed from encoder to decoder 

- Positional encoding 

- Only look to left in decoder 

- Scaling 

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., et al. (2017, June 12). Attention Is All You Need. Lrec 2018. © Vaswani et al. All rights reserved. This content is excluded from our Creative Commons license. For more information, see https://ocw.mit.edu/help/faq-fair-use/ 



39 

## Multi-headed attention 





Courtesy of Jay Alammar. Used under CC BY-NC-SA. <u>https://jalammar.github.io/illustrated-transformer/</u> 

40 

## ELMo—Embeddings from Language Models 

- Bidirectional LSTM 

- Builds models for every _token_ , not just for every _type_ 

   - i.e., different embeddings for the same word in different contexts 

   - basis for word-sense disambiguation 

- Significantly improves performance on nearly all NLP tasks 



Peters, M. E., Neumann, M., Iyyer, M., 0001, M. G., Clark, C., Lee, K., & Zettlemoyer, L. (2018). Deep Contextualized Word Representations. _Naacl-Hlt_ . © Peters et al. All rights reserved. This content is excluded from our Creative 41 Commons license. For more information, see <u>https://ocw.mit.edu/help/faq-fair-use/</u> 

## BERT Bidirectional Encoder Representations from Transformers 

© Devlin et al. All rights reserved. This content is excluded from our Creative Commons license. For more information, see <u>https://ocw.mit.edu/help/faq-fair-use/</u> 

- Word-piece tokens 

- Predict masked tokens (~15%) 

   - Large performance improvement on many tasks 

- Predict next sentence 

- Trained on 800M word Books, 2,500M word Wikipedia corpus 

Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2018, October 10). BERT: Pre-training of 42 Deep Bidirectional Transformers for Language Understanding. _arXiv_ . 

## BERT Performance Improvements 

© Devlin et al. All rights reserved. This content is excluded from our Creative Commons license. For more information, see <u>https://ocw.mit.edu/help/faq-fair-use/</u> 

- MNLI Multi-Genre Natural Language Inference 

- QQP Quora Question Pairs 

- QNLI Question Natural Language Inference 

- SST-2 The Stanford Sentiment Treebank 

   - STS-B The Semantic Textual Similarity Benchmark 

   - MRPC Microsoft Research Paraphrase Corpus 

   - RTE Recognizing Textual Entailment 

- CoLA The Corpus of Linguistic Acceptability 

43 

GPT-2 (Generative Pre-Training) see https://blog.openai.com/better-language-models/ 



- Unified transformer-based architecture for many tasks 

      - WebText: scrape of 8M documents linked from Reddit with “karma” ≥ 3 

- Task is itself given as a sequence of tokens, e.g., 

   - (translate to french, english text, french text) 

   - (answer the question, document, question, answer) 

   - ~40GB 

- Byte-level language models 

- PPL = perplexity 

- ACC = accuracy on a choose best next word out of 10 



Radford, A., Wu, J., Child, R., Luan, D., Amodei, D., & Sutskever, I. (2019, February 14). Language Models are Unsupervised Multitask Learners. © Radford et al. All rights reserved. This content is excluded from our Creative Commons license. For more 44 information, see https://ocw.mit.edu/help/faq-fair-use/ 

## Open-AI’s GPT-2 model Generative Pre-trained Transformer; ~1.5B parameters 

### prompt 

### completion 

- A train carriage containing controlled nuclear materials was stolen in Cincinnati today. Its whereabouts are unknown. 

- The incident occurred on the downtown train line, which runs from Covington and Ashland stations. 

In an email to Ohio news outlets, the U.S. Department of Energy said it is working with the Federal Railroad Administration to find the thief. 

“The theft of this nuclear material will have significant negative consequences on public and environmental health, our workforce and the economy of our nation,” said Tom Hicks, the U.S. Energy Secretary, in a statement. “Our top priority is to secure the theft and ensure it doesn’t happen again.” 

The stolen material was taken from the University of Cincinnati’s Research Triangle Park nuclear research site, according to a news release from Department officials. The Nuclear Regulatory Commission did not immediately release any information. According to the release, the U.S. Department of Energy’s Office of Nuclear Material Safety and Security is leading that team’s investigation. 

“The safety of people, the environment and the nation’s nuclear stockpile is our highest priority,” Hicks said. “We will get to the bottom of this and make no 45 excuses.” <u>https://blog.openai.com/better-language--language-language--models/#sample2</u> 

<u>https://blog.openai.com/better-language--language-language--models/#sample2</u> 

MIT OpenCourseWare https://ocw.mit.edu 

**6.S897 / HST.956 Machine Learning for Healthcare** Spring 2019 

For information about citing these materials or our Terms of Use, visit: https://ocw.mit.edu/terms 

46 

