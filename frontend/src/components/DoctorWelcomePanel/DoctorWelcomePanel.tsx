import styles from './DoctorWelcomePanel.module.css';

export function DoctorWelcomePanel() {
  return (
    <section className={styles.panel} aria-label="Welcome message">
      <div className={styles.illustration}>
        <div className={styles.glow} aria-hidden="true" />
        <span className={styles.doctor} role="img" aria-label="Doctor seated on a chair">
          🧑‍⚕️
        </span>
      </div>
      <p className={styles.message}>
        Welcome to your AI Health Assistant! lets begin your guided checkup today
      </p>
    </section>
  );
}
