import Link from "next/link";

export default function Home() {
  return (
    <main className="flex min-h-screen items-center justify-center p-8">
      <section className="rounded-2xl border bg-white p-8 shadow-sm">
        <h1 className="text-3xl font-bold">ClueGrid</h1>
        <p className="mt-2 text-slate-600">Evidence-native investigation workspace</p>
        <Link
          className="mt-6 inline-block rounded-lg bg-blue-600 px-4 py-2 text-white"
          href="/case/demo-case"
        >
          Open demo case
        </Link>
      </section>
    </main>
  );
}
