import os
import logging
import random
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, ConversationHandler

# Set up logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()
BOT_TOKEN = os.getenv('BOT_TOKEN')

# Define states
CHOOSING, READING, QUIZZING = range(3)

# Define lesson content
lessons = {
    'intro': [
        "Avalanche is a high-performance, scalable Layer 1 blockchain platform designed for decentralized applications and enterprise use cases.",
        "It was created by Ava Labs, founded by Professor Emin Gün Sirer, Kevin Sekniqi, and Maofan 'Ted' Yin at Cornell University.",
        "Avalanche launched its mainnet in September 2020 and has since become one of the fastest smart contract platforms in the blockchain industry.",
        "The native token of Avalanche is AVAX, which is used for paying transaction fees, staking to secure the network, and as a basic unit of account across Avalanche's multi-chain ecosystem.",
        "Avalanche is trusted by major institutions worldwide, including BlackRock, Citi, and Republic, for building enterprise-grade blockchain solutions."
    ],
    'features': [
        "Key features of Avalanche include:",
        "1. Snowman Consensus Protocol: A novel consensus mechanism that enables sub-second finality, high throughput, and energy efficiency — without relying on Proof of Work.",
        "2. Multi-Chain Architecture: Avalanche's Primary Network runs three specialized blockchains:\n"
        "   - C-Chain (Contract Chain): An EVM-compatible chain for smart contracts written in Solidity.\n"
        "   - P-Chain (Platform Chain): Manages validators, staking, and Avalanche L1 (subnet) creation.\n"
        "   - X-Chain (Exchange Chain): Handles the creation and trading of Avalanche Native Tokens.",
        "3. Customizable Layer 1s (Subnets): Developers can launch their own sovereign blockchains with custom rules, virtual machines, and token economics — all natively connected through Avalanche Interchain Messaging.",
        "4. EVM Compatibility: The C-Chain is fully compatible with Ethereum tooling (MetaMask, Hardhat, Remix), making it easy for Ethereum developers to migrate or build on Avalanche.",
        "5. Scalability: Avalanche's architecture enables near-infinite horizontal scalability. Each L1/subnet operates independently, so network congestion on one chain doesn't affect others.",
        "6. Low Fees & Fast Finality: Transactions finalize in about 1 second with very low gas fees compared to Ethereum mainnet."
    ],
    'start_guide': [
        "Welcome to 'Getting Started with Avalanche'! Let's begin your journey into the Avalanche ecosystem.",

        "Step 1: Set up an Avalanche Wallet\n"
        "- Visit Core (https://core.app) — the official wallet and portfolio manager for Avalanche\n"
        "- Core is available as a browser extension and mobile app\n"
        "- You can also use MetaMask by adding the Avalanche C-Chain network:\n"
        "  - Network Name: Avalanche C-Chain\n"
        "  - Chain ID: 43114\n"
        "  - RPC URL: https://api.avax.network/ext/bc/C/rpc\n"
        "  - Currency Symbol: AVAX\n"
        "  - Explorer: https://snowtrace.io",

        "Step 2: Acquire Some AVAX Tokens\n"
        "- For testnet (Fuji): Use the Avalanche Faucet to get free testnet AVAX\n"
        "- For mainnet: Purchase AVAX from major exchanges like Coinbase, Binance, or Kraken\n"
        "- You can also bridge assets from Ethereum or other chains using the Avalanche Bridge",

        "Step 3: Explore the Avalanche Explorer\n"
        "- Visit https://explorer.avax.network or https://snowtrace.io\n"
        "- Use it to view transactions, blocks, validators, and network activity across all chains",

        "Step 4: Join the Avalanche Community\n"
        "- Follow Avalanche on X (https://x.com/avax)\n"
        "- Join the official Discord server (https://discord.gg/avax)\n"
        "- Check out the Reddit community (https://reddit.com/r/avax)\n"
        "- Subscribe to the Snow Report newsletter for monthly ecosystem updates",

        "Step 5: Start Learning and Building\n"
        "- Explore the Avalanche Academy (https://build.avax.network/academy) for developer courses\n"
        "- Read the official documentation (https://build.avax.network/docs)\n"
        "- Try the Avalanche Starter Kit for deploying your first smart contract\n"
        "- Check out the Builder Console (https://build.avax.network/console) for managing deployments",

        "Congratulations! You've taken your first steps into the Avalanche ecosystem. Continue exploring to discover the full power of Avalanche's multi-chain architecture."
    ],
    'basic_ops': [
        "Welcome to Basic Operations on Avalanche! Let's explore the fundamental actions you can perform on the Avalanche network.",

        "1. Sending Transactions\n"
        "- Open your Core wallet or MetaMask (connected to Avalanche C-Chain)\n"
        "- Select 'Send' and enter the recipient's address\n"
        "- Specify the amount of AVAX to send\n"
        "- Review the transaction details — fees on Avalanche are typically fractions of a cent\n"
        "- Confirm and your transaction finalizes in about 1 second",

        "2. Exploring and Interacting with NFTs\n"
        "- NFTs on Avalanche are created and traded on the C-Chain using ERC-721/ERC-1155 standards\n"
        "- Browse NFT marketplaces like Joepegs, Campfire, or Salvor to explore Avalanche NFTs\n"
        "- Connect your wallet to these platforms to buy, sell, or trade NFTs\n"
        "- Many gaming projects on Avalanche (Off The Grid, MapleStory, Beam) have in-game NFT assets\n"
        "- View your NFT collection in the Core wallet or on NFT explorer platforms",

        "3. Staking AVAX\n"
        "- Staking secures the network and earns you rewards\n"
        "- To run a validator node, you need a minimum of 2,000 AVAX\n"
        "- For delegation, you can stake smaller amounts by choosing a validator to delegate to\n"
        "- Use Core wallet or the P-Chain to manage your staking\n"
        "- Validators must maintain at least 90% uptime to receive rewards",

        "4. Using the Avalanche Bridge\n"
        "- The Avalanche Bridge allows you to transfer assets between Ethereum and Avalanche\n"
        "- Visit Core (https://core.app) and use the built-in bridge feature\n"
        "- Bridge popular assets like WETH, USDC, USDT, and many more\n"
        "- Bridging is fast and has low fees compared to other cross-chain solutions",

        "5. Exploring DeFi on Avalanche\n"
        "- Avalanche has a thriving DeFi ecosystem with protocols like:\n"
        "  - Trader Joe (LFJ) — DEX and liquidity provider\n"
        "  - BENQI — Lending and liquid staking\n"
        "  - Aave — Lending and borrowing\n"
        "  - Dexalot — Central limit order book DEX\n"
        "- You can swap tokens, provide liquidity, lend, borrow, and farm yields\n"
        "- Always research protocols thoroughly and understand the risks involved",

        "6. Cross-Chain Transfers (C-Chain / P-Chain / X-Chain)\n"
        "- Avalanche's three chains serve different purposes\n"
        "- Use Core wallet to transfer AVAX between chains\n"
        "- Move AVAX to P-Chain for staking, to C-Chain for DeFi, or to X-Chain for fast token transfers\n"
        "- Cross-chain transfers within Avalanche are fast and low-cost",

        "Remember, always double-check addresses, transaction details, and smart contract interactions to ensure the security of your assets on Avalanche."
    ],
    'advanced': [
        "Welcome to Advanced Topics in Avalanche! Let's explore some of the more complex aspects of the Avalanche platform.",

        "1. Snowman Consensus Protocol — Deep Dive\n"
        "- Snowman Consensus works through repeated sub-sampled voting\n"
        "- A node queries a random subset of k=20 validators for their preference\n"
        "- If alpha=14 or more respond with the same answer, the node adopts that preference\n"
        "- After beta=20 consecutive rounds of agreement, the decision is finalized\n"
        "- Key innovations: subsampling (constant message overhead regardless of network size) and transitive voting (a vote for a block is a vote for all its ancestors)\n"
        "- No slashing: misbehaving validators simply don't receive rewards, but their stake is returned\n"
        "- The protocol is energy-efficient — no mining or intensive computation required",

        "2. Avalanche L1s (Subnets)\n"
        "- Avalanche L1s are sovereign, application-specific blockchains\n"
        "- Each L1 can define its own execution logic, consensus parameters, and fee structure\n"
        "- L1s can use any virtual machine: EVM, custom VMs, WASM-based VMs, etc.\n"
        "- Examples: DeFi Kingdoms (DFK Chain), Dexalot, Beam (gaming), MapleStory Universe\n"
        "- Avalanche Interchain Messaging (ICM) enables native communication between L1s\n"
        "- The Retro9000 grant program provides retroactive funding for L1 builders",

        "3. The C-Chain & EVM Development\n"
        "- The C-Chain runs the Coreth VM — a fork of go-ethereum optimized for Avalanche\n"
        "- Smart contracts are written in Solidity, just like on Ethereum\n"
        "- All standard Ethereum tooling works: Hardhat, Foundry, Remix, ethers.js, web3.js\n"
        "- Chain ID: 43114 (mainnet), 43113 (Fuji testnet)\n"
        "- The Fuji testnet is the primary testing environment for developers",

        "4. Tokenomics & AVAX Supply\n"
        "- AVAX has a capped supply of 720 million tokens\n"
        "- Transaction fees on Avalanche are burned, making AVAX deflationary over time\n"
        "- Staking rewards come from both remaining allocations and are designed to incentivize long-term participation\n"
        "- AVAX is used across all three Primary Network chains for fees and staking\n"
        "- Track burned AVAX at https://burnedavax.com",

        "5. Avalanche Community Proposals (ACPs)\n"
        "- ACPs are formal proposals for changes to the Avalanche protocol\n"
        "- They follow a structured process: proposal then discussion then implementation\n"
        "- Community members and developers can submit and review ACPs\n"
        "- Example: ACP-267 increased the validator uptime requirement from 80% to 90%\n"
        "- ACPs are tracked at https://build.avax.network/docs/acps",

        "6. Real-World Adoption & Enterprise Use Cases\n"
        "- Institutional tokenization: Progmat migrated $2B+ in tokenized securities to Avalanche\n"
        "- Avalanche Evergreen subnets are designed for enterprise/institutional use with permissioned environments\n"
        "- Gaming: Off The Grid, MapleStory Universe, Beam, and more run on Avalanche L1s\n"
        "- Music industry: Record Financial brought real-time royalty infrastructure to Avalanche\n"
        "- Avalanche is used for DeFi, NFTs, supply chain, loyalty programs, and more",

        "7. Developer Resources & Grants\n"
        "- Avalanche Academy: Free courses for all developer levels (https://build.avax.network/academy)\n"
        "- Codebase Incubator: Official accelerator for early-stage Web3 startups\n"
        "- Grant Programs: InfraBUIDL(), InfraBUIDL(AI), and Retro9000 provide funding\n"
        "- Codebase Hackathons: Regular hackathons with prizes and mentorship\n"
        "- Builder Console: Manage L1s, validators, and deployments from one place",

        "These advanced topics represent the cutting edge of Avalanche technology. Understanding them gives you deep insight into one of the most innovative blockchain ecosystems."
    ],
}

