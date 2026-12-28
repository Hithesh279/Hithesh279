<#
.SYNOPSIS
    Updates descriptions, topics, and homepage URLs for all 14 public repositories
    under GitHub user Hithesh279 using the GitHub CLI (`gh`).

.NOTES
    Prerequisites:
      1. Install GitHub CLI: winget install GitHub.cli
      2. Authenticate:       gh auth login
    Run with -DryRun to preview changes without modifying GitHub.
#>

param(
    [string]$Owner = "Hithesh279",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

if (-not $DryRun -and -not (Get-Command gh -ErrorAction SilentlyContinue)) {
    Write-Error "GitHub CLI (gh) is not installed. Run: winget install GitHub.cli"
    exit 1
}

$repos = @(
    @{
        Name        = "Hithesh279"
        Description = "GitHub profile README with custom theme-aware SVGs and self-hosted GitHub Actions metrics."
        Homepage    = "https://github.com/Hithesh279"
        Topics      = @("profile-readme", "github-actions", "svg", "portfolio")
    },
    @{
        Name        = "NeuralSQL"
        Description = "Dual-brain Text-to-SQL engine combining a custom PyTorch AST model, offline Qwen-2.5-Coder (Ollama), and zero-backend WASM/WebLLM edge mode."
        Homepage    = "https://neuralsql.hitheshmedasani27.workers.dev"
        Topics      = @("text-to-sql", "pytorch", "llm", "ollama", "webllm", "fastapi", "cloudflare-pages")
    },
    @{
        Name        = "AI-Driver-Monitoring-System"
        Description = "Real-time, privacy-first CPU driver safety co-pilot (~30 FPS) with MediaPipe 478-pt iris tracking, YOLOv8, Random Forest risk scoring & Auto-SOS."
        Homepage    = ""
        Topics      = @("computer-vision", "mediapipe", "yolov8", "opencv", "fastapi", "driver-monitoring", "scikit-learn")
    },
    @{
        Name        = "E-commerce-Customer-Intelligence-Personalization-Platform"
        Description = "End-to-end NLP, 11-aspect ABSA, 4-strategy hybrid recommender, Star-Schema BI & FastAPI/Streamlit suite (97/97 pytest passing)."
        Homepage    = ""
        Topics      = @("nlp", "recommendation-system", "sentiment-analysis", "fastapi", "streamlit", "power-bi", "machine-learning")
    },
    @{
        Name        = "CheckMate-RL"
        Description = "Self-play reinforcement learning chess arena pitting Double Dueling DQN + PER (White) against PPO-LSTM (Black), with Stockfish benchmarking."
        Homepage    = ""
        Topics      = @("reinforcement-learning", "pytorch", "chess", "dqn", "ppo", "deep-learning", "self-play")
    },
    @{
        Name        = "SmartResume-Screener"
        Description = "ResumeIQ: full-stack batch PDF resume parser & 1-100 semantic scorer built with FastAPI, React 18, and Gemini/Claude/OpenAI/Grok."
        Homepage    = ""
        Topics      = @("llm", "fastapi", "react", "resume-parser", "gemini", "automation", "sqlite")
    },
    @{
        Name        = "PixelCraft-Wallpaper-Studio"
        Description = "12 procedural 4K HTML5 Canvas generators + Wallhaven 4K search packaged as a web app and standalone Windows .exe."
        Homepage    = "https://pixel-craft-wallpaper-studio.vercel.app/"
        Topics      = @("generative-art", "html5-canvas", "python", "wallpaper", "desktop-app", "vercel")
    },
    @{
        Name        = "SmartTone-VoiceTranslator"
        Description = "AI voice-to-voice translator supporting 5 dialects (EN, HI, TA, TE, KN) with Web Speech API and Gemini tone-aware translation."
        Homepage    = ""
        Topics      = @("voice-translator", "speech-to-text", "text-to-speech", "gemini", "javascript")
    },
    @{
        Name        = "Oxygen-Browser"
        Description = "Lightweight, minimal desktop web browser built with Java and JavaFX WebView."
        Homepage    = ""
        Topics      = @("java", "javafx", "web-browser", "desktop-app", "maven")
    },
    @{
        Name        = "NexRate--Currency-Converter"
        Description = "Live currency converter covering 170+ currencies with 5 custom dark themes in vanilla HTML, CSS, and JavaScript."
        Homepage    = ""
        Topics      = @("currency-converter", "javascript", "css", "dark-mode", "exchange-rate-api")
    },
    @{
        Name        = "customer-churn-prediction"
        Description = "Machine learning pipeline to predict customer churn using Python, Pandas, and scikit-learn."
        Homepage    = ""
        Topics      = @("machine-learning", "customer-churn", "python", "scikit-learn", "data-science")
    },
    @{
        Name        = "Mental-Health-Prediction"
        Description = "Machine learning & TF-IDF NLP system predicting mental health risk levels (Low, Medium, High) from survey and text data."
        Homepage    = ""
        Topics      = @("machine-learning", "nlp", "tfidf", "scikit-learn", "jupyter-notebook")
    },
    @{
        Name        = "product-analytics-ab-testing"
        Description = "Product analytics & randomized A/B testing case study evaluating onboarding uplift with hypothesis tests and confidence intervals."
        Homepage    = ""
        Topics      = @("ab-testing", "product-analytics", "statistics", "python", "power-bi")
    },
    @{
        Name        = "Sentiment-analyser"
        Description = "Exploratory NLP sentiment analysis notebook built with Python and Jupyter."
        Homepage    = ""
        Topics      = @("nlp", "sentiment-analysis", "python", "jupyter-notebook")
    }
)

foreach ($r in $repos) {
    $full = "$Owner/$($r.Name)"
    $topicArgs = @()
    foreach ($t in $r.Topics) { $topicArgs += "--add-topic"; $topicArgs += $t }

    if ($DryRun) {
        Write-Host "[DRY-RUN] $full" -ForegroundColor Cyan
        Write-Host "  desc:     $($r.Description)"
        if ($r.Homepage) { Write-Host "  homepage: $($r.Homepage)" }
        Write-Host "  topics:   $($r.Topics -join ', ')"
        continue
    }

    Write-Host "Updating $full..." -ForegroundColor Green
    $args = @("repo", "edit", $full, "--description", $r.Description) + $topicArgs
    if ($r.Homepage) {
        $args += "--homepage"
        $args += $r.Homepage
    }
    gh @args
}

Write-Host "`nDone! Remember to add a LICENSE file (e.g., MIT) to each repo — especially PixelCraft-Wallpaper-Studio — and pin your top 6 repos on your profile page." -ForegroundColor Yellow
