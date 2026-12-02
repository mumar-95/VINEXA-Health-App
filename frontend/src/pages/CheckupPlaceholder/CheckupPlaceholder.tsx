import { useNavigate } from 'react-router-dom';
import { VinexaHeader } from '../../components/VinexaHeader/VinexaHeader';
import { useLanguage } from '../../context/useLanguage';
import { getLanguageByCode } from '../../types/language';
import styles from './CheckupPlaceholder.module.css';

export function CheckupPlaceholder() {
  const navigate = useNavigate();
  const { selectedLanguage } = useLanguage();
  const language = getLanguageByCode(selectedLanguage);

  return (
    <div className={styles.page}>
      <VinexaHeader />
      <main className={styles.main}>
        <section className={styles.panel} aria-label="Checkup placeholder">
          <h1 className={styles.title}>Checkup</h1>
          <p className={styles.message}>
            Checkup flow will be added in the next phase
          </p>
          <p className={styles.language}>
            Selected language:{' '}
            {language.code === 'en'
              ? language.nativeName
              : `${language.nativeName} (${language.label})`}
          </p>
          <button
            type="button"
            className={styles.back}
            onClick={() => navigate('/')}
          >
            Back
          </button>
        </section>
      </main>
    </div>
  );
}
