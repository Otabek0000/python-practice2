balance = 20000
fare = 3400
j = ["home-university", "university-bazaar", "bazaar-gym", "gym-home"]

count = 0
spent = 0

for i in j:
    if balance < fare:
        print(f"Warning: not enough balance for {i} (balance {balance})")
        break
    balance -= fare
    spent += fare
    count += 1
    print(f"{i}: -{fare}, balance {balance}")

print(f"End of day. Trips: {count}, spent: {spent} so'm")


print("2rd ----------------------------------")

scores = [78, 45, 92, 61, 38, 85, 70]
pass_mark = 60

passed = 0
failed = 0
highest = scores[0]
total = 0

for score in scores:
    if score >= pass_mark:
        passed += 1
    else:
        failed += 1

    if score > highest:
        highest = score

    total += score

average = total / len(scores)

print(f"Passed: {passed}, Failed: {failed}")
print(f"Highest score: {highest}")
print(f"Average: {round(average)}")

print("3rd ----------------------------------")

products = ["tomatoes", "beef", "rice", "bread", "apples"]
prices = [12000, 95000, 18000, 4000, 15000]

total = 0
highest_price = prices[0]
expensive = products[0]
cheap = []

for i in range(len(products)):
    print(f"{products[i]} - {prices[i]}")
    total += prices[i]

    if prices[i] > highest_price:
        highest_price = prices[i]
        expensive = products[i]

    if prices[i] < 20000:
        cheap.append(products[i])

print(f"Total: {total} so'm")
print(f"Most expensive: {expensive}")
print(f"Under 20000: {', '.join(cheap)}")

print("4rd ----------------------------------")

passwords = ["qwerty", "Tash2026!", "a1", "KattaQurgon99"]

for p in passwords:
    digit = False
    capital = False

    for letter in p:
        if letter.isdigit():
            digit = True
        if letter.isupper():
            capital = True

    if len(p) < 8:
        print(p, "-> WEAK (shorter than 8)")
    elif digit == False:
        print(p, "-> WEAK (no digit)")
    elif capital == False:
        print(p, "-> WEAK (no uppercase letter)")
    else:
        print(p, "-> STRONG")

print("5rd ----------------------------------")

temps = [-2, 1, 4, 3, -1, 0, 5]

warmest = temps[0]
coldest = temps[0]
warm_day = 1
cold_day = 1
below = 0
above = []

for i in range(len(temps)):
    t = temps[i]
    day = i + 1

    if t > warmest:
        warmest = t
        warm_day = day
    if t < coldest:
        coldest = t
        cold_day = day

    if t < 0:
        below += 1
    elif t > 0:
        above.append(t)

print(f"Warmest: day {warm_day} ({warmest}°C), Coldest: day {cold_day} ({coldest}°C)")
print(f"Days below zero: {below}")
print(f"Above zero: {above}")

print("6rd ----------------------------------")

contacts = {"Aziz": "+998901112233", "Malika": "+998935554411"}

def add_contact(name, number):
    contacts[name] = number
    print(f"Added: {name}")

def find_contact(name):
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print(f"{name}: Not found")

def show_all():
    print(f"--- All contacts ({len(contacts)}) ---")
    for name, number in contacts.items():
        print(f"{name}: {number}")

add_contact("Dilshod", "+998900000000")
find_contact("Malika")
find_contact("Javlon")
show_all()

print("7rd ----------------------------------")

def convert(amount_usd, rate):
    return amount_usd * rate

def convert_back(amount_uzs, rate):
    return round(amount_uzs / rate, 2)

customers = [("Umid", 100), ("Sevara", 250), ("Botir", 40)]
rate = 12650

for name, usd in customers:
    print(f"{name}: {usd} USD = {convert(usd, rate)} so'm")

print(convert_back(1265000, rate))

print("8rd ----------------------------------")

words = {"olma": "apple", "kitob": "book", "quyosh": "sun", "daryo": "river"}
answers = {"olma": "apple", "kitob": "notebook", "quyosh": "sun", "daryo": "sea"}

score = 0

for word, correct in words.items():
    answer = answers[word]
    if answer == correct:
        print(f"{word} -> {answer} ✓")
        score += 1
    else:
        print(f"{word} -> {answer} ✗ (correct: {correct})")

percent = score * 100 // len(words)
print(f"Score: {score}/{len(words)} ({percent}%)")

print("8rd ----------------------------------")

words = {"olma": "apple", "kitob": "book", "quyosh": "sun", "daryo": "river"}
answers = {"olma": "apple", "kitob": "notebook", "quyosh": "sun", "daryo": "sea"}

score = 0

for word, correct in words.items():
    answer = answers[word]
    if answer == correct:
        print(f"{word} -> {answer} ✓")
        score += 1
    else:
        print(f"{word} -> {answer} ✗ (correct: {correct})")

percent = score * 100 // len(words)
print(f"Score: {score}/{len(words)} ({percent}%)")

print("9rd ----------------------------------")

menu = {"osh": 35000, "lagman": 32000, "somsa": 8000, "choy": 3000, "kola": 10000}
order = {"osh": 2, "somsa": 4, "choy": 3}

