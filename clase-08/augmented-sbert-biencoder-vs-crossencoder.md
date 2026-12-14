<!-- Convertido desde: Augmented_SBERT_BiEncoder_vs_CrossEncoder.pdf (15 páginas) -->

# **Augmented SBERT: Data Augmentation Method for Improving Bi-Encoders for Pairwise Sentence Scoring Tasks** 

**Nandan Thakur, Nils Reimers, Johannes Daxenberger and Iryna Gurevych** Ubiquitous Knowledge Processing Lab (UKP-TUDA) Department of Computer Science, Technische Universität Darmstadt 

www.ukp.tu-darmstadt.de 

## **Abstract** 

There are two approaches for pairwise sentence scoring: _Cross-encoders_ , which perform full-attention over the input pair, and _Bi-encoders_ , which map each input independently to a dense vector space. While crossencoders often achieve higher performance, they are too slow for many practical use cases. Bi-encoders, on the other hand, require substantial training data and fine-tuning over the target task to achieve competitive performance. We present a simple yet efficient data augmentation strategy called _Augmented SBERT_ , where we use the cross-encoder to label a larger set of input pairs to augment the training data for the bi-encoder. We show that, in this process, selecting the sentence pairs is non-trivial and crucial for the success of the method. We evaluate our approach on multiple tasks (in-domain) as well as on a domain adaptation task. _Augmented SBERT_ achieves an improvement of up to 6 points for in-domain and of up to 37 points for domain adaptation tasks compared to the original bi-encoder performance.<sup>1</sup> 

## **1 Introduction** 

Pairwise sentence scoring tasks have wide applications in NLP. They can be used in information retrieval, question answering, duplicate question detection, or clustering. An approach that sets new state-of-the-art performance for many tasks including pairwise sentence scoring is BERT (Devlin et al., 2018). Both sentences are passed to the network and attention is applied across all tokens of the inputs. This approach, where both sentences are simultaneously passed to the network, is called _cross-encoder_ (Humeau et al., 2020). 

A downside of cross-encoders is the extreme computational overhead for many tasks. For example, clustering of 10,000 sentences has a quadratic complexity with a cross-encoder and would require 

> 1Code available: www.sbert.net 

Cross vs. Bi-Encoders in STSb (English) 



<!-- Start of picture text -->
0 . 8<br>0 . 75<br>0 . 7<br>Cross-encoder<br>Bi-encoder<br>0 . 5 1 2 3 4 5 6<br>Training sizes in thousands ( k )<br>()Spearmanrankcorrelation ρ<br><!-- End of picture text -->

Figure 1: Spearman rank correlation ( _ρ_ ) test scores for different STS Benchmark (English) training sizes. 

about 65 hours with BERT (Reimers and Gurevych, 2019). End-to-end information retrieval is also not possible with cross-encoders, as they do not yield independent representations for the inputs that could be indexed. In contrast, _bi-encoders_ such as Sentence BERT (SBERT) (Reimers and Gurevych, 2019) encode each sentence independently and map them to a dense vector space. This allows efficient indexing and comparison. For example, the complexity of clustering 10,000 sentences is reduced from 65 hours to about 5 seconds (Reimers and Gurevych, 2019). Many realworld applications hence depend on the quality of bi-encoders. 

A drawback of the SBERT bi-encoder is usually a lower performance in comparison with the BERT cross-encoder. We depict this in Figure 1, where we compare a fine-tuned cross-encoder (BERT) and a fine-tuned bi-encoder (SBERT) over the popular English STS Benchmark dataset<sup>2</sup> (Cer et al., 2017) for different training sizes and spearman rank correlation ( _ρ_ ) on the test split. 

This performance gap is the largest when little 

> 2http://ixa2.si.ehu.es/stswiki/index.php/STSbenchmark 

training data is available. The BERT cross-encoder can compare both inputs simultaneously, while the SBERT bi-encoder has to solve the much more challenging task of mapping inputs independently to a meaningful vector space which requires a sufficient amount of training examples for fine-tuning. 

dressed by SBERT (Reimers and Gurevych, 2019), which applies BERT independently on the inputs followed by mean pooling on the output to create fixed-sized sentence embeddings. 

Humeau et al. (2020) showed that cross-encoders typically outperform bi-encoders on sentence scoring tasks. They proposed a third strategy (poly-encoders), that is in-between cross- and biencoders. Poly-encoders utilize two separate transformers, one for the candidate and one for the context. A given candidate is represented by one vector, while the context is jointly encoded with the candidates (similar to cross-encoders). Unlike cross-encoder’s full self attention technique, polyencoders apply attention between two inputs only at the top layer. Poly-encoders have the drawback that they are only practical for certain applications: The score function is not symmetric, i.e., they cannot be applied for tasks with a symmetric similarity relation. Further, poly-encoder representations cannot be efficiently indexed, causing issues for retrieval tasks with large corpora sizes. 

In this work, we present a data augmentation method, which we call _Augmented SBERT_ (AugSBERT), that uses a BERT cross-encoder to improve the performance for the SBERT bi-encoder. We use the cross-encoder to label new input pairs, which are added to the training set for the bi-encoder. The SBERT bi-encoder is then fine-tuned on this larger augmented training set, which yields a significant performance increase. As we show, selecting the input pairs for soft-labeling with the cross-encoder is non-trivial and crucial for improving performance. Our method is easy to apply to many pair classification and regression problems, as we show in the exhaustive evaluation of our approach. 

First, we evaluate the proposed AugSBERT method on four diverse tasks: Argument similarity, semantic textual similarity, duplicate question detection, and news paraphrase identification. We observe consistent performance increases of 1 to 6 percentage points over the state of the art SBERT bi-encoder’s performance. Next, we demonstrate the strength of AugSBERT in a domain adaptation scenario. Since the bi-encoder is not able to map the new domain to a sensible vector space, the performance drop on the target domain for SBERT bi-encoders is much higher than for BERT crossencoders. In this scenario, AugSBERT achieves a performance increase of up to 37 percentage points. 

Chen et al. (2020) propose the DiPair architecture which, similar to our work, also uses a crossencoder model to annotate unlabeled pairs for finetuning a bi-encoder model. DiPair focuses on inference speed and provides a detailed ablation for optimal bi-encoder architectures for performance versus speed trade-offs. The focus of our work are sampling techniques, which we find crucial for performance boosts in the bi-encoder model while keeping its architecture constant. 

Our proposed data augmentation approach is performance increase of up to 37 percentage points. based on semi-supervision (Blum and Mitchell, **2 Related Work** 1998) for in-domain tasks, which has been applied successfully for a wide range of tasks. Uva et al. Sentence embeddings are a well studied area in (2018) train a SVM model with few gold samples recent literature. Earlier techniques included unand apply semi-supervision with pre-training neusupervised methods such as Skip-thought vectors ral networks. Another common strategy is to gener(Kiros et al., 2015) and supervised methods such asKiros et al., 2015) and supervised methods such as, 2015) and supervised methods such as 2015) and supervised methods such as) and supervised methods such as ate paraphrases of existent sentences, for example, InferSent (Conneau et al., 2017) or USE (Cer et al.,Conneau et al., 2017) or USE (Cer et al.,, 2017) or USE (Cer et al., 2017) or USE (Cer et al.,) or USE (Cer et al.,Cer et al.,, by replacing words with synonyms (Wei and Zou, 2018).). For pairwise scoring tasks, more recent sen2019), by using round-trip translation (Yu et al., tence embedding techniques are also able to encode 2018; Xie et al., 2020), or with seq2seq-models a pair of sentences jointly. Among these, BERT (Kumar et al., 2019). Other approaches generate (Devlin et al., 2018) can be used as a cross-encoder.Devlin et al., 2018) can be used as a cross-encoder., 2018) can be used as a cross-encoder. 2018) can be used as a cross-encoder.) can be used as a cross-encoder. synthetic data by using generative adversarial netBoth inputs are separated by a special SEP token SEP token token works (Tanaka and Aranha, 2019), by using a lanand multi-head attention is applied over all input guage model to replace certain words (Wu et al., tokens. While the BERT cross-encoder achieves 2019) or to generate complete sentences (Anabyhigh performances for many sentence pair-tasks, Tavor et al., 2019). These data augmentation apa drawback is that no independent sentence repreproaches have in common that they were applied sentations are generated. This drawback was adto single sentence classification tasks. In our work, 

