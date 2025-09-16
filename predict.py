import pandas as pd
import pickle
def predict_cancer_outcome(
    age, num_partners, first_intercourse, num_pregnancies, smokes,
    packs_per_year, hormonal_contraceptives, contraceptives_years, stds,
    stds_hpv, stds_diagnosis, dx_cin, dx_hpv, schiller
):
    # Convert "yes"/"no" to 1/0 if applicable
    mapping = {"yes": 1, "no": 0}
    smokes = mapping.get(smokes.lower(), smokes) if isinstance(smokes, str) else smokes
    hormonal_contraceptives = mapping.get(hormonal_contraceptives.lower(), hormonal_contraceptives) if isinstance(hormonal_contraceptives, str) else hormonal_contraceptives
    stds = mapping.get(stds.lower(), stds) if isinstance(stds, str) else stds
    stds_hpv = mapping.get(stds_hpv.lower(), stds_hpv) if isinstance(stds_hpv, str) else stds_hpv
    dx_cin = mapping.get(dx_cin.lower(), dx_cin) if isinstance(dx_cin, str) else dx_cin
    dx_hpv = mapping.get(dx_hpv.lower(), dx_hpv) if isinstance(dx_hpv, str) else dx_hpv

    # Prepare the input data as a single-row DataFrame
    input_data = pd.DataFrame([[
        age, num_partners, first_intercourse, num_pregnancies, smokes,
        packs_per_year, hormonal_contraceptives, contraceptives_years, stds,
        stds_hpv, stds_diagnosis, dx_cin, dx_hpv, schiller
    ]], columns=[
        "Age", "Number of sexual partners", "First sexual intercourse",
        "Num of pregnancies", "Smokes", "Smokes (packs/year)",
        "Hormonal Contraceptives", "Hormonal Contraceptives (years)", "STDs",
        "STDs:HPV", "STDs: Number of diagnosis", "Dx:CIN", "Dx:HPV", "Schiller"
    ])

    # Convert all columns to numeric if they are not already
    input_data = input_data.apply(pd.to_numeric, errors='coerce')

    # Define the model file paths
    model_files = {
        "Logistic Regression": "pickels/logistic_regression.pkl",
        "Decision Tree": "pickels/decision_tree.pkl",
        "Random Forest": "pickels/random_forest.pkl",
        "SVM": "pickels/svm.pkl",
        "XGBoost": "pickels/xgboost.pkl",
    }

    # Dictionary to store predictions
    predictions = {}

    # Load each model and make predictions
    for model_name, model_file in model_files.items():
        try:
            with open(model_file, "rb") as f:
                model = pickle.load(f)
            # Predict using the model
            predictions[model_name] = model.predict(input_data)[0]
        except Exception as e:
            predictions[model_name] = f"Error: {e}"

    return predictions
# result = predict_cancer_outcome(
#     age=25, num_partners=3, first_intercourse=18, num_pregnancies=2, 
#     smokes="no", packs_per_year=0, hormonal_contraceptives="yes", 
#     contraceptives_years=5, stds="no", stds_hpv="no", stds_diagnosis=0, 
#     dx_cin="no", dx_hpv="no", schiller=0.8
# )

# print(result)

def evaluate_safety(model_outputs):
    """
    Evaluates safety based on the percentage of 0s in the input dictionary.

    Parameters:
        model_outputs (dict): A dictionary where keys are model names and values are 0 or 1.

    Returns:
        str: A message about the safety level based on the input values.
    """
    # Count the number of 0s
    zero_count = list(model_outputs.values()).count(0)
    total_models = len(model_outputs)

    # Calculate percentage of 0s
    zero_percentage = (zero_count / total_models) * 100

    # Determine safety level
    if zero_count == 5:
        return "100% Safe."
    elif zero_count == 4:
        return "80% Safe."
    elif zero_count == 3:
        return "Getting hospital best advice is recommended."
    else:
        return "Check the hospital immediately.Better to be cautious."

