<!-- Convertido desde: [Evaluación del Retriever] Stanford IR - Precision, Recall y métricas de ranking.pdf (8 páginas) -->

_<mark>Introduction to Information Retrieval</mark>_ 





_<mark>Introduction to Information Retrieval</mark>_ 





# Situation 





<!-- Start of picture text -->
Introduction to<br>Information Retrieval<br>CS276<br>Information Retrieval and Web Search<br>Chris Manning, Pandu Nayak and Prabhakar Raghavan<br>Evaluation<br><!-- End of picture text -->

- Thanks to your stellar performance in CS276, you quickly rise to VP of Search at internet retail giant nozama.com. Your boss brings in her nephew Sergey, who claims to have built a better search engine for nozama. Do you 

   - Laugh derisively and send him to rival Tramlaw Labs? 

   - Counsel Sergey to go to Stanford and take CS276? 

   - Try a few queries on his engine and say “Not bad”? 

   - … ? 

2 





_<mark>Introduction to Information Retrieval</mark>_ 

# What could you ask Sergey? 



- How fast does it index? 

   - Number of documents/hour 

   - Incremental indexing – nozama adds 10K products/day 

- How fast does it search? 

   - Latency and CPU needs for nozama’s 5 million products 

- Does it recommend related products? 

- This is all good, but it says nothing about the _quality_ of Sergey’s search 

   - You want nozama’s users to be happy with the search experience 

3 





_<mark>Introduction to Information Retrieval</mark>_ 

# Happiness: elusive to measure 



- Most common proxy: _relevance_ of search results 

- But how do you measure relevance? 

- Three elements: 

1. A benchmark document collection 

2. A benchmark suite of queries 

3. An assessment of either Relevant or Nonrelevant for each query and each document 

5 





_<mark>Introduction to Information Retrieval</mark>_ 

# How do you tell if users are happy? 



- Search returns products relevant to users 

   - How do you assess this at scale? 

- Search results get clicked a lot 

   - Misleading titles/summaries can cause users to click 

- Users buy after using the search engine 

   - Or, users spend a lot of $ after using the search engine 

- Repeat visitors/buyers 

   - Do users leave soon after searching? 

   - Do they come back within a week/month/… ? 

4 

_<mark>Introduction to Information Retrieval</mark>_ 

# So you want to measure the quality of a new search algorithm 



- Benchmark documents – nozama’s products 

- Benchmark query suite – more on this 

- Judgments of document relevance for each query 



<!-- Start of picture text -->
 Do we really need every query-doc pair?<br>Relevance<br>judgement<br>6<br><!-- End of picture text -->

1 





_<mark>Introduction to Information Retrieval</mark>_ 

# Relevance judgments 



- Binary (relevant vs. non-relevant) in the simplest case, more nuanced (0, 1, 2, 3 …) in others 

- What are some issues already? 

- 5 million times 50K takes us into the range of a quarter trillion judgments 

   - If each judgment took a human 2.5 seconds, we’d still need 10<sup>11</sup> seconds, or nearly $300 million if you pay people $10 per hour to assess 





### _<mark>Introduction to Information Retrieval</mark>_ 

# Crowd source relevance judgments? 



   - Present query-document pairs to low-cost labor on online crowd-sourcing platforms 

      - Hope that this is cheaper than hiring qualified assessors 

   - Lots of literature on using crowd-sourcing for such tasks 

   - Main takeaway – you get some signal, but the variance in the resulting judgments is very high 

- 10K new products per day 

7 





_<mark>Introduction to Information Retrieval</mark>_ 

# What else? 



8 





_<mark>Introduction to Information Retrieval</mark>_ 

# Some public test Collections 



- Still need test queries 

   - Must be germane to docs available 

   - Must be representative of actual user needs 

   - Random query terms from the documents generally not a good idea 

   - Sample from query logs if available 

- Classically (non-Web) 

   - Low query rates – not enough query logs 

   - Experts hand-craft “user needs” 

9 





_<mark>Introduction to Information Retrieval</mark>_ 

# Now we have the basics of a benchmark 



- Let’s review some evaluation measures 

   - _Precision_ 

   - _Recall_ 

   - DCG 

   - … 



