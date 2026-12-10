/// <reference types="astro/client" />

interface Window {
  dataLayer: unknown[];
  gtag?: (...args: unknown[]) => void;
  clarity?: (...args: unknown[]) => void;
  reopenCookiePreferences?: () => void;
  luyiLoadAnalytics?: () => void;
}