Sentence embeddings are a well studied area in recent literature. Earlier techniques included unsupervised methods such as Skip-thought vectors (Kiros et al., 2015) and supervised methods such asKiros et al., 2015) and supervised methods such as, 2015) and supervised methods such as 2015) and supervised methods such as) and supervised methods such as InferSent (Conneau et al., 2017) or USE (Cer et al.,Conneau et al., 2017) or USE (Cer et al.,, 2017) or USE (Cer et al., 2017) or USE (Cer et al.,) or USE (Cer et al.,Cer et al.,, 2018).). For pairwise scoring tasks, more recent sentence embedding techniques are also able to encode a pair of sentences jointly. Among these, BERT (Devlin et al., 2018) can be used as a cross-encoder.Devlin et al., 2018) can be used as a cross-encoder., 2018) can be used as a cross-encoder. 2018) can be used as a cross-encoder.) can be used as a cross-encoder. Both inputs are separated by a special SEP token SEP token token and multi-head attention is applied over all input tokens. While the BERT cross-encoder achieves high performances for many sentence pair-tasks, a drawback is that no independent sentence representations are generated. This drawback was ad- 

we focus on _sentence pair tasks_ , for which we need to generate suitable sentence pairs. As we show, randomly combining sentences is insufficient. Sampling appropriate pairs has a decisive impact on performance which corresponds to recent findings on similar datasets (Peinelt et al., 2019). 

## **3 Methods** 

In this section we present Augmented SBERT for diverse sentence pair in-domain tasks. We also evaluate our method for domain adaptation tasks. 

### **3.1 Augmented SBERT** 

Given a pre-trained, well-performing crossencoder, we sample sentence pairs according to a certain _sampling strategy_ (discussed later) and label these using the cross-encoder. We call these weakly labeled examples the _silver dataset_ and they will be merged with the gold training dataset. We then train the bi-encoder on this extended training dataset. We refer to this model as Augmented SBERT (AugSBERT). The process is illustrated in Figure 2. 



<!-- Start of picture text -->
Unlabeled Sentence Pairs<br>step 1.1 Labeling<br>Fine Tuning Cross-Encoder<br>step 0 (BERT)<br>Gold Dataset<br>step 1.2 Sampling<br>Silver Dataset<br>step 2.1 Fine Tuning<br>Bi-Encoder<br>(SBERT)<br>step 2.2 Prediction<br>Output<br><!-- End of picture text -->

Figure 2: Augmented SBERT In-domain approach 

**Pair Sampling Strategies** The novel sentence pairs, that are to be labeled with the cross-encoder, can either be new data or we can re-use individual sentences from the gold training set and re-combine pairs. In our in-domain experiments, we re-use the sentences from the gold training set. This is of course only possible if not all combinations have 

been annotated. However, this is seldom the case as there are _n ×_ ( _n −_ 1) _/_ 2 possible combinations for _n_ sentences. Weakly labeling all possible combinations would create an extreme computational overhead, and, as our experiments show, would likely not lead to a performance improvement. Instead, using the right sampling strategy is crucial to achieve a performance improvement. 

**_Random Sampling (RS):_** We randomly sample a sentence pair and weakly label it with the crossencoder. Randomly selecting two sentences usually leads to a dissimilar (negative) pair; positive pairs are extremely rare. This skews the label distribution of the silver dataset heavily towards negative pairs. 

**_Kernel Density Estimation (KDE):_** We aim to get a similar label distribution for the silver dataset as for the gold training set. To do so, we weakly label a large set of randomly sampled pairs and then keep only certain pairs. For classification tasks, we keep all the positive pairs. Subsequently we randomly sample out negative pairs from the remaining dominant negative silver-pairs, in a ratio identical to the gold dataset training distribution (positives/negatives). For regression tasks, we use kernel density estimation (KDE) to estimate the continuous density functions _Fgold_ ( _s_ ) and _Fsilver_ ( _s_ ) for scores _s_ . We try to minimize KL Divergence (Kullback and Leibler, 1951) between distributions 

using a sampling function which retains a sample with score _s_ with probability _Q_ ( _s_ ): 



<!-- Start of picture text -->
 1 if  Fgold ( s )  ≥ Fsilver ( s )<br>Q ( s ) =<br> Fgold ( s ) if  Fgold ( s )  < Fsilver ( s )<br> Fsilver ( s )<br><!-- End of picture text -->

Note, that the KDE sampling strategy is computationally inefficient as it requires labeling many, randomly drawn samples, which are later discarded. 

**_BM25 Sampling (BM25):_** In information retrieval, the Okapi BM25 (Amati, 2009) algorithm is based on lexical overlap and is commonly used as a scoring function by many search engines. We utilize ElasticSearch<sup>3</sup> for the creation of indices which helps in fast retrieval of search query results. For our experiments, we index every unique sentence, query for each sentence and retrieve the top _k_ similar sentences. These pairs are then weakly labeled using the cross-encoder. Indexing and re- 

3https://www.elastic.co/ 

trieving similar sentences is efficient and all weakly labeled pairs will be used in the silver dataset. 

**_Semantic Search Sampling (SS):_** A drawback of BM25 is that only sentences with lexical overlap can be found. Synonymous sentences with no or little lexical overlap will not be returned, and hence, not be part of the silver dataset. We train a bi-encoder (SBERT) on the gold training set as described in section 5 and use it to sample further, similar sentence pairs. We use cosine-similarity and retrieve for every sentence the top _k_ most similar sentences in our collection. For large collections, approximate nearest neighbour search like Faiss<sup>4</sup> could be used to quickly retrieve the _k_ most similar sentences. 

**_BM25 + Semantic Search Sampling (BM25S.S.):_** We apply both BM25 and Semantic Search (S.S.) sampling techniques simultaneously. Aggregating the strategies helps capture the lexical and semantically similar sentences but skews the label distribution towards negative pairs. 

**Seed Optimization** Dodge et al. (2020) show a high dependence on the random seed for transformer based models like BERT, as it converges to different minima that generalize differently to unseen data (LeCun et al., 1998; Erhan et al., 2010; Reimers and Gurevych, 2017). This is especially the case for small training datasets. In our experiments, we apply _seed optimization_ : We train with 5 random seeds and select the model that performs best on the development set. In order to speed this up, we apply _early stopping_ at 20% of the training steps and only continue training the best performing model until the end. We empirically found that we can predict the final score with high confidence at 20% of the training steps (Appendix D). 



<!-- Start of picture text -->
Target Unlabeled<br>Fine Label Fine<br>Output<br>Tuning Target Tuning<br>Source Target<br>Bi-Encoder<br>Cross-Encoder (SBERT)<br>(BERT)<br><!-- End of picture text -->

Figure 3: Domain adaptation with AugSBERT. 

### **3.2 Domain Adaptation with AugSBERT** 

Until now we discussed Augmented SBERT for indomain setups, i.e., when the training and test data are from the same domain. However, we expect an even higher performance gap of SBERT on out-ofdomain data. This is because SBERT fails to map sentences with unseen terminology to a sensible vector space. Unfortunately, annotated data for new domains is rarely available. 

Hence, we evaluate the proposed data augmentation strategy for domain adaptation: We first finetune a cross-encoder (BERT) over the source domain containing pairwise annotations. After finetuning, we use this fine-tuned cross-encoder to label the target domain. Once labeling is complete, we train the bi-encoder (SBERT) over the labeled target domain sentence pairs (Figure 3). 

## **4 Datasets** 

Sentence pair scoring can be differentiated in regression and classification tasks. Regression tasks assign a score to indicate the similarity between the inputs. For classification tasks, we have distinct labels, for example, _paraphrase_ vs. _non-paraphrase_ . 

### **4.1 Single-Domain Datasets** 

In our single-domain (i.e. in-domain) experiments, we use two sentence pair regression tasks: semantic textual similarity and argument similarity. Furthermore, we use two binary sentence pair classification tasks: Duplicate question detection and news paraphrase identification. Examples for all datasets are given in Table 2. 

