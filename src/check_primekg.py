import sys, pandas as pd
sys.stdout.reconfigure(encoding='utf-8')

# Check what kg.csv (PrimeKG) looks like
df = pd.read_csv(r'd:\Polaris\Documents\work4\DementiaHKG\DementiaHKG\图谱构建\ADNI\kg.csv', nrows=5)
print('=== kg.csv (PrimeKG full graph) ===')
print('Columns:', df.columns.tolist())
print(df.head())
print()

# Check what PrimeKG_Sub looks like
sub_path = r'd:\Polaris\Documents\work4\DementiaHKG\DementiaHKG\图谱构建\ADNI\DementiaHKG_PrimeKG_Sub.csv'
df2 = pd.read_csv(sub_path, nrows=5)
print('=== DementiaHKG_PrimeKG_Sub.csv (PrimeKG subgraph) ===')
print('Columns:', df2.columns.tolist())
print(df2.head())

df2_full = pd.read_csv(sub_path)
print(f'Sub total rows: {len(df2_full)}')
print(f'Sub unique entities: {len(set(df2_full.iloc[:,0].tolist() + df2_full.iloc[:,2].tolist()))}')

# Check full kg.csv size
import os
kg_path = r'd:\Polaris\Documents\work4\DementiaHKG\DementiaHKG\图谱构建\ADNI\kg.csv'
full_rows = sum(1 for _ in open(kg_path, encoding='utf-8')) - 1
print(f'\nFull PrimeKG rows: {full_rows}')
