import Papa from 'papaparse';
import { ChurnData, SurvivalData } from '../types';

const loadCSV = (url: string): Promise<any[]> => {
  return new Promise((resolve, reject) => {
    Papa.parse(url, {
      header: true,
      dynamicTyping: true,
      skipEmptyLines: true,
      complete: (results) => {
        console.log(`Loaded ${url}:`, results.data.length, 'rows');
        resolve(results.data as any[]);
      },
      error: (error) => {
        console.error(`Error loading ${url}:`, error);
        reject(error);
      },
      download: true,
    });
  });
};

export const loadAppData = async () => {
  try {
    const baseUrl = import.meta.env.BASE_URL || '/Churnguard-web/';
    
    console.log('Loading data from base URL:', baseUrl);

    const [preds, survCurves, masterFeatures] = await Promise.all([
      loadCSV(`${baseUrl}data/churn_predictions_phase2.csv`),
      loadCSV(`${baseUrl}data/survival_curves.csv`),
      loadCSV(`${baseUrl}data/master_features.csv`),
    ]);

    // Merge behavioral columns
    const masterMap = new Map(masterFeatures.map(row => [row.customer_id, row]));
    const behavCols = [
      'days_since_last_login', 'session_dur_trend', 'logins_last_30d',
      'usage_last_30d', 'unique_features_used', 'sticky_feature_count',
      'avg_weekly_logins', 'has_cancel_ticket', 'has_payment_failure',
      'payment_failure_count', 'open_tickets', 'total_tickets', 'avg_session_duration'
    ];

    const mergedPreds = preds.map((pred: any) => {
      const master = masterMap.get(pred.customer_id) || {};
      const merged = { ...pred };
      behavCols.forEach(col => {
        if (!(col in merged)) {
          merged[col] = master[col] ?? getDefault(col);
        }
      });
      return merged;
    });

    console.log('Merged data:', mergedPreds.length, 'customers');
    console.log('Survival curves:', survCurves.length, 'records');

    return {
      data: mergedPreds as ChurnData[],
      survivalCurves: survCurves as SurvivalData[],
    };
  } catch (error) {
    console.error('Error loading data:', error);
    throw error;
  }
};

const getDefault = (col: string): any => {
  const defaults: Record<string, any> = {
    session_dur_trend: 1.0,
    days_since_last_login: 0,
    logins_last_30d: 0,
    usage_last_30d: 0,
    unique_features_used: 0,
    sticky_feature_count: 0,
    avg_weekly_logins: 0.0,
    has_cancel_ticket: 0,
    has_payment_failure: 0,
    payment_failure_count: 0,
    open_tickets: 0,
    total_tickets: 0,
    avg_session_duration: 0.0,
  };
  return defaults[col] ?? 0;
};