# Industrial Temperature Monitoring

temperatures = [30, 35, 42, 32, 38]

print("INDUSTRIAL TEMPERATURE MONITORING")
print("--------------------------------")

print("Temperature readings:", temperatures)
print("Maximum temperature:", max(temperatures))
print("Minimum temperature:", min(temperatures))

average = sum(temperatures) / len(temperatures)

print("Average temperature:", average)

for temp in temperatures:
    if temp > 40:
        print(temp, "C - High Temperature Warning")
    else:
        print(temp, "C - Normal")
