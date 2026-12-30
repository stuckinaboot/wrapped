# Is it clear?

A film can be true and beautiful and still leave people asking "what does that mean?" The maker is the last to notice.

## While writing

- **Say what the subject is,** early and in a few plain words, unless everyone knows. A name isn't an explanation.
- **Start right away.** About five seconds in, a viewer knows the subject and the period and has seen something real happen. Open on one of the most startling facts, before the title if that's stronger, but save the one the ending needs. Let that first moment teach the visual idea. If the idea needs setting up first, pick a simpler one.
- **Don't explain the style.** "A forest keeps its story in rings" only justifies drawing rings. "A dry spring, then the wettest autumn in 40 years" is about the year. Saying what a mark counts is fine when it's needed: "Each leaf is 100 trees." A mark should mean one thing for the whole film.
- **Use words people already know.** Watch for the subject's own jargon, for words borrowed from the picture's world, and for regional ones. A clever word that needs explaining isn't worth it.
- **Make each caption stand alone.** What is it, who did it, why should I care? Be careful with "it", "now" and "through".
- **Write dates that last.** People may watch next year, so "in January" beats "this January" or "last month".
- **Use the names people know,** and make clear what each number is about.
- **Watch what the picture says about the words.** Crossing out "Free entry" says the opposite of keeping it.
- **Numbers shouldn't raise questions.** If two seem to disagree, or one sounds small without context, explain it or drop it.
- **Give each moment one thing to look at.** If a caption, a number and a picture compete, keep the one that matters most. A top five shown together is one thing. Don't give the ending away early.
- **Give the key fact the space.** If the ending depends on something, it can't be small print.

A little mystery is fine if the film answers it.

## Cold viewing

Show the preview to someone who knows nothing about it. If you can start a fresh assistant, give it only frames from the film, in order: no plan, no story file, no project name. If you have no tool for that but `claude` is installed, `claude -p` allowed only to read a folder of those frames works too (add `</dev/null`, or it waits for input). Otherwise look at the frames yourself as a stranger would, and tell the user nobody fresh has seen it. If they're reviewing, they can show a friend. Pick one frame at about five seconds and one per caption, after counting, typing and building have finished, or they read as mistakes: `film.cjs stills $W 4 9 15` leaves them in `$W/stills/`; copy those to a folder with a neutral name. Ask:

1. What is this about, what is the subject, and what stretch of time does it cover? Which frame first told you, and in which did something first happen?
2. Did the pictures make sense without being explained? Did any line talk about the style instead of the subject?
3. Go through every line of text. What does it mean? Which words were unclear, or came too early?
4. Where did your eye go? Was anything distracting, or on screen without helping?
5. Without looking back, which facts do you remember? Did they tell you different things, or the same kind of thing again and again? What did it all add up to?

Compare the answers with what you meant. Fix whatever they got wrong or had to guess, usually by changing words rather than adding them, then ask a new viewer, since the last one now knows. Every viewer finds something, so stop once nobody misreads the story, or at the number of viewers for the chosen speed. Don't explain the film to them: if it needs explaining, that's the finding.

If the film is only for insiders, tell the viewer who it's for, and let the audience's own words stay.
