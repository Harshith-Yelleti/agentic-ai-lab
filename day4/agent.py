# Step 1: Extract numbers
def extract_numbers(query):
    numbers = [int(x) for x in query.split() if x.isdigit()]
    return numbers

# Step 2: Compute average
def compute_average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)

# Step 3: Summarize result
def summarize_result(avg):
    return f"The average is {avg}, which is a moderate value."

# Main multi-step agent
def run_agent():
    query = input("Enter query: ")

    print("\nStep 1: Extracting numbers...")
    numbers = extract_numbers(query)
    print("Numbers:", numbers)

    print("\nStep 2: Calculating average...")
    avg = compute_average(numbers)
    print("Average:", avg)

    print("\nStep 3: Summarizing result...")
    summary = summarize_result(avg)

    print("\nFinal Output:", summary)

run_agent()
