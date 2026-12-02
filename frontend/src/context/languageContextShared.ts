import { createContext } from 'react';
import type { LanguageCode } from '../types/language';

export interface LanguageContextValue {
  selectedLanguage: LanguageCode;
  setSelectedLanguage: (code: LanguageCode) => void;
}

export const LanguageContext = createContext<LanguageContextValue | undefined>(
  undefined,
);
