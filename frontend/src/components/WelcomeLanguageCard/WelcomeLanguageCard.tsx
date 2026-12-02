import { useNavigate } from 'react-router-dom';
import { useLanguage } from '../../context/useLanguage';
import { LanguageSelector } from '../LanguageSelector/LanguageSelector';
import { StartCheckupButton } from '../StartCheckupButton/StartCheckupButton';
import styles from './WelcomeLanguageCard.module.css';

export function WelcomeLanguageCard() {
  const navigate = useNavigate();
  const { selectedLanguage, setSelectedLanguage } = useLanguage();

  return (
    <section className={styles.card} aria-label="Get started">
      <p className={styles.eyebrow}>GET STARTED</p>
      <h1 className={styles.title}>Welcome to VINEXA™</h1>
      <p className={styles.subtitle}>
        AI Healthcare Intelligence Platform for Any Time Clinic
      </p>
      <p className={styles.description}>
        Guided Symptom Intake • Vitals Screening • Doctor Consultation Support
      </p>

      <hr className={styles.divider} />

      <p className={styles.sectionLabel}>SELECT YOUR PREFERRED LANGUAGE</p>
      <LanguageSelector
        selectedLanguage={selectedLanguage}
        onSelect={setSelectedLanguage}
      />

      <StartCheckupButton onClick={() => navigate('/checkup')} />
      <p className={styles.helper}>
        Takes approximately 10–12 minutes • No medical history required to start
      </p>
    </section>
  );
}
