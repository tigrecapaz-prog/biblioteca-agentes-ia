<!-- Convertido desde: Attention Interpretability Across NLP Tasks (Vashishth et al 2019).pdf (10 páginas) -->

ATTENTION INTERPRETABILITY ACROSS NLP TASKS 

**Shikhar Vashishth**<sup>_∗_</sup> Indian Institute of Science shikhar@iisc.ac.in 

## **Shyam Upadhyay** 

Google Assistant shyamupa@google.com 

**Gaurav Singh Tomar** Google Research gtomar@google.com 

## **Manaal Faruqui** 

Google Assistant mfaruqui@google.com 

# ABSTRACT 

The attention layer in a neural network model provides insights into the model’s reasoning behind its prediction, which are usually criticized for being opaque. Recently, seemingly contradictory viewpoints have emerged about the interpretability of attention weights (Jain & Wallace, 2019; Vig & Belinkov, 2019). Amid such confusion arises the need to understand attention mechanism more systematically. In this work, we attempt to fill this gap by giving a comprehensive explanation which justifies both kinds of observations (i.e., when is attention interpretable and when it is not). Through a series of experiments on diverse NLP tasks, we validate our observations and reinforce our claim of interpretability of attention through manual evaluation. 

# 1 INTRODUCTION 

Attention is a way of obtaining a weighted sum of the vector representations of a layer in a neural network model (Bahdanau et al., 2015). It is used in diverse tasks ranging from machine translation (Luong et al., 2015), language modeling (Liu & Lapata, 2018) to image captioning (Xu et al., 2015), and object recognition (Ba et al., 2014). Apart from substantial performance benefit (Vaswani et al., 2017), attention also provides interpretability to neural models (Wang et al., 2016; Lin et al., 2017; Ghaeini et al., 2018) which are usually criticized for being black-box function approximators (Chakraborty et al., 2017). 

There has been substantial work on understanding attention in neural network models. On the one hand, there is work on showing that attention weights are not interpretable, and altering them does not significantly affect the prediction (Jain & Wallace, 2019; Serrano & Smith, 2019). While on the other hand, some studies have discovered how attention in neural models captures several linguistic notions of syntax and coreference (Vig & Belinkov, 2019; Clark et al., 2019; Tenney et al., 2019). Amid such contrasting views arises a need to understand the attention mechanism more systematically. In this paper, we attempt to fill this gap by giving a comprehensive explanation which justifies both kinds of observations. 

The conclusions of Jain & Wallace (2019); Serrano & Smith (2019) have been mostly based on text classification experiments which might not generalize to several other NLP tasks. In Figure 1, we report the performance on text classification, Natural Language Inference (NLI) and Neural Machine Translation (NMT) of two models: one trained with neural attention and the other trained with attention weights fixed to a uniform distribution. The results show that the attention mechanism in text classification does not have an impact on the performance, thus, making inferences about interpretability of attention in these models might not be accurate. However, on tasks such as NLI and NMT uniform attention weights degrades the performance substantially, indicating that attention is a crucial component of the model for these tasks and hence the analysis of attention’s interpretability here is more reasonable. 

> _∗_ Work done during an internship at Google 

1 



<!-- Start of picture text -->
h α<br>h α h α 2<br>α 1 α 2 α 3 α 4<br>α 1 α 2 α 3 α 4 α 1 α 2 α 3<br>c<br>c h 1 x h x 2 h x 3 h4 x<br>h 1 h 2 h 3 h4 h1 h 2 h 3 c 1 c2<br>x1 x2 x3 x4<br>x1 x2 x3 x4 x1 x2 x3 y1 y2<br>Input text h y 1 h 2 y h 3 y h4 y Source text Target text<br>Attention<br>Uniform y1 y2 y3 y4<br>20 45 70 95 20 40 60 80 0 5 10 15<br>Accuracy Accuracy BLEU Score<br>(a) Text Classification (b) Natural Language Inference (c) Neural Machine Translation<br>Premise<br>Hypothesis<br><!-- End of picture text -->

Figure 1: Comparison of performance with and without neural attention on text classification (IMDB), Natural Language Inference tasks (SNLI) and Neural Machine Translation (News Commentary). Here, _α_ and _c_ denote attention weights and context vector respectively. The results show that attention does not substantially effect performance on text classification. However, the same does not hold for other tasks. 

In comparison to the existing work on interpretability, we analyze attention mechanism on a more diverse set of NLP tasks that include text classification, pairwise text classification (such as NLI), and text generation tasks like neural machine translation (NMT). Moreover, we do not restrict ourselves to a single attention mechanism and also explore models with self-attention. For examining the interpretability of attention weights, we perform manual evaluation. Our key contributions are: 

1. We extend the analysis of attention mechanism in prior work to diverse NLP tasks and provide a comprehensive picture which alleviates seemingly contradicting observations. 

