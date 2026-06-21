# Pedestrian Safety & Smartphone Convergence Study

This repository contains a data-driven historical analysis examining the convergence of pedestrian safety, vehicle sizes, fleet composition, and smartphone adoption in the United States from 1980 to 2024.

The project models and visualizes the relationship between the rising rates of U.S. pedestrian fatalities and several key historical indicators:
*   **Physical dimensions of vehicles** (curb weight and front-end hood height).
*   **Fleet size of SUVs and light trucks** on the road.
*   **Smartphone adoption rates** following the iPhone launch.

---

## Data Sources

The underlying data has been synthesized from the following primary sources:

*   **Pedestrian Fatality Data:**
    *   [NHTSA Fatality Analysis Reporting System (FARS)](https://www.nhtsa.gov/crash-data-systems/fatality-analysis-reporting-system): The federal database tracking fatal motor vehicle crashes.
    *   [Governors Highway Safety Association (GHSA)](https://www.ghsa.org/): For state-level preliminary pedestrian fatality reporting.
*   **Vehicle Specifications & Fleet Dynamics:**
    *   [EPA Automotive Trends Report](https://www.epa.gov/automotive-trends/data-automotive-trends-report): Historical curb weight and specifications of light trucks and SUVs.
    *   [Bureau of Transportation Statistics (BTS) Table 1-11](https://www.bts.gov/content/number-us-aircraft-vehicles-vessels-and-other-conveyances): Registered vehicles tracking the market shift to light trucks.
*   **Vehicle Height & Geometry Studies:**
    *   [Insurance Institute for Highway Safety (IIHS)](https://www.iihs.org/): Research demonstrating the risk of taller front-end geometries (leading-edge height) on pedestrian survivability.
*   **Smartphone Adoption:**
    *   [Pew Research Center Mobile & Internet Fact Sheets](https://www.pewresearch.org/): Historical surveys tracking the rise of smartphones.

---

## Installation & Setup

Ensure you have Python 3.x installed. Then, follow these steps to run the analysis:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/jaymasl/pedestrian-smartphone.git
    cd pedestrian-smartphone
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the analysis script:**
    ```bash
    python script.py
    ```

---

## Outputs

Running the script produces the following outputs:

1.  **`unified_pedestrian_safety_study.csv`**: A consolidated dataset aligning all variables by year.
2.  **`master_convergence_comprehensive_chart.png`**: A multi-axis chart showing the convergence of vehicle size, smartphone adoption, and pedestrian deaths over time.

### Visualization

![Master Convergence Chart](master_convergence_comprehensive_chart.png)

