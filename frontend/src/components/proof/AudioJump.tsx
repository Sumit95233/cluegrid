export function AudioJump({ seconds }: { seconds: number }) {
  return <audio controls data-start={seconds} />;
}