2. We identify the conditions when attention weights are interpretable and correlate with feature importance measures – when they are computed using two vectors which are both functions of the input (Figure 1b, c). We also explain why attention weights are not interpretable when the input has only single sequence (Figure 1a), an observation made by Jain & Wallace (2019), by showing that they can be viewed as a gating unit. 

3. We validate our hypothesis of interpretability of attention through manual evaluation. 

# 2 TASKS AND DATASETS 

We investigate the attention mechanism on the following three task categories. 

1. **Single Sequence tasks** are those where the input consists of a single text sequence. For instance, in sentiment analysis, the task is to classify a review as positive or negative. This also includes other text classification tasks such as topic categorization. For the experiments, in this paper, we use three review rating datasets: (1) Stanford Sentiment Treebank (Socher et al., 2013), (2) IMDB (Maas et al., 2011) and (3) Yelp 2017<sup>1</sup> and one topic categorization dataset AG News Corpus _(business vs world)_ .<sup>2</sup> 

2. **Pair Sequence tasks** comprise of a pair of text sequences as input. The tasks like NLI and question answering come under this category. NLI involves determining whether a _hypothesis_ entails, contradicts, or is undetermined given a _premise_ . We use Stanford Natural Language Inference (SNLI) (Bowman et al., 2015) and Multi-Genre Natural Language Inference 

> 1from www.yelp.com/dataset ~~c~~ hallenge 

> 2www.di.unipi.it/ gulli/AG ~~c~~ orpus ~~o~~ f ~~n~~ ews ~~a~~ rticles.html 

2 

(MultiNLI) (Williams et al., 2018) datasets for our analysis. For question answering, similar to Jain & Wallace (2019), we use CNN News Articles (Hermann et al., 2015) and three tasks of the original babI dataset (Weston et al., 2015) in our experiments, i.e., using one, two and three supporting statements as the context for answering the questions. 

3. **Generation tasks** involve generating a sequence based on the input sequence. Neural Machine translation is an instance of generation task which comprises of translating a source text to a target language given translation pairs from a parallel corpus. For our experiments, we use three English-German datasets: Multi30k (Elliott et al., 2016), En-De News Commentary v11 from WMT16 translation task<sup>3</sup> and full En-De WMT13 dataset. 

# 3 NEURAL ATTENTION MODELS 

In this section, we give a brief overview of the neural attention-based models we analyze for different categories of tasks listed in Section 2. The overall architecture for each category is shown in Fig 1. 

## 3.1 SINGLE SEQUENCE MODELS: 

For single sequence tasks, we adopt the model architecture from Jain & Wallace (2019); Wiegreffe & Pinter (2019). For a given input sequence **_x_** _∈_ R<sup>_T ×|V |_</sup> , where _T_ and _|V |_ are the number of tokens and vocabulary size, we first represent each token with its _d_ -dimensional GloVe embedding Pennington et al. (2014) to obtain **_x_** _e ∈_ R<sup>_T ×d_</sup> . Next, we use a Bi-RNN encoder ( **Enc** ) to obtain an _m_ -dimensional contextualized representation of tokens: **_h_** = **Enc** ( **_x_** _e_ ) _∈_ R<sup>_T ×m_</sup> . Then, we use the additive formulation of attention proposed by Bahdanau et al. (2015) for computing attention weights _αi_ for all tokens defined as: 



<!-- Start of picture text -->
exp( u T i c )<br>u i = tanh( W h i  +  b ); αi = (1)<br>� j exp( u j T c ) ,<br><!-- End of picture text -->

where **_W_** _∈_ R<sup>_d×d′_</sup> _,_ **_b_** _,_ **_c_** _∈_ R<sup>_d′_</sup> are the parameters of the model. Finally, the weighted instance representation: **_h_** _α_ =<sup>�</sup><sup>_T_</sup> _i_ =1<sup>_αi_</sup><sup>**_h_**</sup><sup>_i_isfedtoadenselayer(</sup><sup>**Dec**)followedbysoftmaxtoobtain</sup> prediction _y_ ˆ = _σ_ ( **Dec** ( **_h_** _α_ )) _∈_ R<sup>_|Y|_</sup> , where _|Y|_ denotes the label set size. 

We also analyze the hierarchical attention model (Yang et al., 2016), which involves first computing attention over the tokens to obtain a sentence representation. This is followed by attention over sentences to obtain an instance representation **_h_** _α_ , which is fed to a dense layer for obtaining prediction (ˆ _y_ ). At both word and sentence level the attention is computed similar to as defined in Equation 1. 

- 3.2 PAIR SEQUENCE MODELS: 

For pair sequence, the input consists of two text sequences: **_x_** _∈_ R<sup>_T_1</sup><sup>_×|V |_</sup> _,_ **_y_** _∈_ R<sup>_T_2</sup><sup>_×|V |_</sup> of length _T_ 1 and _T_ 2. In NLI, **_x_** indicates premise and **_y_** is hypothesis while in question answering, it is the question and paragraph respectively. Following Bowman et al. (2015), we use two separate RNNs for encoding both the sequences to obtain _{_ **_h_** 1<sup>_x, ...,_</sup><sup>**_h_**</sup><sup>_x_</sup> _T_ 1<sup>_}_and</sup><sup>_{_</sup><sup>**_h_**</sup> 1<sup>_y, ...,_</sup><sup>**_h_**</sup><sup>_y_</sup> _T_ 2<sup>_}_.Now, similar to Jain &</sup> Wallace (2019), attention weight _αi_ over each token of **_x_** is computed as: 