**SemEval Spanish STS:** Semantic Textual Similarity (STS)<sup>5</sup> is the task of assessing the degree of similarity between two sentences over a scale ranging from [0 _,_ 5] with 0 indicating no semantic overlap and 5 indicating identical content (Agirre et al., 2016). We choose Spanish STS data to test our methods for a different language than English. For our training and development dataset, we use the datasets provided by SemEval STS 2014 (Agirre et al., 2014) and SemEval STS 2015 (Agirre et al., 2015). These consist of annotated sentence pairs from news articles and from Wikipedia. As test set, we use SemEval STS 2017 (Cer et al., 2017), which annotated image caption pairs from SNLI (Bowman et al., 2015). For all our experiments, we normalise the original similarity scores to [0 _,_ 1] by dividing the score by 5. 

> 5https://ixa2.si.ehu.es/stswiki 

4https://github.com/facebookresearch/faiss 

|**Dataset**|**Spanish-STS**|**BWS (cross-topic)**|**BWS (in-topic)**|**Quora-QP**|**MRPC**|
|---|---|---|---|---|---|
|# training-samples|1,400|2125|2471|10,000|4,340|
|# development-samples|220|425|478|3,000|731|
|# testing-samples|250|850|451|3,000|730|
|# total-samples|**1,870**|**3,400**|**3,400**|**16,000**|**5,801**|



Table 1: Summary of all datasets being used for diverse in-domain sentence pair tasks in this paper. 

|**Dataset**|**Sentence 1**|**Sentence 2**|**Score**|
|---|---|---|---|
|BWS|Cloning treats children as objects.|It encourages parents to regard their children as property.|0.89|
|Quora-QP|How does one cook broccoli?|What are the best ways to cook broccoli?|1|
|Spanish-STS|Dos hombres en trajes rojos practicando<br>artes marciales.|Dos hombre en uniformes de artes marciales entrenando.|0.80|
|MRPC|The DVD-CCA then appealed to the<br>state Supreme Court.|DVD CCA appealed that decision to the U.S. Supreme<br>Court.|1|



Table 2: Dataset examples for our in-domain tasks. We report the normalized similarity score [0 _,_ 1] for regression tasks and the binary label _{_ 0 _,_ 1 _}_ for classification tasks. 

**BWS Argument Similarity Dataset (BWS):** Existing similarity datasets have the disadvantage that the sentence pair selection/sampling process is not always comprehensible. To overcome this limitation, we create and publicly release a novel dataset<sup>6</sup> for argument similarity. 

We annotate sentential arguments on controversial topics on a continuous scale. We use the dataset by Stab et al. (2018), which contains pro and con stance arguments for eight controversial topics ( _T_ 1 - _T_ 8) (“cloning”, “abortion”, “minimum wage”, “marijuana legalization”, “nuclear energy”, “death penalty”, “gun control”, “school uniforms”) retrieved from heterogeneous web sources. 

Previous work addressing argument similarity (Misra et al., 2016; Reimers et al., 2019) used discrete scales. However, expressing an inherently continuous property in this way is counter-intuitive and potentially unreliable due to different assumptions made when binning a range of values into a discrete class (Kingsley and Brown, 2010). 

Collecting continuous annotations is complex due to selection bias and due to a lack of consistency for a single annotator (Kendall, 1948). To solve the consistency problem, we apply a comparative approach, which converts the annotation into a preference problem: the annotators stated their preference on pairs of sentential arguments. We utilized the Best-Worst Scaling ( _BWS_ ) method (Kiritchenko and Mohammad, 2016) to reduce the number of required annotations. For each topic 

6Public Data Release (BWS Argument Similarity Corpus): https://tudatalib.ulb.tu-darmstadt.de/handle/tudatalib/2496 

regardless of stance, all arguments were randomly paired and for ensuring a certain proportion of similar arguments within the pairings, a distant supervision filtering strategy was implemented by labeling pairs with scores between 0 and 1 using the system proposed by Misra et al. (2016). Next, all argument pairs were sampled with a desired similarity distribution, by creating argument pair bins across three categories: top 1%, top 2-50% and remaining pairs. As the final step, we randomly drew pairs from the top 1% with 50% probability, and with each 25% from the two other bins. 

The resulting argument pairs were annotated using crowdsourcing via the Amazon Mechanical Turk Platform. For each annotation task, workers were shown four argument pairs and had to select the most and least similar pair amongst them. Each of these tasks was assigned to four different workers. To assess the quality of the resulting annotations, we used split-half reliability measure (Callender and Osburn, 1979). Workers’ votes were split by half and used to independently rank all argument pairs with the BWS method for each half on each task. Finally, the Spearman’s rank correlation between the resulting rankings is calculated as a proxy for consistency. The resulting average correlation across all topics in our dataset is 0.66 (random splits are repeated 25 times and final scores averaged), which, given the small number of votes per half (two), is in an acceptable range and reflects the difficulty of this task (Kiritchenko and Mohammad, 2016). Table 3 lists the mean splithalf reliability estimates for all topics (averaged 

over 25 random splits) in the dataset. 

|**Topic**_T_|**Score**|**Topic**_T_|**Score**|
|---|---|---|---|
|Cloning|0.84|Nuclear energy|0.64|
|Abortion|0.79|Death penalty|0.58|
|Minimum wage|0.50|Gun control|0.59|
|Marijuana legal.|0.57|School uniforms|0.64|
||Whole dat|aset = 0.66||



Table 3: Mean split-half reliability estimate is calculated using Spearman’s rank correlation _ρ_ per topic _T_ and over the whole _BWS Argument Similarity_ dataset. 

We use the resulting _BWS Argument Similarity Dataset_ with different splitting strategies in our paper. In _cross-topic_ tasks, we fix topics ( _T_ 1 - _T_ 5) for training, _T_ 6 for development and ( _T_ 7 and _T_ 8) for test sets. This is a difficult task, as models are evaluated on completely unseen topics. 

Note that the cross-topic experiments on this dataset are quite different from cross-domain tasks (subsection 3.2): the model fine-tunes in-domain on fixed topics ( _T_ 1 - _T_ 5 in our case) and is evaluated on unseen topics, whereas in the domain adaptation experiments we fine-tune on target domain data. For _in-topic_ , we randomly sample fixed and disjoint pairs from each and every topic ( _T_ 1 - _T_ 8) and create our train, development and test splits with approximately equal number of pairs from each topic. 

**Quora Question Pairs (Quora-QP):** Duplicate question classification identifies whether two questions are duplicates. Quora released a dataset<sup>7</sup> containing 404,290 question pairs. We start with the same dataset partitions from Wang et al. (2017)<sup>8</sup> . We remove all overlaps and ensure that a question in one split of the dataset does not appear in any other split to mitigate the transductive classification problem (Ji et al., 2010). As we observe performance differences between cross- and bi-encoders mainly for small datasets, we randomly downsample the training set to 10,000 pairs while preserving the original balance of non-duplicate to duplicate question pairs. 

**Microsoft Research Paraphrase Corpus (MRPC):** Dolan et al. (2004) presented a paraphrase identification dataset consisting of sentence pairs automatically extracted from online news sources. Each pair was manually annotated by 

> 7https://www.quora.com/q/quoradata/First-QuoraDataset-Release-Question-Pairs 

|**Dataset**_k_|**Train / Dev / Test**|**Train**|**Dev / Test**|
|---|---|---|---|
||(Total Pairs)|(Ratio)|(Ratio)|
|**AskUbuntu**|919706 / 101k / 101k|1 : 100|1 : 100|
|**Quora**|254142 / 10k / 10k|3.71 : 100|1 : 1|
|**Sprint**|919100 / 101k / 101k|1 : 100|1 : 100|
|**SuperUser**|919706 / 101k / 101k|1 : 100|1 : 100|



Table 4: Summary of multi-domain datasets originally proposed by Shah et al. (2018) and used for our domain adaptation experiments. Ratio denotes the duplicate pairs (positives) vs. not duplicate pairs (negatives). 

two human judges whether they describe the same news event. We use the originally provided train-test splits<sup>9</sup> . We ensured that all splits have disjoint sentences. 

### **4.2 Multi-Domain Datasets** 

One of the most prominent sentence pair classification tasks with datasets from multiple domains is _duplicate question detection_ . Since our focus is on pairwise sentence scoring, we model this task as a question vs. question (title/headline) binary classification task. 

