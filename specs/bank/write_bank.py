import json, os
OUT="/home/claude/richinlife-videos/specs/bank"
os.makedirs(OUT, exist_ok=True)
def P(*l, s=2.0): return {"type":"paper","lines":list(l),"seconds":s}
def K(t, s=1.8): return {"type":"punch","text":t,"seconds":s}
def G(off,on,s=2.0): return {"type":"toggles","off":off,"on":on,"seconds":s}
def C(t,s=2.1): return {"type":"clock","text":t,"seconds":s}
def I(pic,t,s=2.0): return {"type":"picture","pic":pic,"text":t,"seconds":s}
O={"type":"outro","seconds":2.6}
def save(name, scenes, title, caption, tags, music=0.9, frame="square", extra=None):
    spec={"frame":frame,"disclaimer":"","music":music,"scenes":scenes,
          "post":{"title":title,"caption":caption,"tags":tags}}
    if extra: spec.update(extra)
    json.dump(spec,open(f"{OUT}/{name}.json","w"),indent=1,ensure_ascii=False)
    return name
names=[]
HASH_M="#motivation #discipline #selfimprovement #mindset #richinlife"
HASH_T="#moneytips #ukmoney #personalfinanceuk #savingmoney #richinlife"

# ---------- M shorts (10:00, clean, text + hype music) ----------
m=[
("M34_nobody_is_coming",[K("NOBODY'S\nCOMING."),P("No rescue.","No perfect moment."),I("road","IT'S\nON YOU"),G("Waiting","Working"),P("Hard? Yes.","Worth it? Also yes."),K("START\nTODAY."),C("What are you starting?")],"Nobody is coming to save you","Nobody's coming. So start. What are you starting this week? 👇"),
("M35_tired_isnt_a_reason",[P("Tired?"),K("DO IT\nTIRED."),P("Tired people","still build things."),I("stairs","ONE MORE\nSTEP"),G("Excuse","Effort"),P("Rest after.","Not instead."),C("Done it tired today?")],"Tired isn't a reason to stop","Rest after. Not instead. 👇"),
("M36_small_wins_stack",[K("10 PUSH-UPS\nA DAY."),P("Feels like nothing."),P("365 days later:","3,650 push-ups."),I("summit","SMALL\nSTACKS UP"),G("Someday","Daily"),K("START\nSMALL."),C("What's your daily 10?")],"Small things every day add up","10 a day is 3,650 a year. What's your daily 10? 👇"),
("M37_your_circle",[P("Look at your","five closest people."),K("THAT'S\nYOUR\nLEVEL."),P("Want more?"),I("arms","RAISE\nTHE ROOM"),G("Moaners","Builders"),P("Choose the room","you grow in."),C("Who pushes you?")],"Your circle sets your level","Choose the room you grow in. Who pushes you? 👇"),
("M38_finish_the_year",[K("2 WEEKS\nLEFT."),P("Most people","have already quit."),P("Not you."),I("road","FINISH\nSTRONG"),G("January","Now"),K("WHY\nWAIT?"),C("What will you finish?")],"Finish the year strong","Don't wait for January. What will you finish before the year's out? 👇"),
("M39_quiet_work",[P("Nobody claps","at 6am."),K("DO IT\nANYWAY."),P("Quiet work.","Loud results."),I("stairs","KEEP\nCLIMBING"),G("Applause","Progress"),P("They'll notice","when it's done."),C("What are you building?")],"Quiet work, loud results","Nobody claps at 6am. Do it anyway. 👇"),
("M40_promise_to_yourself",[P("You'd never let","a mate down."),K("SO WHY\nLET YOURSELF\nDOWN?"),P("Keep the small","promises to you."),I("summit","SELF\nRESPECT"),G("Snooze","Stand up"),K("SHOW\nUP."),C("What did you promise yourself?")],"Keep the promises you make to yourself","Keep the small promises. That's self-respect. 👇"),
]
for n,sc,t,cap in m: names.append(save(n,sc,t+" #shorts",cap+"\n"+HASH_M,["motivation","discipline","self improvement","mindset"]))