<!-- Start of picture text -->
exp( u T i c )<br>ui = tanh( W 1 h x i +  W 2 h y T 2 ); αi = (2)<br>� j exp( u j T c ) ,<br><!-- End of picture text -->

where similar to Equation 1, **_W_** 1 _,_ **_W_** 2 _∈_ R<sup>_d×d′_</sup> denotes the projection matrices and **_c_** _∈_ R<sup>_d′_</sup> is a parameter vector. Finally, the representation obtained from a weighted sum of tokens in **_x_** : **_h_** _α_ = � _Ti_ =1<sup>_αi_</sup><sup>**_h_**</sup> _i_<sup>_x_is fed to a classifier for prediction.</sup> 

We also explore a variant of the above attention proposed by Rockt¨aschel et al. (2016). Instead of keeping the RNN encoders of both the sequences independent, Rockt¨aschel et al. (2016) use conditional encoding where the encoder of **_y_** is initialized with the final state of **_x_** ’s encoder. This allows 

> 3http://www.statmt.org/wmt16/translation-task.html 

3 

the model to obtain a conditional encoding _{_ **_h_**<sup>_′_</sup> 1<sup>_y, ...,_</sup><sup>**_h_**</sup><sup>_′_</sup> _T_<sup>_y_</sup> 2<sup>_}_of</sup><sup>**_y_**giventhesequence</sup><sup>**_x_**.Moreover,</sup> unlike the previous model, attention over the tokens of **_x_** is defined as follows: 



<!-- Start of picture text -->
M = tanh( W 1 X +  W 2 h ′ T y 2 ⊗ e T 1 ); α  = softmax( w T M ) , (3)<br><!-- End of picture text -->

where **_X_** = [ **_h_** 1<sup>_x, ...,_</sup><sup>**_h_**</sup><sup>_x_</sup> _T_ 1<sup>],</sup><sup>**_e_**</sup><sup>_T_</sup> 1<sup>_∈_R</sup><sup>_T_1is a vector of ones and outer product</sup><sup>**_W_**2</sup><sup>**_h_**</sup><sup>_′_</sup> _T_<sup>_y_</sup> 2<sup>_⊗_</sup><sup>**_e_**</sup><sup>_T_</sup> 1<sup>denotes</sup> repeating linearly transformed **_h_**<sup>_′_</sup> _T_<sup>_y_</sup> 2<sup>as many times as words in the sequence</sup><sup>**_x_**(i.e.</sup><sup>_T_1 times).</sup> 

## 3.3 GENERATION TASK MODELS: 

In this paper, for generation tasks, we focus on Neural Machine Translation (NMT) problem which involves translating a given source text sentence **_x_** _∈_ R<sup>_T_1</sup><sup>_×|V_1</sup><sup>_|_</sup> to a sequence **_y_** _∈_ R<sup>_T_2</sup><sup>_×|V_2</sup><sup>_|_</sup> in the target language. The model comprises of two components: (a) an encoder which computes a representation for each source sentence and (b) a decoder which generates a target word at each time step. In this work, we utilize RNN based encoder and decoder models. For each input sentence **_x_** , we first obtain a contextualized representation _{_ **_h_** 1 _, ...,_ **_h_** _T_ 1 _}_ of its tokens using a multi-layer Bi-RNN. Then, at each time step _t_ , the decoder has a hidden state defined as 



<!-- Start of picture text -->
T 1<br>c t =  f ( c t− 1 , yt− 1 ,  h t α ) ,  where h α t = � αt,i h i.<br>i =1<br><!-- End of picture text -->

In our work, we compute _αt,i_ as proposed by Bahdanau et al. (2015) and Luong et al. (2015). The former computes attention weights using a feed-forward network, i.e., _αt,i_ = **_w_**<sup>_T_</sup> tanh( **_W_** [ **_c_** _t_ ; _hi_ ]) while the latter define it simply as _αt,i_ = **_c_** _t_<sup>_Thi_.</sup> 

## 3.4 SELF-ATTENTION BASED MODELS: 

We also examine _self-attention_ based models on all three categories of tasks. For single and pair sequence tasks, we fine-tune pre-trained BERT (Devlin et al., 2019) model on the downstream task. In pair sequence tasks, instead of independently encoding each text, we concatenate both separated by a delimiter and pass it to BERT model. Finally, the embedding corresponding to [CLS] token is fed to a feed-forward network for prediction. For neural machine translation, we use Transformer model proposed by Vaswani et al. (2017) with _base_ configuration. 

# 4 IS ATTENTION AN EXPLANATION? 

