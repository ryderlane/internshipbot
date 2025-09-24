import pandas as pd

# Load internships table from HTML file
df_list = pd.read_html("internships.html")  # make sure the file is in the same folder
df = df_list[0]  # first table

# Show all columns
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

print("Available columns:", df.columns.tolist())

# Ask user for a location
location = input("Enter a city or state to filter (e.g., 'Chicago' or 'CA'): ")

# Filter the dataframe
filtered = df[df.apply(lambda row: row.astype(str).str.contains(location, case=False).any(), axis=1)]

if filtered.empty:
    print(f"No results found for '{location}'.")
else:
    print("\nFiltered Results:\n")
    print(filtered.to_string(index=False))

    # Save to CSV
    filtered.to_csv("filtered_internships.csv", index=False)
    print(f"\n✅ Results saved to filtered_internships.csv")
