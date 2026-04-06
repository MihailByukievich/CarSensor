import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "CarSensor — Used Cars",
  description: "Browse used cars from Japan",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