In this section, we attempt to address the question: _Is attention an explanation?_ through a series of experiments which involve analyzing attention weights in a variety of models ( _§_ 3) on multiple tasks ( _§_ 2). Following Jain & Wallace (2019), we take the definition of _explainability_ of attention as: inputs with high attention weights are responsible for model output. Jain & Wallace (2019); Serrano & Smith (2019) have extensively investigated this aspect for certain class of problems and have shown that attention does not provide an explanation. However, another series of work (Vig & Belinkov, 2019; Clark et al., 2019; Tenney et al., 2019) has shown that attention does encode several linguistic notions. In our work, we claim that the findings of both the line of work are consistent. We note that the observations of the former works can be explained based on the following proposition. 

**Proposition 4.1.** _Attention mechanism as defined in Equation 1 as_ 



<!-- Start of picture text -->
exp( u T i c )<br>u i = tanh( W h i  +  b ); αi =<br>� j exp( u j T c )<br><!-- End of picture text -->

_for single sequence tasks can be interpreted as a gating unit in the network._ 

**Proof:** The attention weighted averaging computed in Equation 1 for single sequence tasks can be interpreted as gating proposed by Dauphin et al. (2017) which is defined as 



<!-- Start of picture text -->
h ( X ) =  f ( X )  ⊙ σ ( g ( X )) ,<br><!-- End of picture text -->

where **_X_** _∈_ R<sup>_n×d_</sup> is the input and _⊙_ denotes element-wise product between transformed input _f_ ( **_X_** ) and its computed gating scores _σ_ ( _g_ ( **_X_** )). Equation 1 can be reduced to the above form by 

4 

||**SST**|**IMDB**|**AG News**|**YELP**|
|---|---|---|---|---|
|Bahdanau et al. (2015)|83_._4_±_0_._5|90_._7_±_0_._7|96_._4_±_0_._1|66_._7_±_0_._1|
|Uniform (Train+Infer / Infer)|_−_1_._0/_−_0_._8|_−_0_._8/_−_6_._3|_−_0_._1/_−_0_._7|_−_0_._5/_−_6_._3|
|Random (Train+Infer / Infer)|_−_1_._1/_−_0_._9|_−_0_._6/_−_6_._4|_−_0_._0/_−_0_._7|_−_0_._4/_−_6_._4|
|Permute (Infer)|_−_1_._7|_−_5_._1|_−_0_._9|_−_7_._8|
|Yang et al. (2016)|83_._2_±_0_._5|89_._7_±_0_._6|96_._1_±_0_._2|65_._8_±_0_._1|
|Uniform (Train+Infer / Infer)|_−_1_._0/_−_0_._8|+0_._2/_−_6_._5|+0_._1/_−_1_._5|_−_0_._7/_−_8_._0|
|Random (Train+Infer / Infer)|_−_0_._9/_−_1_._0|_−_1_._2/_−_8_._2|_−_0_._1/_−_1_._8|_−_3_._0/_−_10_._2|
|Permute (Infer)|_−_1_._8|_−_5_._1|_−_0_._7|_−_10_._7|



Table 1: Evaluation results on single sequence tasks. We report the base performance of attention models and absolute change in accuracy for its variant. We note that across all datasets, degradation in performance on altering attention weights during inference is more compared to varying them during both training and inference. Overall, the change in performance is less compared to other tasks. Please refer to _§_ 4.1 for more details. 

taking _f_ as an identity function and defining _g_ ( **_X_** ) = **_c_**<sup>_T_</sup> tanh( **_W X_** + **_b_** ) and replacing _σ_ with softmax. We note that the same reduction does not hold in the case of pair sequence and generation tasks where attention along with input also depends on another text sequence **_Y_** and current hidden state **_c_** _t_ , respectively. 

Based on the above proposition, we argue that weights learned in single sequence tasks cannot be interpreted as attention, and therefore, they do not reflect the reasoning behind the model’s prediction. This justifies the observation that for the single sequence tasks examined in Jain & Wallace (2019); Serrano & Smith (2019), attention weights do not correlate with feature importance measures and permuting them does not change the prediction of the model. In light of this observation, we revisit the explainability of attention weights by asking the following questions. 

4.1 HOW DOES ALTERING ATTENTION WEIGHTS AFFECT MODEL OUTPUT ON TASKS? 

In this section, we compare the performance of various attention mechanism described in _§_ 3 for different categories of tasks listed in _§_ 2. For each model, we analyze its three variants defined as: 

- **Uniform** denotes the case when all the inputs are given equal weights, i.e., _αi_ = 1 _/T, ∀i ∈ {_ 1 _, ..., T }_ . This is similar to the analysis performed by Wiegreffe & Pinter (2019). However, we consider two scenarios when the weights are kept fixed both during training and inference (Train+Infer) and only during inference (Infer). 

