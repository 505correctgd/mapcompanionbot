#!/usr/bin/python3 
import discord
import random
import re
import winextra 
from discord.ext import commands


def main():

    def isCmd(content):
        return content.startswith(client.command_prefix)
    async def gather_thread_scores(thread):
        latest_by_judge = {}
        async for m in thread.history(limit=None, oldest_first=True):
            if m.author.bot:
                continue
            if isCmd(m.content):
                continue

            parsed = winextra.parseScore(m.content)
            if parsed is None or not winextra.in_range(parsed):
                continue
            latest_by_judge[m.author.id] = parsed

        return latest_by_judge
    print('f')
    intents = discord.Intents.default()
    intents.message_content = True
    client = commands.Bot(command_prefix="!", intents=intents)
    judgeTest = 1484767493900730538
    judgeLMUMC = 1365504302403289198
    judgeOct = 1444779213470040104
    allNonPlayers = []
    allLMPlayers = []
    clearanceTest = [1332914605365661767]
    clearanceLM = [1332914605365661767, 846877748281606144, 1111986380332089495, 386270564341383168, 1059751273882193930,1342238897320624259, 532331889655152642]
    clearanceOct = (1332914605365661767,1271018490358272064,1436058857452343416, 1333961354880618507, 1342238897320624259, 1219626450731405365, 984840908094730341, 1284509393135603869, 898613285488828426,748070500210835488, 1340695284853768193)
    eightBall = ['Probably.', 'YEAH! :D', 'It\'s looking like a yes...', 'That\'s like asking if Kaplor won LMUMC 1, so yes.','The Nonarchy and LMUMC gods say YES...', 'Oh, yes, oh yes, oh yes, oh yes.' ,'slightly yeah',  'Hmmm, I don\'t know.' , 'Possibly/Maybe', 'i\'m handling some work right now, so pls ask later, ty!', 'zzzz', 'This is rare. The spirits are completely neutral.', 'afoe poland world', 'can my left eye go yellow when i go to war?', 'hey you should leave me alone' , 'very slight no', 'looks like a nope!', 'ABSOLUTELY no!', 'No! What a dumb question to ask!',  'No.', 'I would say yes, but I want to troll, so i\'ll say no', 'I don\'t know, but what I do know is where you live.']
    forbiddenRandom = ['No', 'Disallowed.', 'You are not a producer.', 'Forbidden.', 'I refuse.', 'Fuck off!', 'My lawyer has advised me not to proceed.', 'You can\'t run this command!']
    allSubsOct = []
    allSubsLMUMC = []
    allSubsTest = []
    scoreLog = {}
    CATEGORY_IDS = [1527474870873489529, 1583901742737920090, 1532359898980028477, 1575920761925926972, 1424979784206913536]
    mapEmojiAvg = {
        "0️⃣":0,
        "1️⃣":1,
        "2️⃣":2,
        "3️⃣":3,
        "4️⃣":4,
        "5️⃣":5,
        "6️⃣":6,
        "7️⃣":7,
        "8️⃣":8,
        "9️⃣":9,
        "🔟":10,
        
    }
  
    global FINAL_PLAYERS
    FINAL_PLAYERS = []
    global subsLocked 
    subsLocked = None
    global subsLockedLMUMC
    global subsLockedOct
    with open("storage.txt", "r", encoding="utf-8") as k:
        Kcontent = k.read()
    subsLockedOct = True if "text" in Kcontent else False
    subsLockedLMUMC = True if "miku" in Kcontent else False
    global newSub
   # —————————————————————————————————————————————
    # CLASSES
    class Player:
        def __init__(self, name, id, confessional):
            self.name = name
            self.id = id
            self.confessional = confessional
    class Submission:
        def __init__(self, player, score):
            self.player = player
            self.score = score
    # —————————————————————————————————————————————
    def registerPlayer():
        pass
    async def generateForbiddenMsg(message):
        if random.randint(0,1000) == 69:
            await message.reply("This message is rare. Despite your luck, I may not let you use this command.")
        else:
            await message.reply(forbiddenRandom[random.randint(0, len(forbiddenRandom)-1)], mention_author=True)
    # —————————————————————————————————————————————
    async def findPlayer(name):
        flagFoundPlayer = False
        foundPlayer = None
        for jk in FINAL_PLAYERS:
            if name == jk.name:
                if not flagFoundPlayer:
                    flagFoundPlayer = True
                    foundPlayer = jk
                else:
                    await BOT_LOGS.send("<@1332914605365661767>, <@748070500210835488> HEYYYY!!!! There was an error regarding there being two of the same player name in the same player array! Please fix ASAP!")
                    raise Exception('Two or more players share a player name.')
        return foundPlayer
                
                
            

    @client.event
    async def on_ready():
        global BOT_LOGS
        BOT_LOGS = client.get_channel(1587724147423707227)
        print(BOT_LOGS)
        print(f'Reboot successful. Heh, you didn\'t even program a proper reboot message, Greece.')
        #testa = client.get_channel(1578627316198809732)
        #await testa.send("lowkey please submit tho")
        with open("Players.txt", "r", encoding="utf-8") as j:
            RAW_PLAYERS = j.read()
            PLAYER_ARRAY = RAW_PLAYERS.split("//")
            for ii in PLAYER_ARRAY:
                INDIV_ARRAY = ii.split("|")
                iii  = 0
                for thetest in INDIV_ARRAY:
                    try:
                        integerTest = int(thetest)
                    except:
                        iii +=1
                        continue
                    INDIV_ARRAY[iii] = integerTest
                    iii +=1
                FINAL_PLAYERS.append(Player(INDIV_ARRAY[0],INDIV_ARRAY[1],INDIV_ARRAY[2]))

        
            


    @client.event
    async def on_message(message):
        global subsLocked
        global subsLockedOct
        global subsLockedLMUMC
        #print("OCT " + str(subsLockedOct))
        #print("LMUMC " + str(subsLockedLMUMC))
        
        global newSub

        # Grabbing second to last message
        allMessages = [message async for message in message.channel.history(limit=2)]
        try:
            secondLastMessage = allMessages[1]
        except:
            return
        
        if message.author == client.user:
            return
        # TESTING
        if message.content.startswith('!bum'):
            ctx3 = message.content.replace("!bum ", "")
            targetPlayer = await findPlayer(ctx3)
            if targetPlayer:
                # print(targetPlayer)
                await client.get_channel(targetPlayer.confessional).send(f"Hello, I hope this message finds you well,{targetPlayer.name} (<@{targetPlayer.id}>) \n You have been eliminated. I also now know your IP Address, and have banned you from many servers. You will be sent to Jakarta, safe travels." )
        if message.content.startswith('ol!locksubs'):
            if message.author.id in clearanceTest:
                subsLocked = True
                await message.reply('Subs are now CLOSED!', mention_author=True)
            else:
                await generateForbiddenMsg(message)
            
        if message.content.startswith('ol!unlocksubs'):
            if message.author.id in clearanceTest:
                subsLocked = False
                await message.reply('Subs are now OPEN!', mention_author=True)
            else:
                await generateForbiddenMsg(message)
        
        # LMUMC
        if message.content.startswith('!lmumc locksubs'):
            if subsLockedLMUMC:
                await message.reply('Subs are already locked.', mention_author=True)
            else:
                if message.author.id in clearanceLM:
                    subsLockedLMUMC = True
                    await message.reply('Subs are now CLOSED!', mention_author=True)
                    with open("storage.txt", "a", encoding="utf-8") as p3:
                        p3.write("miku")
                else:
                    await message.reply('You cannot use that command.', mention_author=True)
            
        if message.content.startswith('!lmumc unlocksubs'):
            if subsLockedLMUMC:
                await message.reply('Subs are already unlocked.', mention_author=True)
            else:
                if message.author.id in clearanceLM:
                    subsLockedLMUMC = False
                    await message.reply('Subs are now OPEN!', mention_author=True)
                    with open("storage.txt", "w+", encoding="utf-8") as p4:
                        STORAGE_L = p4.read()
                        newStorage = STORAGE_L.replace("miku", "")
                        p4.write(newStorage)
                else:
                    await message.reply('You cannot use that command.', mention_author=True)
        
        # Nomnarchy
        if message.content.startswith('!non locksubs'):
            if message.author.id in clearanceOct:
                if subsLockedOct:
                    await message.reply('Subs are already locked.', mention_author=True)
                else:
                    subsLockedOct = True
                    with open("storage.txt", "a", encoding="utf-8") as p1:
                        p1.write("text")
                    await message.reply('Subs are now CLOSED!', mention_author=True)
            else:
                await message.reply('You cannot use that command.', mention_author=True)
            
        if message.content.startswith('!non unlocksubs'):
            if message.author.id in clearanceOct:
                if subsLockedOct:
                    subsLockedOct = False
                    await message.reply('Subs are now OPEN!', mention_author=True)
                    with open("storage.txt", "w+", encoding="utf-8") as p2:
                        STORAGE = p2.read()
                        #print(STORAGE)
                        newStorage = STORAGE.replace("text", "")
                        #print(newStorage)
                        p2.write(newStorage)
                else:
                    await message.reply('Subs are already open.', mention_author=True)
            else:
                await message.reply('You cannot use that command.', mention_author=True)
        # test

        if message.content.startswith('!rocaps'):
            await message.channel.send("**Wait for Rocaps Graxam T-Series Bat Anti-Mapping's Dawn...** ")
        if message.content.startswith('ol!submit'):
            print(subsLocked)
            if not subsLocked:
                judgeTestChannel = client.get_channel(judgeTest) 
               # await message.channel.send('**Sending to judging channel...**')
                newTestSub = await secondLastMessage.forward(judgeTestChannel, fail_if_not_exists=False)
                await newTestSub.add_reaction("0️⃣")
                await newTestSub.add_reaction("1️⃣")
                await newTestSub.add_reaction("2️⃣")
                await newTestSub.add_reaction("3️⃣")
                await newTestSub.add_reaction("4️⃣")
                await newTestSub.add_reaction("5️⃣")
                await newTestSub.add_reaction("6️⃣")
                await newTestSub.add_reaction("7️⃣")
                await newTestSub.add_reaction("8️⃣")
                await newTestSub.add_reaction("9️⃣")
                await newTestSub.add_reaction("🔟")         
                allSubsTest.append(newTestSub)               
                await message.channel.send('Your submission has been sent to Judging Channel.')
            else:
                await message.reply('Oop, you were late! Subs are now closed!', mention_author=True)
        elif message.content.startswith('!lmumc submit'):
            if not subsLockedLMUMC:
                judgeLMUMCChannel = client.get_channel(1365504302403289198)
               # await message.channel.send('Sending to judging channel...')
                try:
                    newLMSub = await secondLastMessage.forward(judgeLMUMCChannel, fail_if_not_exists=False)
                except discord.errors.Forbidden:
                    await message.channel.send('**This bot currently does not have permissions to send the sub to the judging channel. Please ping Louisiana Mapper for help.**')
                if "confessional" in message.channel.name:

                    if "\u2705-" in message.channel.name:
                        pass
                    else:
                        checkConfName = "\u2705 " + message.channel.name
                        await message.channel.edit(name=checkConfName)
                    await newLMSub.add_reaction("0️⃣")
                    await newLMSub.add_reaction("1️⃣")
                    await newLMSub.add_reaction("2️⃣")
                    await newLMSub.add_reaction("3️⃣")
                    await newLMSub.add_reaction("4️⃣")
                    await newLMSub.add_reaction("5️⃣")
                    await newLMSub.add_reaction("6️⃣")
                    await newLMSub.add_reaction("7️⃣")
                    await newLMSub.add_reaction("8️⃣")
                    await newLMSub.add_reaction("9️⃣")
                    await newLMSub.add_reaction("🔟")
                    allSubsLMUMC.append(newLMSub)                                        
                    await message.channel.send('Submission sent to Judging Channel.')
                else:
                    await message.reply('Submit in a confessional.', mention_author=True)
            else:
                await message.reply('Oop, you were late! Subs are now closed!', mention_author=True)      
              
        elif message.content.startswith('!non submit'):
            if not subsLockedOct:
                judgeOctChannel = client.get_channel(1444779213470040104)
                print(judgeOctChannel)
                if "confessional" not in message.channel.name:
                    await message.reply("Submit in a confessional!")
                    assert False
                else:
                    if "\u2705-" in message.channel.name:
                        pass
                    else:
                        checkConfName = "\u2705 " + message.channel.name
                        await message.channel.edit(name=checkConfName)
                    newOctSub = await secondLastMessage.forward(judgeOctChannel, fail_if_not_exists=False)
                    await message.channel.send('Sending to judging channel...')
                    # print('text')
                    await newOctSub.create_thread(
                        name="Submission:",
                        auto_archive_duration=10080 
                        )    
                    await message.channel.send('Submission sent to Judging Channel.')
            else:
                await message.reply('NU Subs are closed.k!', mention_author=True)
        elif message.content.startswith('!non judge'):
                
                await message.add_reaction("0️⃣")
                await message.add_reaction("1️⃣")
                await message.add_reaction("2️⃣")
                await message.add_reaction("3️⃣")
                await message.add_reaction("4️⃣")
                await message.add_reaction("5️⃣")
                await message.add_reaction("6️⃣")
                await message.add_reaction("7️⃣")
                await message.add_reaction("8️⃣")
                await message.add_reaction("9️⃣")
                await message.add_reaction("🔟")
        #elif message.content.startswith('!non excuse'):
         #  excuser = message. TO BE CONTRINUED
        elif message.content.startswith('!non clearchannels'):
            if message.author.get_role(1583883885723258891) is None:
                await generateForbiddenMsg(message)
            else:
                for t in message.guild.channels:
                    print(t)
                    if t.name.startswith("\u2705"):
                        newConfName = t.name.replace("\u2705-", "")
                        await t.edit(name=newConfName)
                    '''if t.category_id in CATEGORY_IDS:
                        roleL = message.guild.get_role(1583883885723258891)
                        overwrite = discord.PermissionOverwrite() 
                        overwrite.view_channel = True
                        await t.set_permissions(roleL, overwrite=overwrite)'''
                        

            

        elif message.content.startswith('!non predict'):
            await message.reply(eightBall[random.randint(0, len(eightBall)-1)], mention_author=True)
        elif message.content.startswith('!non average'):
            await average(message)
        elif message.author.id == 1400150873971359956:
           # await message.reply("Hey! Don't tell me what to do or I will fo", mention_author=True)
           pass
        elif message.content.startswith('!non register'):
            # CODE IS CURRENTLY NOT FUNCTIONAL.
            ## arrayPlayInfo = playerInfo.split()
           ## allNonPlayers.append(Player(arrayPlayInfo[0],arrayPlayInfo[1],message.channel.id))
           # with open("The.txt", "x") as j:
              #  j.write(f"{playerInfo} \n")
               # await message.reply("hell prison")
            with open("Players.txt", "a") as j:
                j.write("Test")
            pass
        elif message.content.startswith("!non playertest"):
            try:
                x = random.randint(0, len(allNonPlayers)-1)
                y = random.randint(0,2)
            except:
                print("Tortilla. better known as TORT. Delphic, better known as N*RVON THE 49ers LOVER")
                return
        
            if y == 1:
                await message.channel.send(allNonPlayers[x].name)
            elif y == 2:
                await message.channel.send(allNonPlayers[x].id)
            else:
                await message.channel.send(allNonPlayers[x].confessional)
        


            
        '''if message.content.startswith('oct!avgsubs'):
            if message.author.id in clearanceOct:
                judgingScores = []
                for i in allSubsOct:
                    print(type(i))
                    judgingScores = []
                    for k in i.reactions:
                        print(i.reactions)
                        judgingScores.append(mapEmojiAvg[k])
                        print(judgingScores)
                    for l in list(range(10)):

                        judgingScores.remove(l)
                    totalScore = sum(judgingScores)/(judgingScores)
                    await message.channel.send("Submission "+allSubsOct.index(i)+": "+totalScore)'''

                    
            
                
           # else:
                # await message.reply('You cannot use that command.', mention_author=True)

    async def average(ctx):
        print("text")
        if ctx.author.id not in clearanceOct and ctx.author.get_role(1444842065614737501) is None: 
            await generateForbiddenMsg(ctx)
            return
        if not isinstance(ctx.channel, discord.Thread):
            await ctx.reply("Run this inside a submission's thread, What the fuck are you doing?", mention_author=True)
            return
        collected = await gather_thread_scores(ctx.channel)
        scoreLog[ctx.channel.id] = collected

        if len(collected) == 0:
            scoreLog.pop(ctx.channel.id, None)
            await ctx.reply("I couldn't find any scores in this thread yet.", mention_author=True)
            return

        output = winextra.format_results(scoreLog[ctx.channel.id])
        await ctx.reply(output, allowed_mentions=discord.AllowedMentions.none())
        scoreLog.pop(ctx.channel.id, None)


    '''intents = discord.Intents.default()
    client = MyClient(intents=intents)'''
    with open("secretsdontlook.txt", "r") as file:
        BOT_TOKEN = file.read().strip()
    client.run(BOT_TOKEN)
    
if __name__ == "__main__":
    main()

     
    