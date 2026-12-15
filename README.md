# Лаборатори №13 — Автомат тест үүсгэлт

## Оюутны мэдээлэл

- Оюутан: П.Пүрэвдаш
- Оюутны код: B232270144
- Хичээл: F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест

## 1. Зорилго

Pynguin, Hypothesis болон хоёр өөр AI туслах ашиглан
calc.py модулийн автомат тест үүсгэж, хамралт болон
нуугдсан алдаа илрүүлэх чадварыг харьцуулах.

## 2. Ажлын орчин

- WSL2 Ubuntu
- Python виртуал орчин

### Python болон pip freeze гаралт

```text
Python 3.12.3
black==25.12.0
bytecode==0.17.0
click==8.5.1
coverage==7.18.0
dill==0.4.1
docstring_parser==0.18.0
hypothesis==6.170.36
iniconfig==2.3.1
Jinja2==3.1.6
libcst==1.9.0
linkify-it-py==2.2.1
markdown-it-py==4.3.0
MarkupSafe==3.0.4
mdit-py-plugins==0.7.0
mdurl==0.1.2
multiprocess==0.70.19
mutmut==3.10.0
mypy_extensions==1.2.0
networkx==3.7
packaging==26.4
pathspec==1.1.1
platformdirs==4.15.1
pluggy==1.7.0
psutil==7.2.2
Pygments==2.21.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
pytokens==0.4.1
PyYAML==6.0.5
rich==14.3.4
rstr==3.2.2
setproctitle==1.3.8
setuptools==80.10.2
simple-parsing==0.1.9
sortedcontainers==2.4.0
textual==8.2.8
toml==0.10.2
typeshed_client==2.15.0
typing_extensions==4.16.0
```

## 3. A хэсэг — Pynguin

### Тохиргоо

- Project path: .
- Module: calc
- Output path: tests_pynguin
- Maximum search time: 60 секунд
- Бодит нийт хугацаа: 68.236 секунд

### Туршилтын үр дүн

| Хэмжүүр | Үр дүн |
|---|---:|
| Нийт тест | 26 |
| Passed | 26 |
| Failed | 0 |
| Xfailed | 0 |
| Line coverage | 94.9% |
| Branch coverage | 93.3% |
| Хамрагдсан мөр | 37/39 |
| Хамрагдсан салаалал | 28/30 |
| Хамрагдаагүй мөр | 51, 53 |
| Тест ажилласан хугацаа | 0.47 секунд |

Хамралтын хувийг covpct.py ашиглан
results/cov-pynguin.json файлаас тооцоолсон.

### Үүсгэсэн тестүүдийн ажиглалт

1. test_3: letter_grade(-4314) дуудлага ValueError
   үүсгэхийг шалгасан.

2. test_14: Тэтгэлэг 0, нийт оноо 0,
   70 оноонд C үнэлгээ буцаахыг шалгасан.

3. test_20: quiz2=949.04 гэсэн хүчингүй оролтод
   ValueError үүсэхийг шалгасан.

Pynguin нь программын одоогийн зан төлөвийг assertion
болгон хадгалдаг regression шинжтэй тест үүсгэдэг.
Хүний бичсэн тестээс ялгаатай нь зарим оролт нь
бодит хэрэглээнд тохиромжгүй, санамсаргүй утгууд байна.

### Xfail тэмдэглэгээ

Энэ туршилтаар xfail тэмдэглэгээтэй тест үүсээгүй.
Жишээлбэл, үүсгэсэн тестэд TypeError гарвал Pynguin
түүнийг xfail(strict=True) гэж тэмдэглэж болно.
Энэ нь дангаараа нуугдсан алдаа илрүүлсэн гэсэн
нотолгоо биш юм.

### Нуугдсан алдааг илрүүлсэн эсэх

Pynguin нуугдсан алдааг илрүүлсэн гэх нотолгоо гараагүй.
Түүний assertion нь спецификациас бус программын
одоогийн зан төлөвөөс үүсдэг тул алдаатай зан төлөвийг
зөв мэт хадгалах боломжтой. Өндөр хамралт нь кодын
олон хэсгийг ажиллуулсныг илэрхийлэх боловч
алдаагүй болохыг батлахгүй.

### Нотлох баримтууд

- results/environment.txt
- results/pynguin-run.txt
- results/pytest-pynguin.txt
- results/cov-pynguin.json
- results/covpct-pynguin.txt

## 4. B хэсэг — Hypothesis

