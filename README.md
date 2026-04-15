# Quality-and-defect-Reduction
Q1: EXCEL 
Create DefectRate = DefectCount / ProductionUnits. Build a plant-wise and 
machine-wise defect performance report (pivot) and identify top 15 machines 
by average DefectRate. 
 
Q2: EXCEL 
Build a quality monitoring sheet: daily DefectCount trend per Plant, 7-day 
rolling average, and conditional formatting to flag days where DefectCount > 
plant daily average + 2 std. 
 
Q3: SQL 
Compute (a) daily DefectCount and DefectRate per Plant, and (b) rolling 7-day 
average of DefectRate per Plant. 
 
Q4: SQL 
Create view quality_hotspots_2025 listing MachineID and Plant where average 
DefectRate is in top 10% within that plant, including their avg 
Temperature/Vibration/Pressure. 
 
Q5: PYTHON 
Regression: predict DefectRate (or DefectCount) from sensor variables + 
EnergyConsumption + ProductionUnits. Include feature importance. 
 
Q6: PYTHON 
Clustering: cluster MachineID based on mean DefectRate, mean Vibration, 
mean Temperature, mean Pressure. Label clusters as “High Defect / High 
Vibration” etc. Output cluster summary. 
 
Q7: POWER BI 
Quality dashboard: DefectRate by Plant, Top defect machines, trend line of 
daily defects, slicers for Plant and MachineID. 
 
Q8:  POWER BI 
Root-cause exploration page: scatter plot Vibration vs DefectRate with bubble 
size = ProductionUnits and color by Plant; add tooltip with 
Temperature/Pressure.