**AskUbuntu, Quora, Sprint, and SuperUser:** We replicate the setup of Shah et al. (2018) for domain adaptation experiments. The AskUbuntu and SuperUser data comes from Stack Exchange, which is a family of technical community support forums. Sprint FAQ is a crawled dataset from the Sprint technical forum website. We exclude Apple and Android datasets due to unavailability of labeled question pairs. The Quora dataset (originally derived from the Quora website) is artificially balanced by removing negative question pairs. The statistics for the datasets can be found in Table 4. Since negative question pairs are not explicitly labeled, Shah et al. (2018) add 100 randomly sampled (presumably) negative question pairs per duplicate question for all datasets except Quora, which has explicit negatives. 

## **5 Experimental Setup** 

We conduct our experiments using PyTorch Huggingface’s transformers (Wolf et al., 2019) and the sentence-transformers framework<sup>10</sup> (Reimers and Gurevych, 2019). The latter showed that BERT outperforms other transformer-like networks when used as bi-encoder. For English datasets, we use _bert-base-uncased_ and for the Spanish dataset we 

> 9https://github.com/wasiahmad/paraphrase_identification 

> 10https://github.com/UKPLab/sentence-transformers 

8https://drive.google.com/file/d/0B0PlTAo– BnaQWlsZl9FZ3l1c28 

|Task|||Regression (_ρ ×_100|)|Classific|iation (_F_1)|
|---|---|---|---|---|---|---|
|Model / Dataset|(Seed Opt.)|**Spanish-STS**|**BWS (cross-topic)**|**BWS (in-topic)**|**Quora-QP**|**MRPC**|
|Baseline|-|30.27|5.53|6.98|66.67|80.80|
|USE (Yang et al.,2019)|-|86.86|53.43|57.23|74.16|81.51|
|BERT||77.50_±_1.49|65.06_±_1.06|65.91_±_1.20|80.40_±_1.05|88.95_±_0.67|
|SBERT||68.36_±_5.28|58.04_±_1.46|61.20_±_1.66|73.44_±_0.65|84.44_±_0.68|
|BERT (_Upper-bound_)||77.74_±_1.24|65.78_±_0.78|66.54_±_0.94|81.23_±_0.93|89.00_±_0.56|
|SBERT (_Lower-bound_)||72.07_±_2.05|60.54_±_0.99|63.77_±_2.29|74.66_±_0.31|84.39_±_0.51|
|SBERT-NLPAug||74.11_±_2.58|58.15_±_1.66|61.15_±_0.86|73.08_±_0.42|84.47_±_0.79|
|AugSBERT-R.S.||62.05_±_2.53|59.95_±_0.70|64.54_±_1.90|73.42_±_0.74|82.28_±_0.38|
|AugSBERT-KDE||74.67_±_1.01|**61.49**_±_**0.71**|**69.76**_±_**0.50**|**79.31**_±_**0.46**|84.33_±_0.27|
|AugSBERT-BM25||75.08_±_1.94|61.48_±_0.73|68.63_±_0.79|79.01_±_0.45|**85.46**_±_**0.52**|
|AugSBERT-S.S.||74.99_±_2.30|61.05_±_1.02|68.06_±_0.93|77.20_±_0.41|82.42_±_0.32|
|AugSBERT-BM25+S.S.||**76.24**_±_**1.42**|59.41_±_0.98|63.30_±_1.34|72.45_±_0.77|82.68_±_0.33|



Table 5: Summary of all the datasets being used for the in-domain tasks in this paper. STS and BWS are regression tasks, where we report Spearman’s rank correlation _ρ ×_ 100. Quora-QP and MRPC are classification tasks, where we report _F_ 1 score of the positive class. Scores with the best AugSBERT strategy are highlighted. Corresponding development set performances can be found in Appendix G, Table 12. 

use _bert-base-multilingual-cased_ . Every AugSBERT model exhibits computational speeds identical to the SBERT model (Reimers and Gurevych, 2019). 

**Cross-encoders** We fine-tune the BERTuncased model by optimizing a variety of hyperparameters: hidden-layer sizes, learning-rates and batch-sizes. We add a linear layer with sigmoid activation on top of the _[CLS]_ token to output scores 0 to 1. We achieve optimal results with the combination: learning rate of 1 _×_ 10<sup>_−_5</sup> , hidden-layer sizes in _{_ 200 _,_ 400 _}_ and a batch-size of 16. Refer to Table 7 in Appendix C. 

**Bi-encoders** We fine-tune SBERT with a batch-size of 16, a fixed learning rate of 2 _×_ 10<sup>_−_5</sup> , and AdamW optimizer. Table 8 in Appendix C lists hyper-parameters we initially evaluated. **BM25 and Semantic Search** We evaluate for various top _k_ in _{_ 3 _, ...,_ 18 _}_ . We conclude the impact of _k_ is not big and overall accomplish best results with _k_ = 3 or _k_ = 5 for our experiments. More details in Appendix E. 

**Evaluation** If not otherwise stated, we repeat our in-domain experiments with 10 different random seeds and report mean scores along with standard deviation. For in-domain regression tasks (STS and BWS), we report the Spearman’s rank correlation ( _ρ ×_ 100) between predicted and gold similarity scores and for in-domain classification tasks (Quora-QP, MRPC), we determine the optimal threshold from the development set and use it for the test set. We report the _F_ 1 score of the positive label. For all domain adaptation tasks, we weakly-label the target domain training dataset and 

measure AUC(0.05) as the metric since it is more robust against false negatives (Shah et al., 2018). AUC(0.05) is the area under the curve of the true positive rate as function of the false positive rate ( _fpr_ ), from _fpr_ = 0 to _fpr_ = 0.05. 

**Baselines** For the in-domain regression tasks, we use Jaccard similarity to measure the word overlap of the two input sentences. For the in-domain classification tasks, we use a majority label baseline. Further, we compare our results against Universal Sentence Encoder (USE) (Yang et al., 2019), which is a popular state-of-the-art sentence embedding model trained on a wide rang of training data. We utilise the multilingual model<sup>11</sup> . Fine-tuning code for USE is not available, hence, we utilise USE as a comparison to a large scale, pre-trained sentence embedding method. Further, we compare our data augmentation strategy AugSBERT against a straightforward data augmentation strategy provided by NLPAug, which implements 15 methods for text data augmentation.<sup>12</sup> We include synonym replacement replacing words in sentences with synonyms utilizing a BERT language model. We empirically found synonym-replacement to work best from the rest of the methods provided in NLPAug. 

## **6 Results and Discussion** 

### **6.1 In-Domain Experiments for AugSBERT** 

Table 5 summarizes all results for all in-domain datasets. The plain bi-encoder (SBERT w/o Seed 

> 11https://tfhub.dev/google/universal-sentence-encoder- 

> multilingual-large/3 

> 12https://github.com/makcedward/nlpaug 

|||In-Domain||Cross-Do|main||
|---|---|---|---|---|---|---|
|**Source**<br>(Train)|**Target**<br>(Evaluate)|**SBERT**<br>(_Upper-bound_)|**AugSBERT**|**SBERT**<br>(_Lower-bound_)|**Bi-LSTM**<br>(Direct)|**Bi-LSTM**<br>(Adversarial)|
||Quora|0.504|**0.496**|**0.496**|0.059|0.066|
|AskUbuntu|Sprint|0.869|0.852|0.747|**0.93**|0.923|
||SuperUser|0.802|0.779|0.738|**0.806**|0.798|
||AskUbuntu|0.715|**0.602**|0.501|0.351|0.328|
|Quora|Sprint|0.869|**0.875**|0.505|**0.875**|0.867|
||SuperUser|0.802|**0.645**|0.504|0.523|0.485|
||AskUbuntu|0.715|**0.709**|0.637|0.629|0.627|
|SuperUser|Quora|0.504|**0.495**|0.495|0.058|0.067|
||Sprint|0.869|0.876|0.785|0.936|**0.937**|
||AskUbuntu|0.715|**0.663**|0.613|0.519|0.543|
|Sprint|Quora|0.504|0.495|**0.496**|0.048|0.063|
||SuperUser|0.802|**0.769**|0.660|0.658|0.636|



Table 6: AUC(0.05) scores for domain adaptation experiments. All except SBERT (in-domain) are evaluated in cross-domain setup with the best transfer strategy highlighted. We adapt (Shah et al., 2018) Bi-LSTM models. Corresponding development set performances can be found in Appendix G, Table 13. 

Opt.) consistently underperforms (4.5 - 9.1 points) the cross-encoder across all in-domain tasks. Optimizing the seed helps SBERT more than BERT, however, the performance gap remains open (2.8 - 8.2 points). Training with multiple random seeds and selecting the best performing model on the development set can significantly improve the performance. For the smallest dataset (STS), we observe large performance differences between different random seeds. The best and worst seed for SBERT have a performance difference of more than 21 points. For larger datasets, the dependence on the random seed decreases. We observe bad training runs can often be identified and stopped early using the early stopping algorithm (Dodge et al., 2020). Detailed results with seed optimization can be found in Appendix D. 

