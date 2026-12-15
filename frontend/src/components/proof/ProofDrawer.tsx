export function ProofDrawer({ children }: { children: React.ReactNode }) {
  return <aside className="fixed right-0 top-0 h-full w-96 border-l bg-white p-4">{children}</aside>;
}
