import { LANGUAGES, type LanguageCode } from '../../types/language';
import styles from './LanguageSelector.module.css';

interface LanguageSelectorProps {
  selectedLanguage: LanguageCode;
  onSelect: (code: LanguageCode) => void;
}

export function LanguageSelector({
  selectedLanguage,
  onSelect,
}: LanguageSelectorProps) {
  return (
    <ul className={styles.list} role="list">
      {LANGUAGES.map((language) => {
        const isSelected = selectedLanguage === language.code;
        return (
          <li key={language.code}>
            <button
              type="button"
              className={`${styles.option} ${isSelected ? styles.selected : ''}`}
              aria-pressed={isSelected}
              aria-label={`${language.nativeName} (${language.label})`}
              onClick={() => onSelect(language.code)}
            >
              <span className={styles.flag} aria-hidden="true">
                {language.flag}
              </span>
              <span className={styles.label}>
                {language.code === 'en'
                  ? language.nativeName
                  : `${language.nativeName} (${language.label})`}
              </span>
              {isSelected ? (
                <span className={styles.check} aria-hidden="true">
                  ✓
                </span>
              ) : (
                <span className={styles.checkPlaceholder} aria-hidden="true" />
              )}
            </button>
          </li>
        );
      })}
    </ul>
  );
}