# ---------- H highlighter (18:00, uncut, 1-2 swears in video only) ----------
h=[
("H2026-12-14",[P("Christmas on","a credit card?"),K("JANUARY\nREMEMBERS."),P("Interest doesn't","care about tinsel."),P("Spend what you have.","Not what you'll owe."),C("Paying for last Christmas still?"),O],"January remembers","Spend what you have, not what you'll owe. Not financial advice."),
("H2026-12-15",[P("Buy now.","Pay later."),K("STILL\nPAYING."),P("Later comes","bloody fast."),P("If you can't buy it now,","you can't afford it."),C("Ever regretted one?"),O],"Buy now, pay later still means paying","If you can't buy it now, you can't afford it. Not financial advice."),
("H2026-12-16",[P("Gifts to impress","people you don't like?"),K("STOP\nIT."),P("A card and a laugh","beats debt."),P("Nobody remembers","the price tag."),C("Best cheap gift you've had?"),O],"Gifts don't need to impress","Nobody remembers the price tag. Not financial advice."),
("H2026-12-17",[P("Payday hits."),P("Gone in a week."),K("WHERE'S\nIT GOING?"),P("Check your bank app.","Every damn Sunday."),C("Do you know where it went?"),O],"Where does your money go?","Check your bank app every week. Not financial advice."),
("H2026-12-18",[P("Christmas party","£80 night out."),P("Taxi, drinks,","kebab, regret."),K("SET A\nLIMIT."),P("Cash in your pocket.","Card stays home."),C("What's your party limit?"),O],"Set a limit for the Christmas party","Cash in your pocket, card stays home. Not financial advice."),
("H2026-12-19",[P("New year,","new phone?"),K("YOURS\nWORKS."),P("£40 a month","for 2 years."),P("That's £960","for slightly better selfies."),C("How old is your phone?"),O],"Your phone still works","£40 a month for 2 years is £960. Illustrative. Not financial advice."),
("H2026-12-20",[P("Boxing Day sale.","Saving 50%!"),K("SPENDING\n50%."),P("A bargain you","didn't need is crap value."),P("Make the list","before you shop."),C("Sales: list or no list?"),O],"A sale is still spending","Make the list before you shop. Not financial advice."),
]
for n,sc,t,cap in h: names.append(save(n,sc,t+" #shorts",cap+"\n#moneytips #ukmoney #christmasmoney #richinlife",["money tips","uk money","christmas budget","money habits"],extra={"frame":"square"}))