<!-- Start of picture text -->
Typical<br>TREC<br>10<br><!-- End of picture text -->







_<mark>Introduction to Information Retrieval</mark>_ 

# Evaluating an IR system 



- Note: **user need** is translated into a **query** 

- Relevance is assessed relative to the **user need** **_,_** _not_ the **query** 

- E.g., Information need: _My swimming pool bottom is becoming black and needs to be cleaned._ 

- <u>Query:</u> **_pool cleaner_** 

- Assess whether the doc addresses the underlying need, not whether it has these words 

11 

12 

2 





_<mark>Introduction to Information Retrieval</mark>_ 

## Unranked retrieval evaluation: 

## Precision and Recall – recap from IIR 8/video 





_<mark>Introduction to Information Retrieval</mark>_ 

# Rank-Based Measures 



 **<u>Binary assessments</u> Precision** : fraction of retrieved docs that are relevant = P(relevant|retrieved) 

**Recall** : fraction of relevant docs that are retrieved 

- Binary relevance 

   - Precision@K (P@K) 

   - Mean Average Precision (MAP) 

   - Mean Reciprocal Rank (MRR) 

= P(retrieved|relevant) 

||Relevant|Nonrelevant|
|---|---|---|
|Retrieved|tp|fp|
|Not Retrieved|fn|tn|



   - Multiple levels of relevance 

      - Normalized Discounted Cumulative Gain (NDCG) 

- Precision P = tp/(tp + fp) 

- Recall R = tp/(tp + fn) 13 





_<mark>Introduction to Information Retrieval</mark>_ 

# Precision@K 





_<mark>Introduction to Information Retrieval</mark>_ 

# A precision-recall curve 



- Set a rank threshold K 

- Compute % relevant in top K 

- Ignores documents ranked lower than K 



- Ex: 

   - Prec@3 of 2/3 

   - Prec@4 of 2/4 

   - Prec@5 of 3/5 

- In similar fashion we have Recall@K 





### _<mark>Introduction to Information Retrieval</mark>_ 

# Mean Average Precision 



<!-- Start of picture text -->
1.0<br>0.8<br>0.6<br>0.4<br>0.2<br>0.0<br>0.0 0.2 0.4 0.6 0.8 1.0<br>Recall<br>16<br>Precision<br><!-- End of picture text -->





_<mark>Introduction to Information Retrieval</mark>_ 

# Average Precision 



- Consider rank position of each **_relevant_** doc  K1, K2, … KR 

- Compute Precision@K for each K1, K2, … KR 

- Average precision = average of P@K 

- Ex:                    has AvgPrec of 1  1  2  3   .076 3  1 3 5  

- MAP is Average Precision across multiple queries/rankings 





3 





_<mark>Introduction to Information Retrieval</mark>_ 

# MAP 











_<mark>Introduction to Information Retrieval</mark>_ 

# **BEYOND BINARY RELEVANCE** 





### _<mark>Introduction to Information Retrieval</mark>_ 

# Mean average precision 



- If a relevant document never gets retrieved, we assume the precision corresponding to that relevant doc to be zero 

- MAP is macro-averaging: each query counts equally 

- Now perhaps most commonly used measure in research papers 

- Good for web search? 

- MAP assumes user is interested in finding many relevant documents for each query 

- MAP requires many relevance judgments in text collection 





### _<mark>Introduction to Information Retrieval</mark>_ 



<!-- Start of picture text -->
fair<br>fair<br>Good<br><!-- End of picture text -->

21 





_<mark>Introduction to Information Retrieval</mark>_ 

# Discounted Cumulative Gain 



- Popular measure for evaluating web search and related tasks 

- Two assumptions: 

   - Highly relevant documents are more useful than marginally relevant documents 

   - the lower the ranked position of a relevant document, the less useful it is for the user, since it is less likely to be examined 





### _<mark>Introduction to Information Retrieval</mark>_ 

# Discounted Cumulative Gain 



- Uses _graded relevance_ as a measure of usefulness, or _gain,_ from examining a document 

- Gain is accumulated starting at the top of the ranking and may be reduced, or _discounted_ , at lower ranks 