# Define quiz questions
quizzes = {
    'intro': [
        {
            'question': "What is Avalanche?",
            'options': ["A Layer 2 scaling solution", "A high-performance Layer 1 blockchain platform", "A cryptocurrency wallet", "A consensus algorithm only"],
            'correct': 1
        },
        {
            'question': "Who created Avalanche?",
            'options': ["Vitalik Buterin", "Satoshi Nakamoto", "Emin Gun Sirer and team at Cornell", "The Bitcoin Core team"],
            'correct': 2
        },
        {
            'question': "What is the native token of Avalanche?",
            'options': ["ETH", "AVAX", "SOL", "ADA"],
            'correct': 1
        },
        {
            'question': "When did Avalanche launch its mainnet?",
            'options': ["2018", "2019", "2020", "2021"],
            'correct': 2
        }
    ],
    'features': [
        {
            'question': "What consensus protocol does Avalanche use?",
            'options': ["Proof of Work", "Nakamoto Consensus", "Snowman Consensus", "Tendermint"],
            'correct': 2
        },
        {
            'question': "Which Avalanche chain is EVM-compatible for smart contracts?",
            'options': ["X-Chain", "P-Chain", "C-Chain", "A-Chain"],
            'correct': 2
        },
        {
            'question': "What are Avalanche's customizable blockchains called?",
            'options': ["Sidechains", "Parachains", "Rollups", "L1s (Subnets)"],
            'correct': 3
        },
        {
            'question': "How fast does Avalanche finalize transactions?",
            'options': ["10 minutes", "30 seconds", "About 1 second", "5 minutes"],
            'correct': 2
        }
    ],
    'start_guide': [
        {
            'question': "What is the official Avalanche wallet and portfolio manager?",
            'options': ["MetaMask", "Core", "Trust Wallet", "Phantom"],
            'correct': 1
        },
        {
            'question': "What is the Chain ID for Avalanche C-Chain mainnet?",
            'options': ["1", "56", "43114", "137"],
            'correct': 2
        },
        {
            'question': "What testnet does Avalanche use for development?",
            'options': ["Rinkeby", "Goerli", "Fuji", "Mumbai"],
            'correct': 2
        },
        {
            'question': "Where can you find Avalanche developer courses?",
            'options': ["Coursera", "Avalanche Academy", "YouTube only", "GitHub Wiki"],
            'correct': 1
        },
        {
            'question': "What is the Avalanche community newsletter called?",
            'options': ["The Avalanche Times", "Snow Report", "Chain Updates", "AVAX Weekly"],
            'correct': 1
        },
        {
            'question': "Which block explorer can you use for Avalanche C-Chain?",
            'options': ["Etherscan", "Snowtrace", "BscScan", "Polygonscan"],
            'correct': 1
        },
        {
            'question': "How can you get free testnet AVAX?",
            'options': ["Buy it on an exchange", "Mine it", "Use the Avalanche Faucet", "Request it via email"],
            'correct': 2
        },
        {
            'question': "Where is the official Avalanche documentation hosted?",
            'options': ["docs.ethereum.org", "build.avax.network/docs", "wiki.avalanche.com", "readthedocs.io/avalanche"],
            'correct': 1
        }
    ],
    'basic_ops': [
        {
            'question': "How long does a typical transaction take to finalize on Avalanche?",
            'options': ["10 minutes", "About 1 second", "30 seconds", "5 minutes"],
            'correct': 1
        },
        {
            'question': "What is the minimum AVAX required to run a validator node?",
            'options': ["100 AVAX", "500 AVAX", "2,000 AVAX", "10,000 AVAX"],
            'correct': 2
        },
        {
            'question': "Which DeFi protocol on Avalanche provides a central limit order book DEX?",
            'options': ["Aave", "BENQI", "Dexalot", "Uniswap"],
            'correct': 2
        },
        {
            'question': "What is the purpose of the Avalanche Bridge?",
            'options': ["Connect validators", "Transfer assets between Ethereum and Avalanche", "Bridge the P-Chain and X-Chain only", "Speed up consensus"],
            'correct': 1
        },
        {
            'question': "Which Avalanche chain do you move AVAX to for staking?",
            'options': ["C-Chain", "X-Chain", "P-Chain", "Any chain"],
            'correct': 2
        },
        {
            'question': "What uptime percentage must validators maintain to receive rewards?",
            'options': ["50%", "75%", "80%", "90%"],
            'correct': 3
        },
        {
            'question': "What should you always do before confirming a transaction?",
            'options': ["Close your wallet", "Double-check addresses and details", "Wait 24 hours", "Contact support"],
            'correct': 1
        }
    ],
    'advanced': [
        {
            'question': "In Snowman Consensus, how many validators does a node query per round (k)?",
            'options': ["5", "10", "20", "50"],
            'correct': 2
        },
        {
            'question': "What happens to misbehaving validators on Avalanche?",
            'options': ["Their stake is slashed", "They are permanently banned", "Their stake is returned but they receive no reward", "They must pay a fine"],
            'correct': 2
        },
        {
            'question': "What is the maximum supply of AVAX tokens?",
            'options': ["100 million", "500 million", "720 million", "Unlimited"],
            'correct': 2
        },
        {
            'question': "What happens to transaction fees on Avalanche?",
            'options': ["They go to validators", "They are burned", "They go to Ava Labs", "They are recycled into staking rewards"],
            'correct': 1
        },
        {
            'question': "What is Avalanche Interchain Messaging (ICM) used for?",
            'options': ["Sending emails", "Communication between Avalanche L1s", "Bridging to Bitcoin", "Validator coordination only"],
            'correct': 1
        },
        {
            'question': "What VM does the C-Chain run?",
            'options': ["Move VM", "Solana VM", "Coreth (EVM)", "CosmWasm"],
            'correct': 2
        },
        {
            'question': "What ACP increased the validator uptime requirement to 90%?",
            'options': ["ACP-100", "ACP-200", "ACP-267", "ACP-300"],
            'correct': 2
        }
    ],
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    logger.info(f"User {update.effective_user.id} started the bot")
    await send_main_menu(update, context)
    return CHOOSING

async def send_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [InlineKeyboardButton("Introduction to Avalanche", callback_data='intro')],
        [InlineKeyboardButton("Key Features", callback_data='features')],
        [InlineKeyboardButton("Getting Started", callback_data='start_guide')],
        [InlineKeyboardButton("Basic Operations", callback_data='basic_ops')],
        [InlineKeyboardButton("Advanced Topics", callback_data='advanced')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    message_text = "Welcome to the Avalanche Educational Bot! \n\nI'm here to help you learn about the Avalanche blockchain — one of the fastest and most scalable platforms in Web3.\n\nWhat would you like to learn about?"

    if update.message:
        await update.message.reply_text(message_text, reply_markup=reply_markup)
    else:
        await update.callback_query.message.edit_text(message_text, reply_markup=reply_markup)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()
    logger.info(f"User {update.effective_user.id} pressed button: {query.data}")

    if query.data == 'menu':
        await send_main_menu(update, context)
        return CHOOSING
    elif query.data in lessons:
        context.user_data['lesson'] = query.data
        context.user_data['lesson_index'] = 0
        context.user_data['quiz_index'] = 0
        context.user_data['score'] = 0
        await send_lesson(update, context)
        return READING
    else:
        await query.message.reply_text("I'm sorry, that option isn't available yet.")
        return CHOOSING

async def send_lesson(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    lesson = context.user_data['lesson']
    index = context.user_data['lesson_index']

    if index < len(lessons[lesson]):
        keyboard = [[InlineKeyboardButton("Next", callback_data='next')]]
        if index > 0:
            keyboard[0].insert(0, InlineKeyboardButton("Previous", callback_data='prev'))
        reply_markup = InlineKeyboardMarkup(keyboard)

        await update.callback_query.message.edit_text(
            lessons[lesson][index],
            reply_markup=reply_markup
        )
        return READING
    else:
        await update.callback_query.message.edit_text(
            "You've completed this lesson! Let's test your knowledge with a quiz.",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Start Quiz", callback_data='start_quiz')]])
        )
        return QUIZZING

async def navigate_lesson(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()

    if query.data == 'next':
        context.user_data['lesson_index'] += 1
    elif query.data == 'prev':
        context.user_data['lesson_index'] -= 1
    elif query.data == 'menu':
        await send_main_menu(update, context)
        return CHOOSING

    return await send_lesson(update, context)

async def start_quiz(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()

    return await send_quiz_question(update, context)

async def send_quiz_question(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    lesson = context.user_data['lesson']
    index = context.user_data['quiz_index']

    if index < len(quizzes[lesson]):
        question = quizzes[lesson][index]
        keyboard = [[InlineKeyboardButton(opt, callback_data=f'quiz_{i}') for i, opt in enumerate(question['options'])]]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await update.callback_query.message.edit_text(
            f"Question {index + 1}: {question['question']}",
            reply_markup=reply_markup
        )
        return QUIZZING
    else:
        score = context.user_data['score']
        total = len(quizzes[lesson])
        await update.callback_query.message.edit_text(
            f"Quiz completed! Your score: {score}/{total}\n"
            "Choose another topic to continue learning.",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Back to Menu", callback_data='menu')]])
        )
        return CHOOSING

async def handle_quiz_answer(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()

    lesson = context.user_data['lesson']
    index = context.user_data['quiz_index']
    question = quizzes[lesson][index]

    user_answer = int(query.data.split('_')[1])
    if user_answer == question['correct']:
        context.user_data['score'] += 1
        await query.message.reply_text("Correct!")
    else:
        await query.message.reply_text(f"Sorry, the correct answer was: {question['options'][question['correct']]}")

    context.user_data['quiz_index'] += 1
    return await send_quiz_question(update, context)

def main() -> None:
    logger.info("Starting bot...")
    application = Application.builder().token(BOT_TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            CHOOSING: [CallbackQueryHandler(button)],
            READING: [CallbackQueryHandler(navigate_lesson)],
            QUIZZING: [
                CallbackQueryHandler(start_quiz, pattern='^start_quiz$'),
                CallbackQueryHandler(handle_quiz_answer, pattern='^quiz_'),
                CallbackQueryHandler(button, pattern='^menu$'),
            ],
        },
        fallbacks=[CommandHandler("start", start)],
    )

    application.add_handler(conv_handler)

    logger.info("Bot is running...")
    application.run_polling()

if __name__ == "__main__":
    main()
