# IMPORT REQUIRED PACKAGES
import pandas as pd
from scipy.stats import chi2_contingency, chi2


def main() -> None:
    print("Hello from main.py!")

    # IMPORT DATA
    campaign_data = pd.read_excel("grocery_database.xlsx", sheet_name="campaign_data")

    # FILTER DATA
    campaign_data = campaign_data.loc[campaign_data["mailer_type"] != "Control"]

    # SUMMARIZE TO GET OBSERVED FREQUENCIES
    observed_values = pd.crosstab(
        campaign_data["mailer_type"], campaign_data["signup_flag"]
    ).values

    mailer1_signup_rate = 123 / (123 + 252)
    mailer2_signup_rate = 127 / (127 + 209)
    print("Mailer1 signup rate:", mailer1_signup_rate)
    print("Mailer2 signup rate:", mailer2_signup_rate)

    # STATE HYPOTHESIS & SET ACCEPTANCE CRITERIA
    null_hypothesis = "There is no relationship between mailer type and signup rate. They are mutually independent"
    alternate_hypothesis = "There is a relationship between mailer type and signup rate. They are not independent"
    acceptance_criteria = 0.05

    # CALCULATE EXPECTED FREQUENCIES & CHI SQUARE STATISTICS
    chi_statistic, p_value, dof, expected_values = chi2_contingency(
        observed_values, correction=False
    )
    print("chi_statistic: ", chi_statistic)
    print("p_value: ", p_value)

    # FIND THE CRITICAL VALUE FOR OUR TEST
    critical_value = chi2.ppf(1 - acceptance_criteria, dof)
    print("critical_value: ", critical_value)

    # PRINT THE RESULT (Chi-square statistics)
    if chi_statistic > critical_value:
        print(
            f"As our chi-square statistic of {chi_statistic} is higher than our critical value of {critical_value} - we reject the null hypothesis and conclude that:{alternate_hypothesis}"
        )
    else:
        print(
            f"As our chi-square statistic of {chi_statistic} is less than our critical value of {critical_value} - we retain the null hypothesis and conclude that:{null_hypothesis}"
        )

    # PRINT THE RESULT (based on p-value)

    if p_value <= acceptance_criteria:
        print(
            f"As our p-value of {p_value} is lower than our acceptance_criteria of {acceptance_criteria} - we reject the null hypothesis, and conclude that: {alternate_hypothesis}"
        )
    else:
        print(
            f"As our p-value of {p_value} is higher than our acceptance_criteria of {acceptance_criteria} - we retain the null hypothesis, and conclude that: {null_hypothesis}"
        )


if __name__ == "__main__":
    main()