# ---------- T money lessons (15:00 + 21:00, YouTube; clean) ----------
t=[
("T13_christmas_3_pots",[K("CHRISTMAS\nIN 3 POTS."),P("Gifts. Food.","Going out."),P("£300 budget?"),P("£150 gifts","£100 food · £50 out"),K("POT EMPTY?\nSTOP."),C("Which pot runs out first?")],"Christmas budget in 3 pots","£300 split into gifts, food and going out. Illustrative. Which pot runs out first? 👇 Not financial advice."),
("T14_whats_aer",[K("WHAT'S\nAER?"),P("The yearly rate","with interest added in."),P("£1,000 at 4% AER","≈ £1,040 after a year."),K("COMPARE\nAER."),P("Not the headline","bonus rate."),C("What rate is yours?")],"What AER means on savings","AER = the yearly rate including compounding. Illustrative. Rates change. Not financial advice."),
("T15_self_assessment",[K("SELF-EMPLOYED?\nSIDE HUSTLE?"),P("Online tax return","due 31 January."),P("Miss it:","£100 fine straight away."),K("DON'T LEAVE\nIT TILL\nJANUARY."),P("Start it this week."),C("Done yours yet?")],"Self Assessment deadline: 31 January","Online returns are due 31 January, and late ones get a £100 penalty. Check GOV.UK. Not financial advice."),
("T16_latte_maths",[K("£3.50\nA DAY."),P("5 days a week."),P("£17.50 a week","= £910 a year."),K("NOT\n'JUST A\nCOFFEE'."),P("Keep it if you love it.","Just know the number."),C("What's your daily £3.50?")],"The real cost of a daily £3.50","£3.50 x 5 days x 52 weeks = £910 a year. Not financial advice."),
("T17_one_month_ahead",[K("LIVE ONE\nMONTH\nAHEAD."),P("This month's pay","covers next month."),P("No more","payday panic."),P("Build it slowly:","a bit each month."),K("BREATHE."),C("How far ahead are you?")],"Get one month ahead","Spend last month's pay, not this month's. Not financial advice."),
("T18_minimum_payment_trap",[K("MINIMUM\nPAYMENTS?"),P("They keep you","in debt for years."),P("Pay more than","the minimum."),P("Even £20 extra","cuts the interest."),K("CLEAR IT\nFASTER."),C("Paying the minimum?")],"The minimum payment trap","Pay more than the minimum when you can. Struggling? MoneyHelper is free and impartial. Not financial advice."),
("T19_sinking_fund_car",[K("CAR MOT\n+ SERVICE?"),P("About £300 a year."),P("Divide by 12."),K("£25 A\nMONTH."),P("No more","surprise bills."),C("What bill always catches you out?")],"Stop car bills catching you out","£300 a year ÷ 12 = £25 a month. Illustrative. Not financial advice."),
("T20_cashback_isnt_saving",[K("10%\nCASHBACK!"),P("Spend £100,","get £10 back."),K("YOU'RE STILL\n£90\nDOWN."),P("Only buy what you","were buying anyway."),C("Fallen for this?")],"Cashback isn't saving","Spend £100, get £10 back: you're still £90 down. Not financial advice."),
("T21_pay_yourself_first",[K("PAY YOURSELF\nFIRST."),P("Payday:","savings go out first."),P("Then bills.","Then spending."),G("Save what's left","Spend what's left"),K("AUTOMATE\nIT."),C("Do you save first?")],"Pay yourself first","Savings out on payday, then bills, then spending. Not financial advice."),
("T22_emergency_fund_target",[K("EMERGENCY\nFUND?"),P("Step 1:","£1,000."),P("Step 2:","3 months of essentials."),P("Essentials £1,200/month?","Target £3,600."),K("START\nAT £1,000."),C("How far are you?")],"How big should your emergency fund be?","£1,200 a month of essentials x 3 = £3,600. Illustrative. Not financial advice."),
("T23_round_ups",[P("Coffee £2.60."),P("Round up to £3.","40p saved."),K("ON EVERY\nCARD\nPAYMENT."),P("Small change","adds up quietly."),C("Use round-ups?")],"Round-ups: saving without noticing","Round each card payment up to the next pound and save the difference. Not financial advice."),
("T24_gift_list_rule",[K("GIFT\nLIST\nRULE."),P("Names first.","Then a price."),P("Total it up","before you shop."),K("OVER?\nCUT IT."),P("No list,","no shopping."),C("Got your list?")],"Write the gift list before you shop","Names, a price each, total it, then shop. Not financial advice."),
("T25_payday_plan",[K("PAYDAY\nPLAN."),P("Day 1:","bills, savings, pots."),P("What's left","is for spending."),G("Guessing","Planning"),K("10 MINUTES.\nDONE."),C("Got a payday plan?")],"A 10-minute payday plan","Bills, savings and pots on day one. What's left is for spending. Not financial advice."),
("T26_free_fun",[K("FREE\nDECEMBER\nPLANS."),P("Lights walk.","Film night."),P("Board games.","Park run."),K("FUN ISN'T\nA PRICE\nTAG."),C("Best free plan?")],"Free things to do in December","Fun isn't a price tag. Best free plan? 👇 Not financial advice."),
]
for n,sc,ti,cap in t: names.append(save(n,sc,ti+" #shorts",cap+"\n"+HASH_T,["money tips","uk money","personal finance uk","saving money"]))