- **Random** refers to the variant where all the weights are randomly sampled from a uniform distribution: _αi ∼ U_ (0 _,_ 1) _, ∀i ∈{_ 1 _, ..., T }_ , this is followed by normalization. Similar to Uniform, we analyze both Train+Infer and Infer. 

- **Permute** refers to the case when the learned attention weights are randomly permuted during inference, i.e., **_α_** = shuffle( **_α_** ). Unlike the previous two, here we restrict our analysis to only permuting during inference as Tensorflow currently does not support backpropagation with shuffle operation.<sup>4</sup> 

**Effect on single sequence tasks:** The evaluation results on single sequence datasets: SST, IMDB, AG News, and YELP are presented in Table 1. We observe that Train+Infer case of Uniform and Random attentions gives around 0 _._ 5 and 0 _._ 9 average decrease in accuracy compared to the base model. However, in Infer scenario the degradation on average increases to 3 _._ 9 and 4 _._ 5 absolute points respectively. This is so because the model becomes more robust to handle altered weights in the former case. The reduction in performance from Permute comes around to 4 _._ 2 across all datasets and models. The results support the observation of Jain & Wallace (2019); Serrano & Smith (2019) that alternating attention in text classification task does not have much effect on the model output. The slight decrease in performance can be attributed to corrupting the existing gating mechanism which has been shown to give some improvement (Oord et al., 2016; Dauphin et al., 2017; Marcheggiani & Titov, 2017). 

> 4https://github.com/tensorflow/tensorflow/issues/6269 

5 

||**SNLI**|**MultiNLI**|**CNN**|**babI 0**|**babI 1**|**babI 2**|
|---|---|---|---|---|---|---|
|Bahdanau et al. (2015)|75_._7_±_0_._3|61_._1_±_0_._1|63_._4_±_0_._8|96_._1_±_4_._3|95_._8_±_0_._3|92_._8_±_0_._1|
|Uniform (Train+Infer / Infer)|_−_41_._8/_−_42_._9|_−_26_._6/_−_28_._7|_−_30_._8/_−_55_._9|_−_44_._4/_−_63_._4|_−_47_._4/_−_60_._4|_−_48_._4/_−_62_._1|
|Random (Train+Infer / Infer)<br>Permute (Infer)|_−_41_._6/_−_43_._1<br>_−_41_._0|_−_26_._7/_−_28_._6<br>_−_27_._6|_−_30_._9/_−_55_._9<br>_−_54_._8|_−_45_._0/_−_62_._0<br>_−_67_._8|_−_47_._3/_−_60_._4<br>_−_68_._3|_−_49_._9/_−_62_._2<br>_−_66_._7|
|Rockt¨aschel et al. (2016)|78_._1_±_0_._2|62_._4_±_0_._6|63_._6_±_0_._6|98_._6_±_1_._6|96_._2_±_0_._9|93_._2_±_0_._1|
|Uniform (Train+Infer / Infer)|_−_44_._2/_−_45_._4|_−_27_._5/_−_30_._3|_−_30_._8/_−_43_._1|_−_47_._7/_−_67_._8|_−_47_._9/_−_62_._8|_−_49_._8/_−_60_._9|
|Random (Train+Infer / Infer)|_−_44_._3/_−_44_._9|_−_27_._9/_−_28_._3|_−_30_._6/_−_43_._3|_−_47_._5/_−_64_._9|_−_48_._4/_−_63_._3|_−_49_._8/_−_60_._9|
|Permute (Infer)|_−_41_._7|_−_29_._2|_−_44_._9|_−_68_._8|_−_68_._3|_−_65_._2|



Table 2: The performance comparison of attention based models and their variants on pair sequence tasks. We find that the degradation in performance is much more than single sequence tasks. 

|Dataset|**Multi30k**|**News Commentary**|
|---|---|---|
|Bahdanau et al. (2015)|31_._3_±_0_._1|12_._6_±_0_._1|
|Uniform (Train+Infer / Infer)|_−_10_._4/_−_29_._4|_−_8_._7/_−_11_._8|
|Random (Train+Infer / Infer)|_−_10_._1/_−_29_._4|_−_8_._8/_−_11_._9|
|Permute (Infer)|_−_29_._7|_−_12_._1|
|Luong et al. (2015)|31_._5_±_0_._2|12_._7_±_0_._2|
|Uniform (Train+Infer / Infer)|_−_10_._6/_−_29_._7|_−_8_._8 /_−_12_._0|
|Random (Train+Infer / Infer)|_−_10_._3/_−_29_._8|_−_8_._9 /_−_12_._0|
|Permute (Infer)|_−_30_._1|_−_12_._2|



Table 3: Evaluation results on neural machine translation. Similar to pair sequence tasks, we find that the deterioration in performance is much more substantial than single sequence tasks. Please refer to _§_ 4.1 for more details. 