- Typical discount is 1/log _(rank)_ 

   - With base 2, the discount at rank 4 is 1/2, and at rank 8 it is 1/3 

4 





_<mark>Introduction to Information Retrieval</mark>_ 

# Summarize a Ranking: DCG 



- What if relevance judgments are in a scale of [0,r]? r>2 

- Cumulative Gain (CG) at rank n 

   - Let the ratings of the n documents be r1, r2, …rn (in ranked order) 

   - CG = r1+r2+…rn 

- Discounted Cumulative Gain (DCG) at rank n 

   - DCG = r1 + r2/log22 + r3/log23 + … rn/log2n 

      - We may use any base for the logarithm 





_<mark>Introduction to Information Retrieval</mark>_ 

# Discounted Cumulative Gain 



- _DCG_ is the total gain accumulated at a particular rank _p_ : 



- Alternative formulation: 



- used by some web search companies 

- emphasis on retrieving highly relevant documents 

25 





_<mark>Introduction to Information Retrieval</mark>_ 

# DCG Example 



- 10 ranked documents judged on 0-3 relevance scale: 3, 2, 3, 0, 0, 1, 2, 2, 3, 0 

- discounted gain: 

   - 3, 2/1, 3/1.59, 0, 0, 1/2.59, 2/2.81, 2/3, 3/3.17, 0 = 3, 2, 1.89, 0, 0, 0.39, 0.71, 0.67, 0.95, 0 

- DCG: 

   - 3, 5, 6.89, 6.89, 6.89, 7.28, 7.99, 8.66, 9.61, 9.61 





_<mark>Introduction to Information Retrieval</mark>_ 

# Summarize a Ranking: NDCG 



- Normalized Discounted Cumulative Gain (NDCG) at rank _n_ 

   - Normalize DCG at rank _n_ by the DCG value at rank _n_ of the ideal ranking 

   - The ideal ranking would first return the documents with the highest relevance level, then the next highest relevance level, etc 

- Normalization useful for contrasting queries with varying numbers of relevant results 

- NDCG is now quite popular in evaluating Web search 28 





_<mark>Introduction to Information Retrieval</mark>_ 

# NDCG - Example 













<!-- Start of picture text -->
Ground Truth  Ranking Function1  Ranking Function2<br>i  Document  Document  Document<br>Order  ri  Order  ri  Order  ri<br>1  d4  2  d3  2  d3  2<br>2  d3  2  d4  2  d2  1<br>3  d2  1  d2  1  d4  2<br>4  d1  0  d1  0  d1  0<br>NDCGGT=1.00 NDCGRF1=1.00  NDCGRF2=0.9203<br>DCGGT  2     log22 2  log12 3  log02 4     .46309<br>DCGRF 1  2     log22 2  log12 3  log02 4     .46309<br>DCGRF 2  2     log12 2  log22 3  log02 4     .42619<br>MaxDCG  DCGGT  .46309<br><!-- End of picture text -->





_<mark>Introduction to Information Retrieval</mark>_ 

## What if the results are not in a list? 



- Suppose there’s only one Relevant Document 

- Scenarios: 

   - known-item search 

   - navigational queries 

   - looking for a fact 

- Search duration ~ Rank of the answer 

   - measures a user’s effort 

30 

5 





### _<mark>Introduction to Information Retrieval</mark>_ 

# Mean Reciprocal Rank 





_<mark>Introduction to Information Retrieval</mark>_ 

# Human judgments are 



- Consider rank position, K, of first relevant doc  Could be – only clicked doc 

      - Expensive 

      - Inconsistent 

         - Between raters 

   - 1 

- Reciprocal Rank score = _K_ 

- MRR is the mean RR across multiple queries 

   - Over time 

- Decay in value as documents/query mix evolves 

- Not always representative of “real users” 

   - Rating vis-à-vis query, vs underlying need 

- So – what alternatives do we have? 

32 

### _<mark>Introduction to Information Retrieval</mark>_ 





_<mark>Introduction to Information Retrieval</mark>_ 





# What do clicks tell us? 



# **USING USER CLICKS** 

33 





### _<mark>Introduction to Information Retrieval</mark>_ 

# Relative vs absolute ratings 



















35 



