from faker import Faker

target_name = "Ross Freeman"
matching_seeds = []

# for seed in range(1, 100000):
#     fake = Faker('en_UK')
#     fake.seed_instance(seed)

#     first_name = fake.name()

#     if first_name == target_name:
#         matching_seeds.append(seed)
#         print(f"Found match! Seed: {seed}")

# print(f"\nSeeds that generate '{target_name}': {matching_seeds}")



# fake = Faker('en_UK')
# fake.seed_instance(123456789)
# print(f"Seed 123456789 generates: {fake.name()}")
# print("\nSearching for other matching seeds...")

# test_ranges = [
#     range(123456789 - 10000, 123456789 + 10000),  # Close to original
#     range(1, 10000000, 1000),  # Sample every 1000 in first 10 million
#     range(100000000, 150000000, 1000),  # Sample in the hundred millions
# ]

# for test_range in test_ranges:
#     for seed in test_range:
#         fake = Faker('en_UK')
#         fake.seed_instance(seed)
        
#         first_name = fake.name()

#         if first_name == target_name:
#             matching_seeds.append(seed)
#             print(f"Found match! Seed: {seed}")

# print(f"\nAll matching seeds found: {matching_seeds}")


# Test a much larger range
for seed in range(1, 500000000):  # Test up to 500 million
    fake = Faker('en_UK')
    fake.seed_instance(seed)
    
    first_name = fake.name()
    
    if first_name == target_name:
        matching_seeds.append(seed)
        print(f"Found match! Seed: {seed}")
    
    # Print progress every 5 million
    if seed % 5000000 == 0:
        print(f"Tested up to seed {seed}...")

print(f"\nAll matching seeds found: {matching_seeds}")

# Check second names for all matching seeds
if len(matching_seeds) >= 2:
    print("\nChecking second names:")
    for seed in matching_seeds:
        fake = Faker('en_UK')
        fake.seed_instance(seed)
        first = fake.name()
        second = fake.name()
        print(f"Seed {seed}: First={first}, Second={second}")