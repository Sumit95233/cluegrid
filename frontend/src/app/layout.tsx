import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "ClueGrid",
  description: "Evidence-native investigation workspace",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
