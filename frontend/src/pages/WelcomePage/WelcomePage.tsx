import { DoctorWelcomePanel } from '../../components/DoctorWelcomePanel/DoctorWelcomePanel';
import { VinexaHeader } from '../../components/VinexaHeader/VinexaHeader';
import { WelcomeLanguageCard } from '../../components/WelcomeLanguageCard/WelcomeLanguageCard';
import styles from './WelcomePage.module.css';

export function WelcomePage() {
  return (
    <div className={styles.page}>
      <VinexaHeader />
      <main className={styles.main}>
        <DoctorWelcomePanel />
        <WelcomeLanguageCard />
      </main>
    </div>
  );
}
