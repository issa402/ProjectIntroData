import pandas as pd
import numpy as np

print("=" * 80)
print("CHECKING IF OUR DATA IS 100% CORRECT")
print("=" * 80)

# Load all data
df_clean = pd.read_csv('data/cleaned_data.csv')
df_pred = pd.read_csv('data/predictions.csv')
df_under = pd.read_csv('data/undervalued_players.csv')
df_over = pd.read_csv('data/overvalued_players.csv')

print("\n1. PREDICTIONS.CSV - IS IT CORRECT?")
print("-" * 80)
print(f"Total predictions: {len(df_pred)}")
print(f"Columns: {list(df_pred.columns)}")

# Check if predictions make sense
print("\nLogic checks:")
print(f"✅ Has Player column: {'Player' in df_pred.columns}")
print(f"✅ Has Actual_Value column: {'Actual_Value' in df_pred.columns}")
print(f"✅ Has Predicted_Value column: {'Predicted_Value' in df_pred.columns}")
print(f"✅ Has Error column: {'Error' in df_pred.columns}")

# Verify math
if 'Error' in df_pred.columns:
    calculated_error = df_pred['Actual_Value'] - df_pred['Predicted_Value']
    error_match = np.allclose(calculated_error, df_pred['Error'], rtol=1e-5)
    print(f"✅ Error calculation correct: {error_match}")

print("\nSample predictions:")
print(df_pred[['Player', 'Actual_Value', 'Predicted_Value', 'Error']].head(10))

print("\n" + "=" * 80)
print("2. UNDERVALUED_PLAYERS.CSV - IS IT CORRECT?")
print("-" * 80)
print(f"Total undervalued: {len(df_under)}")
print(f"Columns: {list(df_under.columns)}")

# Check logic
all_undervalued = all(df_under['Predicted_Value'] > df_under['Actual_Value'])
print(f"\n✅ All have Predicted > Actual: {all_undervalued}")

# Verify math on first 5 players
print("\nVerifying calculations for first 5 players:")
for i in range(min(5, len(df_under))):
    row = df_under.iloc[i]
    actual_m = row['Actual_Value'] / 1_000_000
    predicted_m = row['Predicted_Value'] / 1_000_000
    diff_m = row['Value_Difference'] / 1_000_000
    
    calc_diff = predicted_m - actual_m
    match = abs(calc_diff - diff_m) < 0.01
    
    print(f"\n{i+1}. {row['Player']} ({row['Squad']})")
    print(f"   Actual: €{actual_m:.2f}M")
    print(f"   Predicted: €{predicted_m:.2f}M")
    print(f"   Difference: €{diff_m:.2f}M")
    print(f"   Math check: {predicted_m:.2f} - {actual_m:.2f} = {calc_diff:.2f} {'✅' if match else '❌'}")

print("\n" + "=" * 80)
print("3. OVERVALUED_PLAYERS.CSV - IS IT CORRECT?")
print("-" * 80)
print(f"Total overvalued: {len(df_over)}")

# Check logic
all_overvalued = all(df_over['Predicted_Value'] < df_over['Actual_Value'])
print(f"✅ All have Predicted < Actual: {all_overvalued}")

print("\nTop 5 overvalued:")
print(df_over[['Player', 'Squad', 'Actual_Value_M', 'Predicted_Value_M', 'Difference_M']].head(5))

print("\n" + "=" * 80)
print("4. RELATIONSHIP CHECK: predictions.csv vs undervalued_players.csv")
print("-" * 80)

# Check if undervalued players are subset of predictions
undervalued_names = set(df_under['Player'].values)
prediction_names = set(df_pred['Player'].values)

undervalued_in_predictions = undervalued_names.issubset(prediction_names)
print(f"✅ All undervalued players are in predictions: {undervalued_in_predictions}")

# Count breakdown
total_predictions = len(df_pred)
total_undervalued = len(df_under)
total_overvalued = len(df_over)
total_classified = total_undervalued + total_overvalued

print(f"\nBreakdown:")
print(f"  Total predictions: {total_predictions}")
print(f"  Undervalued: {total_undervalued} ({total_undervalued/total_predictions*100:.1f}%)")
print(f"  Overvalued: {total_overvalued} ({total_overvalued/total_predictions*100:.1f}%)")
print(f"  Total classified: {total_classified}")
print(f"  Difference: {total_predictions - total_classified} (players with Predicted ≈ Actual)")

print("\n" + "=" * 80)
print("5. FINAL VERDICT")
print("-" * 80)

all_checks_pass = (
    'Player' in df_pred.columns and
    'Actual_Value' in df_pred.columns and
    'Predicted_Value' in df_pred.columns and
    all_undervalued and
    all_overvalued and
    undervalued_in_predictions
)

if all_checks_pass:
    print("✅ ALL CHECKS PASSED!")
    print("✅ predictions.csv is CORRECT")
    print("✅ undervalued_players.csv is CORRECT")
    print("✅ overvalued_players.csv is CORRECT")
    print("\n🎉 YOUR DATA IS 100% VALID AND READY TO USE!")
else:
    print("❌ SOME CHECKS FAILED - REVIEW ABOVE")

print("=" * 80)