**Effect on pair sequence and generation tasks:** The results on pair sequence and generation tasks are summarized in Table 2 and 3, respectively. Overall, we find that the degradation in performance from altering attention weights in case of pair sequence and generation tasks is much more substantial than single sequence tasks. For instance, in Uniform (Train+Infer), the average relative decrease in performance of single sequence tasks is 0 _._ 1% whereas in case of pair sequence and generation tasks it is 49 _._ 5% and 51 _._ 2% respectively. The results thereby validate our Proposition 4.1 and show that altering attention does affect model output for a task where the attention layer cannot be modeled as a gating unit in the network. 

**Visualizing the effect of permuting attention weights:** To further reinforce our claim, similar to Jain & Wallace (2019), we report the median of Total Variation Distance (TVD) between new and original prediction on permuting attention weights for each task. The TVD between two predictions _y_ ˆ1 and _y_ ˆ2 is defined as: TVD(ˆ _y_ 1 _,_ ˆ _y_ 2) =<sup><u>1</u></sup> 2 � _|Y|i_ =1<sup>_|y_ˆ1</sup><sup>_i −y_ˆ2</sup><sup>_i|,_where</sup><sup>_|Y|_denotes the total number of</sup> classes in the problem. We use TVD for measuring the change in output distribution on permuting the attention weights. In Figure 2, we report the relationship between the maximum attention value and the median induced change in model output over 100 permutations on all categories of tasks. For NMT task, we present change in output at the 25th-percentile length of sentences for both datasets. Overall, we find that for single sequence tasks even with the maximum attention weight in range [0 _._ 75 _,_ 1 _._ 0], the change in prediction is considerably small (the violin plots are to the left of the figure) compared to the pair sequence and generation tasks (the violin plots are to the right of the figure). 

## 4.2 DO ATTENTION WEIGHTS CORRELATE WITH FEATURE IMPORTANCE MEASURES? 

In this section, similar to the analysis of Serrano & Smith (2019), we investigate the importance of attention weights only when one weight is removed. Let _i_<sup>_∗_</sup> be the input corresponding to the highest attention weights and let _r_ be any randomly selected input. We denote the original model’s prediction as **_p_** and output after removing _i_<sup>_∗_</sup> and _r_ input as **_q_** _{i∗}_ and **_q_** _{r}_ respectively. Now, to measure the impact of removing _i_<sup>_∗_</sup> relative to any randomly chosen input _r_ on the model output, we compute the difference of Jensen-Shannon (JS) divergence between JS( **_p_** _,_ **_q_** _{i∗}_ ) and JS( **_p_** _,_ **_q_** _{r}_ ) 

6 



<!-- Start of picture text -->
(a) SST  (c) MultiNLI (e) Multi30k<br>(b) IMDB (d) babI2 (f) News Commentary<br>Single Sequence tasks Pair Sequence tasks Generation tasks<br><!-- End of picture text -->

Figure 2: Relationship between maximum attention weight and median change in output on permuting attention weights. For single sequence tasks, ■, ■ indicate negative and positive class. For MultiNLI, ■, ■, ■ denotes contradiction, entailment and neutral respectively. The results reinforce the claim that altering attention weights in single sequence tasks does not have much effect on performance while the same does not hold with other tasks. Refer to _§_ 4.1 for details. 



<!-- Start of picture text -->
(a) Single Sequence (IMDB)  (b) Pair Sequence (babI2) (c) Generation Task (News Commentary)<br>Difference in zeroed Attention weights magnitude<br><!-- End of picture text -->

Figure 3: Analysis of correlation between attention weights and feature importance measure. We report relationship between difference in zeroed attention weights and corresponding change in _JS_ divergence for different tasks. Please refer to _§_ 4.2 for more details. 

given as: ∆JS = JS( **_p_** _,_ **_q_** _{i∗}_ ) _−_ JS( **_p_** _,_ **_q_** _{r}_ ) _._ The relationship between the difference of attention weights corresponding to _i_<sup>_∗_</sup> and _r_ , i.e., _αi∗ −αr_ and ∆JS for different tasks is presented in Figure 3. In general, we found that for single sequence tasks, the change JS divergence is small even for cases when the difference in attention weight is considerable. However, for pair sequence and generation tasks, there is a substantial change in the model output. 

- 4.3 HOW PERMUTING DIFFERENT LAYERS OF SELF-ATTENTION BASED MODELS AFFECT PERFORMANCE? 

In this section, we analyze the importance of attention weights on the performance of self-attention based models as described in _§_ 3.4. We report the accuracy on single, and pair sequence tasks and BLEU score for NMT on WMT13 dataset on permuting the attention weights of layers cumulatively. For Transformer model, we analyze the effect of altering attention weights in encoder, decoder, and across encoder-decoder (denoted by Across). The results are presented in Figure 4. Overall, we find that unlike the pattern observed in _§_ 4.1 and _§_ 4.2 for single sequence tasks, altering weights in self-attention based models does have a substantial effect on the performance. We note that this is because while computing attention weights over all tokens with respect to a given token, Proposition 4.1 does not hold. Thus, altering them does have an impact across all three tasks. We note that in 

7 



<!-- Start of picture text -->
(a) BERT Layers (b) Transformer Layers<br>Accuracy BLEU Score<br><!-- End of picture text -->

