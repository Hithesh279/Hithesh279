# Profile Setup Checklist (Manual GitHub UI Steps)

Everything in `README.md`, `assets/`, `scripts/`, `LICENSE`, and `.github/workflows/update-profile.yml` is ready to push. Complete these quick steps in the GitHub UI (and one script run) to finish 100% of the upgrade:

## 1. Confirm Your Email in `README.md`
- `README.md` was updated from `hitheshmedasani@gmail.com` to **`hitheshmedasani27@gmail.com`** (matching your local `.gitconfig` and `NeuralSQL` Workers subdomain). Double-check before pushing!

## 2. Push This Repo to GitHub
From `C:\Users\hithe\.gemini\antigravity\scratch\Hithesh279`:
```powershell
git add .
git commit -m "feat: redesign profile README with custom SVGs, architectures, and Actions metrics"
git push origin main
```

## 3. Upload Your Custom Avatar & Fill Out Your Sidebar
Go to **[github.com/settings/profile](https://github.com/settings/profile)**:
- **Profile picture:** Upload `assets/avatar-hm.png` (1024×1024 minimalist `HM` monogram matching your hero banner).
- **Bio:** Already strong! Optionally trim slightly for crispness:
  `AI/ML Engineer · Python, LLMs, CV, Edge ML & Agentic AI · Final-year CS (AI/ML) @ VIT University`
- **Company / School:** `VIT University`
- **Location:** *(add your city/country, e.g., India)*
- **Email:** Select `hitheshmedasani27@gmail.com` (or keep private if preferred).
- **Social accounts:** Add `https://www.linkedin.com/in/hitheshmedasani` and `https://leetcode.com/u/Hithesh2795` to your GitHub sidebar (both badges are already live in `README.md`!).
- **University:** `VIT University` (no CGPA or phone number shown anywhere in `README.md`).
- **Available for hire:** Enable **Available for hire** in your GitHub profile settings.
- **Status:** Set a short emoji + status like `Building NeuralSQL v2.0 & open to AI/ML roles`.

## 4. Pin Your Top 6 Flagship Repositories
On **[github.com/Hithesh279](https://github.com/Hithesh279)**, click **Customize your pins** and select:
1. `NeuralSQL`
2. `AI-Driver-Monitoring-System`
3. `E-commerce-Customer-Intelligence-Personalization-Platform`
4. `CheckMate-RL`
5. `SmartResume-Screener`
6. `PixelCraft-Wallpaper-Studio`

## 5. Apply Repo Descriptions, Topics & Homepages in One Shot
After installing & signing into GitHub CLI (`winget install GitHub.cli` then `gh auth login`):
```powershell
# Preview first
.\scripts\update_repos.ps1 -DryRun

# Apply to all 14 public repos
.\scripts\update_repos.ps1
```
Also copy `LICENSE` (MIT) into your other public repos — especially `PixelCraft-Wallpaper-Studio`, whose README already shows an MIT badge.

## 6. Enable Daily Self-Hosted Metrics Refresh
1. Go to **Settings → Actions → General → Workflow permissions** and select **Read and write permissions**.
2. Go to **Actions → Update Profile Metrics → Run workflow** to confirm `assets/metrics-grid.svg` refreshes from GitHub GraphQL (after that, it runs daily at 00:00 UTC automatically).