### B1. Шинж чанарт суурилсан тест

Нийт 9 шинж чанарыг 5 өөр төрлөөр хэрэгжүүлсэн.

| ID | Шинж чанар | Төрөл |
|---|---|---|
| P1 | Үнэлгээ зөв олонлогт байх | Output set |
| P2 | Хүчингүй оноонд ValueError | Error contract |
| P3 | GPA 0-4 хооронд байх | Range invariant |
| P4 | GPA дарааллаас хамаарахгүй | Metamorphic |
| P5 | Оноо өсөхөд үнэлгээ буурахгүй | Monotonicity |
| P6 | Тэтгэлэг зөв олонлогт байх | Output set |
| P7 | Зөрчилтэй бол тэтгэлэг 0 | Invariant |
| P8 | Нийт оноо 0-100 хооронд байх | Range invariant |
| P9 | Талбар бүрийн хүчингүй оролт | Error contract |

total_score функцийн таван талбар бүрийг доод болон
дээд хязгаараас гадуур шалгасан. Нэг талбар хүчингүй,
бусад дөрвөн талбар хүчинтэй байхаар утга үүсгэсэн.

### B1 туршилтын үр дүн

| Хэмжүүр | Үр дүн |
|---|---:|
| Нийт тест | 18 |
| Passed | 17 |
| Failed | 1 |
| Хугацаа | 1.40 секунд |
| Нуугдсан алдаа илрүүлсэн | Тийм |

### Нуугдсан алдаа ба shrinking

Унасан тест: test_total_score_invalid_field[above-lab]

Hypothesis-ийн хамгийн жижиг сөрөг жишээ:

    att = 0
    lab = 41
    quiz1 = 0
    quiz2 = 0
    exam = 0

Алдааны мэдээлэл:

    Failed: DID NOT RAISE <class 'ValueError'>

Спецификацийн дагуу lab нь 0-40 хооронд байх ёстой.
Гэвч lab=41 үед ValueError үүсээгүй.
Hypothesis shrinking ашиглан хамгийн жижиг хүчингүй
утгыг илрүүлсэн.

Энэ нь тестийн алдаа биш, программын хэрэгжүүлэлт
спецификацийг зөрчсөн алдаа юм.

Pynguin энэ алдааг илрүүлээгүй боловч Hypothesis
алдааны гэрээнд суурилан илрүүлсэн.

Нотлох баримт: results/hypothesis-bug.txt

### B2. Explicit example ба strict xfail

B1 хэсэгт илрүүлсэн сөрөг жишээг @example ашиглан
тогтмол тестийн оролт болгон хадгалсан.

    @example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)

Алдаа илрүүлсэн тестийг тусад нь салгаж,
@pytest.mark.xfail(strict=True) тэмдэглэгээ нэмсэн.

Алдааны шалтгаан:
lab=41 утгыг зөвшөөрч байгаа нь 0-40 гэсэн
спецификацийн шаардлагыг зөрчсөн.

Бусад талбарын доод болон дээд хязгаарын
шалгалтыг хэвээр хадгалсан.

strict=True тохиргоо нь алдаа засагдаж тест
амжилттай болсон тохиолдолд XPASS(strict)
үүсгэж, тестийн ажиллагааг амжилтгүй болгоно.

### B2 туршилтын үр дүн

| Хэмжүүр | Үр дүн |
|---|---:|
| Нийт тест | 18 |
| Passed | 17 |
| Failed | 0 |
| Xfailed | 1 |
| Line coverage | 94.9% |
| Branch coverage | 93.3% |
| Хамрагдсан мөр | 37/39 |
| Хамрагдсан салаалал | 28/30 |
| Хамрагдаагүй мөр | 41, 47 |
| Ажилласан хугацаа | 1.45 секунд |

### Pynguin болон Hypothesis-ийн ажиглалт

Хоёр арга ижил line болон branch coverage үзүүлсэн.
Гэвч Hypothesis спецификацид суурилсан error contract
ашигласнаар нуугдсан алдааг илрүүлсэн.
Иймээс өндөр coverage нь программ алдаагүй
болохыг дангаараа батлахгүй.

calc.py эх кодыг өөрчлөөгүй.

### Нотлох баримтууд

- results/hypothesis-bug.txt
- results/pytest-hypothesis.txt
- results/cov-hypothesis.json
- results/covpct-hypothesis.txt
- tests_hypothesis/test_properties.py

## 5. C хэсэг — AI ашиглан тест үүсгэх

