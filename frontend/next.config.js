/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    remotePatterns: [
      { protocol: "https", hostname: "**.carsensor.net" },
      { protocol: "https", hostname: "**.carview.co.jp" },
    ],
  },
};

module.exports = nextConfig;