def bill(menu, order):
    subtotal = 0
    for item, qty in order.items():
        if item not in menu:
            print(f"Sorry, we don't have {item}.")
            continue
        cost = menu[item] * qty
        subtotal += cost
        print(f"{item} x{qty} = {cost}")

    service = subtotal * 10 // 100
    print(f"Subtotal: {subtotal}")
    print(f"Service 10%: {service}")
    print(f"TOTAL: {subtotal + service} so'm")

bill(menu, order)

print("10rd ----------------------------------")

attendance = {"Aziza": [1, 1, 0, 1, 1], "Bekzod": [1, 0, 0, 1, 0], "Kamola": [1, 1, 1, 1, 1]}
perfect = []

for name, lessons in attendance.items():
    percent = sum(lessons) * 100 // len(lessons)

    if percent < 80:
        print(f"{name}: {percent}% WARNING")
    else:
        print(f"{name}: {percent}%")

    if percent == 100:
        perfect.append(name)

print(f"Perfect attendance: {', '.join(perfect)}")

print("11rd ----------------------------------")

def analyze(text):
    words = text.lower().split()
    longest = ""
    counts = {}

    for word in words:
        if len(word) > len(longest):
            longest = word
        counts[word] = counts.get(word, 0) + 1

    print(f"Words: {len(words)}")
    print(f"Longest word: {longest}")
    print(f"Counts: {counts}")

analyze("Bu yil qish sovuq keldi lekin bu yil qor kam")

print("12rd ----------------------------------")

def fare(km, minutes, is_night):
    price = 5000 + 2000 * km + 300 * minutes
    if is_night:
        price *= 1.5
    return int((price + 50) // 100) * 100

rides = [(7, 18, False), (12, 25, True), (3, 9, False)]

for number, (km, minutes, is_night) in enumerate(rides, 1):
    time = "night" if is_night else "day"
    print(f"Ride {number}: {km} km, {minutes} min, {time} -> {fare(km, minutes, is_night)} so'm")

print("13rd ----------------------------------")

results = [("Paxtakor", "Navbahor", 2, 1), ("Bunyodkor", "Paxtakor", 0, 0), ("Navbahor", "Bunyodkor", 3, 2)]
points = {}

for home, away, home_goals, away_goals in results:
    points.setdefault(home, 0)
    points.setdefault(away, 0)

    if home_goals > away_goals:
        points[home] += 3
    elif away_goals > home_goals:
        points[away] += 3
    else:
        points[home] += 1
        points[away] += 1

table = sorted(points.items(), key=lambda team: team[1], reverse=True)

for place, (team, pts) in enumerate(table, 1):
    word = "pt" if pts == 1 else "pts"
    print(f"{place}. {team} - {pts} {word}")

print("14rd ----------------------------------")

questions = [
    {"q": "Capital of Uzbekistan?", "options": ["Samarkand", "Tashkent", "Bukhara"], "correct": 1},
    {"q": "2 + 2 * 2 = ?", "options": ["6", "8", "4"], "correct": 0},
    {"q": "Largest planet?", "options": ["Mars", "Saturn", "Jupiter"], "correct": 2},
    {"q": "Year Amir Temur was born?", "options": ["1336", "1405", "1441"], "correct": 0},
]

def play(questions, answers):
    score = 0

    for i in range(len(questions)):
        item = questions[i]
        chosen = item["options"][answers[i]]
        right = item["options"][item["correct"]]

        if answers[i] == item["correct"]:
            print(f"Q{i + 1}: {item['q']} -> {chosen} ✓")
            score += 1
        else:
            print(f"Q{i + 1}: {item['q']} -> {chosen} ✗ (correct: {right})")

    percent = score * 100 // len(questions)
    if percent == 100:
        verdict = "Champion!"
    elif percent >= 50:
        verdict = "Not bad"
    else:
        verdict = "Read more books"

    print(f"Result: {score}/{len(questions)} ({percent}%) - {verdict}")

play(questions, [1, 1, 2, 0])

print("15th ------------------------------------------------")

stock = {"cola": {"price": 10000, "qty": 24}, "pepsi": {"price": 9500, "qty": 0}, "suv": {"price": 2000, "qty": 150}}

def sell(name, qty):
    left = stock[name]["qty"]
    if qty > left:
        print(f"Cannot sell {qty} {name} - only {left} left")
    else:
        stock[name]["qty"] -= qty
        print(f"Sold {qty} {name}")

def restock(name, qty):
    stock[name]["qty"] += qty
    print(f"Restocked {name} +{qty}")

def report():
    print("--- INVENTORY ---")
    total = 0
    for name, item in stock.items():
        value = item["price"] * item["qty"]
        total += value
        flag = " OUT OF STOCK" if item["qty"] == 0 else ""
        print(f"{name}: {item['qty']} pcs x {item['price']} = {value}{flag}")
    print(f"Total value: {total} so'm")

sell("cola", 2)
sell("pepsi", 5)
restock("pepsi", 12)
report()