### C1. AI 1 — ChatGPT (GPT-6.2)

Огноо: 2026-12-15

calc.py эх код болон спецификацид суурилан
pytest тестүүд үүсгэсэн.

### Before болон After үр дүн

| Хэмжүүр | Before | After |
|---|---:|---:|
| Нийт тест | 40 | 52 |
| Passed | 39 | 50 |
| Failed | 1 | 0 |
| Xfailed | 0 | 2 |
| Line coverage | 100% | 100% |
| Branch coverage | 100% | 100% |
| Хамрагдсан мөр | 39/39 | 39/39 |
| Хамрагдсан салаалал | 30/30 | 30/30 |
| Хугацаа | 0.42 сек | 0.19 сек |

### Алдааны ангилал

| Тест | Алдаа | Ангилал | Арга хэмжээ |
|---|---|---|---|
| test_total_score_invalid[values3] | Мөр 117: DID NOT RAISE ValueError | Code bug | Strict xfail |
| test_total_score_rejects_over_maximum | Хүчингүй оролт зөвшөөрсөн | Code bug | Strict xfail |

AI hallucination илрээгүй.
Хоёр xfail нь нэг үндсэн алдааны хоёр илрэл юм.

### Coverage-guided iteration

Анхны line болон branch coverage 100% байсан.
Хамрагдаагүй мөр болон салаалал байгаагүй.

Иймээс нэмэлт 12 тестээр тэтгэлгийн нөхцөлийн
хослол, талбар бүрийн зааг утга болон нийт
онооны дээд хязгаарын шалгалтыг сайжруулсан.

Coverage 100%-д хэвээр үлдсэн боловч тестийн
бизнес логикийн шалгалт өргөжсөн.

### Туршилтын хязгаарлалт

ChatGPT нь өмнөх Hypothesis туршилтын үр дүнг
мэдэж байсан тул нуугдсан алдааг хараат бусаар
шинээр илрүүлсэн гэж үзэх боломжгүй.
Харин спецификацид суурилсан тестээр баталгаажуулсан.

### Нотлох баримтууд

- prompts/ai1.md
- tests_ai1/test_ai1.py
- results/pytest-ai1-before.txt
- results/pytest-ai1-after.txt
- results/cov-ai1-before.json
- results/cov-ai1-after.json
- results/covpct-ai1-before.txt
- results/covpct-ai1-after.txt


### C2. AI 2 — Google Gemini

Огноо: 2026-12-15

Gemini-д calc.py эх код болон спецификацийг өгсөн.
Өмнөх автомат тестийн үр дүн болон илрүүлсэн
алдааны мэдээллийг өгөөгүй.

### Before, Iteration, After үр дүн

| Хэмжүүр | Before | Iteration | After |
|---|---:|---:|---:|
| Нийт тест | 75 | 81 | 81 |
| Passed | 73 | 78 | 79 |
| Failed | 2 | 1 | 0 |
| Xfailed | 0 | 2 | 2 |
| Line coverage | 100% | - | 100% |
| Branch coverage | 100% | - | 100% |
| Хамрагдсан мөр | 39/39 | - | 39/39 |
| Хамрагдсан салаалал | 30/30 | - | 30/30 |
| Хугацаа | 0.46 сек | 0.32 сек | 0.46 сек |

### Алдааны ангилал

| Тест | Алдааны мэдээлэл | Ангилал | Арга хэмжээ |
|---|---|---|---|
| test_total_score_invalid_inputs_raise_value_error[5-41-5-5-15] | Мөр 206: DID NOT RAISE ValueError | Code bug | Strict xfail |
| test_total_score_invalid_inputs_raise_value_error[10-50-10-10-30] | Мөр 206: DID NOT RAISE ValueError | Code bug | Strict xfail |
| test_scholarship_normal_and_boundary[3.79-15-False-50] | Мөр 141: AssertionError: assert 70 == 50 | AI hallucination | Expected утгыг 70 болгож зассан |

### AI hallucination шинжилгээ

Gemini нэмэлт тест үүсгэхдээ дараах буруу
хүлээгдэж буй үр дүнг тодорхойлсон.

    (3.79, 15, False, 50)

Спецификацийн дагуу GPA >= 3.4 бөгөөд
credits >= 12 бол тэтгэлэг 70 байна.

Иймээс зөв тестийн оролт:

    (3.79, 15, False, 70)

Энэ нь программын алдаа биш, AI-ийн үүсгэсэн
тестийн алдаа тул xfail ашиглалгүй зассан.

