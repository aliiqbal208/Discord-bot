# 🤖 Discord Bot

A simple and lightweight Discord bot built with Python and discord.py that responds to mentions, direct messages, and basic commands.

## ✨ Features

- **Mention Response**: Automatically responds when mentioned in any channel
- **Direct Message Support**: Handles private messages from users
- **Basic Commands**: Simple command system with ping, hello, and help
- **Environment Configuration**: Secure token management using .env files
- **Real-time Logging**: Console output for debugging and monitoring

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- A Discord bot token
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/discord-bot.git
   cd discord-bot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   DISCORD_BOT_TOKEN=your_discord_bot_token_here
   ```

4. **Run the bot**
   ```bash
   python discord_bot.py
   ```

## 🔧 Configuration

### Discord Bot Setup

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create a new application
3. Go to the "Bot" section
4. Create a bot and copy the token
5. Add the bot to your server with appropriate permissions

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `DISCORD_BOT_TOKEN` | Your Discord bot token | ✅ Yes |

## 📋 Commands

| Command | Description | Usage |
|---------|-------------|-------|
| `ping` | Responds with "Pong!" | `ping` |
| `hello` | Bot greets the user | `hello` |
| `!help` | Shows available commands | `!help` |

## 🏗️ Project Structure

```
discord-bot/
├── discord_bot.py      # Main bot file
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (create this)
└── README.md          # This file
```

## 🛠️ Dependencies

- **discord.py** - Discord API wrapper for Python
- **python-dotenv** - Environment variable management
- **aiohttp** - Async HTTP client/server framework

## 🔒 Security

- **Never commit your bot token** to version control
- Use environment variables or .env files for sensitive data
- The `.env` file is already in `.gitignore` to prevent accidental commits

## 🚨 Troubleshooting

### Common Issues

1. **"No DISCORD_BOT_TOKEN found"**
   - Make sure you have a `.env` file with your token
   - Check that the token is correct

2. **Bot doesn't respond to commands**
   - Ensure the bot has the necessary permissions in your server
   - Check that the bot is online and connected

3. **Import errors**
   - Make sure all dependencies are installed: `pip install -r requirements.txt`

### Bot Permissions

Your bot needs these permissions in Discord:
- Send Messages
- Read Message History
- Use Slash Commands (if you add them later)

## 🚀 Deployment

### Local Development
```bash
python discord_bot.py
```

### Production
For production deployment, consider:
- Using a process manager like PM2
- Setting up proper logging
- Using environment variables instead of .env files
- Running in a Docker container

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [discord.py](https://github.com/Rapptz/discord.py)
- Inspired by the Discord bot community

## 📞 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check the [Discord.py documentation](https://discordpy.readthedocs.io/)
- Join the [Discord.py community server](https://discord.gg/dpy)

---

**Happy coding! 🎉**
