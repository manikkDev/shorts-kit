// All options: https://remotion.dev/docs/config. The Node API (scripts/stills-batch.mjs) ignores this file,
// so it repeats the GL setting. Render settings for masters live in the kit's tools/render_chunks.py.
import { Config } from "@remotion/cli/config";

Config.setRspack(true);
Config.setChromiumOpenGlRenderer("angle"); // GPU for Three.js / WebGL (and faster SVG filters)
// RAM safety on a 16 GB machine: one browser tab renders at a time; chunks run in fresh processes (render_chunks.py).
Config.setConcurrency(1);
Config.setOffthreadVideoCacheSizeInBytes(150_000_000);
Config.setVideoImageFormat("jpeg");
Config.setJpegQuality(95);
