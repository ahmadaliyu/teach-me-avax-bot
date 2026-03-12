# Teach Me AVAX Bot

## Overview

A Telegram educational bot designed to teach users about the **Avalanche blockchain**. The bot provides interactive lessons and quizzes covering everything from the basics of Avalanche to advanced topics like Snowman Consensus, Avalanche L1s (Subnets), and DeFi.

The bot onboards new users into the Avalanche ecosystem through a structured, interactive learning experience — all within Telegram.

## Features

- **Interactive Lessons:** Step-by-step educational content delivered via inline keyboard navigation (Next/Previous)
- **Quizzes:** Multiple-choice quizzes at the end of each lesson to reinforce learning
- **Score Tracking:** Users receive a score at the end of each quiz
- **5 Topic Modules:**
  1. **Introduction to Avalanche** — What Avalanche is, its origins, AVAX token
  2. **Key Features** — Snowman Consensus, multi-chain architecture (C/P/X-Chain), subnets, EVM compatibility
  3. **Getting Started** — Wallet setup (Core, MetaMask), acquiring AVAX, explorer, community resources
  4. **Basic Operations** — Sending transactions, NFTs, staking, Avalanche Bridge, DeFi, cross-chain transfers
  5. **Advanced Topics** — Consensus deep dive, L1s/Subnets, C-Chain development, tokenomics, ACPs, enterprise adoption, grants

## Tech Stack

- **Python 3.11+**
- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) (v21+)
- [python-dotenv](https://github.com/theskumar/python-dotenv)

## Setup

1. **Clone the repository:**
   ```bash
   git clone git@github.com:ahmadaliyu/teach-me-avax-bot.git
   cd teach-me-avax-bot
   ```

2. **Create a virtual environment and install dependencies:**
   ```bash
   python3 -m venv botenv
   source botenv/bin/activate
   pip install -r requirements.txt
   ```

3. **Create a `.env` file** with your Telegram bot token:
   ```
   BOT_TOKEN=your-telegram-bot-token-here
   ```

4. **Run the bot:**
   ```bash
   python bot.py
   ```

5. **Open Telegram** and message your bot with `/start`

## Project Structure

```
teach-me-avax-bot/
├── bot.py              # Main bot with all Avalanche lessons and quizzes
├── test_bot.py         # Test/development version of the bot
├── requirements.txt    # Python dependencies
├── README.md           # This file
├── .env                # Bot token (not committed)
└── .gitignore          # Git ignore rules
```

## Resources

- [Avalanche Website](https://www.avax.network/)
- [Avalanche Documentation](https://build.avax.network/docs)
- [Avalanche Academy](https://build.avax.network/academy)
- [Core Wallet](https://core.app)
- [Snowtrace Explorer](https://snowtrace.io)
- [Avalanche Discord](https://discord.gg/avax)

## License

This project is open source.