Our proposed AugSBERT approach improves the performance for all tasks by 1 up to 6 points, significantly outperforming the existing bi-encoder SBERT and reducing the performance difference to the cross-encoder BERT. It outperforms the synonym replacement data augmentation technique ( _NLPAug_ ) for all tasks. Simple word replacement strategies as shown are not helpful for data augmentation in sentence-pair tasks, even leading to worse performances compared to models without augmentation for BWS and Quora-QP. Compared to the off the shelf USE model, we see a significant improvement with AugSBERT for all tasks except Spanish-STS. This is presumably due to the fact that USE was trained on the SNLI corpus (Bowman et al., 2015), which was used as basis for the 

Spanish STS test set, i.e., USE has seen the test sentence pairs during training. 

For the novel BWS argument similarity dataset, we observe AugSBERT only gives a minor improvement for cross-topic split. We assume this is due to cross-topic setting being a challenging task, mapping sentences of an unseen topic to a vector space such that similar arguments are close. However, on known topics (in-topic), AugSBERT shows its full capabilities and even outperforms the cross-encoder. We think this is due a better generalization of SBERT bi-enconder compared to the BERT cross-encoder. Sentences from known topics (in-topic) are mapped well within a vector space by a bi-encoder. 



<!-- Start of picture text -->
6 Gold Standard<br>5 Random Sampling<br>Kernel Density Estimation<br>4 BM25<br>Semantic Search<br>3<br>2<br>1<br>0<br>0.0 0.2 0.4 0.6 0.8 1.0<br><!-- End of picture text -->

Figure 4: Comparison of the density distributions of gold standard with silver standard for various sampling techniques on Spanish-STS (in-domain) dataset. 

**Pairwise Sampling** We observe that the sampling strategy is critical to achieve an improvement using AugSBERT. Random sampling (R.S.) decreases performance compared to training SBERT without any additional silver data in most cases. 

BM25 sampling and KDE produces the best AugSBERT results, followed by Semantic Search (S.S.). Figure 4, which shows the score distribution for the gold and silver dataset for Spanish-STS, visualizes the reason for this. With random sampling, we observe an extremely high number of low similarity pairs. This is expected, as randomly sampling two sentences yields in nearly all cases a dissimilar pair. In contrast, _BM25_ generates a silver dataset with similar score distribution to the gold training set. It is still skewed towards low similarity pairs, but has the highest percentage of high similarity pairs. _BM25+S.S._ , apart on Spanish-STS, overall performs worse in this combination than the individual methods. It even underperforms random sampling on the BWS and Quora-QP datasets. We believe this is due to the aggregation of a high number of dissimilar pairs from the sampling strategies combined. _KDE_ shows the highest performance in three tasks, but only marginally outperforms BM25 in two of these. Given that BM25 is the most computationally efficient sampling strategy and also creates smaller silver datasets (numbers are given in Appendix F, Table 11), it is likely the best choice for practical applications. 

### **6.2 Domain Adaptation with AugSBERT** 

We evaluate the suitability of AugSBERT for the task of domain adaptation. We use duplicate question detection data from different (specialized) online communities. Results are shown in Table 6. We can see in almost all combinations that AugSBERT outperforms SBERT trained on out-ofdomain data (cross-domain). On the Sprint dataset (target), the improvement can be as large as 37 points. In few cases, AugSBERT even outperforms SBERT trained on gold in-domain target data. 

We observe that AugSBERT benefits a lot when the source domain is rather generic (e.g. Quora) and the target domain is rather specific (e.g. Sprint). We assume this is due to Quora forum covering many different topics including both technical and non-technical questions, transferred well by a crossencoder to label the specific target domain (thus benefiting AugSBERT). Vice-versa, when we go from a specific domain (Sprint) to a generic target domain (Quora), only a slight performance increase is noted. 

For comparison, Table 6 also shows the state-ofthe-art results from Shah et al. (2018), who applied direct and adversarial domain adaptation with a Bi- 

LSTM bi-encoder. With the exception of the Sprint dataset (target), we outperform that system with substantial improvement for many combinations. 

## **7 Conclusion** 

We presented a simple, yet effective data augmentation approach called AugSBERT to improve biencoders for pairwise sentence scoring tasks. The idea is based on using a more powerful crossencoder to soft-label new sentence pairs and to include these into the training set. 

We saw a performance improvement of up to 6 points for in-domain experiments. However, selecting the right sentence pairs for soft-labeling is crucial and the naive approach of randomly selecting pairs fails to achieve a performance gain. We compared several sampling strategies and found that BM25 sampling provides the best trade-off between performance gain and computational complexity. 

The presented AugSBERT approach can also be used for domain adaptation, by soft-labeling data on the target domain. In that case, we observe an improvement of up to 37 points compared to an SBERT model purely trained on the source domain. 

## **Acknowledgements** 

This work has been supported by the German Federal Ministry of Education and Research (BMBF) under the promotional reference 03VP02540 (ArgumenText), by the German Research Foundation through the German-Israeli Project Cooperation (DIP, grant DA 1600/1-1 and grant GU 798/17-1) and has been funded by the German Federal Ministry of Education and Research and the Hessian Ministry of Higher Education, Research, Science and the Arts within their joint support of the National Research Center for Applied Cybersecurity ATHENE. We would like to thank Andreas Rücklé, Jan-Christoph Klie, Mohsen Mesgar, Kevin Stowe and the anonymous reviewers for their feedback. 

## **References** 

- Eneko Agirre, Carmen Banea, Claire Cardie, Daniel Cer, Mona Diab, Aitor Gonzalez-Agirre, Weiwei Guo, Inigo Lopez-Gazpio, Montse Maritxalar, Rada Mihalcea, et al. 2015. Semeval-2015 task 2: Semantic textual similarity, english, spanish and pilot on interpretability. In _Proceedings of the 9th international workshop on semantic evaluation (SemEval 2015)_ , pages 252–263. 

- Eneko Agirre, Carmen Banea, Claire Cardie, Daniel Cer, Mona Diab, Aitor Gonzalez-Agirre, Weiwei Guo, Rada Mihalcea, German Rigau, and Janyce Wiebe. 2014. SemEval-2014 task 10: Multilingual semantic textual similarity. In _Proceedings of the 8th International Workshop on Semantic Evaluation (SemEval 2014)_ , pages 81–91, Dublin, Ireland. Association for Computational Linguistics. 

- Eneko Agirre, Carmen Banea, Daniel Cer, Mona Diab, Aitor Gonzalez Agirre, Rada Mihalcea, German Rigau Claramunt, and Janyce Wiebe. 2016. Semeval-2016 task 1: Semantic textual similarity, monolingual and cross-lingual evaluation. In _SemEval-2016. 10th International Workshop on Semantic Evaluation; 2016 Jun 16-17; San Diego, CA. Stroudsburg (PA): ACL; 2016. p. 497-511._ ACL (Association for Computational Linguistics). 

- Giambattista Amati. 2009. _BM25_ , volume 1, pages 257–260. Springer US, Boston, MA. 

- Ateret Anaby-Tavor, Boaz Carmeli, Esther Goldbraich, Amir Kantor, George Kour, Segev Shlomov, Naama Tepper, and Naama Zwerdling. 2019. Not Enough Data? Deep Learning to the Rescue! _arXiv preprint arXiv:1911.03118_ . 

- Avrim Blum and Tom Mitchell. 1998. Combining labeled and unlabeled data with co-training. In _Proceedings of the Eleventh Annual Conference on Computational Learning Theory_ , COLT’ 98, page 92–100, New York, NY, USA. Association for Computing Machinery. 

