export function ConflictSplit({ claim, proof }: { claim: string; proof: string }) {
  return (
    <div className="grid grid-cols-2 gap-2">
      <div className="rounded border p-3">{claim}</div>
      <div className="rounded border p-3">{proof}</div>
    </div>
  );
}
