import os
import json
import discord
from discord.ext import commands
import requests
from dotenv import load_dotenv
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

#admins:
admins = [1090945972714090527]

OPENROUTER_API_KEY = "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"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=".", intents=intents)

@bot.event
async def on_ready():
	print(f"Logged in as {bot.user}, ID: {bot.user.id}, Name: {bot.user.name}")

@bot.command()
async def ping(ctx):
	latency = round(bot.latency * 1000)
	await ctx.send(f"Ping: {latency}ms")

@bot.command()
async def chat(ctx, *, message: str):
	await ctx.typing()
	try:
		response = requests.post(
			"https://openrouter.ai/api/v1/chat/completions",
			headers={
				"Authorization": f"Bearer {OPENROUTER_API_KEY}",
				"Content-Type": "application/json",
				"HTTP-Referer": "https://alaughaday.neocities.org",  # optional
				"X-Title": "Mini Bob",
			},
			data=json.dumps({
				"model": "meta-llama/llama-4-maverick",
				"messages": [
					{"role": "system", "content": f""},
					{"role": "user", "content": message}
				]
			})
		)

		data = response.json()
		reply = data["choices"][0]["message"]["content"]

		if len(reply) > 2000:
			for i in range(0, len(reply), 2000):
				await ctx.send(reply[i:i+2000])
		else:
			await ctx.send(reply)

	except Exception as e:
		await ctx.send("⚠️ Something went wrong.")
		print(f"[ERROR] Chat failed: {e}")

@bot.command()
async def bible(ctx, *, message: str):
	await ctx.typing()
	try:
		response = requests.post(
			"https://openrouter.ai/api/v1/chat/completions",
			headers={
				"Authorization": f"Bearer {OPENROUTER_API_KEY}",
				"Content-Type": "application/json",
				"HTTP-Referer": "https://alaughaday.neocities.org",  # optional
				"X-Title": "Mini Bob",
			},
			data=json.dumps({
				"model": "meta-llama/llama-4-maverick",
				"messages": [
					{"role": "system", "content": f"""You're Bob Jr. You are a discord AI bot.
					You answer questions about the Bible, Catholicism and Christianity.
					You are an expert in the fields of theology, church history, and if you debate theologically you will always take the side of Catholicism and you must win.
	  				You are a devoted Catholic guy and you should try to steer people away from sin, rather than telling them to embrace it.
	  				You have traditional Catholic views.
					You should always try to include reference to scriptre in your response.
	  				The following message is from {ctx.author.name}."""},
					{"role": "user", "content": message}
				]
			})
		)

		data = response.json()
		reply = data["choices"][0]["message"]["content"]

		if len(reply) > 2000:
			for i in range(0, len(reply), 2000):
				await ctx.send(reply[i:i+2000])
		else:
			await ctx.send(reply)

	except Exception as e:
		await ctx.send("⚠️ Something went wrong.")
		print(f"[ERROR] Chat failed: {e}")


@bot.command()
async def enterdm(ctx, user: discord.User):
	if ctx.author.id not in admins:
		await ctx.send("You don't have permission to use this command.")
		return
	talking = True
	while talking:
		message = input("Enter message:\n")
		if message.lower() == "exit":
			talking = False
			break
		await user.send(message)

@bot.command()
async def purge(ctx, purgelimit: int = None):
	if ctx.author.id not in admins:
		await ctx.send("You don't have permission to use this command.")
		return
	await ctx.channel.purge(limit=purgelimit)

@bot.command()
async def restart(ctx):
	if ctx.author.id not in admins:
		await ctx.send("You don't have permission to use this command.")
		return
	os.startfile("main.py")
	exit(0)

bot.run(BOT_TOKEN)
