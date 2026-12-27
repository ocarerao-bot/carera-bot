"""Long-form 'One car. Eight eras. The Volkswagen Golf' - METRIC script (user, 2026-12-22/27: km, km/h, kg; power stays in HP).
beat = (id, chapter, gap_after_s, [(voice, SUBTITLE line1|line2, highlighted part)])"""
B=[
("h1",0,.15,[("This Volkswagen Golf has two engines.","THIS GOLF HAS|TWO ENGINES.","TWO ENGINES.")]),
("h2",0,.15,[("This one has twelve cylinders...","THIS ONE HAS|12 CYLINDERS...","12 CYLINDERS..."),("right where the back seats should be.","WHERE THE BACK SEATS|SHOULD BE.","SHOULD BE.")]),
("h3",0,.3,[("And the Golf itself... may be named after a horse.","AND ITS NAME?|MAYBE A HORSE.","MAYBE A HORSE.")]),
("h4",0,.9,[("One car.","ONE CAR.",""),("Eight eras.","EIGHT ERAS.","EIGHT ERAS."),("The Volkswagen Golf!","THE VOLKSWAGEN|GOLF!","GOLF!")]),

("a1",1,.35,[("Nineteen seventy-four.","1974.",""),("Volkswagen is in deep trouble.","VOLKSWAGEN IS IN|DEEP TROUBLE.","DEEP TROUBLE.")]),
("a2",1,.3,[("The Beetle is getting old...","THE BEETLE|IS GETTING OLD...",""),("and in a single year, the company loses more than eight hundred million marks.","800 MILLION MARKS|LOST IN ONE YEAR.","800 MILLION MARKS")]),
("a3",1,.4,[("Everything depends on one small, boxy car.","EVERYTHING DEPENDS ON|ONE SMALL, BOXY CAR.","ONE SMALL, BOXY CAR."),("Drawn by the same man who later designed the DeLorean.","DRAWN BY THE MAN WHO|LATER DID THE DELOREAN.","DELOREAN.")]),
("a4",1,.45,[("And it works.","AND IT WORKS.",""),("The press called it: the little savior.","THE PRESS CALLED IT:|\"THE LITTLE SAVIOR\".","THE LITTLE SAVIOR"),("One million Golfs in just two and a half years.","1 MILLION GOLFS|IN 2.5 YEARS.","1 MILLION GOLFS")]),
("a5",1,.45,[("But why is it called Golf?","BUT WHY IS IT|CALLED \"GOLF\"?","CALLED \"GOLF\"?"),("Most people say: the Gulf Stream.","MOST PEOPLE SAY:|THE GULF STREAM.",""),("Volkswagen's former head of purchasing tells a better story.","VW'S FORMER HEAD OF PURCHASING|TELLS A BETTER STORY.",""),("Golf... was his horse.","GOLF...|WAS HIS HORSE.","WAS HIS HORSE.")]),
("a6",1,.3,[("Then, a few employees start a secret project.","THEN: A|SECRET PROJECT.","SECRET PROJECT."),("A Golf for the fast lane. The GTI.","A GOLF FOR THE FAST LANE.|THE GTI.","THE GTI.")]),
("a7",1,.4,[("Tartan seats. And a golf ball as a gear knob.","TARTAN SEATS. AND A|GOLF BALL GEAR KNOB.","GOLF BALL GEAR KNOB."),("The plan was to build five thousand.","THE PLAN:|5,000 CARS.",""),("They built more than four hundred sixty thousand.","THEY BUILT|460,000.","460,000.")]),
("a8",1,.8,[("And here's one almost nobody knows.","ALMOST NOBODY|KNOWS THIS:",""),("In nineteen seventy-six, there was already an electric Golf.","1976: THE FIRST|ELECTRIC GOLF.","ELECTRIC GOLF."),("Its range? Fifty kilometers.","ITS RANGE?|50 KM.","50 KM.")]),

("b1",2,.35,[("Nineteen eighty-three. Golf number two.","1983.|GOLF NUMBER TWO.",""),("Designed to be built by robots.","DESIGNED TO BE|BUILT BY ROBOTS.","BUILT BY ROBOTS."),("Which, by the way, kept breaking down.","WHICH KEPT|BREAKING DOWN.","BREAKING DOWN.")]),
("b2",2,.35,[("But the wildest one never saw a showroom.","THE WILDEST ONE|NEVER SAW A SHOWROOM.",""),("One engine in the front.","ONE ENGINE|IN THE FRONT.",""),("And another one in the back.","AND ANOTHER ONE|IN THE BACK.","IN THE BACK.")]),
("b3",2,.35,[("Together: six hundred forty-three horsepower.","TOGETHER:|643 HORSEPOWER.","643 HORSEPOWER."),("Zero to one hundred in three point four seconds.","0-100 KM/H|IN 3.4 SECONDS.","IN 3.4 SECONDS.")]),
("b4",2,.35,[("In nineteen eighty-seven, it attacks Pikes Peak.","1987: IT ATTACKS|PIKES PEAK.","PIKES PEAK."),("A race to the clouds, up to four thousand three hundred meters.","A RACE TO THE CLOUDS,|UP TO 4,300 METERS.","4,300 METERS."),("Halfway up, it is on course for the fastest time.","HALFWAY UP: ON COURSE|FOR THE FASTEST TIME.","FOR THE FASTEST TIME.")]),
("b5",2,.9,[("And then... four hundred meters before the finish...","THEN... 400 METERS|BEFORE THE FINISH...",""),("the suspension breaks.","THE SUSPENSION|BREAKS.","BREAKS.")]),

("c1",3,.35,[("Nineteen ninety-one. Golf number three.","1991.|GOLF NUMBER THREE.",""),("The first Golf with six cylinders.","THE FIRST GOLF WITH|SIX CYLINDERS.","SIX CYLINDERS."),("A trick engine, so narrow that it needs only one cylinder head.","SO NARROW IT NEEDS|ONE CYLINDER HEAD.","ONE CYLINDER HEAD.")]),
("c2",3,.35,[("But the craziest nineties Golf... looked like this.","THE CRAZIEST 90s GOLF|LOOKED LIKE THIS.","LOOKED LIKE THIS."),("The Harlequin.","THE HARLEQUIN.","THE HARLEQUIN.")]),
("c3",3,.35,[("Volkswagen took finished cars in four colors...","FINISHED CARS|IN 4 COLORS...","IN 4 COLORS..."),("and swapped the doors, the hoods and the bumpers.","THEN: SWAP THE DOORS,|HOODS AND BUMPERS.","SWAP THE DOORS,")]),
("c4",3,.9,[("Only two hundred sixty-four were made.","ONLY 264|WERE MADE.","ONLY 264"),("One dealer even swapped the panels back... just to sell them.","ONE DEALER SWAPPED|THEM BACK... TO SELL THEM.","TO SELL THEM.")]),

("d1",4,.35,[("Nineteen ninety-seven. Golf number four.","1997.|GOLF NUMBER FOUR.",""),("Solid, clean, grown up.","SOLID. CLEAN.|GROWN UP.","")]),
("d2",4,.35,[("And then they built the R thirty-two.","THEN THEY BUILT|THE R32.","THE R32."),("A three point two liter six cylinder. All-wheel drive.","3.2-LITER SIX.|ALL-WHEEL DRIVE.","ALL-WHEEL DRIVE."),("Two hundred fifty kilometers an hour.","250 KM/H.","250 KM/H."),("They sold three times as many as planned.","SOLD 3X MORE|THAN PLANNED.","SOLD 3X MORE")]),
("d3",4,.35,[("In two thousand three, it made history.","IN 2003,|IT MADE HISTORY.","IT MADE HISTORY."),("The first production car in the world with a dual-clutch gearbox.","WORLD'S FIRST PRODUCTION CAR|WITH A DUAL-CLUTCH GEARBOX.","DUAL-CLUTCH GEARBOX.")]),
("d4",4,.9,[("Two clutches. The next gear is already waiting.","TWO CLUTCHES. THE NEXT GEAR|IS ALREADY WAITING.",""),("Today, Ferrari and Bugatti use the same idea.","TODAY, FERRARI & BUGATTI|USE THE SAME IDEA.","USE THE SAME IDEA.")]),

("e1",5,.35,[("Two thousand three. Golf number five.","2003.|GOLF NUMBER FIVE.",""),("A good, sensible car.","A GOOD,|SENSIBLE CAR.",""),("Until the engineers lost their minds.","UNTIL THE ENGINEERS|LOST THEIR MINDS.","LOST THEIR MINDS.")]),
("e2",5,.35,[("They took a twelve-cylinder engine from Bentley...","A 12-CYLINDER ENGINE|FROM BENTLEY...","FROM BENTLEY..."),("and put it where the back seats used to be.","WHERE THE BACK SEATS|USED TO BE.","USED TO BE."),("The rear axle? From a Lamborghini.","THE REAR AXLE?|FROM A LAMBORGHINI.","FROM A LAMBORGHINI.")]),
("e3",5,.35,[("Six hundred forty-one horsepower.","641|HORSEPOWER.","HORSEPOWER."),("Three hundred twenty-five kilometers an hour.","325 KM/H.","325 KM/H."),("In a Golf.","IN A GOLF.","IN A GOLF.")]),
("e4",5,.9,[("They built exactly one.","THEY BUILT|EXACTLY ONE.","EXACTLY ONE."),("And in twenty twenty-six, they brought it back to life.","AND IN 2026, THEY|BROUGHT IT BACK TO LIFE.","BROUGHT IT BACK TO LIFE.")]),

("f1",6,.35,[("Two thousand eight. Golf number six.","2008.|GOLF NUMBER SIX.",""),("And it did the exact opposite.","AND IT DID|THE EXACT OPPOSITE.","THE EXACT OPPOSITE.")]),
("f2",6,.35,[("The BlueMotion diesel was so economical...","THE BLUEMOTION DIESEL:|SO ECONOMICAL...",""),("that on paper, one tank was enough for more than fourteen hundred kilometers.","ON PAPER, ONE TANK =|OVER 1,400 KM.","OVER 1,400 KM.")]),
("f3",6,.9,[("World Car of the Year, two thousand nine.","WORLD CAR|OF THE YEAR 2009.","OF THE YEAR 2009."),("And after only four years... it was gone.","AND AFTER ONLY 4 YEARS...|IT WAS GONE.","IT WAS GONE.")]),

("g1",7,.35,[("Two thousand twelve. Golf number seven.","2012.|GOLF NUMBER SEVEN.",""),("New cars always get heavier. This one lost up to one hundred kilos.","NEW CARS GET HEAVIER.|THIS ONE LOST 100 KG.","LOST 100 KG.")]),
("g2",7,.35,[("Then Volkswagen went hunting for a record.","THEN VW WENT|RECORD HUNTING.","RECORD HUNTING."),("The Clubsport S. Three hundred six horsepower. No back seats.","THE CLUBSPORT S.|306 HP. NO BACK SEATS.","NO BACK SEATS.")]),
("g3",7,.35,[("The N\u00fcrburgring, in seven minutes forty-nine.","THE N\u00dcRBURGRING|IN 7:49.","IN 7:49."),("The fastest front-wheel-drive production car ever, at that time.","THE FASTEST FRONT-WHEEL-DRIVE|PRODUCTION CAR (2016).","FASTEST FRONT-WHEEL-DRIVE"),("And only four hundred were built.","AND ONLY 400|WERE BUILT.","ONLY 400")]),
("g4",7,.9,[("Oh, and in twenty fourteen, the electric Golf finally arrived.","IN 2014, THE E-GOLF|FINALLY ARRIVED.","FINALLY ARRIVED."),("Thirty-eight years after the first try.","38 YEARS|AFTER THE FIRST TRY.","38 YEARS")]),

("i1",8,.35,[("Two thousand nineteen. Golf number eight.","2019.|GOLF NUMBER EIGHT.",""),("Now, the Golf even talks back.","NOW THE GOLF|EVEN TALKS BACK.","EVEN TALKS BACK."),("Since twenty twenty-four, ChatGPT is on board.","SINCE 2024, CHATGPT|IS ON BOARD.","IS ON BOARD.")]),
("i2",8,.35,[("And for the fiftieth birthday of the GTI, they went back to the ring.","FOR 50 YEARS OF GTI,|BACK TO THE RING.","BACK TO THE RING."),("Three hundred twenty-one horsepower.","321|HORSEPOWER.","HORSEPOWER.")]),
("i3",8,.8,[("Seven minutes, forty-four and a half seconds.","7:44.523.","7:44.523."),("It beat the Honda Civic Type R... by less than half a second.","IT BEAT THE CIVIC TYPE R|BY UNDER HALF A SECOND.","BY UNDER HALF A SECOND.")]),

("z1",9,.4,[("Now look at this. The strongest GTI of every generation.","THE STRONGEST GTI|OF EVERY GENERATION.","OF EVERY GENERATION."),("From one hundred ten... to three hundred twenty-one horsepower.","FROM 110...|TO 321 HORSEPOWER.","TO 321 HORSEPOWER.")]),
("z2",9,.4,[("More than thirty-seven million Golfs.","MORE THAN 37 MILLION|GOLFS.","37 MILLION"),("That's over two thousand every single day... for fifty years.","OVER 2,000 A DAY...|FOR 50 YEARS.","FOR 50 YEARS.")]),
("z3",9,1.6,[("Which era is your era?","WHICH ERA IS|YOUR ERA? \u2193","YOUR ERA? \u2193"),("Tell me in the comments. And subscribe, for the next car.","COMMENT BELOW +|SUBSCRIBE!","SUBSCRIBE!")]),
]
CHAPTERS=["Intro","Golf 1 (1974)","Golf 2 (1983)","Golf 3 (1991)","Golf 4 (1997)","Golf 5 (2003)","Golf 6 (2008)","Golf 7 (2012)","Golf 8 (2019)","Finale"]
