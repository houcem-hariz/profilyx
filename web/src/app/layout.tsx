import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Profilyx",
  description:
    "CV / job matching with explainable gaps and training recommendations.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