<!-- Start of picture text -->
# of clicks received<br>34<br><!-- End of picture text -->





### _<mark>Introduction to Information Retrieval</mark>_ 

# Pairwise relative ratings 



- Pairs of the form: DocA better than DocB for a query 

   - Doesn’t mean that DocA relevant to query 

- Now, rather than assess a rank-ordering wrt per-doc relevance assessments 

- Assess in terms of conformance with historical pairwise preferences recorded from user clicks 

- BUT! 

- Don’t learn and test on the same ranking algorithm  I.e., if you learn historical clicks from nozama and compare Sergey vs nozama on this history … 

36 

6 





_<mark>Introduction to Information Retrieval</mark>_ 

# Interleaved docs (Joachims 2002) 



- One approach is to obtain pairwise orderings from results that interleave two ranking engines A and B 

### _<mark>Introduction to Information Retrieval</mark>_ 

# Comparing two rankings to a baseline ranking 



- Given a set of pairwise preferences _P_ 

- We want to measure two rankings _A_ and _B_ 

- Define a proximity measure between _A_ and _P_ 

|Top From A|Top From B|
|---|---|
|Top From B|Top From A|
|2<sup>nd</sup>From A|2<sup>nd</sup>From B|
|2<sup>nd</sup>From B|2<sup>nd</sup>From A|
|3<sup>rd</sup>From A|3<sup>rd</sup>From B|
|3<sup>rd</sup>From B|3<sup>rd</sup>From A|



37 





_<mark>Introduction to Information Retrieval</mark>_ 

# Kendall tau distance 



- Let X be the number of agreements between a ranking (say _A_ ) and _P_ 

- Let Y be the number of disagreements 

   - And likewise, between _B_ and _P_ 

- Want to declare the ranking with better proximity to be the winner 

- Proximity measure should reward agreements with _P_ and penalize disagreements 

38 





_<mark>Introduction to Information Retrieval</mark>_ 

# Critique of additive relevance 



   - Relevance vs Marginal Relevance 

      - A document can be redundant even if it is highly relevant  Duplicates 

         - The same information from different sources 

- Then the Kendall tau distance between _A_ and _P_ is 

- (X-Y)/(X+Y) 

- Say P = {(1,2), (1,3), (1,4), (2,3), (2,4), (3,4))} and A=(1,3,2,4) 

- Then X=5, Y=1 … 

- (What are the minimum and maximum possible values of the Kendall tau distance?) 

39 





_<mark>Introduction to Information Retrieval</mark>_ 

# Beyond measuring lists 



- Marginal relevance is a better measure of utility for the user 

   - But harder to create evaluation set 

   - See Carbonell and Goldstein (1998) 

- Pushes us to assess a _slate_ of results, rather than to sum relevance over individually assessed results 

   - Raters shown two lists, and asked to pick the better one 

   - Reminiscent of interleaved doc idea we just saw 

40 





_<mark>Introduction to Information Retrieval</mark>_ 

# Facts/entities (what happens to clicks?) 



- Results for a query don’t have to be presented as a list of docs 

- Using facts/entities as evaluation unit can more directly measure true recall 

- Also related is seeking diversity in first page results 

   - See **<u>Diversity in Document Retrieval</u>** workshops 

41 

42 

7 

_<mark>Introduction to Information Retrieval</mark>_ 





# A/B testing at web search engines 



- Purpose: Test a single innovation 

- Prerequisite: You have a large search engine up and running. 

- Have most users use old system 

- Divert a small proportion of traffic (e.g., 1%) to the new system that includes the innovation 

- Evaluate with an “automatic” measure like clickthrough on first result 

- Now we can directly see if the innovation does improve user happiness. 

- Probably the evaluation methodology that large search engines trust most 

- In principle less powerful than doing a multivariate regression analysis, but easier to understand 

43 





_<mark>Introduction to Information Retrieval</mark>_ 

# Recap 



- Benchmarks consist of 

   - Document collection 

   - Query set 

   - Assessment methodology 

- Assessment methodology can use raters, user clicks, or a combination 

   - These get quantized into a _goodness measure_ – Precision/NDCG etc. 

   - Different engines/algorithms compared on a benchmark together with a goodness measure 

44 

8 

