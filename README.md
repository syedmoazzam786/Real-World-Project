# Real-world AI and data science notebooks

Explore 27 Jupyter notebooks covering data analysis, machine learning, vision and language models. Use the included Python tool to identify imports and data files before opening a notebook.

## Try a chatbot in your browser

[Open the routing lab in Colab](https://colab.research.google.com/github/syedmoazzam786/Real-World-Project/blob/main/Chatbot_Routing_Lab.ipynb) or [read the notebook](./Chatbot_Routing_Lab.ipynb). Run the cells in order. The lab uses ten synthetic English, Hindi and Hinglish messages. No API key, data download or extra Python packages are required. Compare accuracy and automation coverage, then find the cancellation request that goes to the wrong queue.

[Report an example that fails](https://github.com/syedmoazzam786/Real-World-Project/issues/new?title=Routing%20lab%20example&body=Synthetic%20message%3A%20%0AExpected%20route%3A%20%0AObserved%20route%3A%20%0APython%20version%3A%20). Use invented messages only. Please omit customer details, real conversations and API keys.

**More starting points** · [Titanic EDA](./Titanic_EDA_Project.ipynb) for exploratory analysis · [Customer segmentation](./5_Smart_Segmentation_Unlocking_Customer_Personas_with_AI%20%281%29.ipynb) for clustering · [Object detection](./11_Real_World_Computer_Vision_Building_a_Object_Detector.ipynb) for vision · [Retrieval-augmented chatbot](./18_Chat_with_Your_Knowledge_Base_Building_a_Powerful_RAG_Chatbot.ipynb) for retrieval

## Inspect a notebook offline

The inspector uses Python 3.10+ and its standard library. It reads notebook JSON and parses Python syntax without running cells, downloading data or installing packages.

```sh
git clone https://github.com/syedmoazzam786/Real-World-Project.git
cd Real-World-Project
python notebook_check.py Titanic_EDA_Project.ipynb
python notebook_check.py . --json
```

Example output for the first notebook command:

```text
Titanic_EDA_Project.ipynb (9 code cells)
  imports: ["matplotlib", "numpy", "pandas", "seaborn", "ydata_profiling"]
  data_files: ["Titanic-Dataset.csv"]
  dynamic_reads: 0
  skipped_cells: []
```

For your own files, pass a notebook or a directory. Directory scans cover the top level only. Exit code 2 means empty directory, invalid input or a read error.

- **imports** lists top-level import names outside the standard library. Package names can differ, e.g. `sklearn` comes from `scikit-learn`.
- **data_files** lists literal basenames from calls named `read_csv`, `read_excel`, `read_json` or `read_parquet`. Paths are neither opened nor checked for availability.
- **dynamic_reads** counts those calls where the input cannot be resolved as a string literal.
- **skipped_cells** gives one-based cell positions for cell magics and unparseable Python. Standalone shell and line magic commands are ignored. Inspect these manually. Dynamic imports, other data loaders and external services may be missed.

## Run your first analysis

For [Titanic EDA](./Titanic_EDA_Project.ipynb), create an isolated environment with Python 3.11:

```sh
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# On macOS or Linux use: source .venv/bin/activate
python -m pip install jupyterlab pandas numpy matplotlib seaborn ydata-profiling
python -m jupyter lab
```

Supply your own authorized copy of `Titanic-Dataset.csv` beside the notebook or edit the first CSV read. For [Heart disease visualization](./Data_visualization_on_Heart_disease_EDA.ipynb), replace the Google Drive path with your local path to `heart.csv`. Neither dataset is bundled. Package versions are unpinned and notebook execution depends on external files. Review cells before running them, particularly shell commands and paid API calls. Keep credentials and private data out of notebook outputs.

## Notebook index

### Exploration

- [Titanic survival and data storytelling](./1_%281%29_Data_Storytelling__Analysing_Survival_on_the_Titanic.ipynb)
- [Netflix content strategy](./2_Cracking_the_Code_An_Inside_Look_at_Netflix%27s_Content_Strategy.ipynb)

### Prediction and segmentation

- [Housing market trends](./3_Predicting_Housing_Market_Trends_with_AI%20%281%29.ipynb)
- [Heart disease prediction](./4_AI_in_Healthcare_Building_a_Life_Saving_Heart_Disease_Predictor%20%281%29.ipynb)
- [Customer segmentation](./5_Smart_Segmentation_Unlocking_Customer_Personas_with_AI%20%281%29.ipynb)
- [Store sales forecasting](./6_Predicting_Future_Store_Sales_with_AI%20%281%29.ipynb)
- [Customer churn and feature transformation](./7_Preventing_Customer_Churn_with_Feature_Transformation%20%281%29.ipynb)

### Vision, language and forecasting

- [Digit recognition](./8_Vision_AI_Fundamentals_Building_a_Digit_Recognizer_from_Scratch.ipynb)
- [Advanced vision](./9_Advanced_Vision.ipynb)
- [Hugging Face pipelines](./10_The_AI_Swiss_Army_Knife_One_Line_Solutions_with_Hugging_Face_Pipelines.ipynb)
- [Object detection](./11_Real_World_Computer_Vision_Building_a_Object_Detector.ipynb)
- [Deep learning for time series](./12_Next_Gen_Forecasting_Applying_Deep_Learning_to_Time_Series_Data.ipynb)
- [GPT text generation](./13_Build_Your_Own_GPT_Creating_a_Custom_Text_Generation_Engine.ipynb)

### Applied AI

- [Market analysis](./14%20data%20analysis%20market_analysis.ipynb)
- [Natural language to SQL](./15_Talk_to_Your_Data_Building_a_Natural_Language_to_SQL_Generator.ipynb)
- [Document OCR](./16_Intelligent_Document_Automation_Building_a_Smart_OCR_Bot.ipynb)
- [Image search](./17_Build_your_own_Intelligent_Image_Search_Engine.ipynb)
- [Retrieval-augmented chatbot](./18_Chat_with_Your_Knowledge_Base_Building_a_Powerful_RAG_Chatbot.ipynb)

### Agents and workflows

- [Market research agents](./19_Autonomous_Market_Analyst_Building_AI_Agents_for_Deep_Research.ipynb)
- [Background verification and diligence](./20_Background_Verification_and_Diligence.ipynb)
- [Newsletter pipeline with n8n](./21_Building_an_AI_Powered_Newsletter_Pipeline_on_n8n.ipynb)

### Additional data analyses

- [Black Friday sales](./Black_Friday_Sales_Data_Analysis.ipynb)
- [Heart disease visualization](./Data_visualization_on_Heart_disease_EDA.ipynb)
- [GDP analysis](./GDP_ANALYSIS_.ipynb)
- [Titanic EDA](./Titanic_EDA_Project.ipynb)
- [Sugarcane production](./project_sugarcane_production.ipynb)

## Tests and contributions

Run `python -m unittest -v test_notebook_check` from the repository root. Tests use temporary synthetic notebooks and require no data downloads.

To report a reproducibility issue, include the notebook name, cell number, Python version and sanitized error. For a new data loader, add a minimal test with synthetic paths and document any detection limits. Clear sensitive outputs before submitting a change.

The [MIT license for the inspector](LICENSE-inspector.txt) covers only `notebook_check.py` and `test_notebook_check.py`. Check permissions separately for notebooks, datasets and models.
