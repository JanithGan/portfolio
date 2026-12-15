# Janith Ganepola Portfolio

An Astro portfolio with a portrait hero, interactive skills grid, theme switch, animated sections, selected project work, and an ATS-friendly recruiter CV.

## Start locally

```sh
pnpm install
pnpm dev
```

Open the local URL printed by Astro. Use `pnpm build` to create the static site in `dist/`.

## CV

- `/cv` is the print-ready recruiter view.
- The portfolio and recruiter CV page use `src/data/profile.json` as their shared content source. The Download CV links serve `public/janith-ganepola-cv.pdf`, generated from the same data.
- The CV text is based on the supplied resume. Current positions and studies remain marked Present.
- Selected project work is drawn from the Sysco Shop and WSO2 experience in the supplied resume.
- The one-page PDF uses a single-column layout with standard headings and ATS-readable text.

The hero uses the portrait supplied for the portfolio. Technology logos are bundled locally from Simple Icons and Devicon; their license notes are in `public/icons/ATTRIBUTION.md`.

To regenerate the PDF, install `requirements-cv.txt` and run `python3 scripts/generate_cv_pdf.py`. GitHub Actions regenerates it before building and deploying the site.
