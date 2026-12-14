<!-- Convertido desde: Transformer Slides 14+ (Deck).pdf (36 páginas) -->



# **165B Machine Learning Transformer** Lei Li (leili@cs) UCSB 



1 

## **Encoder-Decoder Paradigm** 



<!-- Start of picture text -->
I like singing and dancing<br>output<br>Decoder<br>Encoder<br>input<br>我 喜欢 唱歌 和 跳舞<br><!-- End of picture text -->

2 

## **Seq2Seq** 

- Machine translation as directly learning a function mapping from source sequence to target sequence 



<!-- Start of picture text -->
target:<br>P ( Y | X ) = ∏ P ( yt | y < t ,  x )<br>The weather is   nice<br>Training loss: Cross-Entropy<br>t1 t2 t3 t4<br>Encoder: LSTM log  fθ ( xn ,  yn ,1, …,  yn , t −1)<br>h1 h2 h3 h4 l  = − ∑ n ∑ t<br>Teacher-forcing during training.<br>_<br>ea eb ec ed ex ey ez (pretend to know groundtruth for prefix)<br>Source: 天 ⽓ 很 好 Decoder:  LSTM<br><!-- End of picture text -->

3 

Sutskever et al. Sequence to Sequence Learning with Neural Networks. 2014 

## **Limitation of RNN/LSTM** 

- No full context (only oneside) 

   - Bidirectional LSTM encoder could alleviate 

target: The weather is   nice 

- But still no long context 

- • Sequential computation in nature (encoder) 

- - not possible to parallelize the computation 



<!-- Start of picture text -->
t1 t2 t3 t4<br>Encoder: LSTM<br>h1 h2 h3 h4<br>_<br>ea eb ec ed ex ey ez<br>Source: 天 ⽓ 很 好 Decoder:  LSTM<br><!-- End of picture text -->

• Vanishing gradient 

4 

## **Transformer** 

###### • Only use Attention in both encoder and decoder 

• no recurrent 

target: 

I like singing and dancing. 



<!-- Start of picture text -->
Decoder<br>Encoder<br><!-- End of picture text -->

Source: 我喜欢唱歌和跳舞。 

5 

## **Transformer** 



<!-- Start of picture text -->
Encoder Decoder<br>I like singing and dancing. Beam<br>y 1 y 2 y3 Search<br>Softma Softma Softma<br>Add & Norm Encode Encode Encode Encode Decod Decod Decod<br>Feed Forward<br>Add &<br>Add & Norm Encode Encode Encode Encode Decod Decod Decod Feed<br>Multi-Head<br>Attention Add &<br>Multi-Head<br>0 1 2 3 Decod Decod Decod Attention<br>+ + + +<br>Tok  Tok  Tok  Tok  Add &<br><BOS> y1 y2 Masked<br>Multi-Head<br>我 喜 欢 唱 歌 和 跳 舞 。<br><!-- End of picture text -->

6 

Vaswani et al. Attention is All You Need. 2017 

### **Transformer Multi-head Attention** 

• C layers of encoder (=6) • D layers of decoder (=6) 

###### Output 



<!-- Start of picture text -->
Softmax<br>Multi-Head  Scaled Dot-Product<br>Linear<br>Linear MatMul<br>Add & Norm<br>Feed Forward Concat SoftMax<br>Add & Norm Scaled Dot-Product  Mask (opt.)<br>Add & Norm Multi-Head  Attention h<br>Attention<br>Feed Forward Scale<br>Add & Norm LinearLinear LinearLinear LinearLinear<br>Add & Norm MatMul<br>Masked<br>Multi-Head  Multi-Head  Q K V<br>Attention Attention<br>Q K V<br>Input  Output<br>Embedding Embedding<br>Output<br>Inputs<br><!-- End of picture text -->

7 

## **Scaled Dot-Product Attention** 

•<sup>Attention(</sup><sup>_Q_,</sup><sup>_K_,</sup><sup>_V_) = Softmax(</sup><sup>_QKT_</sup> 



<!-- Start of picture text -->
d<br><!-- End of picture text -->



<!-- Start of picture text -->
) V<br><!-- End of picture text -->



<!-- Start of picture text -->
Scaled Dot-Product<br>MatMul<br>SoftMax<br>Mask (opt.)<br>Scale<br>MatMul<br>Q K V<br><!-- End of picture text -->



8 

## **Multi-head Attention** 

- Instead of one vector for each token 

- break into multiple heads 

• each head perform attention Head _i_ = Attention( _QW_<sup>_Q_</sup> _i_<sup>,</sup><sup>_VW_</sup> _i_<sup>_V_)</sup> _i_<sup>,</sup><sup>_KWK_</sup> 