### Coverage-guided iteration

Анхны line болон branch coverage 100% байсан.
Хамрагдаагүй мөр болон салаалал байгаагүй.

Gemini нэмэлт 6 тест үүсгэж GPA, тэтгэлгийн
нөхцөлийн хослол болон нийт онооны шалгалтыг
өргөжүүлсэн.

Нэмэлт тестийн нэг нь буруу expected утгатай
байсныг спецификацитай тулган зассан.

Хоёр code bug тестийг strict xfail болгон
хадгалсан. Эдгээр нь нэг үндсэн алдааны
хоёр өөр илрэл юм.

calc.py эх кодыг өөрчлөөгүй.

### Нотлох баримтууд

- prompts/ai2.md
- tests_ai2/test_ai2.py
- results/pytest-ai2-before.txt
- results/pytest-ai2-iteration.txt
- results/pytest-ai2-after.txt
- results/cov-ai2-before.json
- results/cov-ai2-after.json
- results/covpct-ai2-before.txt
- results/covpct-ai2-after.txt


## 6. Дөрвөн тест үүсгэх аргын харьцуулалт

| Арга | Line coverage | Branch coverage | Нуугдсан алдааг олсон уу? |
|---|---:|---:|---|
| Pynguin | 94.9% (37/39) | 93.3% (28/30) | Үгүй |
| Hypothesis | 94.9% (37/39) | 93.3% (28/30) | Тийм |
| AI 1 — ChatGPT | 100% (39/39) | 100% (30/30) | Тийм, өмнөх алдааг баталгаажуулсан |
| AI 2 — Gemini | 100% (39/39) | 100% (30/30) | Тийм |

### Тестийн үр дүн

| Арга | Нийт тест | Passed | Failed | Xfailed | AI hallucination |
|---|---:|---:|---:|---:|---|
| Pynguin | 26 | 26 | 0 | 0 | - |
| Hypothesis | 18 | 17 | 0 | 1 | - |
| ChatGPT | 52 | 50 | 0 | 2 | 0 |
| Gemini | 81 | 79 | 0 | 2 | 1, зассан |

ChatGPT өмнөх Hypothesis туршилтын үр дүнг мэдэж байсан
тул хараат бус алдаа илрүүлэлт гэж үзэхгүй.

Таван xfail нь нэг үндсэн программын алдааг
шалгасан таван тест юм.

### Нэгдсэн тестийн үр дүн

- Нийт тест: 177
- Passed: 172
- Failed: 0
- Xfailed: 5
- Хугацаа: 0.85 секунд
- Нотлох баримт: results/pytest-all.txt

### Fresh clone баталгаажуулалт

GitHub-аас төслийг шинэ хавтсанд clone хийж,
Python 3.12.3 виртуал орчин үүсгэн,
requirements.txt ашиглан сангуудыг суулгасан.

- Нийт тест: 177
- Passed: 172
- Failed: 0
- Xfailed: 5
- Хугацаа: 1.19 секунд
- Нэгдсэн line coverage: 100% (39/39)
- Нэгдсэн branch coverage: 100% (30/30)
- Coverage-тэй ажилласан хугацаа: 1.62 секунд
- calc.py: өөрчлөгдөөгүй
- Git working tree: clean

## 7. Дүгнэлт

1. Энэхүү лабораторийн ажлаар автомат тест үүсгэх дөрвөн аргыг нэг программын модуль дээр харьцуулсан.
2. Pynguin нь 26 тест автоматаар үүсгэсэн тул одоо байгаа программд regression тест бэлтгэхэд тохиромжтой.
3. Hypothesis нь есөн шинж чанарт суурилан нуугдсан алдааг илрүүлсэн бөгөөд тооцоолол, өгөгдөл боловсруулах системд тохиромжтой.
4. Shrinking механизм нь lab=41 гэсэн хамгийн жижиг сөрөг жишээг тодорхойлсон.
5. ChatGPT болон Gemini нь спецификацид суурилсан тест үүсгэж line болон branch coverage-ийг 100 хувьд хүргэсэн.
6. LLM ашиглах нь бизнесийн дүрэм ихтэй системийн тестийг хурдан боловсруулахад тохиромжтой боловч хүний хяналт шаарддаг.
7. Gemini-ийн буруу expected утга нь AI hallucination үүсэх боломжтойг харуулсан.
8. Лекц 9, 11-ийн тестийн хамралт болон алдаа илрүүлэлтийн ойлголттой холбон үзэхэд өндөр coverage нь программын зөв ажиллагааг дангаараа батлахгүй.
9. Илрүүлсэн программын алдааг strict xfail ашиглан хадгалж, calc.py эх кодыг өөрчлөөгүй.
10. Pynguin, Hypothesis болон LLM аргуудыг хослуулан ашиглах нь тестийн хамралт, бизнесийн дүрмийн шалгалт болон алдаа илрүүлэх боломжийг сайжруулна.