# ---------- Voiced hype (12:00, Dan, ElevenLabs at render time) ----------
v=[
("M27v_nobody_owes_you",["[intense, shouting] Nobody owes you a damn thing.","[firm] Not your boss. Not the government. Not your mates.","[driven] If you want more, you go and get it.","[angry] Stop waiting for someone to notice you.","[building energy] Get better so they can't ignore you.","[passionate] Every morning you get up is another chance.","[serious, slower] Use it, or someone else will.","[shouting] So get off your arse and go take it."],[I("road","NOBODY\nOWES YOU",1),P("Not your boss.","Not your mates."),K("GO GET\nIT."),G("Waiting","Working"),I("stairs","CAN'T\nIGNORE YOU"),P("Every morning","is a chance."),C("Use it."),K("GO TAKE\nIT.")],"Nobody owes you anything"),
("M28v_scroll_less",["[intense] You've scrolled for two hours today.","[angry] Two hours watching other people live their lives.","[firm] That's fourteen hours a week. Gone.","[driven] Imagine putting that into something that pays you back.","[building energy] A skill. A side hustle. Your body.","[passionate] Your phone is making someone else rich.","[serious, slower] Put it down.","[shouting] And build your own shit for once."],[K("2 HOURS\nSCROLLING."),P("Watching other","people live."),K("14 HOURS\nA WEEK."),I("stairs","BUILD\nINSTEAD"),P("A skill.","A side hustle."),G("Scroll","Build"),C("Put it down."),K("BUILD\nYOURS.")],"Put the phone down"),
("M29v_december_excuse",["[intense, shouting] Don't you dare say you'll start in January.","[firm] January is just December with worse weather.","[angry] You said that last year. And the year before.","[driven] Start today. Badly, if you have to.","[building energy] By January you'll be four weeks ahead.","[passionate] While everyone else is just starting, you're moving.","[serious, slower] Nobody remembers who started on the first.","[shouting] They remember who didn't fucking stop."],[K("NOT\nJANUARY."),P("You said that","last year."),I("road","START\nTODAY"),G("January","Today"),P("4 weeks","ahead."),I("summit","ALREADY\nMOVING"),C("Start badly."),K("DON'T\nSTOP.")],"Don't wait for January"),
("M30v_comfort_zone",["[firm] Your comfort zone is lovely.","[intense] Nothing grows there.","[angry] Same job. Same money. Same moans. Every year.","[driven] Want something different? Do something different.","[building energy] Ask for the raise. Learn the skill. Make the call.","[passionate] Scared? Good. That means it matters.","[serious, slower] Comfort today is regret later.","[shouting] So get uncomfortable, and get after it."],[P("Your comfort zone","is lovely."),K("NOTHING\nGROWS\nTHERE."),P("Same job.","Same moans."),G("Comfort","Growth"),I("stairs","DO\nDIFFERENT"),P("Scared?","Good."),C("Get uncomfortable."),K("GET AFTER\nIT.")],"Nothing grows in your comfort zone"),
("M31v_two_jobs",["[intense] Working two jobs and still skint?","[firm] Then the hours aren't the problem. The plan is.","[driven] Know where every pound goes.","[building energy] Cut what doesn't matter. Save before you spend.","[passionate] Hard work plus a plan beats hard work alone.","[angry] Grafting with no plan is just being busy.","[serious, slower] Make your graft count.","[shouting] Work hard, and work bloody smart."],[K("TWO JOBS.\nSTILL\nSKINT?"),P("It's not the hours.","It's the plan."),I("road","KNOW EVERY\nPOUND"),G("Busy","Building"),P("Save first.","Spend second."),I("summit","GRAFT\nCOUNTS"),C("Got a plan?"),K("WORK\nSMART.")],"Hard work needs a plan"),
("M32v_prove_them_wrong",["[intense, shouting] They said you'd never do it.","[firm] Good. Write their names down.","[driven] Not to hate them. To remember.","[building energy] Every early morning, every late night, every no.","[passionate] Turn it into fuel.","[angry] Stop explaining yourself to people who don't get it.","[serious, slower] Let the results talk.","[shouting] And make them so fucking loud they can't be missed."],[K("THEY SAID\nNEVER."),P("Remember it."),I("stairs","USE IT\nAS FUEL"),P("Early mornings.","Late nights."),G("Explaining","Proving"),I("summit","RESULTS\nTALK"),C("Let them watch."),K("MAKE IT\nLOUD.")],"Let your results talk"),
("M33v_one_year",["[firm] Give me one year.","[intense] One year of no excuses.","[driven] Gym four times a week. Save every month. Learn one skill.","[building energy] One year from now you won't recognise yourself.","[passionate] Your bank, your body, your head, all different.","[angry] Or stay the same and moan about it again next Christmas.","[serious, slower] Your choice.","[shouting] One year. No excuses. Go."],[K("ONE\nYEAR."),P("No excuses."),P("Train. Save.","Learn."),I("summit","NEW\nYOU"),G("Same","Different"),P("Or moan again","next Christmas."),C("Your choice."),K("NO\nEXCUSES.")],"Give me one year"),
]
for n,says,scenes,ti in v:
    assert len(says)==len(scenes)
    sc=[dict(s,say=x.split("] ",1)[1]) for s,x in zip(scenes,says)]
    for s in sc: s.pop("seconds",None)
    save(n,sc,ti+" #shorts",ti+". Follow for more. 👇\n"+HASH_M,["motivation","discipline","self improvement","mindset"],music=0.16,extra={"sign_lines":["Follow for more.","Now move."]})
    open(f"{OUT}/{n}.voice.txt","w").write("\n\n".join(says)+"\n")
    names.append(n)

# maths checks
assert 3.50*5*52==910; assert 1000*1.04==1040; assert 300/12==25; assert 1200*3==3600; assert 40*24==960; assert 150+100+50==300; assert 10*365==3650
import re
bad=[w for n in os.listdir(OUT) if n.endswith(".json") for w in ["fuck","shit","arse","damn","bloody","crap"] if w in json.load(open(f"{OUT}/{n}"))["post"]["caption"].lower()+json.load(open(f"{OUT}/{n}"))["post"]["title"].lower()]
print(len(names),"specs; swears in captions/titles:",bad)