MultiHead( _Q_ , _K_ , _V_ ) = Concat(Head1, Head2, …, Head _h_ ) _W_<sup>_o_</sup> 



<!-- Start of picture text -->
Multi-Head<br>Linear<br>Concat<br>Scaled Dot-Product<br>h<br>Attention<br>Linear Linear Linear<br>Linear Linear Linear<br>Q K V<br><!-- End of picture text -->

9 

## **Multi-head Attention** 





<!-- Start of picture text -->
sent len x sent len<br><!-- End of picture text -->



sent len x dim 

10 

Alammar, The Illustrated Transformer 

## **Self-Attention for Decoder** 

###### • Maskout right side before softmax (-inf) 

Scaled Dot-Product 



<!-- Start of picture text -->
MatMul<br>SoftMax<br>Mask (opt.)<br>Scale<br>MatMul<br>Q K V<br><!-- End of picture text -->

11 

## **Feedforward Net** 

• FFN( _x_ ) = max(0, _x_ ⋅ _W_ 1 + _b_ 1) ⋅ _W_ 2 + _b_ 2 • internal dimension size = 2048 (in Vaswani 2017) 



<!-- Start of picture text -->
Add & Norm<br>Feed Forward<br>Add & Norm<br>Multi-Head<br>Attention<br><!-- End of picture text -->

12 

##### **Residual Connection and Layer** **<u>Normalization</u>** 

• Residual Connection 

• Make it zero mean and unit variance within layer 

• Post-norm 

• Pre-norm 

13 

## **Embedding** 

- Token Embedding: 512 (base), 1024 (large) – Shared (tied) input and output embedding 

- • Positional Embedding: 

   - to distinguish words in different position, Map position labels to embedding, dimension is same as Tok Emb 



_<u>pos</u> PEpos_ ,2 _i_ = sin( 1000<sup>2</sup><sup>_i_/</sup><sup>_d_)</sup> _<u>pos</u> PEpos_ ,2 _i_ +1 = cos( 1000<sup>2</sup><sup>_i_/</sup><sup>_d_)</sup> 

14 

## **Transformer** 



<!-- Start of picture text -->
Encoder Decoder<br>I like singing and dancing. Beam<br>y 1 y 2 y3 Search<br>Softma Softma Softma<br>Add & Norm Encode Encode Encode Encode Decod Decod Decod<br>Feed Forward<br>Add &<br>Add & Norm Encode Encode Encode Encode Decod Decod Decod Feed<br>Multi-Head<br>Attention Add &<br>Multi-Head<br>0 1 2 3 Decod Decod Decod Attention<br>+ + + +<br>Tok  Tok  Tok  Tok  Add &<br><BOS> y1 y2 Masked<br>Multi-Head<br>我 喜 欢 唱 歌 和 跳 舞 。<br><!-- End of picture text -->

15 

Vaswani et al. Attention is All You Need. 2017 

## **Training Loss** 

_P_ ( _Y_ | _X_ ) = ∏ _P_ ( _yt_ | _y_ < _t_ , _x_ ) Training loss: Cross-Entropy log _fθ_ ( _xn_ , _yn_ ,1, …, _yn_ , _t_ −1) _l_ = − ∑ _n_<sup>∑</sup> _t_ Teacher-forcing during training. (pretend to know groundtruth for prefix) 

target: I like singing and dancing. Decoder Encoder 

Source: 我喜欢唱歌和跳舞。 

16 

## **Training** 

• Dropout – Applied to before residual – and to embedding, pos emb. – p=0.1 ~ 0.3 

• Label smoothing – 0.1 probability assigned to non-truth • Vocabulary: – En-De: 37K using BPE – En-Fr: 32k word-piece (similar to BPE) 

17 

## **Label Smoothing** 

