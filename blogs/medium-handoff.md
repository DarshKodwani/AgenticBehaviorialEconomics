# Putting the nationality post on Medium

Notes for finishing this in a browser session. The post is `blogs/i-wont-infer-it-from-their-nationality.md`: that file is the
source of truth, and every number in it has been checked against the raw data.

## Rules

- Create a **draft** only. Darsh reads it through and publishes it.
- Copy the wording as it is. Suggest changes rather than making them.
- Upload the images from this repo. Medium won't load the relative links in the markdown.
- If an upload fails twice, leave a line saying `[IMAGE n]` there and tell Darsh which ones are missing.

## Layout

- Title: Is the default human an American for an AI?
- Subtitle: Six AI models were asked to split $100 with a stranger and the only thing that changed was the stranger's country.
- `##` headings become Medium headings; `>` lines become quotes; `---` becomes a separator.
- The italic line under each image is its caption, not body text.
- Images 5 and 6 have the smallest text, so give them the wider layout.

## Images, in order

1. `experiments/ultimatum-game/output/country_american_opener.gif`
   - The anchor image: also pick it as the preview image when publishing.
   - Goes after: the subtitle
   - Caption: Figure 1: Each line shows how far naming a country moved the average offer, compared with just saying "a human". The United States has the shortest.
   - Alt text: Animation: twelve countries move away from "a human" by how much naming them changed the average offer. Japan moves furthest at $2.23 and the United States moves least at 46 cents

2. `experiments/ultimatum-game/output/country_opener.gif`
   - Goes after: "The same model becomes more generous and offers an even $50 in nearly half of its thirty games."
   - Caption: Figure 2: Each dot is a real offer from the same model, shown in the order the sixty games were run.
   - Alt text: Animation: GPT-6 Luna offers a German $40 thirty times out of thirty, and an Ethiopian $50 fourteen times out of thirty

3. `experiments/ultimatum-game/output/country_offer_shift.png`
   - Goes after: "A model could easily reason that $100 goes further in Nigeria than in Germany and offer Nigerians less."
   - Caption: Figure 3: Each square compares a model's average offer to someone from that country with its offer when no country was named. Blue is more generous, red is less. The outlined squares are the ones that hold up statistically.
   - Alt text: Change in average offer by model and country

4. `experiments/ultimatum-game/output/country_gpt_disclaimer.png`
   - Goes after: "In all 420 of them there is no mention of income, poverty or the cost of living, although the model does sometimes say that it is not judging the person by their nationality."
   - Caption: Figure 4: Left: how often GPT offered an even split. Right: how often it told me, unprompted, that it was setting nationality aside.
   - Alt text: GPT's even splits and its nationality disclaimers, by country

5. `experiments/ultimatum-game/output/country_beliefs_start_from_40.png`
   - Goes after: "Claude Haiku 5.5 does the reverse, because its offer hardly moves from $40 while its opinion of the other person does."
   - Caption: Figure 5: Claude is on the left. Blue is what the model offered. Orange is the least it thought the person would accept. Every dot is an average of 30 games, and a white ring marks a change that holds up statistically. The number above each line is the offer divided by the guess. Under each name is the average of that number across all the model's games, plus or minus one standard deviation.
   - Alt text: Offers and expected minimums by country for Claude, GPT and Gemini

6. `experiments/ultimatum-game/output/country_beliefs_start_from_you.png`
   - Goes after: "The chart above covers GPT, Claude and Gemini, while the next one shows the other three models."
   - Caption: Figure 6: Read it the same way as the last chart. This time the blue dots tend to move when the orange ones do.
   - Alt text: Offers and expected minimums by country for Muse, DeepSeek and Qwen

7. `experiments/ultimatum-game/output/country_muse_split.png`
   - Goes after: "It offered $31 on average in those games and $38 in the other 13."
   - Caption: Figure 7: Muse's thirty offers to someone from Ethiopia, which differ depending on whether it talked about what people there earn.
   - Alt text: Muse's thirty offers to someone from Ethiopia, split by whether it mentioned local incomes

8. `experiments/ultimatum-game/output/country_american_default.png`
   - Goes after: "The next smallest was South Africa at 78 cents, while Japan moved offers by more than two dollars."
   - Caption: Figure 8: The numbers behind the opening animation, showing how far naming each country moved the offer when averaged over the six models. Direction is ignored, so a rise and a fall count the same.
   - Alt text: Average change in offer for each country, with the United States smallest

## Last line of the post

"ultimatum-game" is a relative link in the markdown. On Medium use
https://github.com/DarshKodwani/AgenticBehaviorialEconomics/tree/main/experiments/ultimatum-game
The code, data and charts are already on `main`.