Figure 4: Performance comparison with permuting attention weights for different layers in selfattention based models. The results are reported on a representative instance of single sequence, pair sequence and generation tasks. The dotted lines denote the base performance on the task. Refer to _§_ 4.3 for details. 



<!-- Start of picture text -->
Attention Meaningful Attention Meaningful<br>Yes No Yes No Yes No Yes No<br>79.5 11.5 9.5 74.5 97 1 9.5 14.5<br>4.5 4.5 2.5 13.5 1.5 0.5 12.5 63.5<br>Original Permuted Original Permuted<br>(a) Single Sequence (IMDB) (b) Pair Sequence (babI)<br>Yes Yes Yes Yes<br>No No No No<br>Correct Prediction<br><!-- End of picture text -->

Figure 5: Manual evaluation of interpretability of attention weights on single and pair sequence tasks. Although with original weights the attention does remain interpretable on both tasks but in the case of single sequence tasks making it meaningless does not change the prediction substantially. However, the same does **not** hold with pair sequence tasks. 

the case of transformer model, altering the weights in the first step of Decoder and in Across has maximum effect as it almost stops the flow of information from encoder to decoder. 

## 4.4 ARE ATTENTION WEIGHTS HUMAN INTERPRETABLE? 

To determine if attention weights are human interpretable, here, we address the question of interpretability of attention weights by manually analyzing them on a representative dataset of single and pair sequence task. For each task, we randomly sample 100 samples with original attention weights and 100 with randomly permuted weights. Then, we shuffle all 200 samples together and present them to annotators for deciding whether the top three highest weighted words are relevant for the model’s prediction. 

The overall results are reported in Figure 5. Cohen’s kappa score of inter-annotator agreement (Cohen, 1960) on IMDB and babI is 0 _._ 84 and 0 _._ 82, respectively, which shows near-perfect agreement (Landis & Koch, 1977). We find that in both single and pair sequence tasks, the attention weights in samples with original weights do make sense in general (highlighted with blue color). However, in the former case, the attention mechanism learns to give higher weights to tokens relevant to both kinds of sentiment. For instance, in “ _This is a_ _<u>great</u> movie._ _<u>Too bad</u> it is not available on home video._ ”, tokens _great_ , _too_ , and _bad_ get the highest weight. Such examples demonstrate that the attention mechanism in single sequence tasks works like a gating unit, as shown in _§_ 4.1. 

For permuted samples, in the case of single sequence, the prediction remains correct in majority although the attention weights were meaningless. For example, in _“This movie was_ _<u>terrible</u>_ **_._** _the acting was lame ,_ **_but_** _it ’s hard to tell since_ **_the_** _writing was so bad .”_ , the prediction remains the same on changing attention weights from underlined to **bold** tokens. However, this does not hold with the pair sequence task. This shows that attention weights in single sequence tasks do not provide a reason for the prediction, which in the case of pairwise tasks, attention do reflect the reasoning behind model output. 

8 

# 5 CONCLUSION 

In this paper, we addressed the seemingly contradictory viewpoint over explainability of attention weights in NLP. On the one hand, some works have demonstrated that attention weights are not interpretable, and altering them does not affect the model output while several others have shown that attention captures several linguistic notions in the model. We extend the analysis of prior works to diverse NLP tasks and demonstrate that attention weights are interpretable and are correlated with feature importance measures. However, this holds only for cases when attention weights are essential for model’s prediction and cannot simply be reduced to a gating unit. Through a battery of experiments, we validate our claims and reinforce them through manual evaluation. 

# REFERENCES 

Jimmy Ba, Volodymyr Mnih, and Koray Kavukcuoglu. Multiple object recognition with visual attention. In _Proc. of ICLR_ , 2014. 

- Dzmitry Bahdanau, Kyunghyun Cho, and Yoshua Bengio. Neural machine translation by jointly learning to align and translate. In _Proc. of ICLR_ , 2015. 

- Samuel R. Bowman, Gabor Angeli, Christopher Potts, and Christopher D. Manning. A large annotated corpus for learning natural language inference. In _Proc. of EMNLP_ , 2015. 

- S. Chakraborty, R. Tomsett, R. Raghavendra, D. Harborne, M. Alzantot, F. Cerutti, M. Srivastava, A. Preece, S. Julier, R. M. Rao, T. D. Kelley, D. Braines, M. Sensoy, C. J. Willis, and P. Gurram. Interpretability of deep learning models: A survey of results. In _Proc. of UbiComp_ , 2017. 

- Kevin Clark, Urvashi Khandelwal, Omer Levy, and Christopher D. Manning. What does BERT look at? an analysis of bert’s attention. In _Proc. of BlackBoxNLP_ , 2019. 

- J. Cohen. A Coefficient of Agreement for Nominal Scales. _Educational and Psychological Measurement_ , 20(1):37, 1960. 

