from e import *
notes = [
"Question 2 is a case-based factual passage of about 300–350 words with verbal or visual inputs such as a table, bar chart or survey figures. It carries 8 one-mark questions testing comprehension, interpretation, analysis, inference and evaluation.",
"Read the title, the column headings, the units (%, crore, per 1,000) and the source line of any table or chart before reading the questions.",
"Many questions ask you to compare: highest/lowest, increase/decrease, the gap between two values. Do the arithmetic carefully and write the unit with the number.",
"Some questions ask you to infer a reason or evaluate a claim. Support your answer with a figure from the data ('since the share fell from 42% to 31%…').",
"Questions marked with a blank or 'complete the sentence' need only the missing words; questions with 'why' need a reason.",
"Do not bring in outside facts that contradict the passage: the answer must be supported by the text and data given."
]
P = []
P.append(("""Read the passage and the table, and answer the questions.

A survey of 1,200 students in Classes 9 to 12 across five cities asked how they spend their time after school on a typical weekday. The findings suggest that screens now take up more of a student's evening than homework or outdoor activity.

! Activity | Average time (minutes per day) | Share of students who do it daily
Homework and self-study | 95 | 92%
Social media and video apps | 110 | 81%
Outdoor sports or play | 25 | 34%
Coaching classes | 70 | 58%
Reading for pleasure (not textbooks) | 15 | 22%
Helping at home | 30 | 64%

The researchers noted that students who spent more than two hours on social media reported sleeping about 40 minutes less than others. Those who played outdoor sports daily were more likely to describe themselves as 'mostly happy'. Only one in five students read for pleasure, and many said they had 'no time' for it, even though they spent nearly two hours on video apps.

The report recommends that schools encourage short daily reading periods, that parents agree on screen-free hours with their children, and that cities keep playgrounds open in the evening.

Answer:
(i) How many students took part in the survey?
(ii) Which activity takes up the most time on a weekday?
(iii) What percentage of students play outdoors daily?
(iv) By how many minutes does time on social media exceed time on homework?
(v) What did students who spent over two hours on social media report?
(vi) Why does the writer call the students' claim of having 'no time' to read surprising?
(vii) Which recommendation is meant for parents?
(viii) Based on the data, what link is suggested between outdoor sports and happiness?""", ["(i) 1,200","(ii) Social media and video apps (110 minutes).","(iii) 34%","(iv) 15 minutes (110 - 95).","(v) They slept about 40 minutes less than others.","(vi) Because they spent nearly two hours a day on video apps but only 15 minutes on reading.","(vii) Agreeing on screen-free hours with their children.","(viii) Students who played outdoors daily were more likely to say they were mostly happy."]))
P.append(("""Read the passage and the data, and answer the questions.

India produces over 60 million tonnes of solid waste every year, and the amount is rising with urbanisation. A city's ability to deal with this waste depends largely on whether households separate it at source into wet (kitchen) and dry (plastic, paper, metal) waste.

! City (sample) | Households segregating waste | Waste sent to landfill
City A | 85% | 20%
City B | 60% | 45%
City C | 35% | 70%
City D | 15% | 85%

Where segregation is high, wet waste can be composted and dry waste sent to recyclers, so very little needs to be dumped. Landfills are not just ugly: they release methane, a powerful greenhouse gas, and their liquid run-off can poison groundwater. Several landfill sites near large cities have caught fire in summer.

City A achieved high segregation through a mix of measures: door-to-door collection in separate bins, fines for mixing waste, and the involvement of resident welfare associations that track their area's performance. Waste-pickers were organised into cooperatives and given identity cards, safety gear and a fixed income for sorting dry waste.

Experts say there is no single solution, but the pattern in the data is clear.

Answer:
(i) What are the two categories in which households are asked to separate waste?
(ii) Which city sends the most waste to landfill?
(iii) What is the difference in segregation between City A and City D?
(iv) What 'pattern in the data' does the writer refer to?
(v) Name the greenhouse gas released by landfills.
(vi) State one other danger of landfills.
(vii) How were waste-pickers helped in City A? (any one)
(viii) Which word in the passage means 'separation into groups'?""", ["(i) Wet (kitchen) waste and dry waste.","(ii) City D (85%).","(iii) 70 percentage points (85% - 15%).","(iv) The higher the segregation, the less waste goes to landfill.","(v) Methane.","(vi) Run-off can poison groundwater, or sites catch fire (either).","(vii) Organised into cooperatives with identity cards, safety gear and a fixed income (any one).","(viii) segregation"]))
P.append(("""Read the passage and the chart description, and answer the questions.

A bar chart titled 'Mobile internet users in India (crore)' shows: 2016: 39; 2018: 48; 2020: 62; 2022: 75; 2024: 88.

The rapid growth of mobile internet in India has been driven by cheaper data, affordable smartphones and the spread of 4G networks to small towns and villages. Today a farmer can check crop prices, a student can attend an online class, and a shopkeeper can receive payment through a QR code.

Yet access is uneven. Surveys show that women are less likely than men to own a smartphone, and rural users often depend on a single shared family phone. Many new users are also unaware of online safety: they may click on fraudulent links or share one-time passwords with callers pretending to be bank officials.

Digital literacy programmes in several states train volunteers to teach basic skills, such as using a government services app, recognising fake messages and setting strong passwords. Experts argue that connectivity is only the first step; the real goal is meaningful and safe use.

Answer:
(i) How many crore mobile internet users were there in 2020?
(ii) By how much did the number of users grow between 2016 and 2024?
(iii) In which two-year period was the increase the largest?
(iv) State two factors that drove the growth.
(v) Which groups have less access to smartphones, according to surveys?
(vi) Give one example of an online safety mistake new users make.
(vii) What do digital literacy volunteers teach? (any one)
(viii) What does the writer mean by 'connectivity is only the first step'?""", ["(i) 62 crore","(ii) 49 crore (88 - 39).","(iii) 2018–2020 (an increase of 14 crore).","(iv) Cheaper data, affordable smartphones, 4G networks in small towns (any two).","(v) Women and rural users.","(vi) Clicking on fraudulent links or sharing OTPs with fake callers.","(vii) Using government apps, recognising fake messages, setting strong passwords (any one).","(viii) Having an internet connection is not enough; people must learn to use it meaningfully and safely."]))
P.append(("""Read the passage and the table, and answer the questions.

A district health department studied how many children aged 6–14 in its schools met the recommended level of daily physical activity (60 minutes) over three years.

! Year | Children meeting 60 minutes | Average daily activity (minutes) | Schools with a playground
2022 | 41% | 46 | 52%
2023 | 47% | 51 | 58%
2024 | 58% | 62 | 71%

The improvement followed a programme that asked every school to hold a daily 20-minute activity period, trained teachers to run simple games that need no equipment, and used funds to build or repair playgrounds. Schools also organised 'walk to school' days with parent volunteers guarding busy crossings.

Doctors welcomed the results but warned that girls in the upper classes were still far less active than boys, partly because of a lack of safe spaces and partly because of social expectations. The department now plans girls-only sports clubs and better lighting near school grounds.

Answer:
(i) What is the recommended daily physical activity for children?
(ii) In which year did more than half the children meet the recommendation for the first time?
(iii) By how many minutes did average daily activity rise from 2022 to 2024?
(iv) What change in playgrounds is shown in the table?
(v) Name two parts of the programme.
(vi) Why were parent volunteers needed on 'walk to school' days?
(vii) Which group remains less active, and why? (one reason)
(viii) Which measure is planned to address this problem?""", ["(i) 60 minutes.","(ii) 2024 (58%).","(iii) 16 minutes (62 - 46).","(iv) Schools with a playground rose from 52% to 71%.","(v) A daily 20-minute activity period, teacher training in simple games, building/repairing playgrounds, walk-to-school days (any two).","(vi) To guard busy crossings and keep children safe.","(vii) Girls in the upper classes, because of a lack of safe spaces or social expectations.","(viii) Girls-only sports clubs and better lighting near school grounds."]))
P.append(("""Read the passage and the survey figures, and answer the questions.

When 800 visitors to a hill town were asked what they liked least about their trip, their answers were: traffic jams 38%, litter on trails 24%, high prices 17%, crowded viewpoints 14%, poor signage 7%.

The town, famous for its pine forests and old stone churches, receives more than ten times its population in tourists during the summer months. Hotels and restaurants depend on these visitors, but residents complain that water shortages and traffic have become unbearable.

Last year the local council tried several measures. Private cars were stopped at the edge of town, and electric shuttle buses carried visitors to the centre. A small 'green fee' collected at entry was used to employ trail cleaners and install bins. Volunteers from a college ran a 'leave no trace' campaign, giving cloth bags to tourists.

Early results are encouraging: shopkeepers report that the main street is quieter but business has not fallen, and the trails are visibly cleaner. However, some visitors complained about long waits for the shuttle at peak hours, and hotel owners have asked for more buses.

Answer:
(i) What did the largest share of visitors dislike?
(ii) What percentage complained about poor signage?
(iii) How many visitors, out of 800, complained about litter on trails?
(iv) Why do residents find the tourist season difficult?
(v) How was the 'green fee' used?
(vi) What did the college volunteers do?
(vii) State one positive result and one problem after the measures.
(viii) Which complaint in the survey does the shuttle scheme most directly address?""", ["(i) Traffic jams (38%).","(ii) 7%","(iii) 192 (24% of 800).","(iv) Water shortages and traffic, because tourists far outnumber residents.","(v) To employ trail cleaners and install bins.","(vi) Ran a 'leave no trace' campaign and gave cloth bags to tourists.","(vii) Positive: quieter street, no fall in business, cleaner trails; problem: long waits for the shuttle at peak hours.","(viii) Traffic jams."]))
P.append(("""Read the passage and the table, and answer the questions.

Millets such as jowar, bajra and ragi were once everyday grains in Indian kitchens. Over the decades, rice and wheat replaced them, partly because these were cheaper through the public distribution system. Recently, interest in millets has returned because of their nutrition and their ability to grow with little water.

! Grain (per 100 g) | Protein (g) | Fibre (g) | Water needed to grow (relative)
Ragi | 7.3 | 11.2 | Low
Bajra | 11.0 | 11.5 | Low
Rice (polished) | 6.8 | 0.2 | Very high
Wheat (refined flour) | 10.3 | 2.7 | High

Millets are rich in fibre, which helps digestion and keeps blood sugar steadier. Ragi is also an excellent source of calcium. Because they need little water and tolerate heat, millets are seen as a smart crop for a warming climate.

Challenges remain. Millets take longer to cook, many urban consumers do not know recipes, and processing facilities are few. Some states now include millets in school meals, and start-ups sell ready-to-cook millet foods.

Answer:
(i) Why did rice and wheat replace millets in many kitchens?
(ii) Which grain in the table has the most protein?
(iii) How much more fibre does ragi have than polished rice?
(iv) Name the mineral for which ragi is an excellent source.
(v) Why are millets called a smart crop for a warming climate?
(vi) State two challenges in making millets popular again.
(vii) How are some states encouraging millet use?
(viii) Which word in the passage means 'withstand; put up with'?""", ["(i) They were cheaper through the public distribution system.","(ii) Bajra (11.0 g).","(iii) 11.0 g (11.2 - 0.2).","(iv) Calcium.","(v) They need little water and tolerate heat.","(vi) Longer cooking time, consumers don't know recipes, few processing facilities (any two).","(vii) By including millets in school meals.","(viii) tolerate"]))
qs = [t("data", 8, q, pts) for q, pts in P]
qs += [
mcq("In a table, values rise from 39 to 48 to 62 to 75 to 88. The largest increase is between", ["39 and 48","48 and 62","62 and 75","75 and 88"], 1, "48 to 62 is an increase of 14."),
mcq("'Households segregating waste' rose from 15% in one city to 85% in another. The difference is", ["70%","70 percentage points","100%","5.7 times exactly"], 1, "A difference between two percentages is expressed in percentage points."),
mcq("24% of 800 visitors is", ["192","240","24","176"], 0, "0.24 × 800."),
mcq("Before answering data-based questions you should first read", ["only the last line","the title, headings and units","the answers of a friend","nothing; go straight to the questions"], 1, ""),
]
save(2, "Reading: case-based factual passages", notes, qs)