- Samuel R. Bowman, Gabor Angeli, Christopher Potts, and Christopher D. Manning. 2015. A large annotated corpus for learning natural language inference. In _Proceedings of the 2015 Conference on Empirical Methods in Natural Language Processing (EMNLP)_ . Association for Computational Linguistics. 

- John C. Callender and H. G. Osburn. 1979. An empirical comparison of coefficient alpha, guttman’s lambda - 2, and msplit maximized split-half reliability estimates. _Journal of Educational Measurement_ , 16(2):89–99. 

- Daniel Cer, Mona Diab, Eneko Agirre, Iñigo LopezGazpio, and Lucia Specia. 2017. SemEval-2017 task 1: Semantic textual similarity multilingual and crosslingual focused evaluation. In _Proceedings of the 11th International Workshop on Semantic Evaluation (SemEval-2017)_ , pages 1–14, Vancouver, Canada. Association for Computational Linguistics. 

- Daniel Cer, Yinfei Yang, Sheng-yi Kong, Nan Hua, Nicole Limtiaco, Rhomni St. John, Noah Constant, Mario Guajardo-Cespedes, Steve Yuan, Chris Tar, Brian Strope, and Ray Kurzweil. 2018. Universal sentence encoder for English. In _Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing: System Demonstrations_ , pages 169–174, Brussels, Belgium. Association for Computational Linguistics. 

- Jiecao Chen, Liu Yang, Karthik Raman, Michael Bendersky, Jung-Jung Yeh, Yun Zhou, Marc Najork, Danyang Cai, and Ehsan Emadzadeh. 2020. DiPair: Fast and accurate distillation for trillion-scale text matching and pair modeling. In _Findings of the Association for Computational Linguistics: EMNLP 2020_ , pages 2925–2937, Online. Association for Computational Linguistics. 

- Alexis Conneau, Douwe Kiela, Holger Schwenk, Loïc Barrault, and Antoine Bordes. 2017. Supervised learning of universal sentence representations from natural language inference data. In _Proceedings of the 2017 Conference on Empirical Methods in Natural Language Processing_ , pages 670–680, Copenhagen, Denmark. Association for Computational Linguistics. 

- Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2018. BERT: Pre-training of deep bidirectional transformers for language understanding. _arXiv preprint arXiv:1810.04805_ . 

- Jesse Dodge, Gabriel Ilharco, Roy Schwartz, Ali Farhadi, Hannaneh Hajishirzi, and Noah Smith. 2020. Fine-tuning pretrained language models: Weight initializations, data orders, and early stopping. _arXiv preprint arXiv:2002.06305_ . 

- Bill Dolan, Chris Quirk, and Chris Brockett. 2004. Unsupervised construction of large paraphrase corpora: Exploiting massively parallel news sources. In _COLING 2004: Proceedings of the 20th International Conference on Computational Linguistics_ , pages 350–356, Geneva, Switzerland. COLING. 

- Dumitru Erhan, Yoshua Bengio, Aaron Courville, Pierre-Antoine Manzagol, Pascal Vincent, and Samy Bengio. 2010. Why Does Unsupervised Pre-training Help Deep Learning? _Journal of Machine Learning Research_ , 11:625–660. 

- Samuel Humeau, Kurt Shuster, Marie-Anne Lachaux, and Jason Weston. 2020. Poly-encoders: Architectures and pre-training strategies for fast and accurate multi-sentence scoring. In _International Conference on Learning Representations_ . 

- Ming Ji, Yizhou Sun, Marina Danilevsky, Jiawei Han, and Jing Gao. 2010. Graph regularized transductive classification on heterogeneous information networks. In _Machine Learning and Knowledge Discovery in Databases_ , pages 570–586, Berlin, Heidelberg. Springer Berlin Heidelberg. 

- Maurice Kendall. 1948. _Rank Correlation Methods_ . Griffin, Oxford, UK. 

- David C. Kingsley and Thomas C. Brown. 2010. Preference Uncertainty, Preference Learning, and Paired Comparison Experiments. _Land Economics_ , 86(3). 

- Svetlana Kiritchenko and Saif M. Mohammad. 2016. Capturing reliable fine-grained sentiment associations by crowdsourcing and best–worst scaling. In _Proceedings of the 2016 Conference of the North_ 

_American Chapter of the Association for Computational Linguistics: Human Language Technologies_ , pages 811–817, San Diego, California. Association for Computational Linguistics. 

- Ryan Kiros, Yukun Zhu, Ruslan Salakhutdinov, Richard S. Zemel, Antonio Torralba, Raquel Urtasun, and Sanja Fidler. 2015. Skip-thought vectors. In _Proceedings of the 28th International Conference on Neural Information Processing Systems - Volume 2_ , NIPS’15, page 3294–3302, Cambridge, MA, USA. MIT Press. 

- S. Kullback and R. A. Leibler. 1951. On information and sufficiency. _Ann. Math. Statist._ , 22(1):79–86. 

- Ashutosh Kumar, Satwik Bhattamishra, Manik Bhandari, and Partha Talukdar. 2019. Submodular Optimization-based Diverse Paraphrasing and its Effectiveness in Data Augmentation. In _Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers)_ , pages 3609–3619, Minneapolis, Minnesota. Association for Computational Linguistics. 

- Yann LeCun, Léon Bottou, Genevieve B. Orr, and Klaus-Robert Müller. 1998. Efficient BackProp. In _Neural Networks: Tricks of the Trade, This Book is an Outgrowth of a 1996 NIPS Workshop_ , pages 9– 50, London, UK, UK. Springer-Verlag. 

- Amita Misra, Brian Ecker, and Marilyn A. Walker. 2016. Measuring the similarity of sentential arguments in dialogue. In _Proceedings of the SIGDIAL 2016 Conference, The 17th Annual Meeting of the Special Interest Group on Discourse and Dialogue, 13-15 September 2016, Los Angeles, CA, USA_ , pages 276–287. 

- Nicole Peinelt, Maria Liakata, and Dong Nguyen. 2019. Aiming beyond the obvious: Identifying non-obvious cases in semantic similarity datasets. In _Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics_ , pages 2792–2798, Florence, Italy. Association for Computational Linguistics. 

- Nils Reimers and Iryna Gurevych. 2017. Reporting Score Distributions Makes a Difference: Performance Study of LSTM-networks for Sequence Tagging. In _Proceedings of the 2017 Conference on Empirical Methods in Natural Language Processing_ , pages 338–348, Copenhagen, Denmark. Association for Computational Linguistics. 

- Nils Reimers and Iryna Gurevych. 2019. SentenceBERT: Sentence Embeddings using Siamese BERTNetworks. In _Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing_ . Association for Computational Linguistics. 

- Nils Reimers, Benjamin Schiller, Tilman Beck, Johannes Daxenberger, Christian Stab, and Iryna 

   - Gurevych. 2019. Classification and Clustering of Arguments with Contextualized Word Embeddings. In _Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)_ , pages 567–578, Florence, Italy. 

- Darsh Shah, Tao Lei, Alessandro Moschitti, Salvatore Romeo, and Preslav Nakov. 2018. Adversarial domain adaptation for duplicate question detection. In _Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing_ , pages 1056–1063, Brussels, Belgium. Association for Computational Linguistics. 

- Christian Stab, Tristan Miller, Benjamin Schiller, Pranav Rai, and Iryna Gurevych. 2018. Cross-topic argument mining from heterogeneous sources. In _Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing_ , volume Long Papers, pages 3664–3674. 

- Fabio Henrique Kiyoiti dos Santos Tanaka and Claus Aranha. 2019. Data augmentation using GANs. _arXiv preprint arXiv:1904.09135_ . 

- Antonio Uva, Daniele Bonadiman, and Alessandro Moschitti. 2018. Injecting relational structural representation in neural networks for question similarity. In _Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 2: Short Papers)_ , pages 285–291, Melbourne, Australia. Association for Computational Linguistics. 

- Zhiguo Wang, Wael Hamza, and Radu Florian. 2017. Bilateral multi-perspective matching for natural language sentences. In _Proceedings of the Twenty-Sixth International Joint Conference on Artificial Intelligence, IJCAI-17_ , pages 4144–4150. 

- Jason Wei and Kai Zou. 2019. EDA: Easy Data Augmentation Techniques for Boosting Performance on Text Classification Tasks. In _Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP)_ , pages 6382–6388, Hong Kong, China. Association for Computational Linguistics. 

