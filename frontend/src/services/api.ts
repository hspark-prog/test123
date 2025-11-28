import axios from 'axios';
import { PredictionResponse } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'multipart/form-data',
  },
});

export interface PredictRequest {
  image: File;
  product_id?: string;
  product_name?: string;
  manufacturer?: string;
  category?: string;
}

export const predictProductRisk = async (
  request: PredictRequest
): Promise<PredictionResponse> => {
  const formData = new FormData();
  formData.append('image', request.image);

  if (request.product_id) formData.append('product_id', request.product_id);
  if (request.product_name) formData.append('product_name', request.product_name);
  if (request.manufacturer) formData.append('manufacturer', request.manufacturer);
  if (request.category) formData.append('category', request.category);

  const response = await apiClient.post<PredictionResponse>(
    '/api/v1/predict',
    formData
  );

  return response.data;
};

export const healthCheck = async (): Promise<any> => {
  const response = await apiClient.get('/api/v1/health');
  return response.data;
};
