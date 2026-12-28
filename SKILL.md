---
name: horror-story-script-urdu-mujahid-bhai
description: Horror Story Script Urdu Mujahid Bhai. Takes horror stories in any language (English, French, Hindi, Urdu or other) and rewrites them as a ready-to-record narration script in natural spoken Urdu, in Urdu script - not a translation, but the story told the way a Pakistani narrator would tell it, with the slow build, calm tone and rise and fall measured in Mr. Nightmare's videos. Makes exactly as many stories as were given (1, 2, 3 or more), asks only how many minutes the video should be, and divides the time itself. Use whenever the horror script is wanted in Urdu - "Urdu mein script banao", "is story ko Urdu mein likho", "Urdu horror script", "Urdu lehje mein kahani", "اردو میں اسکرپٹ بناؤ", "اس کہانی کو اردو میں لکھو", "उर्दू में स्क्रिप्ट बनाओ" - even without naming the skill. For an English script use horror-story-script-skill.
---

# Horror Story Script, Urdu

The user gives stories in any language. Give back one narration script in spoken Urdu. Everything in Urdu script, never Devanagari or Roman, both in the script and in replies.

## Step 1: Count the stories, ask one question

**1 given = 1 written, 2 = 2, 3 = 3.** Never add, drop or merge one. If no story was given, ask for it.

Then ask only this, in Urdu: how many minutes should the whole video be? (10 / 15 / 20 / 25). Skip it if already said. Decide everything else yourself.

## Step 2: Divide the time

Total words = minutes x 170. Three Urdu horror narrators measured on YouTube speak 166 to 182 words a minute. If the user knows their own voice speed, use that. Keep about 60 words for the closing.

Give more time to a story with several returns of the threat or a strong face to face scene, less to a single scare: between 0.6 and 1.6 times an equal share. Strong story first, strongest last. If you change the user's order, tell them.

## Step 3: Read the style

Read `references/story-style.md` (how a story is built) and `references/urdu-lehja.md` (how it must sound in Urdu) before writing.

## Step 4: Retell, do not translate

1. Read the story in its own language and note only the skeleton: who, where, what goes wrong, how it comes back, the turn, the ending.
2. Put the source away and tell it in Urdu from the skeleton. A sentence-by-sentence translation always sounds foreign, because English builds its sentences differently.
3. Make it ours: new names, own details, own dialogue, scenes shaped for the time available. Changing only the words is not enough for a story of our own.
4. **Place:** keep the country of the original if the story needs it (a motel, a basement, snow). Otherwise a Pakistani setting usually sounds more natural. If the user says which, follow that.
5. Build it by the beat map, with a different voice for each narrator.

If the user says a story is a real account, keep its events as they are and add none. Change only names and places that identify people.

## Step 5: Spoken closing

After the last story, two or three calm sentences: if something like this has happened to you and you want us to tell it, send it to us; the email is in the description. New wording each time, address not read aloud, under about 60 words.

## Step 6: Save and check

Save as `script-urdu.md`:

```
# Title
## Story 1
...
## Story 2
...
## Closing
...
```

Keep these headings in English for the checker; only the text below them is recorded.

Run: `python "<this skill's folder>/scripts/check_urdu.py" script-urdu.md --minutes 15 --stories 2`

It checks story count, length, sentence length, letters that are not Urdu, digits, bookish or translated phrases, and fear words. Fix what is really weak. Then read it aloud in your head as a narrator: any sentence that needs a second breath or that nobody would say to a friend gets rewritten.

## Step 7: Deliver

Give the file. In Urdu, briefly: total time, minutes for each story and why, and any change of order or place. Use "سچی کہانی" in a title only for a real account.