- Thomas Wolf, Lysandre Debut, Victor Sanh, Julien Chaumond, Clement Delangue, Anthony Moi, Pierric Cistac, Tim Rault, Rémi Louf, Morgan Funtowicz, and Jamie Brew. 2019. Huggingface’s transformers: State-of-the-art natural language processing. 

- Xing Wu, Shangwen Lv, Liangjun Zang, Jizhong Han, and Songlin Hu. 2019. Conditional bert contextual augmentation. In _Computational Science – ICCS 2019_ , pages 84–95, Cham. Springer International Publishing. 

- Qizhe Xie, Zihang Dai, Eduard Hovy, Minh-Thang Luong, and Quoc V. Le. 2020. Unsupervised data augmentation for consistency training. 

- Yinfei Yang, Daniel Cer, Amin Ahmad, Mandy Guo, Jax Law, Noah Constant, Gustavo Hernandez Abrego, Steve Yuan, Chris Tar, Yun-Hsuan Sung, et al. 2019. Multilingual universal sentence encoder for semantic retrieval. _arXiv preprint arXiv:1907.04307_ . 

- Adams Wei Yu, David Dohan, Minh-Thang Luong, Rui Zhao, Kai Chen, Mohammad Norouzi, and Quoc V. Le. 2018. QANet: Combining Local Convolution with Global Self-Attention for Reading Comprehension. In _International Conference on Learning Representations_ . 

## **A Appendices** 

In this appendix, we mention the following sections in detail: MTurk guidelines and density distribution analysis for the BWS argument similarity dataset (B), hyperparameter-tuning (C) and seedoptimization (D); provide analysis of the top- _k_ parameter (E) and computational efficiency (F) for our in-domain sampling strategies; report development set performances for all our tasks (G). 

## **B BWS Argument Similarity Dataset** 

### **B.1 Amazon Mechanical Turk Guidelines** 

The annotations required for the BWS Argument Similarity Corpus were acquired via crowdsourcing on the Amazon Mechanical Turk platform. Workers participating in the study had to be located in the US, with more than 100 HITs approved and an overall acceptance rate of 90% or higher. We paid them at the US federal minimum wage of $7.25/hour. Workers also had to qualify for the study by passing a qualification test consisting of four test questions with argument pairs. Figure 7 exemplifies the instructions given to workers. 



<!-- Start of picture text -->
Spanish-STS<br>2.5 BWS<br>2.0<br>1.5<br>1.0<br>0.5<br>0.0<br>0.0 0.2 0.4 0.6 0.8 1.0<br>Similarity Scores<br>Kernel Density Estimation<br><!-- End of picture text -->

Figure 5: Comparison of density distribution of BWS Argument Similarity dataset with Spanish-STS dataset. 

for both cross-encoders (BERT) and bi-encoders (SBERT). We choose the optimal combination based on the development dataset performance keeping random seed value fixed.<sup>13</sup> 

**Cross-Encoder (BERT):** For all fine-tuning experiments, we optimize a variety of hyperparameters: hidden-layer sizes, learning-rates and batchsizes. We first evaluate over a wide range of parameters and later conduct a deeper fine search of these optimal parameters. Experimental setup can be found in Table 7. 

|BERT model|bert-base (uncased/multi.-cased)|
|---|---|
|hidden layer sizes|{100, 200, 400, 800, 1600, 3200}|
|Learning rates|{1e-4, 1e-5, 1e-6}|
|Batch sizes|{8, 16}|



Table 7: Experimental setup for hyperparameter tuning of cross-encoder (BERT). 

### **B.2 Density Distribution Analysis** 

Figure 5 compares the density distributions of BWS with Spanish-STS. For the Spanish-STS dataset, the pre-sampling process results in a high amount of pairs towards either ends of the similarity scale— leading to selection bias. The pre-sampling of the creation process of the BWS dataset, in turn, is less biased. There is a much lower number of pairs towards either end of the scale, which is in accordance with data from the wild, i.e. randomly paired arguments. 

## **C Hyperparameter Tuning** 

We implement _coarse to fine_ random search to find the optimal combination of hyperparameters 

**Bi-Encoder (SBERT):** For all fine-tuning experiments, we utilize _bert-base_ models, and implement coarse to fine random search with various learning-rates and batch-sizes. Since changing the learning rate scheduler did not contribute to significant improvement, we kept it constant for all our experiments. Experimental setup can be found in Table 8. 

## **D Seed Optimization** 

For our in-domain tasks, we apply seed optimization i.e. we train our models with 5 random seeds 

13Random seed value = 42 during hyperparameter tuning experiments. 

|BERT model|bert-base (uncased/ multi.-cased)|
|---|---|
|Learning rates|{2e-5, 1e-6, 1e-7}|
|Learning rate scheduler|constant|
|Batch sizes|{8, 16}|



Table 8: Experimental setup for hyperparameter tuning of bi-encoder (SBERT). 

and select the model that performs best on the development set, and repeat this complete setup 10 times. Testing various seeds can be computationally expensive. In order to reduce the computational overhead, we evaluate whether bad runs can be identified and stopped early. At x% of the overall training steps we evaluate the model on the development set and compare the rank with the final ranking of the models on the development set. The results are depicted in Figure 6. We observe a Spearman’s rank correlation of over 0.8 at about 20% of the training steps. We conclude, that bad training runs can often be identified and stopped early. 



<!-- Start of picture text -->
1.0<br>0.8<br>0.6<br>Spanish-STS<br>BWS - Cross<br>0.4<br>BWS - In<br>0.2 Quora-QP<br>MRPC<br>5 10 15 20 25 30<br>% Train Steps<br>Spearman Correlation<br><!-- End of picture text -->

BM25 and Table 10 for semantic search sampling strategies respectively. 

## **F Computational Efficiency vs. Size of Silver Datasets** 

The augmented SBERT strategy requires to weakly label a large set of sentence pairs with the crossencoder. The larger the set of silver pairs, the bigger is the overhead for labeling with the cross-encoder and subsequent training the bi-encoder. Hence, for reasons of efficiency, smaller silver dataset sizes are preferable. Table 11 summarizes the performance of each sampling technique versus the size of sampled silver pairs. 

Different sampling strategies create vastly different amounts of sentence pairs. Randomly sampling (R.S.) a large number of sentence pairs is not efficient and often leads to worse performances. KDE with large silver datasets produce optimal scores, but is less computationally efficient. Semantic Search (S.S.) requires the bi-encoder to be additionally trained, which causes computational overhead. Finally, BM25 overall on an average performs best for all tasks given computational efficiency, by sampling out the smallest silver dataset sizes for all tasks in Table 11. 

## **G Development Set Performances** 

The development set performances for all sentence pair in-domain and domain adaptation tasks can be referred in Table 12 and Table 13 respectively. 

Figure 6: Spearman’s rank correlation for SBERT biencoder between development scores at x% of the training steps with final development score for in-domain datasets. 

## **E Impact of Top K in Sampling Strategy** 

In sampling strategies, such as BM25 and semantic search, we are required to pick the top _k_ values returned by the retrieval engine. Typically for small _k_ values, positive-pairs are dominant and with increase in _k_ , negative-pairs start becoming dominant. 

We chose a top _k_ value within {3,5,7,9,12,18} and evaluated the final scores retrieved from our experiments, to measure an impact of _k_ . Overall, we find the impact of _k_ to be rather small and _k_ = 3 or _k_ = 5 producing optimal scores for most of the experiments. Top- _k_ mean test scores for our in-domain datasets are reported in Table 9 for 

|Dataset/Top_k_|Measure|Top 3|Top 5|Top 7|Top 9|Top 12|Top 18|
|---|---|---|---|---|---|---|---|
|Spanish-STS|_ρ ×_100|73.67|**75.08**|74.83|74.71|73.89|72.82|
|BWS (cross)|_ρ ×_100|60.02|60.23|**61.48**|60.65|60.89|61.47|
|BWS (in)|_ρ ×_100|66.26|**68.63**|67.49|67.38|67.74|68.08|
|Quora-QP|_F_1|**79.01**|78.68|78.49|78.40|78.46|77.75|
|MRPC|_F_1|**85.46**|85.17|85.03|84.15|84.24|84.27|