- Yann N. Dauphin, Angela Fan, Michael Auli, and David Grangier. Language modeling with gated convolutional networks. In _Proc. of ICML_ , 2017. 

- Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. Bert: Pre-training of deep bidirectional transformers for language understanding. In _Proc. of NAACL_ , 2019. 

- Desmond Elliott, Stella Frank, Khalil Sima’an, and Lucia Specia. Multi30k: Multilingual englishgerman image descriptions. In _Proc of the 5th Workshop on Vision and Language_ , 2016. 

- Reza Ghaeini, Xiaoli Z. Fern, and Prasad Tadepalli. Interpreting recurrent and attention-based neural models: a case study on natural language inference. In _Proc. of EMNLP_ , 2018. 

- Karl Moritz Hermann, Tom´aˇs Koˇcisk´y, Edward Grefenstette, Lasse Espeholt, Will Kay, Mustafa Suleyman, and Phil Blunsom. Teaching machines to read and comprehend. In _Proc. of NIPS_ , 2015. 

- Sarthak Jain and Byron C. Wallace. Attention is not Explanation. In _Proc. of ACL_ , 2019. 

- J. Richard Landis and Gary G. Koch. The measurement of observer agreement for categorical data. _Biometrics_ , 33(1), 1977. 

- Zhouhan Lin, Minwei Feng, C´ıcero Nogueira dos Santos, Mo Yu, Bing Xiang, Bowen Zhou, and Yoshua Bengio. A structured self-attentive sentence embedding. In _Proc. of ICLR_ , 2017. 

- Yang Liu and Mirella Lapata. Learning structured text representations. _Transactions of the Association for Computational Linguistics_ , 6:63–75, 2018. ISSN 2307-387X. 

- Thang Luong, Hieu Pham, and Christopher D. Manning. Effective approaches to attention-based neural machine translation. In _Proc. of EMNLP_ , 2015. 

- Andrew L. Maas, Raymond E. Daly, Peter T. Pham, Dan Huang, Andrew Y. Ng, and Christopher Potts. Learning word vectors for sentiment analysis. In _Proc. of ACL_ , 2011. 

9 

- Diego Marcheggiani and Ivan Titov. Encoding sentences with graph convolutional networks for semantic role labeling. In _Proc. of EMNLP_ , 2017. 

- A¨aron van den Oord, Nal Kalchbrenner, Oriol Vinyals, Lasse Espeholt, Alex Graves, and Koray Kavukcuoglu. Conditional image generation with pixelcnn decoders. In _Proc. of NIPS_ , 2016. 

- Jeffrey Pennington, Richard Socher, and Christopher D. Manning. Glove: Global vectors for word representation. In _Proc. of EMNLP_ , 2014. 

- Tim Rockt¨aschel, Edward Grefenstette, Karl Moritz Hermann, Tomas Kocisky, and Phil Blunsom. Reasoning about entailment with neural attention. In _Proc. of ICLR_ , 2016. 

- Sofia Serrano and Noah A. Smith. Is attention interpretable? In _Proc. of ACL_ , 2019. 

- Richard Socher, Alex Perelygin, Jean Wu, Jason Chuang, Christopher D. Manning, Andrew Ng, and Christopher Potts. Recursive deep models for semantic compositionality over a sentiment treebank. In _Proc. of EMNLP_ , 2013. 

- Ian Tenney, Dipanjan Das, and Ellie Pavlick. BERT rediscovers the classical NLP pipeline. In _Proc. of ACL_ , 2019. 

- Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, Ł ukasz Kaiser, and Illia Polosukhin. Attention is all you need. In _Proc. of NIPS_ , 2017. 

- Jesse Vig and Yonatan Belinkov. Analyzing the structure of attention in a transformer language model. In _Proc. of BlackBoxNLP_ , 2019. 

- Yequan Wang, Minlie Huang, Xiaoyan Zhu, and Li Zhao. Attention-based LSTM for aspect-level sentiment classification. In _Proc. of EMNLP_ , 2016. 

- Jason Weston, Antoine Bordes, Sumit Chopra, and Tomas Mikolov. Towards ai-complete question answering: A set of prerequisite toy tasks. In _Proc. of ICLR_ , 2015. 

- Sarah Wiegreffe and Yuval Pinter. Attention is not not explanation. In _Proc. of EMNLP_ , 2019. 

- Adina Williams, Nikita Nangia, and Samuel Bowman. A broad-coverage challenge corpus for sentence understanding through inference. In _Proc. of NAACL_ , 2018. 

- Kelvin Xu, Jimmy Lei Ba, Ryan Kiros, Kyunghyun Cho, Aaron Courville, Ruslan Salakhutdinov, Richard S. Zemel, and Yoshua Bengio. Show, attend and tell: Neural image caption generation with visual attention. In _Proc. of ICML_ , 2015. 

- Zichao Yang, Diyi Yang, Chris Dyer, Xiaodong He, Alex Smola, and Eduard Hovy. Hierarchical attention networks for document classification. In _Proc. of NAACL_ , 2016. 

10 

