import { useMemo, useState, type ReactNode } from 'react';
import type { LanguageCode } from '../types/language';
import { LanguageContext } from './languageContextShared';

export function LanguageProvider({ children }: { children: ReactNode }) {
  const [selectedLanguage, setSelectedLanguage] = useState<LanguageCode>('en');

  const value = useMemo(
    () => ({ selectedLanguage, setSelectedLanguage }),
    [selectedLanguage],
  );

  return (
    <LanguageContext.Provider value={value}>{children}</LanguageContext.Provider>
  );
}