## 8. Нэмэлт даалгавар — Mutation testing

### 8.1. Зорилго

Автоматаар үүсгэсэн дөрвөн тестийн багцын алдаа илрүүлэх
чадварыг mutmut ашиглан хэмжиж, line болон branch coverage-ийн
үр дүнтэй харьцуулсан.

### 8.2. Туршилтын орчин

- Python: 3.12.3
- Mutmut: 3.10.0
- Үйлдлийн систем: Ubuntu WSL2
- Шалгасан модуль: calc.py
- Зэрэг ажиллах процесс: 2
- Багц бүрийн мутантын тоо: 107

Mutmut 3.10.0 хувилбарт тохируулан pyproject.toml файлын
paths_to_mutate тохиргоог source_paths болгон шинэчилсэн.

Тестийн багц бүрийг тусад нь сонгож, өмнөх mutants/
хавтсыг тусгаарлан шинэ mutation testing ажиллуулсан.

calc.py эх кодыг өөрчлөөгүй.

### 8.3. Mutation score тооцоолол

Mutation score = Killed / Total mutants * 100

Энэ туршилтад бүх мутант killed эсвэл survived төлөвтэй
байсан тул нийт 107 мутантаар хувааж тооцсон.

### 8.4. Туршилтын үр дүн

| Арга | Тестийн тоо | Mutants | Killed | Survived | Timeout | Mutation score |
|---|---:|---:|---:|---:|---:|---:|
| Pynguin | 26 | 107 | 48 | 59 | 0 | 44.86% |
| Hypothesis | 18 | 107 | 55 | 52 | 0 | 51.40% |
| ChatGPT | 52 | 107 | 80 | 27 | 0 | 74.77% |
| Gemini | 81 | 107 | 81 | 26 | 0 | 75.70% |

### 8.5. Coverage болон mutation score-ийн харьцуулалт

| Арга | Line coverage | Branch coverage | Mutation score |
|---|---:|---:|---:|
| Pynguin | 94.9% | 93.3% | 44.86% |
| Hypothesis | 94.9% | 93.3% | 51.40% |
| ChatGPT | 100% | 100% | 74.77% |
| Gemini | 100% | 100% | 75.70% |

### 8.6. Нотлох баримтууд

| Арга | Туршилтын гаралт | Мутантын үр дүн |
|---|---|---|
| Pynguin | [Run](results/mutation-pynguin-run.txt) | [Results](results/mutation-pynguin-results.txt) |
| Hypothesis | [Run](results/mutation-hypothesis-run.txt) | [Results](results/mutation-hypothesis-results.txt) |
| ChatGPT | [Run](results/mutation-ai1-run.txt) | [Results](results/mutation-ai1-results.txt) |
| Gemini | [Run](results/mutation-ai2-run.txt) | [Results](results/mutation-ai2-results.txt) |

### 8.7. Нэмэлт даалгаврын дүгнэлт

1. Gemini 107 мутантаас 81-ийг илрүүлж 75.70 хувийн mutation score үзүүлсэн.
2. ChatGPT 80 мутант илрүүлж 74.77 хувийн үр дүн үзүүлсэн.
3. Hypothesis нь Pynguin-ээс цөөн тесттэй боловч 7 мутантаар илүү илрүүлсэн.
4. Pynguin болон Hypothesis ижил coverage-тэй боловч mutation score ялгаатай байна.
5. ChatGPT болон Gemini 100 хувийн coverage-тэй боловч бүх мутантыг илрүүлж чадаагүй.
6. Иймээс coverage өндөр байх нь тестийн алдаа илрүүлэх чадварыг дангаараа батлахгүй.
7. Survived мутантуудын дунд эквивалент мутант байж болох бөгөөд тэдгээрийг тусад нь шинжлээгүй.
8. Gemini энэ туршилтад хамгийн өндөр mutation score үзүүлсэн боловч тестийн тоо ялгаатай тул бүх төсөлд хамгийн сайн арга гэж ерөнхийлөх боломжгүй.

