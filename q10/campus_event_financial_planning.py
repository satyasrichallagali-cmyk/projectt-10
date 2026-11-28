
# Campus Event Financial Planning

print("CAMPUS EVENT FINANCIAL PLANNING")
print("--------------------------------")

# Get event expenses
venue = float(input("Enter venue cost: "))
equipment = float(input("Enter equipment cost: "))
catering = float(input("Enter catering cost: "))
transport = float(input("Enter transport cost: "))
certificates = float(input("Enter certificate cost: "))

# Get sponsorship and registration details
sponsorship = float(input("Enter sponsorship amount: "))
participants = int(input("Enter number of participants: "))

# Calculate total expenses
total_expenses = venue + equipment + catering + transport + certificates

print("\nTotal Event Expenses:", total_expenses)

# Calculate sponsorship shortfall
if sponsorship < total_expenses:
    shortfall = total_expenses - sponsorship
else:
    shortfall = 0

print("Sponsorship Shortfall:", shortfall)

# Calculate participant contribution
if participants > 0:
    contribution = shortfall / participants
    print("Contribution per Participant:", round(contribution, 2))
else:
    contribution = 0
    print("No participants registered.")

# Calculate minimum registrations to break even
registration_fee = 200

if registration_fee > 0:
    remaining_cost = total_expenses - sponsorship

    if remaining_cost <= 0:
        minimum_participants = 0
    else:
        minimum_participants = int(
            (remaining_cost + registration_fee - 1) // registration_fee
        )

    print("Registration Fee:", registration_fee)
    print("Minimum Registrations Needed:", minimum_participants)

print("\nEvent Financial Planning Completed!")
