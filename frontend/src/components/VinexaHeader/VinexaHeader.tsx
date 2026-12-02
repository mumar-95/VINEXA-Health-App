import styles from './VinexaHeader.module.css';

export function VinexaHeader() {
  return (
    <header className={styles.header}>
      <div className={styles.brandBlock}>
        <p className={styles.brand}>VINEXA</p>
        <p className={styles.tagline}>
          AI HEALTHCARE INTELLIGENCE | ANY TIME CLINIC • HEALTH ATM
        </p>
      </div>
      <div className={styles.siteBlock}>
        <p className={styles.site}>Site: Hyderabad • Oxygen Homes</p>
        <p className={styles.kiosk}>Kiosk ID: ATC-HYD-01</p>
      </div>
    </header>
  );
}
