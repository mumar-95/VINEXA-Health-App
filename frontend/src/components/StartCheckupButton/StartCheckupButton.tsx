import styles from './StartCheckupButton.module.css';

interface StartCheckupButtonProps {
  onClick: () => void;
}

export function StartCheckupButton({ onClick }: StartCheckupButtonProps) {
  return (
    <button type="button" className={styles.button} onClick={onClick}>
      START CHECKUP
      <span className={styles.arrow} aria-hidden="true">
        →
      </span>
    </button>
  );
}