• Assume            is the one-hot encoding of **y** ∈ℝ<sup>_n_</sup> label 1 if belongs to class _i_ 0 otherwise _yi_ = { 

• Approximating 0/1 values with softmax is hard • The smoothed version 1 − _ϵ_ if belongs to class _i yi_ = { _ϵ_ /( _n_ −1) otherwise 

- Commonly use _ϵ_ = 0.1 

18 

## **Training** 

- Batch 

   - group by approximate sentence length 

   - still need shuffling 

- Hardware 

   - one machine with 8 GPUs (in 2017 paper) 

   - base model: 100k steps (12 hours) 

   - large model: 300k steps (3.5 days) 

- Adam Optimizer 



<!-- Start of picture text -->
– increase learning rate during warmup, then decrease<br>1 t<br>η  = min( 1 , )<br>d t<br>t 0 3<br><!-- End of picture text -->

19 

## **ADAM** 



<!-- Start of picture text -->
mt +1 =  β 1 mt  −(1 − β 1)∇ ℓ ( xt )<br>vt +1 =  β 2 vt  + (1 − β 2)(∇ ℓ ( xt )) 2<br>mt +1<br>mt +1 =<br>1 − β 1 t +1<br>vt +1<br>vt +1 =<br>1 − β 2 t +1<br>η<br>xt +1 =  xt  − mt +1<br>vt ̂ +1 +  ϵ<br><!-- End of picture text -->

20 

## **Model Average** 

• A single model obtained by averaging the last 5 checkpoints, which were written at 10-minute interval (base) • decoding length: within source length + 50 

21 

### **Evaluation for Machine Translation** 

##### **Many possible translation, which is** **<u>better?</u>** 

SpaceX周三晚间进⾏了⼀次发射任务，将四名毫⽆航天经验 的业余⼈⼠送⼊太空轨道。 

SpaceX launched a mission Wednesday night to put four amateurs with no space experience into orbit. SpaceX conducted a launch mission on Wednesday night, sending four amateurs with no aerospace experience into space orbit. 

SpaceX conducted a launch mission Wednesday night that sent four amateurs with no spaceflight experience into orbit. SpaceX carried out a launch mission on Wednesday night to put four amateurs without Aerospace experience into orbit. 

23 

## **BLEU** 

• Measuring the precision of n-grams 

– Precision of n-gram: percentage of tokens in output sentences – _pn_ =<sup>_num_.</sup><sup>_of_.</sup><sup>_correct_.</sup><sup>_token_.</sup><sup>_ngram_</sup> _total_ . _output_ . _ngram_ 

- Penalize for brevity 

– if output is too short – _bp_ = _min_ (1, _e_<sup>1−</sup><sup>_r_/</sup><sup>_c_</sup> ) <u>1</u> 4 •<sup>BLEU=</sup> _bp_ ⋅(∏ _pi_ ) • Notice BLEU is computed over the whole corpus, not on one sentence 

24 

## **Example** 

Ref: A SpaceX rocket was launched into a space orbit Wednesday evening. System A: SpaceX launched a mission Wednesday evening into a space orbit. System B: A rocket sent SpaceX into orbit Wednesday. 

25 

## **Example** 

Ref: A SpaceX rocket was launched into a space orbit Wednesday evening. System A: SpaceX launched a mission Wednesday evening into a space orbit. Precision bp=e<sup>1-12/11</sup> =0.91 Unigram 9/11 BLEU=0.91*(9/11 * 4/10 * 2/9 * 1/8)<sup>1/4</sup> Bigram 4/10 =28.1% Trigram 2/9 Four-gram 1/8 26 

### **Machine Translation using Seq2seq and Transformer** 

## **LSTM Seq2Seq w/ Attention** 



<!-- Start of picture text -->
SMT (moses) SMT (best)<br>LSTM S2S (2014) LSTM w/ AI (RNNSearch)<br>40 LSTM w/ AI (RNNSearch LV)<br>37.03<br>33.3<br>32.68<br>30<br>30.6<br>29.97<br>20<br>20.67<br>16.46 16.95<br>10<br>0<br>En-Fr En-De<br>WMT14<br>Jean et al. On Using Very Large Target Vocabulary for Neural Machine<br>Translation. 2015<br><!-- End of picture text -->

28 

#### **Performance with Model Ensemble** 



<!-- Start of picture text -->
SMT (moses) SMT (best)<br>LSTM S2S (2014) LSTM w/ AI (RNNSearch)<br>40<br>LSTM w/ AI (RNNSearch LV)37.5 LSTM Ensemble<br>37.03<br>33.3<br>32.68<br>30<br>30.6<br>29.97<br>21.59<br>20<br>20.67<br>16.4616.95<br>10<br>0<br>En-Fr En-De<br>WMT14<br><!-- End of picture text -->

Luong et al. Effective Approaches to Attention-based Neural Machine Translation. 2015 

29 

## **Results on WMT14** 



30 

## **Effectiveness of Choices** 

• num. heads • dim of key • num layers • hid dim • ffn dim • dropout • pos emb 

31 

## **Deep Transformer** 

• 30 ~ 60 encoder • 12 decoder • dynamic linear combination of layers (DLCL) – or. deeply supervised 

– combine output from all layers 

Wang et al. Learning Deep Transformer Models for Machine Translation, 2019. 

32 



Wang et al. Learning Deep Transformer Models for Machine Translation, 2019. 

33 



Wang et al. Learning Deep Transformer Models for Machine Translation, 2019. 

34 

## **Summary** 

- Key components in Transformer – Positional Embedding (to distinguish tokens at different pos) 

- – Multihead attention – Residual connection 

– layer norm 

- Transformer is effective for machine translation, and many other tasks 

35 

## **Next Up** 

• Pretraining for NLP 

36 

