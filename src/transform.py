import os
import sys
import pandas as pd

# Ajout du dossier parent au path pour importer config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

def run_transform(raw_dir="data_eng_test_v1", silver_dir="results/silver.parquet"):
    os.makedirs(silver_dir, exist_ok=True)
    
    # 1. Lecture en utilisant les colonnes du fichier config.py
    df_cis = pd.read_csv(f"{raw_dir}/CIS_bdpm.txt", sep='\t', names=config.CIS_bdpm_columns, header=None, encoding='latin1')
    
    df_cip = pd.read_parquet(f"{raw_dir}/CIS_CIP_bdpm.parquet")
    df_cip.columns = config.CIS_CPI_bdpm_columns
    
    df_compo = pd.read_csv(f"{raw_dir}/CIS_COMPO_bdpm.csv", names=config.CIS_COMPO_bdpm_columns, header=0, encoding='latin1')
    
    df_cpd = pd.read_csv(f"{raw_dir}/CIS_CPD_bdpm.txt", sep='\t', names=config.CIS_CPD_bdpm_columns, header=None, encoding='latin1')

    # 2. Nettoyage et typage (Couche Silver)
    df_cis['cis_code'] = df_cis['cis_code'].astype(str).str.zfill(8)
    df_cis['titulaire'] = df_cis['titulaire'].fillna('Inconnu')
    
    df_cip['cis_code'] = df_cip['cis_code'].astype(str).str.zfill(8)
    df_cip['cip13_code'] = df_cip['cip13_code'].astype(str).str.zfill(13)
    df_cip = df_cip.drop_duplicates(subset=['cip13_code'])
    
    df_compo['cis_code'] = df_compo['cis_code'].astype(str).str.zfill(8)
    # Concaténer le dosage et sa référence
    df_compo['dosage'] = df_compo['dosage'].astype(str) + " " + df_compo['dosage_ref'].astype(str)
    
    df_cpd['cis_code'] = df_cpd['cis_code'].astype(str).str.zfill(8)

    # Sauvegarde de la couche Silver
    df_cis.to_parquet(f"{silver_dir}/cis_clean.parquet", index=False)
    df_cip.to_parquet(f"{silver_dir}/cip_clean.parquet", index=False)
    df_compo.to_parquet(f"{silver_dir}/compo_clean.parquet", index=False)
    df_cpd.to_parquet(f"{silver_dir}/cpd_clean.parquet", index=False)
    print("Données Silver générées.")

    # 3. Fusion en "Big Table"
    big_table = df_cis.merge(df_cip, on='cis_code', how='left') \
                      .merge(df_compo, on='cis_code', how='left') \
                      .merge(df_cpd, on='cis_code', how='left')
    
    # 4. Sélection des colonnes cibles
    target_columns_list = [
        'cis_code',
        'denomination_du_medicament',
        'form_pharmaceutique',
        'cip7_code',
        'titulaire',
        'survaillance_reinforce',
        'cip13_code',
        'pharma_element',
        'code_de_substance',
        'nom_de_substance',
        'dosage',
        'condition_d_prescription'
    ]
    
    big_table = big_table[[col for col in target_columns_list if col in big_table.columns]]
    
    return big_table

if __name__ == "__main__":
    run_transform()
