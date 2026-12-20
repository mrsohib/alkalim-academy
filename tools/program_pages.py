"""Content for the program landing pages built by build_seo.py.

Each page reuses the home page design and sections. Only the hero text,
one program section, the selected price tab and the SEO tags change.
Write only facts that are already on the site.
"""

PAGES = [
    {
        "slug": "online-quran-classes-for-kids",
        "tab": "light", "course": "kids",
        "en": {
            "title": "Online Quran Classes for Kids (Ages 5–12) | Al Kalim Altayyeb Academy",
            "description": "Live one-to-one online Quran classes for kids aged 5–12: Noor Al-Bayan, "
                           "short surahs, daily duas and first Arabic words, explained in English. "
                           "30-minute classes. Book a free trial on WhatsApp.",
            "link": "Quran classes for kids",
            "kicker": "Kids Program · ages 5–12",
            "h1": "Online Quran classes for kids, live and one-to-one.",
            "lead": "Short, playful 30-minute lessons with a patient teacher who explains everything in English, at times that suit your time zone. Your first class is free.",
            "h2": "A warm first step into the Quran for your child.",
            "p1": "Children start with the Noor Al-Bayan method to learn the Arabic letters, then move on to short surahs, daily duas, stories of the Prophets and their first Arabic words.",
            "p2": "Every class is live and one-to-one, so the teacher works at your child's pace. Kids' classes are usually 30 minutes to keep them focused, and parents get regular updates on what their child has learned.",
            "note_h": "Free trial class",
            "note": "Your child's first class is free. The teacher gets to know them, checks their level and suggests the right plan.",
            "wa_text": "Assalamu alaikum, I'd like to book a free trial class for my child in the Kids Program.",
        },
        "ar": {
            "title": "حصص قرآن أونلاين للأطفال من ٥ إلى ١٢ سنة | أكاديمية الكلم الطيب",
            "description": "حصص قرآن مباشرة وفردية أونلاين للأطفال من ٥ إلى ١٢ سنة: نور البيان وقصار السور "
                           "والأدعية اليومية وأول كلمات بالعربية، بشرح بالإنجليزية. حصص ٣٠ دقيقة. "
                           "احجز حصة تجريبية مجانية عبر واتساب.",
            "link": "قرآن للأطفال",
            "kicker": "برنامج الأطفال · من ٥ إلى ١٢ سنة",
            "h1": "حصص قرآن أونلاين للأطفال، مباشرة وفردية.",
            "lead": "حصص قصيرة ممتعة مدتها ٣٠ دقيقة مع معلّم صبور يشرح كل شيء بالإنجليزية، وفي مواعيد تناسب توقيت بلدك. وأول حصة مجانية.",
            "h2": "خطوة أولى دافئة لطفلك نحو القرآن.",
            "p1": "يبدأ الأطفال بمنهج نور البيان لتعلّم الحروف العربية، ثم ينتقلون إلى قصار السور والأدعية اليومية وقصص الأنبياء وأول كلماتهم بالعربية.",
            "p2": "كل حصة مباشرة وفردية، فيسير المعلّم بسرعة طفلك. حصص الأطفال عادةً ٣٠ دقيقة ليظلوا مركّزين، ويحصل أولياء الأمور على تقارير دورية بما تعلّمه طفلهم.",
            "note_h": "حصة تجريبية مجانية",
            "note": "أول حصة لطفلك مجانية. يتعرّف المعلّم عليه ويقيّم مستواه ويقترح الباقة المناسبة.",
            "wa_text": "السلام عليكم، أريد حجز حصة تجريبية مجانية لطفلي في برنامج الأطفال.",
        },
    },
    {
        "slug": "online-quran-classes-for-adults",
        "tab": "light", "course": "light",
        "en": {
            "title": "Online Quran Classes for Adults and Beginners | Al Kalim Altayyeb Academy",
            "description": "Learn to read the Quran online as an adult, even from zero. Live one-to-one "
                           "classes with the Noor Al-Bayan method, explained in English, at times that suit "
                           "your time zone. Book a free trial on WhatsApp.",
            "link": "Quran for adults",
            "kicker": "Adults & beginners",
            "h1": "Learn to read the Quran as an adult, even from zero.",
            "lead": "Live one-to-one classes with a patient teacher who explains everything in English, at times that suit your time zone. Your first class is free.",
            "h2": "It's never too late to read the Quran.",
            "p1": "Many of our students start from zero. Your teacher begins with the Arabic letters using the Noor Al-Bayan method, then moves on to reading the Mushaf with correct Tajweed.",
            "p2": "Every class is live and one-to-one, so you learn at your own pace without feeling rushed. Classes are 30, 45 or 60 minutes depending on your plan, scheduled in your local time.",
            "note_h": "Free trial class",
            "note": "Your first class is free. The teacher gets to know you, checks your level and suggests the right plan.",
            "wa_text": "Assalamu alaikum, I'd like to book a free trial Quran class for adults.",
        },
        "ar": {
            "title": "حصص قرآن أونلاين للكبار والمبتدئين | أكاديمية الكلم الطيب",
            "description": "تعلّم قراءة القرآن أونلاين وأنت كبير، حتى لو من الصفر. حصص مباشرة وفردية بمنهج نور البيان، "
                           "بشرح بالإنجليزية وفي مواعيد تناسب توقيت بلدك. احجز حصة تجريبية مجانية عبر واتساب.",
            "link": "قرآن للكبار",
            "kicker": "للكبار والمبتدئين",
            "h1": "تعلّم قراءة القرآن وأنت كبير، حتى لو من الصفر.",
            "lead": "حصص مباشرة وفردية مع معلّم صبور يشرح كل شيء بالإنجليزية، في مواعيد تناسب توقيت بلدك. وأول حصة مجانية.",
            "h2": "لم يفت الأوان لتقرأ القرآن.",
            "p1": "كثير من طلابنا يبدؤون من الصفر. يبدأ معلّمك بالحروف العربية بمنهج نور البيان، ثم ينتقل بك إلى قراءة المصحف بأحكام التجويد.",
            "p2": "كل حصة مباشرة وفردية، فتتعلّم بالسرعة التي تناسبك من غير استعجال. مدة الحصة ٣٠ أو ٤٥ أو ٦٠ دقيقة حسب باقتك، وبمواعيد حسب توقيت بلدك.",
            "note_h": "حصة تجريبية مجانية",
            "note": "أول حصة مجانية. يتعرّف المعلّم عليك ويقيّم مستواك ويقترح الباقة المناسبة.",
            "wa_text": "السلام عليكم، أريد حجز حصة قرآن تجريبية مجانية للكبار.",
        },
    },
    {
        "slug": "learn-tajweed-online",
        "tab": "tajweed", "course": "tajweed",
        "en": {
            "title": "Learn Tajweed Online with One-to-One Classes | Al Kalim Altayyeb Academy",
            "description": "Learn Tajweed online in live one-to-one classes with Ijazah holders. "
                           "Refine your Makharij and recite the Quran correctly, with the rules explained "
                           "in English. Book a free trial on WhatsApp.",
            "link": "Learn Tajweed",
            "kicker": "Quran Excellence · Tajweed",
            "h1": "Learn Tajweed online and recite the Quran correctly.",
            "lead": "Live one-to-one Tajweed classes with Ijazah holders, with every rule explained clearly in English, at times that suit your time zone. Your first class is free.",
            "h2": "Recite with confidence, one rule at a time.",
            "p1": "Our Tajweed classes take you from the Arabic letters to fluent recitation with correct Tajweed. Advanced students learn from Ijazah holders to refine their Makharij and deepen their connection with the text.",
            "p2": "Every class is live and one-to-one, so your teacher listens to your recitation and corrects it as you read. Rules are explained in English, with the meanings of what you read.",
            "note_h": "Free assessment",
            "note": "Your first class is free. The teacher listens to your recitation and places you at the right level.",
            "wa_text": "Assalamu alaikum, I'd like to book a free trial Tajweed class.",
        },
        "ar": {
            "title": "تعلم التجويد أونلاين بحصص فردية | أكاديمية الكلم الطيب",
            "description": "تعلّم التجويد أونلاين في حصص مباشرة وفردية مع حَمَلة الإجازة. أتقن مخارج الحروف "
                           "واقرأ القرآن قراءة صحيحة، مع شرح الأحكام بالإنجليزية. احجز حصة تجريبية مجانية عبر واتساب.",
            "link": "تعلم التجويد",
            "kicker": "إتقان القرآن · التجويد",
            "h1": "تعلّم التجويد أونلاين واقرأ القرآن قراءة صحيحة.",
            "lead": "حصص تجويد مباشرة وفردية مع حَمَلة الإجازة، وكل حكم مشروح بوضوح بالإنجليزية، في مواعيد تناسب توقيت بلدك. وأول حصة مجانية.",
            "h2": "اقرأ بثقة، حكمًا بعد حكم.",
            "p1": "تأخذك حصص التجويد من الحروف العربية إلى التلاوة المتقنة بأحكام التجويد. ويتعلّم الطلاب المتقدمون على يد حَمَلة الإجازة لإتقان مخارج الحروف وتعميق صلتهم بالنص.",
            "p2": "كل حصة مباشرة وفردية، فيستمع معلّمك إلى تلاوتك ويصحّحها أثناء القراءة. تُشرح الأحكام بالإنجليزية مع معاني ما تقرأ.",
            "note_h": "تقييم مجاني",
            "note": "أول حصة مجانية. يستمع المعلّم إلى تلاوتك ويضعك في المستوى المناسب.",
            "wa_text": "السلام عليكم، أريد حجز حصة تجريبية مجانية في التجويد.",
        },
    },
    {
        "slug": "quran-memorization-online",
        "tab": "hifz", "course": "hifz",
        "en": {
            "title": "Online Quran Memorization (Hifz) Classes | Al Kalim Altayyeb Academy",
            "description": "Memorize the Quran online with a personal Hifz plan and live one-to-one "
                           "classes. New lesson plus revision in every plan, explained in English. "
                           "Book a free trial on WhatsApp.",
            "link": "Quran memorization",
            "kicker": "The Hifz Journey · Quran memorization",
            "h1": "Memorize the Quran online with a personal Hifz plan.",
            "lead": "Live one-to-one memorization classes for kids and adults, with a teacher who follows your progress, at times that suit your time zone. Your first class is free.",
            "h2": "Memorization that stays with you.",
            "p1": "Every student gets a personal Hifz plan. Our dual-focus system combines a new lesson with revision, so what you memorize stays permanent and precise.",
            "p2": "Classes are live and one-to-one, so your teacher hears every verse you recite and corrects it with you. Families get regular updates on their child's progress.",
            "note_h": "Free trial class",
            "note": "Your first class is free. The teacher checks what you have already memorized and builds your plan from there.",
            "wa_text": "Assalamu alaikum, I'd like to book a free trial class for Quran memorization (Hifz).",
        },
        "ar": {
            "title": "تحفيظ القرآن الكريم أونلاين بحصص فردية | أكاديمية الكلم الطيب",
            "description": "احفظ القرآن الكريم أونلاين بخطة حفظ شخصية وحصص مباشرة وفردية. حفظ جديد ومراجعة "
                           "في كل باقة، بشرح بالإنجليزية. احجز حصة تجريبية مجانية عبر واتساب.",
            "link": "تحفيظ القرآن",
            "kicker": "رحلة الحفظ · تحفيظ القرآن الكريم",
            "h1": "احفظ القرآن الكريم أونلاين بخطة حفظ شخصية.",
            "lead": "حصص تحفيظ مباشرة وفردية للأطفال والكبار، مع معلّم يتابع تقدّمك، في مواعيد تناسب توقيت بلدك. وأول حصة مجانية.",
            "h2": "حفظ يثبت معك.",
            "p1": "لكل طالب خطة حفظ شخصية. ويجمع نظامنا بين الحفظ الجديد والمراجعة، ليبقى ما تحفظه ثابتًا ومتقنًا.",
            "p2": "الحصص مباشرة وفردية، فيسمع معلّمك كل آية تتلوها ويصحّحها معك. وتحصل الأسرة على تقارير دورية بتقدّم طفلها.",
            "note_h": "حصة تجريبية مجانية",
            "note": "أول حصة مجانية. يراجع المعلّم ما تحفظه بالفعل ويبني خطتك على أساسه.",
            "wa_text": "السلام عليكم، أريد حجز حصة تجريبية مجانية في تحفيظ القرآن.",
        },
    },
    {
        "slug": "learn-arabic-online",
        "tab": "arabic", "course": "arabic",
        "en": {
            "title": "Learn Arabic Online for Non-Arabic Speakers | Al Kalim Altayyeb Academy",
            "description": "Learn Arabic online in live one-to-one classes: reading, writing, vocabulary "
                           "and conversation in Modern Standard Arabic, with a focus on understanding the "
                           "Quran. Book a free trial on WhatsApp.",
            "link": "Learn Arabic",
            "kicker": "The Arabic Speaker · Arabic language",
            "h1": "Learn Arabic online, from the first letters to real conversation.",
            "lead": "Live one-to-one Arabic classes for non-Arabic speakers, explained in English, at times that suit your time zone. Your first class is free.",
            "h2": "Read, write and speak Arabic with confidence.",
            "p1": "Our Arabic course covers reading, writing, vocabulary and conversation in Modern Standard Arabic, with a focus on understanding the Quran.",
            "p2": "Conversation classes are built on real-life scenarios, so you start speaking Arabic from day one. Every class is live and one-to-one, at your own pace.",
            "note_h": "Free assessment",
            "note": "Your first class is free. The teacher checks your level and places you in the right plan.",
            "wa_text": "Assalamu alaikum, I'd like to book a free trial Arabic class.",
        },
        "ar": {
            "title": "تعليم اللغة العربية لغير الناطقين بها أونلاين | أكاديمية الكلم الطيب",
            "description": "تعلّم اللغة العربية أونلاين في حصص مباشرة وفردية: القراءة والكتابة والمفردات والمحادثة "
                           "بالعربية الفصحى، مع التركيز على فهم القرآن. احجز حصة تجريبية مجانية عبر واتساب.",
            "link": "تعلم العربية",
            "kicker": "المتحدث بالعربية · اللغة العربية",
            "h1": "تعلّم اللغة العربية أونلاين، من الحروف الأولى إلى المحادثة.",
            "lead": "حصص لغة عربية مباشرة وفردية لغير الناطقين بها، بشرح بالإنجليزية، في مواعيد تناسب توقيت بلدك. وأول حصة مجانية.",
            "h2": "اقرأ واكتب وتحدّث العربية بثقة.",
            "p1": "تشمل دورة اللغة العربية القراءة والكتابة والمفردات والمحادثة بالعربية الفصحى، مع التركيز على فهم القرآن.",
            "p2": "تُبنى حصص المحادثة على مواقف من الحياة الواقعية، فتبدأ التحدّث بالعربية من أول يوم. كل حصة مباشرة وفردية وبالسرعة التي تناسبك.",
            "note_h": "تقييم مجاني",
            "note": "أول حصة مجانية. يقيّم المعلّم مستواك ويضعك في الباقة المناسبة.",
            "wa_text": "السلام عليكم، أريد حجز حصة تجريبية مجانية في اللغة العربية.",
        },
    },
]
