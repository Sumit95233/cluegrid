import { ChatPanel } from "../../../components/copilot/ChatPanel";
import { ClueBoard } from "../../../components/board/ClueBoard";

export default function CasePage({ params }: { params: { caseId: string } }) {
  return (
    <main className="grid h-screen grid-cols-[1fr_360px]">
      <section className="p-4">
        <h1 className="text-xl font-semibold">Case: {params.caseId}</h1>
        <ClueBoard />
      </section>
      <aside className="border-l bg-white">
        <ChatPanel />
      </aside>
    </main>
  );
}
