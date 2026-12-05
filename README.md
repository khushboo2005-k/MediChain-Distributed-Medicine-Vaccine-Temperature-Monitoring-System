# MediChain-Distributed-Medicine-Vaccine-Temperature-Monitoring-System
A Distributed Medicine &amp; Vaccine Temperature Monitoring System using Python, Multiprocessing, Streamlit, and Fault Tolerance Simulation to monitor temperature readings across multiple medical storage nodes.
# MediChain – A Distributed Medicine & Vaccine Temperature Monitoring System

## Project Overview

MediChain is a distributed temperature monitoring system designed to monitor medicine and vaccine storage conditions across multiple medical locations. It uses Python, multiprocessing, and Streamlit to process temperature readings, identify abnormal conditions, and display monitoring results through an interactive dashboard.

## Project Links

- **Google Colab Notebook:** [Open Notebook](https://colab.research.google.com/drive/1nGA9LjYOVZdLlvoRhk0XjzoUSuhRLCLY?usp=sharing)
- **Live Dashboard:** [Open MediChain Dashboard](https://flame-sister-strongly.ngrok-free.dev/)

## Key Features

- Temperature monitoring across four distributed nodes.
- Detection of normal and abnormal temperature readings.
- Sequential and parallel processing comparison.
- Interactive Streamlit dashboard.
- Node-wise temperature monitoring and summary.
- Fault tolerance simulation.
- Performance visualization using charts.

## Monitoring Nodes

| Node | Location |
|---|---|
| NODE_01 | Karachi Pharmacy |
| NODE_02 | Hyderabad Clinic |
| NODE_03 | Lahore Hospital |
| NODE_04 | Sukkur Medical Store |

## Temperature Classification

| Temperature | Status |
|---|---|
| Below 2°C | LOW ALERT |
| 2°C – 8°C | NORMAL |
| Above 8°C | HIGH ALERT |

*Note: The 2–8°C range is used for project demonstration. Actual storage requirements depend on the specific medicine or vaccine manufacturer's guidelines.*

## Performance Evaluation

The project compares sequential and parallel processing.

| Processing Method | Execution Time |
|---|---:|
| Sequential | 0.000191 seconds |
| Parallel | 0.034018 seconds |

**Speedup:** 0.01x

For this small dataset, sequential processing was faster because multiprocessing introduces additional overhead.

## Fault Tolerance Simulation

The project includes a simulated node failure scenario. NODE_03 is marked as failed, while the dashboard displays a backup monitoring activation message.

*This is a demonstration of fault detection and backup monitoring status, not a real automatic failover mechanism.*

## Technologies Used

- Python
- Pandas
- Multiprocessing
- Streamlit
- Plotly
- Google Colab
- CSV

## System Architecture

1. Temperature readings are generated for four monitoring nodes.
2. The dataset is processed using Python.
3. Sequential and parallel processing times are compared.
4. Temperature readings are classified into normal and alert categories.
5. Results are displayed through the Streamlit dashboard.
6. A simulated node failure is demonstrated.

## Project Structure

```text
MediChain/
├── README.md
├── app.py
├── medichain.py
├── medichain_dataset.csv
├── performance_results.csv
└── screenshots/
    ├── dashboard.png
    ├── temperature_alerts.png
    ├── performance_comparison.png
    └── fault_tolerance.png
```

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/khushboo2005-k/MediChain-Distributed-Medicine-Vaccine-Temperature-Monitoring-System.git
```

Navigate to the project folder:

```bash
cd MediChain-Distributed-Medicine-Vaccine-Temperature-Monitoring-System
```

Install dependencies:

```bash
pip install pandas streamlit plotly
```

Run the dashboard:

```bash
streamlit run app.py
```

## Future Enhancements

- Real-time IoT sensor integration.
- Cloud-based data storage.
- Automated SMS and email alerts.
- Real distributed node communication.
- Automatic backup and failover mechanisms.

## Disclaimer

MediChain is an academic demonstration project using simulated temperature readings. It is not a certified medical monitoring system.

---

**MediChain – Smarter Temperature Monitoring Through Distributed Computing.**
