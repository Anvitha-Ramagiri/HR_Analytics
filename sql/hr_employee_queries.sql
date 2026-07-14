 
use hr_analytics;

#1.View Complete Dataset
SELECT * FROM hr_employee;

#2.Total Employees
Select Count(*) as TotalEmployees 
From hr_employee;

#3.Total Attrition
Select Count(*) as AttritionCount 
From hr_employee 
Where Attrition = 'Yes'; 

#4.Attrition Rate 
Select
ROUND(
SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)
*100/COUNT(*),2) AS AttritionRate
From hr_employee; 

#5.Employees by Department 
Select Department,Count(*) as Employees 
From hr_employee
Group By Department
order by Employees Desc;

#6.Employees by Gender
Select Gender,Count(*) as Employees
From hr_employee
Group By Gender; 

#7.Employees by Job Role
Select JobRole,Count(*) as Employees
From hr_employee 
Group By JobRole 
Order By Employees Desc; 

#8.Employees by Marital Status 
Select MaritalStatus,COUNT(*) AS Employees
From hr_employee
Group By MaritalStatus; 

#9.Employees Working Overtime
Select Overtime,count(*) as Employees
From hr_employee
Group By Overtime; 

#10.Average Employee Age
Select Round(avg(Age),2) as AverageAge
From hr_employee; 

#11.Youngest Employee
Select Min(Age) as YoungestEmployee
From hr_employee; 

#12.Oldest Employee
Select Max(Age) as OldestAge
From hr_employee; 

#13.Average Salary
Select Round(Avg(MonthlyIncome),2) as AverageSalary
From hr_employee; 

#14.Highest Salary
Select Max(MonthlyIncome) as HighestSalary
From hr_employee; 

#15.Lowest Salary
Select Min(MonthlyIncome) as LowestSalary 
From hr_employee; 

#16.Average Salary by Department
Select Department,Round(Avg(MonthlyIncome),2) As Average_Salary
From hr_employee
group by Department; 

#17.Average Salary by Job Role
Select JobRole,Round(Avg(MonthlyIncome),2) as AverageSalary
From hr_employee
Group by JobRole
Order by AverageSalary Desc; 

#18.Top 10 Highest Paid Employees
Select EmployeeNumber,JobRole,MonthlyIncome 
From hr_employee
Order by MonthlyIncome Desc
Limit 10; 

#19.Attrition by Department
Select Department,Count(*) as AttritionCount 
From hr_employee
Where Attrition ='Yes'
Group by Department; 

#20.Attrition by Gender
Select Gender,Count(*) as AttritionCount
From hr_employee
where Attrition = 'Yes'
group by Gender; 

#21.Attrition by JobRole
Select JobRole,Count(*) as AttritionCount
From hr_employee
Where Attrition ='Yes'
group by JobRole
Order by AttritionCount Desc; 

#22.Attrition by Overtime 
Select OverTime,Count(*) as AttritionCount
From hr_employee
where Attrition ='Yes'
group by OverTime; 

#23.Attrition by Marital Status
Select MaritalStatus,Count(*) as AttritionCount
From hr_employee
Where Attrition='Yes'
group by MaritalStatus; 

#24.Average Job Satisfaction
Select Round(Avg(JobSatisfaction),2) as AverageJobSatisfaction
From hr_employee; 

#25.Average Work Life Balance
Select Round(Avg(WorkLifeBalance),2) as AverageWorkLifeBalance
From hr_employee; 

#26.Average Years at Company
Select Round(Avg(YearsAtCompany),2)
as AvgYearsAtCompany
from hr_employee;

#27.Employees with More than 10 Years Experience
Select EmployeeNumber,JobRole,TotalWorkingYears
From hr_employee
Where TotalWorkingYears>10; 

#28.Department Summary
Select Department ,Count(*) as Employees,Round(Avg(Age),2) as AverageSalry
From hr_employee
group by Department; 

#29.Employees Earning Above Average Salary
Select EmployeeNumber,JobRole,MonthlyIncome 
From hr_employee 
Where MonthlyIncome>
(Select Avg(MonthlyIncome)
From hr_employee); 

#30.Complete HR Dashboard Summary
Select Count(*) as TotalEmployees,
Sum(Case When Attrition ='Yes' Then 1 Else 0 End) as AttritionCount,
Round(Avg(Age),2) as AverageAge,
Round(Avg(MonthlyIncome),2) as AverageSalary
From hr_employee;