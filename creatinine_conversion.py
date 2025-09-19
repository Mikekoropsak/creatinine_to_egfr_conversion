def creatinine_conversion(df):
  # Ensures dates are in correct format
  creatinine_grouped['specimen_date'] = pd.to_datetime(creatinine_grouped['specimen_date'])
  creatinine_grouped['age_at_lab'] = creatinine_grouped['specimen_date'] - creatinine_grouped['birth_date'] 
  creatinine_grouped['numeric_days'] = pd.to_timedelta(creatinine_grouped['age_at_lab']).dt.days
  
  creatinine_grouped['numeric_days'] = creatinine_grouped['numeric_days'] / 365

  creatinine_grouped_m = creatinine_grouped[creatinine_grouped['sex'] == 'M'].reset_index(drop=True)
  creatinine_grouped_f = creatinine_grouped[creatinine_grouped['sex'] == 'F'].reset_index(drop=True)

  del creatinine_grouped

  creatinine_grouped_m = creatinine_grouped_m[creatinine_grouped_m['result_num'] > 0]
  creatinine_grouped_f = creatinine_grouped_f[creatinine_grouped_f['result_num']> 0]
  
  creatinine_grouped_m['egfrs'] = creatinine_grouped_m['result_num'].apply(lambda x: 142 * ((min(x / 0.9, 1)) ** -0.302) * (max(x / 0.9, 1) ** -1.200))
  creatinine_grouped_m['egfrs'] = creatinine_grouped_m['egfrs'] * (0.9938 ** creatinine_grouped_m['numeric_days'])
  
  creatinine_grouped_f['egfrs'] = creatinine_grouped_f['result_num'].apply(lambda x: 142 * ((min(x / 0.7, 1)) ** -0.302) * (max(x / 0.7, 1) ** -1.200))
  creatinine_grouped_f['egfrs'] = creatinine_grouped_f['egfrs'] * (0.9938 ** creatinine_grouped_f['numeric_days'])
  creatinine_grouped_f['egfrs'] = creatinine_grouped_f['egfrs'] * 1.012
  
  # patients stage 3 ckd 
  creatinine_ckd3_pts_f = creatinine_grouped_f[(creatinine_grouped_f['egfrs'] <= 30)]
  creatinine_ckd3_pts_m = creatinine_grouped_m[(creatinine_grouped_m['egfrs'] <= 30)]
  
  creatinine_exclusion = pd.concat([creatinine_ckd3_pts_f, creatinine_ckd3_pts_m], ignore_index=True)
  
  del creatinine_ckd3_pts_f
  del creatinine_ckd3_pts_m
  
  creatinine_exclusion['lab_to_index'] = (creatinine_exclusion['specimen_date'] - creatinine_exclusion['index_date']) / np.timedelta64(1, 'D')
  creatinine_exclusion['lab_to_med'] = (creatinine_exclusion['specimen_date'] - creatinine_exclusion['drug_date']) / np.timedelta64(1, 'D')

  return creatinine_exclusion
