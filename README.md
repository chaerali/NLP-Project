# Unveiling Misogyny in Music Over Time

**Has misogyny in Italian and English song lyrics grown since 1960, and does the public reward it?**

*NLP group project (Group 8), MSc Data Science & Business Analytics, Università Bocconi.*  
*Team: Ali Chaer, Claudio Leonelli, Sofia Maselli, Alfredo Mauri, Sviatoslav Mohyletskyi.*

## At a glance

- **Data:** about 3 million Italian and English songs (1960–2022) from a 5-million-text Genius corpus on Kaggle. We sampled the top 2,000 songs per year for each language, plus 500 random English songs per year from the top quartile by views.
- **Models:** the `MilaNLProc/bert-base-uncased-ear-misogyny` classifier and its Italian counterpart, benchmarked against our own fine-tune on the AMI tweet dataset. We added zero-shot classification of the *type* of misogyny (objectification, violence, discrimination, harassment, stereotyping) and topic modelling by decade.
- **Findings:**
  - The share of songs classified as misogynistic **rose sharply in recent years**, peaking above **8% of a year's output** in both languages.
  - The rise tracks the **growth of rap**.
  - Misogynistic songs drew **fewer** views on average once views were adjusted for release year.

## 1. Project Introduction and Aim

This project explores the presence and evolution of misogyny in song lyrics across different genres and time periods. The analysis focuses on Italian and English music and aims to identify prevalence, patterns, types of misogyny, and changes over time.

The project uses popular and randomly selected lyrics to examine whether language, time period, genre, popularity, and other cultural factors are associated with misogynistic content. It is based on the following project report and notebooks:

- `NLP project.docx`
- `notebooks/pre_processing.ipynb`
- `notebooks/topic_modeling.ipynb`
- `notebooks/model.ipynb`
- `notebooks/charts.ipynb`

## 2. Data Used

The source dataset was retrieved from Kaggle and contains approximately five million lyrics and texts scraped from Genius. It includes songs, books, and poems from multiple epochs and languages.

The project filtered the dataset to:

- Song lyrics rather than miscellaneous text.
- Italian and English lyrics.
- Songs released between 1960 and 2022.
- The resulting working corpus contained approximately three million songs.

Three datasets were created:

- The 2,000 most popular Italian songs per year, or all available songs in years with fewer than 2,000 Italian entries.
- The 2,000 most popular English songs per year.
- 500 English songs per year randomly selected from songs in the top 25% by views.

The third dataset was used to study possible correlations between popularity and misogynistic content. Song views were adjusted using 2022 as a reference year so that view counts could be compared across periods.

Text preprocessing removed section labels and square-bracket annotations, escape characters, repeated choruses, and empty spaces or lines. For model input, some lyrics exceeding the available text limit were truncated to the first 1,400 characters.

## 3. Models and Methods Used

Because the music data did not have pre-labeled misogyny classes, the project used a pre-trained Hugging Face classifier:

- `MilaNLProc/bert-base-uncased-ear-misogyny`
- The Italian-tuned version of the model was used for Italian songs.

The model was fine-tuned on the Automatic Misogyny Identification tweet dataset. A subset of 500 tweets was used due to computational constraints, and the fine-tuned model was compared with the selected pre-trained model. The project reports that the pre-trained Hugging Face model performed better and that the two models mostly produced the same classifications on a subset of song lyrics.

The project therefore used the pre-trained model to classify the larger song corpus. It then used zero-shot classification for the misogynistic subset, with labels such as:

- Objectification
- Violence
- Discrimination
- Harassment
- Stereotyping

The same labels were translated into Italian for the Italian dataset.

The project also performed topic modeling independently on the popular Italian and English datasets, dividing each by decade and assigning five topic labels per decade based on notebook results.

## 4. Project Conclusions

The project found a significant rise in the percentage of misogynistic content in both Italian and English music in recent years, with peaks above 8% of songs produced in a given year being classified as misogynistic.

The report links this increase to the growth of rap music, whose production increased substantially and which contains higher levels of misogyny than some other genres. The top 20 English artists by the percentage of misogynistic songs were mostly associated with rap, although the list also included women artists; in the latter cases, the model could classify songs because of misogynistic featured male vocals that could not be separated programmatically.

The adjusted-view analysis found that misogynistic songs had fewer average views than non-misogynistic songs. This suggests that the public did not necessarily find misogynistic content more appealing or entertaining.

The main limitation is contextual classification error. False positives can occur when a particular word triggers the model regardless of intent or context. False negatives can occur when misogyny is implicit. The Italian model also faced dialect and standard-language issues, and the tweet training context differs from song lyrics. The report concludes that the English analysis is valuable despite these limitations and recommends manual song labeling and larger fine-tuning datasets for future work.

## Running Locally

1. Install dependencies: `python -m pip install -r requirements.txt`
2. Download the two Hugging Face models: `python download_models.py`
3. Verify intermediate datasets: `python verify_inputs.py`
4. Start with `notebooks/pre_processing.ipynb`, then run `topic_modeling.ipynb`, `model.ipynb`, and `charts.ipynb` as needed.

The original Kaggle/Genius corpus and several intermediate CSV files are not committed. The model notebook will now stop with a clear file-not-found message if `English_top_2000.csv` or `Canzoni_Italiane_2000.csv` is missing. Restore those source files or regenerate them with the preprocessing notebook.