Table 9: Summary of In-domain BM25 Sampling Strategy: Top _k_ mean test scores. We report Spearman’s rank correlation _ρ ×_ 100 for regression tasks and _F_ 1 score for classification tasks. 

|Dataset/Top_k_|Measure|Top 3|Top 5|Top 7|Top 9|Top 12|Top 18|
|---|---|---|---|---|---|---|---|
|Spanish-STS|_ρ ×_100|73.84|74.22|**74.99**|74.31|74.22|73.61|
|BWS (cross)|_ρ ×_100|60.57|60.51|60.76|**61.04**|60.74|60.87|
|BWS (in)|_ρ ×_100|65.39|**68.06**|67.01|66.78|66.95|65.93|
|Quora-QP|_F_1|**77.20**|76.65|76.41|76.68|76.33|76.32|
|MRPC|_F_1|**82.42**|82.18|82.20|81.86|81.81|81.91|



Table 10: Summary of In-domain Semantic Search Sampling Strategy: Top _k_ mean test scores. We report Spearman’s rank correlation _ρ ×_ 100 for regression tasks and _F_ 1 score for classification tasks. 

|Sampling Tech.|**None**|**BM2**|**5**|**Sem. S**|**earch**|**BM25**|**+ S.S.**|**KD**|**E**|**Random**|**Samp.**|
|---|---|---|---|---|---|---|---|---|---|---|---|
|Dataset|Score|(#Silver)|Score|(#Silver)|(Score)|#Silver|(Score)|(#Silver)|(Score)|(#Silver)|(Score)|
|Spanish-STS|72.07|**3,964**|75.08|12,715|74.99|16,678|**76.24**|230,364|74.67|911,072|62.05|
|BWS (cross-topic)|60.54|**11,694**|61.48|18,824|61.05|28,771|59.41|559,630|**61.49**|72,3540|59.95|
|BWS (in-topic)|63.77|**9,236**|68.63|11,816|68.06|19,830|63.30|394,252|**69.76**|565,820|64.54|
|Quora-QP|74.66|**28,014**|79.01|47,055|77.20|75,067|72.45|50,147|**79.31**|1,000,000|73.42|
|MRPC|84.39|**10,637**|**85.46**|18,292|82.39|25,867|82.68|32,353|84.33|1,000,000|82.28|



Table 11: Summary of ( _#silver dataset samples_ , _mean score_ ) for each sampling technique across all in-domain datasets. For STS and BWS datasets, we report the Spearman’s rank correlation _ρ ×_ 100 and the _F_ 1 score for Quora-QP and MRPC datasets. None represents plain bi-encoder i.e. SBERT. Scores with best sampling strategy and smallest silver dataset size across each dataset are highlighted. 

|Task|||Regression (_ρ ×_100|)|Classific|iation (_F_1)|
|---|---|---|---|---|---|---|
|Model / Dataset|(Seed-Opt.)|**Spanish-STS**|**BWS (cross-topic)**|**BWS (in-topic)**|**Quora-QP**|**MRPC**|
|Baseline|-|16.98|6.31|5.06|66.67|80.75|
|BERT||89.10_±_0.69|60.97_±_1.35|64.89_±_1.41|81.87_±_1.07|89.71_±_0.54|
|SBERT||82.15_±_0.95|54.77_±_0.68|62.66_±_1.06|76.69_±_0.34|87.30_±_0.45|
|BERT (_Upper-bound_)||88.86_±_0.74|62.17_±_0.83|66.23_±_0.96|81.64_±_0.99|89.75_±_0.46|
|SBERT (_Lower-bound_)||82.30_±_1.11|54.90_±_0.88|62.75_±_1.16|76.73_±_0.39|87.37_±_0.52|
|SBERT-NLPAug||84.63_±_0.77|58.66_±_0.49|66.16_±_0.41|79.72_±_0.41|87.24_±_0.52|
|AugSBERT-R.S.||75.90_±_1.89|57.36_±_0.80|67.83_±_0.43|73.42_±_0.74|84.12_±_0.64|
|AugSBERT-KDE||85.69_±_0.54|57.71_±_0.85|66.14_±_0.72|**80.00**_±_**0.31**|87.04_±_0.29|
|AugSBERT-BM25||85.10_±_1.11|**57.95**_±_**0.98**|65.37_±_1.18|77.73_±_0.47|**88.04**_±_**0.51**|
|AugSBERT-S.S.||85.28_±_0.85|56.84_±_1.22|66.21_±_0.92|79.29_±_0.31|83.52_±_0.27|
|AugSBERT-BM25+S.S.||**85.98**_±_**0.75**|57.83_±_0.69|**68.45**_±_**0.57**|79.75_±_0.24|85.26_±_0.56|



Table 12: Summary of development set scores for the in-domain tasks in this paper. STS and BWS are regression tasks, where we report Spearman’s rank correlation _ρ ×_ 100. Quora-QP and MRPC are classification tasks, where we report _F_ 1 score of the positive class. For Baselines, we use a simple Jaccard similarity for regression tasks and a majority label baseline for classification tasks. Scores with the best augmented SBERT strategy are highlighted. 

|||In-Domain||Cross-Do|main||
|---|---|---|---|---|---|---|
|**Source**<br>(Train)|**Target**<br>(Evaluate)|**SBERT**<br>(_Upper-bound_)|**AugSBERT**|**SBERT**<br>(_Lower-bound_)|**Bi-LSTM**<br>(Direct)|**Bi-LSTM**<br>(Adversarial)|
||Quora|0.675|**0.638**|0.496|0.062|0.071|
|AskUbuntu|Sprint|0.989|0.773|0.670|**0.921**|0.917|
||SuperUser|0.908|**0.801**|0.586|0.797|0.782|
||AskUbuntu|0.844|**0.512**|0.511|0.328|0.309|
|Quora|Sprint|0.989|0.675|0.524|0.639|**0.848**|
||SuperUser|0.908|0.509|0.512|**0.529**|0.473|
||AskUbuntu|0.844|0.612|0.564|0.607|**0.620**|
|SuperUser|Quora|0.675|**0.672**|0.496|0.066|0.077|
||Sprint|0.989|**0.848**|0.650|0.936|0.933|
||AskUbuntu|0.844|**0.724**|0.601|0.521|0.532|
|Sprint|Quora|0.511|**0.668**|0.497|0.049|0.063|
||SuperUser|0.908|**0.748**|0.620|0.652|0.631|



Table 13: AUC(0.05) development scores for domain adaptation experiments. All except SBERT (in-domain) are evaluated in cross-domain setup with the best transfer strategy highlighted. We adapt (Shah et al., 2018) Bi-LSTM models. 

#### Arguments are **_similar_** if - 

- They say exactly the same thing in different words. Example for topic “Fracking”, 

- Argument A: “ _And the toxic chemicals associated with fracking operations can contaminate the soil, air and water, and leach into crops_ ”. 

- Argument B: “ _The chemicals used in fracking are toxic and threaten to poison and pollute our air, ground, water and food supplies - basic necessities for life_ ”. 

- They cover the same aspect and only differ in minor details. Example for topic “Electric Cars”, 

- Argument A: “ _With literally hundreds of moving parts, a petro-fired automobile requires considerably more maintenance than an electric car_ ”. 

- Argument B: “ _Electric cars are much more reliable and require less maintenance than gas-powered cars_ ”. 

- They talk about the same general aspect but differ in important details. Example for topic “Electric Cars”, 

- Argument A: “ _Electric cars are environmentally friendly as it reduces air pollution_ ”. 

- Argument B: “ _Many people think that electric cars are better than gasoline models, not only because of lower operating costs, but because of quicker acceleration and cleaner air_ ”. 

Arguments are **_not similar_** if 

- They have the same topic but do not cover the same aspect. Example for topic “Electric cars”, 

- Argument A: “ _Electric cars are environmentally friendly as it reduces air pollution_ ”. 

- Argument B: “ _Generally electric motors for automobiles are much easier to maintain_ ”. 

- They have different topics. Example for topic “Robotic Surgery”, 

- Argument A: “ _Opponents argue that more drilling offshore could damage sensitive ecosystems_ ”. 

- Argument B: “ _Robotic surgery offers patients less pain, fewer complications, and a faster return to normal daily activities_ ”. 

Figure 7: Amazon Mechanical Turk HIT Guidelines used in the annotation study for the BWS Argument Similarity Corpus. 

