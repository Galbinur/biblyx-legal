#!/usr/bin/env python3
"""Interface translations for the English library pages (owner 2026-12-04, option B: the interface in the visitor's
language, same URLs, same English HTML for search engines). Writes library/ui/i18n.json, which assets/library.js loads
only when the interface language is not English. Book texts, descriptions, titles, the About/credits block and the
B10 legal notice stay English (legal text needs its own approval).
Language names: "n" = on its own (a chip, a crumb), "t" = inside a sentence ({Language}).
"""
import json
from pathlib import Path

L = ["English", "French", "Spanish", "German", "Italian", "Portuguese", "Russian", "Polish", "Japanese", "Korean", "Chinese", "Arabic", "Turkish", "Azerbaijani"]

NAMES = {
 "tr": ("İngilizce Fransızca İspanyolca Almanca İtalyanca Portekizce Rusça Lehçe Japonca Korece Çince Arapça Türkçe Azerbaycanca", None),
 "az": ("İngilis Fransız İspan Alman İtalyan Portuqal Rus Polyak Yapon Koreya Çin Ərəb Türk Azərbaycan", "suffix: dili|dilində|lower"),
 "de": ("Englisch Französisch Spanisch Deutsch Italienisch Portugiesisch Russisch Polnisch Japanisch Koreanisch Chinesisch Arabisch Türkisch Aserbaidschanisch", None),
 "es": ("Inglés Francés Español Alemán Italiano Portugués Ruso Polaco Japonés Coreano Chino Árabe Turco Azerbaiyano", "lower"),
 "fr": ("Anglais Français Espagnol Allemand Italien Portugais Russe Polonais Japonais Coréen Chinois Arabe Turc Azerbaïdjanais", "lower"),
 "it": ("Inglese Francese Spagnolo Tedesco Italiano Portoghese Russo Polacco Giapponese Coreano Cinese Arabo Turco Azero", "lower"),
 "pt": ("Inglês Francês Espanhol Alemão Italiano Português Russo Polonês Japonês Coreano Chinês Árabe Turco Azerbaijano", "lower"),
 "ru": ("Английский Французский Испанский Немецкий Итальянский Португальский Русский Польский Японский Корейский Китайский Арабский Турецкий Азербайджанский",
        "английском французском испанском немецком итальянском португальском русском польском японском корейском китайском арабском турецком азербайджанском"),
 "pl": ("Angielski Francuski Hiszpański Niemiecki Włoski Portugalski Rosyjski Polski Japoński Koreański Chiński Arabski Turecki Azerski",
        "angielsku francusku hiszpańsku niemiecku włosku portugalsku rosyjsku polsku japońsku koreańsku chińsku arabsku turecku azersku"),
 "ja": ("英語 フランス語 スペイン語 ドイツ語 イタリア語 ポルトガル語 ロシア語 ポーランド語 日本語 韓国語 中国語 アラビア語 トルコ語 アゼルバイジャン語", None),
 "ko": ("영어 프랑스어 스페인어 독일어 이탈리아어 포르투갈어 러시아어 폴란드어 일본어 한국어 중국어 아랍어 튀르키예어 아제르바이잔어", None),
 "ar": ("الإنجليزية|الفرنسية|الإسبانية|الألمانية|الإيطالية|البرتغالية|الروسية|البولندية|اليابانية|الكورية|الصينية|العربية|التركية|الأذربيجانية", None),
}

def names(lang):
    a, mode = NAMES[lang]
    n = a.split("|") if "|" in a else a.split()
    if mode is None:
        t = n
    elif mode == "lower":
        t = [x.lower() for x in n]
    elif mode.startswith("suffix"):
        own, inside, *case = mode.split(": ")[1].split("|")
        t = [(x.replace("İ", "i").lower() if case else x) + " " + inside for x in n]
        n = [x + " " + own for x in n]
    else:
        t = mode.split()
    return {e: {"n": a_, "t": b_} for e, a_, b_ in zip(L, n, t)}

K = ["crumb_library", "crumb_audiobooks", "hub_h1", "hub_intro", "hub_learning", "shelf_h1", "shelf_h1_noaudio", "shelf_h1_stories",
     "shelf_intro", "shelf_intro_stories", "level_head", "audiobooks_head", "audiobooks_intro", "stories_head", "stories_nav",
     "stories_intro", "stories_all", "story_audio_label", "count_books", "count_audiobooks", "count_stories", "level_label",
     "words_label", "chars_label", "chapters_label", "audio_label", "audio_badge", "retold", "original_label", "download_epub",
     "epub_size", "how_title", "how_android", "how_ios", "how_desktop", "how_qr", "how_qr_alt", "how_other", "excerpt_head",
     "chapters_head", "chapters_all", "listen_head", "listen_note", "related_head", "about_head", "content_note_label",
     "demo_hint", "demo_lang", "demo_note", "ab_h1", "ab_intro", "ab_lang_head", "ab_minutes", "ab_listen", "ab_speed",
     "ab_quick", "ab_open", "ab_follow", "cont_head", "cont_text"]

T = {}
T["tr"] = [
 "Ücretsiz kitaplar", "Sesli kitaplar", "Dil öğrenenler için ücretsiz kitaplar",
 "Dil öğrenenler için ücretsiz EPUB kitaplar, dile ve seviyeye göre sıralı. {a} tanesinin burada dinleyebileceğin tam sesli kitabı var. Herhangi bir kitabı Biblyx'te aç, bir kelimeye ya da cümleye dokun ve çevirisini bağlamıyla gör.",
 "Öğrendiğim dil:", "Öğrenenler için {Language} kitaplar: ücretsiz EPUB ve ses", "Öğrenenler için {Language} kitaplar: ücretsiz EPUB",
 "İngilizce kelime anlamlarıyla {Language} kısa hikâyeler", "Öğrenenler için {n} ücretsiz {Language} kitap: kolay uyarlamalardan özgün klasiklere.",
 "{n} {Language} kısa hikâye: tamamı burada ücretsiz, her birinde İngilizce kelime anlamları ve seslendirme var.",
 "Seviye {lv}", "Sesli kitaplar", "Bu kitapların tam sesli kitabı var. Burada bölüm bölüm dinle ya da EPUB'da takip ederek oku.",
 "{Language} kısa hikâyeler", "Kısa hikâyeler", "İngilizce kelime anlamları, sorular ve okurken dinleyebileceğin seslendirmeyle kısa metinler.",
 "Tüm {Language} hikâyeler →", "Ses", "{n} kitap", "{n} sesli kitap", "{n} hikâye", "Seviye", "{n} kelime", "{n} karakter", "{n} bölüm",
 "Sesli kitap", "Sesli kitap · {min} dk · yapay zekâ seslendirmesi", "Biblyx uyarlaması", "Kaynak",
 "Ücretsiz EPUB'u indir", "EPUB, {mb} MB · kayıt gerekmez", "Dokunarak çeviriyle oku",
 "Android'de: EPUB'u indir, aç ve Biblyx'i seç.", "iPhone'da: EPUB'u indir, sonra Biblyx'te + simgesine dokunup dosyayı seç.",
 "Bilgisayarda: Biblyx'i telefonuna kur ve EPUB'u orada aç.", "Bu sayfayı telefonunda açmak için tara, EPUB'u orada indir ve Biblyx'te aç.",
 "QR kod: bu sayfa", "Diğer cihazlar", "Başlangıcını oku", "İçindekiler", "{n} bölümün tümü", "Sesli kitabı dinle",
 "Yapay zekâ seslendirmesi. Duyduğun metin bu baskının metnidir.", "Daha fazla {Language} kitap", "Bu kitap hakkında", "İçerik notu",
 "Denemek için altı çizili bir kelimeye dokun.", "Anlamlar:",
 "Biblyx uygulamasında bu, kendi kitaplarındaki her kelimede ve senin dilinde çalışır.",
 "Dil öğrenenler için ücretsiz sesli kitaplar",
 "{k} dilde tam sesli kitabı olan kolay kitaplar. Her bölümü kitabın sayfasında dinle, aynı metni ücretsiz EPUB olarak indir ve takip ederek oku: Biblyx'te anlamını görmek için herhangi bir kelimeye dokunabilirsin.",
 "{Language} sesli kitaplar", "{min} dk", "Dinle", "Hız", "Dinle", "Tüm bölümler, metniyle", "Okunan yere dön",
 "Okumaya devam et: kitabın tamamı ücretsiz EPUB'da",
 "Biblyx'te aç ve bir kelimeye dokunarak o cümledeki anlamını kendi dilinde gör. Yeni kelimeleri kaydet, sonra tekrar et."]
T["az"] = [
 "Pulsuz kitablar", "Səsli kitablar", "Dil öyrənənlər üçün pulsuz kitablar",
 "Dil öyrənənlər üçün pulsuz EPUB kitablar, dilə və səviyyəyə görə sıralanıb. Onlardan {a} kitabın burada dinləyə biləcəyin tam səsli versiyası var. İstənilən kitabı Biblyx-də aç, sözə və ya cümləyə toxun və tərcüməsini kontekstdə gör.",
 "Öyrəndiyim dil:", "Öyrənənlər üçün {Language} kitablar: pulsuz EPUB və səs", "Öyrənənlər üçün {Language} kitablar: pulsuz EPUB",
 "{LanguageC} qısa hekayələr, ingiliscə söz mənaları ilə", "Öyrənənlər üçün {Language} {n} pulsuz kitab: sadələşdirilmiş uyğunlaşdırmalardan orijinal klassiklərə qədər.",
 "{LanguageC} {n} qısa hekayə: hamısı burada tam mətnlə və pulsuz, hər birində ingiliscə söz mənaları və səsləndirmə var.",
 "Səviyyə {lv}", "Səsli kitablar", "Bu kitabların tam səsli versiyası var. Burada fəsil-fəsil dinlə və ya EPUB-da izləyərək oxu.",
 "{Language} qısa hekayələr", "Qısa hekayələr", "İngiliscə söz mənaları, suallar və oxuyarkən dinləyə biləcəyin səsləndirmə ilə qısa mətnlər.",
 "{Language} bütün hekayələr →", "Səs", "{n} kitab", "{n} səsli kitab", "{n} hekayə", "Səviyyə", "{n} söz", "{n} simvol", "{n} fəsil",
 "Səsli kitab", "Səsli kitab · {min} dəq · süni intellekt səsi", "Biblyx tərəfindən uyğunlaşdırılıb", "Mənbə",
 "Pulsuz EPUB-u yüklə", "EPUB, {mb} MB · qeydiyyat tələb olunmur", "Toxunaraq tərcümə ilə oxu",
 "Android-də: EPUB-u yüklə, aç və Biblyx-i seç.", "iPhone-da: EPUB-u yüklə, sonra Biblyx-də + işarəsinə toxun və faylı seç.",
 "Kompüterdə: Biblyx-i telefonuna qur və EPUB-u orada aç.", "Bu səhifəni telefonunda açmaq üçün skan et, EPUB-u orada yüklə və Biblyx-də aç.",
 "QR kod: bu səhifə", "Digər cihazlar", "Əvvəlini oxu", "Mündəricat", "Bütün {n} fəsil", "Səsli kitabı dinlə",
 "Süni intellekt səsi. Eşitdiyin mətn bu nəşrin mətnidir.", "{Language} daha çox kitab", "Bu kitab haqqında", "Məzmun qeydi",
 "Sınamaq üçün altından xətt çəkilmiş sözə toxun.", "Mənalar:",
 "Biblyx tətbiqində bu, öz kitablarındakı hər sözdə və sənin dilində işləyir.",
 "Dil öyrənənlər üçün pulsuz səsli kitablar",
 "{k} dildə tam səsli versiyası olan asan kitablar. Hər fəsli kitabın səhifəsində dinlə, eyni mətni pulsuz EPUB kimi yüklə və izləyərək oxu: Biblyx-də mənasını görmək üçün istənilən sözə toxuna bilərsən.",
 "{Language} səsli kitablar", "{min} dəq", "Dinlə", "Sürət", "Dinlə", "Bütün fəsillər, mətni ilə", "Oxunan yerə qayıt",
 "Oxumağa davam et: kitabın tamamı pulsuz EPUB-dadır",
 "Onu Biblyx-də aç və istənilən sözə toxunaraq həmin cümlədəki mənasını öz dilində gör. Yeni sözləri saxla və sonra məşq et."]
T["de"] = [
 "Kostenlose Bücher", "Hörbücher", "Kostenlose Bücher für Sprachlernende",
 "Kostenlose EPUB-Bücher für Lernende, sortiert nach Sprache und Niveau. {a} davon gibt es als vollständiges Hörbuch, das du hier anhören kannst. Öffne ein Buch in Biblyx, tippe auf ein Wort oder einen Satz und sieh die Übersetzung im Zusammenhang.",
 "Ich lerne:", "Bücher auf {Language} für Lernende: kostenloses EPUB und Audio", "Bücher auf {Language} für Lernende: kostenloses EPUB",
 "Kurzgeschichten auf {Language} mit englischen Bedeutungen", "{n} kostenlose Bücher auf {Language} für Lernende, von leichten Nacherzählungen bis zu den Originalklassikern.",
 "{n} Kurzgeschichten auf {Language}, vollständig und hier kostenlos zu lesen, jeweils mit englischen Wortbedeutungen und Audio.",
 "Niveau {lv}", "Hörbücher", "Zu diesen Büchern gibt es ein vollständiges Hörbuch. Hör es hier Kapitel für Kapitel oder lies im EPUB mit.",
 "Kurzgeschichten auf {Language}", "Kurzgeschichten", "Kurze Texte mit englischen Wortbedeutungen, Fragen und einer KI-Stimme, die du beim Lesen abspielen kannst.",
 "Alle Geschichten auf {Language} →", "Audio", "{n} Bücher", "{n} Hörbücher", "{n} Geschichten", "Niveau", "{n} Wörter", "{n} Zeichen", "{n} Kapitel",
 "Hörbuch", "Hörbuch · {min} Min. · KI-Stimme", "Bearbeitet von Biblyx", "Grundlage",
 "Kostenloses EPUB herunterladen", "EPUB, {mb} MB · ohne Anmeldung", "Mit Antipp-Übersetzung lesen",
 "Auf Android: EPUB herunterladen, öffnen und Biblyx wählen.", "Auf dem iPhone: EPUB herunterladen, dann in Biblyx auf + tippen und die Datei wählen.",
 "Am Computer: Biblyx auf dem Handy installieren und das EPUB dort öffnen.", "Scannen, um diese Seite auf dem Handy zu öffnen, das EPUB dort herunterzuladen und in Biblyx zu öffnen.",
 "QR-Code: diese Seite", "Andere Geräte", "Den Anfang lesen", "Inhalt", "Alle {n} Kapitel", "Hörbuch anhören",
 "KI-Stimme. Du hörst den Text dieser Ausgabe.", "Mehr Bücher auf {Language}", "Über dieses Buch", "Inhaltshinweis",
 "Tippe auf ein unterstrichenes Wort, um es auszuprobieren.", "Bedeutungen auf",
 "In der Biblyx-App funktioniert das mit jedem Wort deiner eigenen Bücher, in deiner Sprache.",
 "Kostenlose Hörbücher für Sprachlernende",
 "Leichte Bücher mit vollständigem Hörbuch in {k} Sprachen. Hör jedes Kapitel auf der Seite des Buches, lade denselben Text als kostenloses EPUB herunter und lies mit: In Biblyx tippst du auf ein Wort und siehst seine Bedeutung.",
 "Hörbücher auf {Language}", "{min} Min.", "Anhören", "Tempo", "Anhören", "Alle Kapitel, mit Text", "Zurück zur aktuellen Stelle",
 "Weiterlesen: Das ganze Buch steckt im kostenlosen EPUB",
 "Öffne es in Biblyx und tippe auf ein Wort, um seine Bedeutung in diesem Satz in deiner Sprache zu sehen. Speichere neue Wörter und übe sie später."]
T["es"] = [
 "Libros gratis", "Audiolibros", "Libros gratis para estudiantes de idiomas",
 "Libros EPUB gratis para estudiantes, ordenados por idioma y nivel. {a} tienen un audiolibro completo que puedes escuchar aquí. Abre cualquier libro en Biblyx, toca una palabra o una frase y mira su traducción en contexto.",
 "Estoy aprendiendo:", "Libros en {Language} para estudiantes: EPUB y audio gratis", "Libros en {Language} para estudiantes: EPUB gratis",
 "Cuentos en {Language} con significados en inglés", "{n} libros gratis en {Language} para estudiantes, desde versiones fáciles hasta los clásicos originales.",
 "{n} cuentos en {Language}, completos y gratis para leer aquí, cada uno con significados de palabras en inglés y narración.",
 "Nivel {lv}", "Audiolibros", "Estos libros tienen un audiolibro completo. Escúchalo aquí capítulo a capítulo o sigue la lectura en el EPUB.",
 "Cuentos en {Language}", "Cuentos", "Textos cortos con significados de palabras en inglés, preguntas y una narración que puedes escuchar mientras lees.",
 "Todos los cuentos en {Language} →", "Audio", "{n} libros", "{n} audiolibros", "{n} cuentos", "Nivel", "{n} palabras", "{n} caracteres", "{n} capítulos",
 "Audiolibro", "Audiolibro · {min} min · narración con IA", "Adaptado por Biblyx", "Basado en",
 "Descargar el EPUB gratis", "EPUB, {mb} MB · sin registro", "Léelo con traducción al tocar",
 "En Android: descarga el EPUB, ábrelo y elige Biblyx.", "En iPhone: descarga el EPUB y luego, en Biblyx, toca + y elige el archivo.",
 "En el ordenador: instala Biblyx en tu móvil y abre el EPUB allí.", "Escanea para abrir esta página en tu móvil, descargar allí el EPUB y abrirlo en Biblyx.",
 "Código QR: esta página", "Otros dispositivos", "Lee el comienzo", "Índice", "Los {n} capítulos", "Escucha el audiolibro",
 "Narración con IA. El texto que oyes es el de esta edición.", "Más libros en {Language}", "Sobre este libro", "Aviso de contenido",
 "Toca una palabra subrayada para probarlo.", "Significados en",
 "En la app Biblyx esto funciona con cada palabra de tus propios libros, en tu idioma.",
 "Audiolibros gratis para estudiantes de idiomas",
 "Libros fáciles con audiolibro completo en {k} idiomas. Escucha cada capítulo en la página del libro, descarga el mismo texto como EPUB gratis y sigue la lectura: en Biblyx puedes tocar cualquier palabra para ver su significado.",
 "Audiolibros en {Language}", "{min} min", "Escuchar", "Velocidad", "Escuchar", "Todos los capítulos, con el texto", "Volver a la lectura",
 "Sigue leyendo: el libro completo está en el EPUB gratis",
 "Ábrelo en Biblyx y toca cualquier palabra para ver qué significa en esa frase, en tu idioma. Guarda las palabras nuevas y practícalas después."]
T["fr"] = [
 "Livres gratuits", "Livres audio", "Livres gratuits pour apprendre les langues",
 "Des livres EPUB gratuits pour les apprenants, classés par langue et par niveau. {a} d'entre eux ont un livre audio complet à écouter ici. Ouvrez un livre dans Biblyx, touchez un mot ou une phrase et voyez sa traduction en contexte.",
 "J'apprends :", "Livres en {Language} pour apprenants : EPUB et audio gratuits", "Livres en {Language} pour apprenants : EPUB gratuit",
 "Histoires courtes en {Language} avec le sens en anglais", "{n} livres gratuits en {Language} pour apprenants, des versions faciles aux classiques originaux.",
 "{n} histoires courtes en {Language}, complètes et gratuites à lire ici, chacune avec le sens des mots en anglais et une narration.",
 "Niveau {lv}", "Livres audio", "Ces livres ont un livre audio complet. Écoutez-le ici chapitre par chapitre ou suivez la lecture dans l'EPUB.",
 "Histoires courtes en {Language}", "Histoires courtes", "Des textes courts avec le sens des mots en anglais, des questions et une narration à écouter pendant la lecture.",
 "Toutes les histoires en {Language} →", "Audio", "{n} livres", "{n} livres audio", "{n} histoires", "Niveau", "{n} mots", "{n} caractères", "{n} chapitres",
 "Livre audio", "Livre audio · {min} min · voix IA", "Adapté par Biblyx", "D'après",
 "Télécharger l'EPUB gratuit", "EPUB, {mb} Mo · sans inscription", "Lisez-le avec la traduction au toucher",
 "Sur Android : téléchargez l'EPUB, ouvrez-le et choisissez Biblyx.", "Sur iPhone : téléchargez l'EPUB, puis dans Biblyx touchez + et choisissez le fichier.",
 "Sur ordinateur : installez Biblyx sur votre téléphone et ouvrez-y l'EPUB.", "Scannez pour ouvrir cette page sur votre téléphone, y télécharger l'EPUB et l'ouvrir dans Biblyx.",
 "Code QR : cette page", "Autres appareils", "Lire le début", "Sommaire", "Les {n} chapitres", "Écouter le livre audio",
 "Voix IA. Le texte que vous entendez est celui de cette édition.", "Plus de livres en {Language}", "À propos de ce livre", "Avertissement",
 "Touchez un mot souligné pour essayer.", "Sens en",
 "Dans l'application Biblyx, cela marche avec chaque mot de vos propres livres, dans votre langue.",
 "Livres audio gratuits pour apprendre les langues",
 "Des livres faciles avec un livre audio complet, en {k} langues. Écoutez chaque chapitre sur la page du livre, téléchargez le même texte en EPUB gratuit et suivez la lecture : dans Biblyx, touchez un mot pour voir son sens.",
 "Livres audio en {Language}", "{min} min", "Écouter", "Vitesse", "Écouter", "Tous les chapitres, avec le texte", "Revenir à la lecture",
 "Continuez la lecture : le livre entier est dans l'EPUB gratuit",
 "Ouvrez-le dans Biblyx et touchez un mot pour voir son sens dans cette phrase, dans votre langue. Enregistrez les nouveaux mots et révisez-les plus tard."]
T["it"] = [
 "Libri gratis", "Audiolibri", "Libri gratis per chi studia le lingue",
 "Libri EPUB gratis per chi impara, ordinati per lingua e livello. {a} hanno un audiolibro completo da ascoltare qui. Apri un libro in Biblyx, tocca una parola o una frase e vedi la traduzione nel contesto.",
 "Sto imparando:", "Libri in {Language} per chi impara: EPUB e audio gratis", "Libri in {Language} per chi impara: EPUB gratis",
 "Racconti in {Language} con i significati in inglese", "{n} libri gratis in {Language} per chi impara, dalle versioni facili ai classici originali.",
 "{n} racconti in {Language}, completi e gratis da leggere qui, ognuno con i significati delle parole in inglese e una narrazione.",
 "Livello {lv}", "Audiolibri", "Questi libri hanno un audiolibro completo. Ascoltalo qui capitolo per capitolo o segui la lettura nell'EPUB.",
 "Racconti in {Language}", "Racconti", "Testi brevi con i significati delle parole in inglese, domande e una narrazione da ascoltare mentre leggi.",
 "Tutti i racconti in {Language} →", "Audio", "{n} libri", "{n} audiolibri", "{n} racconti", "Livello", "{n} parole", "{n} caratteri", "{n} capitoli",
 "Audiolibro", "Audiolibro · {min} min · voce IA", "Adattato da Biblyx", "Basato su",
 "Scarica l'EPUB gratis", "EPUB, {mb} MB · senza registrazione", "Leggilo con la traduzione al tocco",
 "Su Android: scarica l'EPUB, aprilo e scegli Biblyx.", "Su iPhone: scarica l'EPUB, poi in Biblyx tocca + e scegli il file.",
 "Sul computer: installa Biblyx sul telefono e apri lì l'EPUB.", "Scansiona per aprire questa pagina sul telefono, scaricare lì l'EPUB e aprirlo in Biblyx.",
 "Codice QR: questa pagina", "Altri dispositivi", "Leggi l'inizio", "Indice", "Tutti i {n} capitoli", "Ascolta l'audiolibro",
 "Voce IA. Il testo che ascolti è quello di questa edizione.", "Altri libri in {Language}", "Informazioni sul libro", "Avviso sui contenuti",
 "Tocca una parola sottolineata per provare.", "Significati in",
 "Nell'app Biblyx funziona con ogni parola dei tuoi libri, nella tua lingua.",
 "Audiolibri gratis per chi studia le lingue",
 "Libri facili con audiolibro completo in {k} lingue. Ascolta ogni capitolo nella pagina del libro, scarica lo stesso testo come EPUB gratis e segui la lettura: in Biblyx tocchi una parola e ne vedi il significato.",
 "Audiolibri in {Language}", "{min} min", "Ascolta", "Velocità", "Ascolta", "Tutti i capitoli, con il testo", "Torna alla lettura",
 "Continua a leggere: il libro intero è nell'EPUB gratis",
 "Aprilo in Biblyx e tocca una parola per vedere cosa significa in quella frase, nella tua lingua. Salva le parole nuove e ripassale più tardi."]
T["pt"] = [
 "Livros grátis", "Audiolivros", "Livros grátis para quem aprende idiomas",
 "Livros EPUB grátis para estudantes, organizados por idioma e nível. {a} têm um audiolivro completo que você pode ouvir aqui. Abra qualquer livro no Biblyx, toque em uma palavra ou frase e veja a tradução no contexto.",
 "Estou aprendendo:", "Livros em {Language} para estudantes: EPUB e áudio grátis", "Livros em {Language} para estudantes: EPUB grátis",
 "Contos em {Language} com significados em inglês", "{n} livros grátis em {Language} para estudantes, de versões fáceis aos clássicos originais.",
 "{n} contos em {Language}, completos e grátis para ler aqui, cada um com significados das palavras em inglês e narração.",
 "Nível {lv}", "Audiolivros", "Estes livros têm um audiolivro completo. Ouça aqui, capítulo por capítulo, ou acompanhe a leitura no EPUB.",
 "Contos em {Language}", "Contos", "Textos curtos com significados das palavras em inglês, perguntas e uma narração para ouvir enquanto você lê.",
 "Todos os contos em {Language} →", "Áudio", "{n} livros", "{n} audiolivros", "{n} contos", "Nível", "{n} palavras", "{n} caracteres", "{n} capítulos",
 "Audiolivro", "Audiolivro · {min} min · narração por IA", "Adaptado pelo Biblyx", "Baseado em",
 "Baixar o EPUB grátis", "EPUB, {mb} MB · sem cadastro", "Leia com tradução ao tocar",
 "No Android: baixe o EPUB, abra-o e escolha o Biblyx.", "No iPhone: baixe o EPUB e, no Biblyx, toque em + e escolha o arquivo.",
 "No computador: instale o Biblyx no celular e abra o EPUB lá.", "Escaneie para abrir esta página no celular, baixar o EPUB lá e abri-lo no Biblyx.",
 "Código QR: esta página", "Outros dispositivos", "Leia o começo", "Sumário", "Todos os {n} capítulos", "Ouça o audiolivro",
 "Narração por IA. O texto que você ouve é o desta edição.", "Mais livros em {Language}", "Sobre este livro", "Aviso de conteúdo",
 "Toque em uma palavra sublinhada para experimentar.", "Significados em",
 "No app Biblyx isso funciona com cada palavra dos seus próprios livros, no seu idioma.",
 "Audiolivros grátis para quem aprende idiomas",
 "Livros fáceis com audiolivro completo em {k} idiomas. Ouça cada capítulo na página do livro, baixe o mesmo texto como EPUB grátis e acompanhe a leitura: no Biblyx você toca em qualquer palavra e vê o significado.",
 "Audiolivros em {Language}", "{min} min", "Ouvir", "Velocidade", "Ouvir", "Todos os capítulos, com o texto", "Voltar à leitura",
 "Continue lendo: o livro inteiro está no EPUB grátis",
 "Abra no Biblyx e toque em qualquer palavra para ver o que ela significa naquela frase, no seu idioma. Salve as palavras novas e pratique depois."]
T["ru"] = [
 "Бесплатные книги", "Аудиокниги", "Бесплатные книги для изучающих языки",
 "Бесплатные книги EPUB для изучающих языки, по языкам и уровням. У {a} из них есть полная аудиокнига, которую можно послушать здесь. Откройте любую книгу в Biblyx, нажмите на слово или предложение и увидите перевод в контексте.",
 "Я изучаю:", "Книги на {Language} для изучающих язык: бесплатный EPUB и аудио", "Книги на {Language} для изучающих язык: бесплатный EPUB",
 "Рассказы на {Language} со значениями на английском", "Бесплатные книги на {Language} для изучающих язык, всего {n}: от простых пересказов до оригинальной классики.",
 "Рассказы на {Language}, всего {n}: полностью и бесплатно здесь, у каждого значения слов на английском и озвучка.",
 "Уровень {lv}", "Аудиокниги", "У этих книг есть полная аудиокнига. Слушайте здесь по главам или следите за текстом в EPUB.",
 "Рассказы на {Language}", "Рассказы", "Короткие тексты со значениями слов на английском, вопросами и озвучкой, которую можно слушать во время чтения.",
 "Все рассказы на {Language} →", "Аудио", "Книг: {n}", "Аудиокниг: {n}", "Рассказов: {n}", "Уровень", "Слов: {n}", "Символов: {n}", "Глав: {n}",
 "Аудиокнига", "Аудиокнига · {min} мин · озвучка ИИ", "Адаптация Biblyx", "По произведению",
 "Скачать бесплатный EPUB", "EPUB, {mb} МБ · без регистрации", "Читайте с переводом по нажатию",
 "На Android: скачайте EPUB, откройте его и выберите Biblyx.", "На iPhone: скачайте EPUB, затем в Biblyx нажмите + и выберите файл.",
 "На компьютере: установите Biblyx на телефон и откройте EPUB там.", "Отсканируйте, чтобы открыть эту страницу на телефоне, скачать там EPUB и открыть его в Biblyx.",
 "QR-код: эта страница", "Другие устройства", "Читать начало", "Содержание", "Все главы ({n})", "Слушать аудиокнигу",
 "Озвучка ИИ. Вы слышите текст этого издания.", "Ещё книги на {Language}", "Об этой книге", "Предупреждение о содержании",
 "Нажмите на подчёркнутое слово, чтобы попробовать.", "Значения на",
 "В приложении Biblyx это работает с каждым словом ваших собственных книг, на вашем языке.",
 "Бесплатные аудиокниги для изучающих языки",
 "Простые книги с полной аудиокнигой на {k} языках. Слушайте каждую главу на странице книги, скачайте тот же текст бесплатно в EPUB и следите за чтением: в Biblyx можно нажать на любое слово и увидеть его значение.",
 "Аудиокниги на {Language}", "{min} мин", "Слушать", "Скорость", "Слушать", "Все главы с текстом", "Вернуться к чтению",
 "Читайте дальше: вся книга в бесплатном EPUB",
 "Откройте его в Biblyx и нажмите на любое слово, чтобы увидеть его значение в этом предложении на вашем языке. Сохраняйте новые слова и повторяйте их позже."]
T["pl"] = [
 "Darmowe książki", "Audiobooki", "Darmowe książki dla uczących się języków",
 "Darmowe książki EPUB dla uczących się, według języka i poziomu. Część z nich ({a}) ma pełny audiobook do wysłuchania tutaj. Otwórz dowolną książkę w Biblyx, dotknij słowa lub zdania i zobacz tłumaczenie w kontekście.",
 "Uczę się:", "Książki po {Language} dla uczących się: darmowy EPUB i audio", "Książki po {Language} dla uczących się: darmowy EPUB",
 "Opowiadania po {Language} ze znaczeniami po angielsku", "Darmowe książki po {Language} dla uczących się ({n}): od łatwych adaptacji po oryginalną klasykę.",
 "Opowiadania po {Language} ({n}): całe i za darmo do czytania tutaj, każde ze znaczeniami słów po angielsku i nagraniem lektora AI.",
 "Poziom {lv}", "Audiobooki", "Te książki mają pełny audiobook. Słuchaj tutaj rozdział po rozdziale albo czytaj równolegle w EPUB.",
 "Opowiadania po {Language}", "Opowiadania", "Krótkie teksty ze znaczeniami słów po angielsku, pytaniami i nagraniem, które możesz włączyć podczas czytania.",
 "Wszystkie opowiadania po {Language} →", "Audio", "Książki: {n}", "Audiobooki: {n}", "Opowiadania: {n}", "Poziom", "Słowa: {n}", "Znaki: {n}", "Rozdziały: {n}",
 "Audiobook", "Audiobook · {min} min · lektor AI", "Adaptacja Biblyx", "Na podstawie",
 "Pobierz darmowy EPUB", "EPUB, {mb} MB · bez rejestracji", "Czytaj z tłumaczeniem po dotknięciu",
 "Na Androidzie: pobierz EPUB, otwórz go i wybierz Biblyx.", "Na iPhonie: pobierz EPUB, a potem w Biblyx dotknij + i wybierz plik.",
 "Na komputerze: zainstaluj Biblyx na telefonie i otwórz tam EPUB.", "Zeskanuj, aby otworzyć tę stronę na telefonie, pobrać tam EPUB i otworzyć go w Biblyx.",
 "Kod QR: ta strona", "Inne urządzenia", "Przeczytaj początek", "Spis treści", "Wszystkie rozdziały ({n})", "Posłuchaj audiobooka",
 "Lektor AI. Słyszysz tekst tego wydania.", "Więcej książek po {Language}", "O tej książce", "Uwaga dotycząca treści",
 "Dotknij podkreślonego słowa, aby spróbować.", "Znaczenia po",
 "W aplikacji Biblyx działa to z każdym słowem Twoich własnych książek, w Twoim języku.",
 "Darmowe audiobooki dla uczących się języków",
 "Łatwe książki z pełnym audiobookiem w {k} językach. Słuchaj każdego rozdziału na stronie książki, pobierz ten sam tekst jako darmowy EPUB i czytaj równolegle: w Biblyx dotykasz słowa i widzisz jego znaczenie.",
 "Audiobooki po {Language}", "{min} min", "Słuchaj", "Tempo", "Słuchaj", "Wszystkie rozdziały z tekstem", "Wróć do czytania",
 "Czytaj dalej: cała książka jest w darmowym EPUB",
 "Otwórz go w Biblyx i dotknij dowolnego słowa, aby zobaczyć, co znaczy w tym zdaniu, w Twoim języku. Zapisuj nowe słowa i ćwicz je później."]
T["ja"] = [
 "無料の本", "オーディオブック", "語学学習者のための無料の本",
 "学習者向けの無料EPUB本を言語とレベル別に並べています。そのうち{a}冊はここで聞ける完全版オーディオブック付きです。Biblyxで本を開き、単語や文をタップすると、文脈に合った訳が表示されます。",
 "学習中の言語:", "学習者向けの{Language}の本：無料EPUBと音声", "学習者向けの{Language}の本：無料EPUB",
 "英語の意味付き{Language}の短編", "学習者向けの{Language}の無料の本{n}冊。やさしいリライトから原作の名作まで。",
 "{Language}の短編{n}話。ここで全文を無料で読め、どれも英語の単語の意味と朗読付きです。",
 "レベル{lv}", "オーディオブック", "これらの本には完全版オーディオブックがあります。ここで章ごとに聞くか、EPUBで読みながら聞けます。",
 "{Language}の短編", "短編", "英語の単語の意味と質問付きの短いテキスト。読みながら朗読を再生できます。",
 "{Language}の短編をすべて見る →", "音声", "{n}冊", "オーディオブック{n}冊", "{n}話", "レベル", "{n}語", "{n}文字", "{n}章",
 "オーディオブック", "オーディオブック · {min}分 · AI音声", "Biblyxによるリライト", "原作",
 "無料のEPUBをダウンロード", "EPUB、{mb} MB · 登録不要", "タップ翻訳で読む",
 "Androidの場合：EPUBをダウンロードして開き、Biblyxを選びます。", "iPhoneの場合：EPUBをダウンロードし、Biblyxで＋をタップしてファイルを選びます。",
 "パソコンの場合：スマホにBiblyxを入れて、EPUBをスマホで開きます。", "スキャンしてこのページをスマホで開き、EPUBをダウンロードしてBiblyxで開きます。",
 "QRコード：このページ", "ほかの端末", "冒頭を読む", "目次", "全{n}章", "オーディオブックを聞く",
 "AI音声。聞こえるのはこの版のテキストです。", "{Language}の本をもっと見る", "この本について", "内容に関する注意",
 "下線のある単語をタップして試してみましょう。", "意味の言語:",
 "Biblyxアプリでは、自分の本のどの単語でも、あなたの言語でこれができます。",
 "語学学習者のための無料オーディオブック",
 "完全版オーディオブック付きのやさしい本を{k}言語で。本のページで各章を聞き、同じテキストを無料EPUBでダウンロードして読みながら聞けます。Biblyxでは単語をタップすると意味が表示されます。",
 "{Language}のオーディオブック", "{min}分", "聞く", "速度", "聞く", "全章とテキスト", "読み上げ位置に戻る",
 "続きを読む：本の全文は無料EPUBに",
 "Biblyxで開き、単語をタップすると、その文での意味があなたの言語で表示されます。新しい単語を保存して、あとで復習しましょう。"]
T["ko"] = [
 "무료 도서", "오디오북", "언어 학습자를 위한 무료 도서",
 "학습자를 위한 무료 EPUB 도서를 언어와 레벨별로 모았습니다. 그중 {a}권에는 여기서 들을 수 있는 완전한 오디오북이 있습니다. Biblyx에서 책을 열고 단어나 문장을 탭하면 문맥에 맞는 번역이 나옵니다.",
 "배우는 언어:", "학습자를 위한 {Language} 책: 무료 EPUB과 오디오", "학습자를 위한 {Language} 책: 무료 EPUB",
 "영어 뜻이 있는 {Language} 단편", "학습자를 위한 무료 {Language} 책 {n}권. 쉬운 각색본부터 원작 고전까지.",
 "{Language} 단편 {n}편. 여기서 전문을 무료로 읽을 수 있고, 모두 영어 단어 뜻과 낭독이 있습니다.",
 "레벨 {lv}", "오디오북", "이 책들에는 완전한 오디오북이 있습니다. 여기서 장별로 듣거나 EPUB으로 따라 읽으세요.",
 "{Language} 단편", "단편", "영어 단어 뜻, 질문, 읽으면서 들을 수 있는 낭독이 있는 짧은 글입니다.",
 "{Language} 단편 전체 보기 →", "오디오", "{n}권", "오디오북 {n}권", "{n}편", "레벨", "{n}단어", "{n}자", "{n}장",
 "오디오북", "오디오북 · {min}분 · AI 낭독", "Biblyx 각색", "원작",
 "무료 EPUB 다운로드", "EPUB, {mb} MB · 가입 불필요", "탭 번역으로 읽기",
 "Android: EPUB을 다운로드해 열고 Biblyx를 선택하세요.", "iPhone: EPUB을 다운로드한 다음 Biblyx에서 +를 탭하고 파일을 선택하세요.",
 "컴퓨터: 휴대폰에 Biblyx를 설치하고 거기서 EPUB을 여세요.", "스캔해서 이 페이지를 휴대폰에서 열고, EPUB을 다운로드해 Biblyx에서 여세요.",
 "QR 코드: 이 페이지", "다른 기기", "처음 부분 읽기", "목차", "전체 {n}장", "오디오북 듣기",
 "AI 낭독. 들리는 내용은 이 판의 텍스트입니다.", "{Language} 책 더 보기", "이 책에 대해", "내용 안내",
 "밑줄 친 단어를 탭해 보세요.", "뜻 언어:",
 "Biblyx 앱에서는 내 책의 모든 단어에서, 내 언어로 이렇게 됩니다.",
 "언어 학습자를 위한 무료 오디오북",
 "완전한 오디오북이 있는 쉬운 책을 {k}개 언어로 제공합니다. 책 페이지에서 각 장을 듣고, 같은 텍스트를 무료 EPUB으로 받아 따라 읽으세요. Biblyx에서는 단어를 탭하면 뜻이 나옵니다.",
 "{Language} 오디오북", "{min}분", "듣기", "속도", "듣기", "전체 장과 텍스트", "읽는 위치로 돌아가기",
 "계속 읽기: 책 전체는 무료 EPUB에 있습니다",
 "Biblyx에서 열고 단어를 탭하면 그 문장에서의 뜻을 내 언어로 볼 수 있습니다. 새 단어를 저장하고 나중에 복습하세요."]
T["ar"] = [
 "كتب مجانية", "كتب صوتية", "كتب مجانية لمتعلمي اللغات",
 "كتب EPUB مجانية للمتعلمين، مرتبة حسب اللغة والمستوى. لـ{a} منها كتاب صوتي كامل يمكنك الاستماع إليه هنا. افتح أي كتاب في Biblyx، والمس كلمة أو جملة لترى ترجمتها في سياقها.",
 "أتعلّم:", "كتب باللغة {Language} للمتعلمين: EPUB وصوت مجانًا", "كتب باللغة {Language} للمتعلمين: EPUB مجانًا",
 "قصص قصيرة باللغة {Language} مع معاني الكلمات بالإنجليزية", "كتب مجانية باللغة {Language} للمتعلمين ({n})، من إعادة صياغة سهلة إلى الكلاسيكيات الأصلية.",
 "قصص قصيرة باللغة {Language} ({n})، كاملة ومجانية للقراءة هنا، ولكل منها معاني الكلمات بالإنجليزية وقراءة صوتية.",
 "المستوى {lv}", "كتب صوتية", "لهذه الكتب كتاب صوتي كامل. استمع هنا فصلًا فصلًا أو تابع القراءة في ملف EPUB.",
 "قصص قصيرة باللغة {Language}", "قصص قصيرة", "نصوص قصيرة مع معاني الكلمات بالإنجليزية وأسئلة وقراءة صوتية يمكنك تشغيلها أثناء القراءة.",
 "كل القصص باللغة {Language} ←", "صوت", "الكتب: {n}", "الكتب الصوتية: {n}", "القصص: {n}", "المستوى", "الكلمات: {n}", "الأحرف: {n}", "الفصول: {n}",
 "كتاب صوتي", "كتاب صوتي · {min} د · صوت بالذكاء الاصطناعي", "إعادة صياغة Biblyx", "مأخوذ عن",
 "حمّل ملف EPUB المجاني", "EPUB، {mb} م.ب · بلا تسجيل", "اقرأه مع الترجمة باللمس",
 "على Android: حمّل ملف EPUB وافتحه واختر Biblyx.", "على iPhone: حمّل ملف EPUB، ثم في Biblyx المس + واختر الملف.",
 "على الكمبيوتر: ثبّت Biblyx على هاتفك وافتح ملف EPUB هناك.", "امسح الرمز لفتح هذه الصفحة على هاتفك وتحميل ملف EPUB هناك وفتحه في Biblyx.",
 "رمز QR: هذه الصفحة", "أجهزة أخرى", "اقرأ البداية", "المحتويات", "كل الفصول ({n})", "استمع إلى الكتاب الصوتي",
 "صوت بالذكاء الاصطناعي. النص الذي تسمعه هو نص هذه الطبعة.", "مزيد من الكتب باللغة {Language}", "عن هذا الكتاب", "ملاحظة عن المحتوى",
 "المس كلمة تحتها خط لتجرّب.", "المعاني باللغة",
 "في تطبيق Biblyx يعمل هذا مع كل كلمة في كتبك أنت، وبلغتك.",
 "كتب صوتية مجانية لمتعلمي اللغات",
 "كتب سهلة مع كتاب صوتي كامل بـ{k} لغة. استمع إلى كل فصل في صفحة الكتاب، وحمّل النص نفسه كملف EPUB مجاني وتابع القراءة: في Biblyx يمكنك لمس أي كلمة لترى معناها.",
 "كتب صوتية باللغة {Language}", "{min} د", "استمع", "السرعة", "استمع", "كل الفصول مع النص", "العودة إلى موضع القراءة",
 "تابع القراءة: الكتاب كاملًا في ملف EPUB المجاني",
 "افتحه في Biblyx والمس أي كلمة لترى معناها في تلك الجملة بلغتك. احفظ الكلمات الجديدة وتدرّب عليها لاحقًا."]

HOME = {"tr": "Ana sayfa", "az": "Ana səhifə", "de": "Startseite", "es": "Inicio", "fr": "Accueil", "it": "Home", "ru": "Главная",
        "pl": "Strona główna", "pt": "Início", "ja": "ホーム", "ko": "홈", "ar": "الرئيسية"}


def nav(lang):
    """The language's own menu (its home page's phone menu row): guides, stories, books, audiobooks, plus Home."""
    import re
    root = Path(__file__).resolve().parent.parent
    h = (root / lang / "index.html").read_text(encoding="utf-8")
    row = re.search(r'<div class="mtabs">(.*?)</div>', h).group(1)
    items = [[a, b] for a, b in re.findall(r'<a href="([^"]+)"[^>]*>([^<]+)</a>', row)]
    assert len(items) in (3, 4), (lang, items)
    return {"home": [f"/{lang}/", HOME[lang]], "items": items}


# ---- C (owner 2026-12-04): localized hub, shelves and audiobooks pages with their own URLs and titles.
# Titles follow the keyword map's real phrases with the "free" intent (docs/seo/keyword-page-map-2026-12-03,
# inputs/keywords_182_pairs_ideas_by_pair.csv.gz), e.g. tr "ingilizce okuma kitapları" (5K) / "ingilizce kitap oku
# ücretsiz", es "libros gratis en ingles para principiantes" (500), pt "livros em inglês para iniciantes grátis" (500),
# ja "英語 多読 無料" (500), ru "английские книги читать бесплатно", ko "영어 원서 읽기" + 무료, pl "audiobooki do nauki
# angielskiego" (500). The existing guides keep the "books for beginners" head terms (no two pages for one query).
SLUGS = {
 "tr": ("ucretsiz-kitaplar", "sesli-kitaplar", "ingilizce fransizca ispanyolca almanca italyanca portekizce rusca lehce japonca korece cince arapca turkce azerbaycanca"),
 "az": ("pulsuz-kitablar", "sesli-kitablar", "ingilis-dili fransiz-dili ispan-dili alman-dili italyan-dili portuqal-dili rus-dili polyak-dili yapon-dili koreya-dili cin-dili ereb-dili turk-dili azerbaycan-dili"),
 "de": ("kostenlose-buecher", "hoerbuecher", "englisch franzoesisch spanisch deutsch italienisch portugiesisch russisch polnisch japanisch koreanisch chinesisch arabisch tuerkisch aserbaidschanisch"),
 "es": ("libros-gratis", "audiolibros", "ingles frances espanol aleman italiano portugues ruso polaco japones coreano chino arabe turco azerbaiyano"),
 "fr": ("livres-gratuits", "livres-audio", "anglais francais espagnol allemand italien portugais russe polonais japonais coreen chinois arabe turc azerbaidjanais"),
 "it": ("libri-gratis", "audiolibri", "inglese francese spagnolo tedesco italiano portoghese russo polacco giapponese coreano cinese arabo turco azero"),
 "pt": ("livros-gratis", "audiolivros", "ingles frances espanhol alemao italiano portugues russo polones japones coreano chines arabe turco azerbaijano"),
 "ru": ("besplatnye-knigi", "audioknigi", "angliyskiy frantsuzskiy ispanskiy nemetskiy italyanskiy portugalskiy russkiy polskiy yaponskiy koreyskiy kitayskiy arabskiy turetskiy azerbaydzhanskiy"),
 "pl": ("darmowe-ksiazki", "audiobooki", "angielski francuski hiszpanski niemiecki wloski portugalski rosyjski polski japonski koreanski chinski arabski turecki azerski"),
 "ja": ("muryo-no-hon", "audiobook", "eigo furansugo supeingo doitsugo itariago porutogarugo roshiago porandogo nihongo kankokugo chugokugo arabiago torukogo azerubaijango"),
 "ko": ("muryo-wonseo", "odiobuk", "yeongeo peurangseueo seupeineueo dogileo italliaeo poreutugaleo reosiaeo pollandeueo ilboneo hangugeo junggugeo arabeo twireukiyeeo ajereubaijaneo"),
 "ar": ("kutub-majjaniyya", "kutub-sawtiyya", "injliziyya faransiyya isbaniyya almaniyya italiyya burtughaliyya rusiyya bulandiyya yabaniyya kuriyya siniyya arabiyya turkiyya adharbayjaniyya"),
}
# Language name forms for titles: "n" (as in the names table above) or "t" (inside a sentence) via {Language} / {LanguageN}.
# Titles and descriptions of the localized collection pages (owner 2026-12-04, re-evaluated against the approved
# keyword map docs/seo/keyword-page-map-2026-12-03 in the dil-okuma-app repo). Rules:
# - the hub and the Audiobooks page speak to learners ("for learning languages"), never to readers looking for free books
#   or audiobooks in general, and never use a phrase an existing guide owns (e.g. ja 多読, ko 영어 원서 읽기, tr "okuma kitapları");
# - a shelf is indexed only when INDEX_SHELVES lists it (a map cluster no live page owns, product fit "orta" or better,
#   content that keeps the promise); every other shelf is a page for visitors (noindex,follow, no sitemap, no hreflang),
#   so it can use the plain templates below without competing with the guides;
# - no "for beginners" where a shelf runs to B2–C1; narration is called AI narration, not a natural voice.
SEO = {
 "tr": {"hub_title": "Dil öğrenenler için ücretsiz kitaplar: 12 dilde, A1–C1",
        "hub_description": "Dil öğrenenler için {n} ücretsiz kitap: {k} dilde, A1'den C1'e kolay uyarlamalar ve klasikler, {a} tanesi sesli. EPUB'u indir, Biblyx'te çeviriyle oku.",
        "shelf_title": "Öğrenenler için {LanguageN} kitaplar: ücretsiz EPUB ve ses", "shelf_title_noaudio": "Öğrenenler için {LanguageN} kitaplar: ücretsiz EPUB",
        "shelf_title_stories": "{LanguageN} kısa hikâyeler: ücretsiz, sesli",
        "shelf_description": "Dil öğrenenler için {n} ücretsiz {Language} kitap ({levels}){audio}. EPUB'u kayıt olmadan indir, Biblyx'te dokunarak çevirisiyle oku.",
        "shelf_audio_part": ", {a} tanesinin sesli kitabı var", "shelf_description_more": "İlk bölümü burada oku.",
        "shelf_description_stories": "{n} ücretsiz {Language} kısa hikâye ({levels}): tamamı burada, İngilizce kelime anlamları, sorular ve yapay zekâ sesiyle seslendirme.",
        "ab_title": "Dil öğrenmek için ücretsiz sesli kitaplar: {k} dilde A1–A2",
        "ab_description": "Dil öğrenenler için {k} dilde {n} ücretsiz sesli kitap (A1–A2): her bölümü burada dinle, aynı metni ücretsiz EPUB olarak indir ve takip ederek oku."},
 "az": {"hub_title": "Dil öyrənənlər üçün pulsuz kitablar: 12 dildə, A1–C1",
        "hub_description": "Dil öyrənənlər üçün {n} pulsuz kitab: {k} dildə, A1-dən C1-ə asan uyğunlaşdırmalar və klassiklər, {a} kitab səsli. EPUB-u yüklə, Biblyx-də tərcümə ilə oxu.",
        "shelf_title": "{LanguageC} pulsuz kitablar: EPUB və səsli kitab", "shelf_title_noaudio": "{LanguageC} pulsuz kitablar: EPUB yüklə",
        "shelf_title_stories": "{LanguageC} qısa hekayələr: pulsuz, səsli",
        "shelf_description": "Öyrənənlər üçün {Language} {n} pulsuz kitab ({levels}){audio}. EPUB-u qeydiyyatsız yüklə və Biblyx-də sözə toxunaraq tərcüməsi ilə oxu.",
        "shelf_audio_part": ", {a} kitab tam səsli", "shelf_description_more": "Birinci fəsli burada oxu.",
        "shelf_description_stories": "{LanguageC} {n} pulsuz qısa hekayə ({levels}): hamısı burada tam mətnlə, ingiliscə söz mənaları, suallar və süni intellekt səsi ilə səsləndirmə.",
        "ab_title": "Dil öyrənmək üçün pulsuz səsli kitablar: {k} dildə A1–A2",
        "ab_description": "Dil öyrənənlər üçün {k} dildə {n} pulsuz səsli kitab (A1–A2): hər fəsli burada dinlə, eyni mətni pulsuz EPUB kimi yüklə və izləyərək oxu."},
 "de": {"hub_title": "Kostenlose Bücher zum Sprachenlernen: EPUB und Hörbücher",
        "hub_description": "{n} kostenlose Bücher für Lernende in {k} Sprachen, A1 bis C1: leichte Nacherzählungen und Klassiker, {a} mit Hörbuch. EPUB laden und in Biblyx mit Übersetzung lesen.",
        "shelf_title": "Bücher auf {Language} für Lernende: EPUB und Hörbuch", "shelf_title_noaudio": "Bücher auf {Language} für Lernende: kostenloses EPUB",
        "shelf_title_stories": "Kurzgeschichten auf {Language} kostenlos, mit Audio",
        "shelf_description": "{n} kostenlose Bücher auf {Language} für Lernende ({levels}){audio}. EPUB ohne Anmeldung laden und in Biblyx mit Übersetzung lesen.",
        "shelf_audio_part": ", {a} davon mit Hörbuch", "shelf_description_more": "Das erste Kapitel hier lesen.",
        "shelf_description_stories": "{n} kostenlose Kurzgeschichten auf {Language} ({levels}), vollständig, mit englischen Wortbedeutungen, Fragen und einer KI-Sprecherstimme.",
        "ab_title": "Kostenlose Hörbücher zum Sprachenlernen (A1–A2)",
        "ab_description": "{n} kostenlose Hörbücher in {k} Sprachen für Lernende auf A1–A2: Kapitel für Kapitel hier anhören, denselben Text als kostenloses EPUB laden, ohne Anmeldung."},
 "es": {"hub_title": "Libros gratis para aprender idiomas: EPUB y audiolibros",
        "hub_description": "{n} libros gratis para estudiantes de {k} idiomas, de A1 a C1: versiones fáciles y clásicos, {a} con audiolibro. Descarga el EPUB y léelo en Biblyx con traducción.",
        "shelf_title": "Libros gratis en {Language}: EPUB y audiolibros", "shelf_title_noaudio": "Libros gratis en {Language} para estudiantes (EPUB)",
        "shelf_title_stories": "Cuentos en {Language} gratis, con audio",
        "shelf_description": "{n} libros gratis en {Language} para estudiantes ({levels}){audio}. Descarga el EPUB sin registro y léelo en Biblyx con traducción.",
        "shelf_audio_part": ", {a} con audiolibro completo", "shelf_description_more": "Lee aquí el primer capítulo.",
        "shelf_description_stories": "{n} cuentos gratis en {Language} ({levels}), completos, con significados de palabras en inglés, preguntas y narración con voz de IA.",
        "ab_title": "Audiolibros gratis para aprender idiomas (A1–A2)",
        "ab_description": "{n} audiolibros gratis en {k} idiomas de nivel A1–A2: escucha cada capítulo aquí y descarga el mismo texto como EPUB gratis para leer mientras escuchas."},
 "fr": {"hub_title": "Livres gratuits pour apprendre les langues : EPUB et audio",
        "hub_description": "{n} livres gratuits pour apprendre {k} langues, du niveau A1 au C1 : versions faciles et classiques, {a} avec livre audio. Téléchargez l'EPUB et lisez-le dans Biblyx.",
        "shelf_title": "Livres gratuits en {Language} : EPUB et livres audio", "shelf_title_noaudio": "Livres gratuits en {Language} pour apprenants (EPUB)",
        "shelf_title_stories": "Histoires courtes en {Language} gratuites, avec audio",
        "shelf_description": "{n} livres gratuits en {Language} pour apprenants ({levels}){audio}. Téléchargez l'EPUB sans inscription et lisez-le dans Biblyx.",
        "shelf_audio_part": ", dont {a} avec livre audio complet", "shelf_description_more": "Lisez le premier chapitre ici.",
        "shelf_description_stories": "{n} histoires courtes gratuites en {Language} ({levels}), complètes, avec le sens des mots en anglais, des questions et une narration par voix IA.",
        "ab_title": "Livres audio gratuits pour apprendre les langues (A1–A2)",
        "ab_description": "{n} livres audio gratuits en {k} langues pour le niveau A1–A2 : écoutez chaque chapitre ici et téléchargez le même texte en EPUB gratuit."},
 "it": {"hub_title": "Libri gratis per imparare le lingue: EPUB e audiolibri",
        "hub_description": "{n} libri gratis per chi studia {k} lingue, dal livello A1 al C1: versioni facili e classici, {a} con audiolibro. Scarica l'EPUB e leggilo in Biblyx con la traduzione.",
        "shelf_title": "Libri gratis in {Language}: EPUB e audiolibri", "shelf_title_noaudio": "Libri gratis in {Language} per chi impara (EPUB)",
        "shelf_title_stories": "Racconti in {Language} gratis, con audio",
        "shelf_description": "{n} libri gratis in {Language} per chi impara ({levels}){audio}. Scarica l'EPUB senza registrazione e leggilo in Biblyx con la traduzione.",
        "shelf_audio_part": ", {a} con audiolibro completo", "shelf_description_more": "Leggi qui il primo capitolo.",
        "shelf_description_stories": "{n} racconti gratis in {Language} ({levels}), completi, con i significati delle parole in inglese, domande e una narrazione con voce IA.",
        "ab_title": "Audiolibri gratis per imparare le lingue (A1–A2)",
        "ab_description": "{n} audiolibri gratis in {k} lingue per il livello A1–A2: ascolta ogni capitolo qui e scarica lo stesso testo come EPUB gratis per leggere mentre ascolti."},
 "pt": {"hub_title": "Livros grátis para aprender idiomas: EPUB e audiolivros",
        "hub_description": "{n} livros grátis para quem aprende {k} idiomas, do A1 ao C1: versões fáceis e clássicos, {a} com audiolivro. Baixe o EPUB e leia no Biblyx com tradução ao tocar.",
        "shelf_title": "Livros grátis em {Language}: EPUB e áudio", "shelf_title_noaudio": "Livros grátis em {Language} para estudantes (EPUB)",
        "shelf_title_stories": "Contos em {Language} grátis, com áudio",
        "shelf_description": "{n} livros grátis em {Language} para estudantes ({levels}){audio}. Baixe o EPUB sem cadastro e leia no Biblyx tocando nas palavras para ver a tradução.",
        "shelf_audio_part": ", {a} com audiolivro completo", "shelf_description_more": "Leia aqui o primeiro capítulo.",
        "shelf_description_stories": "{n} contos grátis em {Language} ({levels}), completos, com significados das palavras em inglês, perguntas e narração com voz de IA.",
        "ab_title": "Audiolivros grátis para aprender idiomas (A1–A2)",
        "ab_description": "{n} audiolivros grátis em {k} idiomas para o nível A1–A2: ouça cada capítulo aqui e baixe o mesmo texto como EPUB grátis para acompanhar a leitura."},
 "ru": {"hub_title": "Книги для изучения языков бесплатно: EPUB и аудиокниги",
        "hub_description": "Бесплатные книги для изучающих языки: {n} книг на {k} языках, от A1 до C1, адаптации и классика, из них {a} с аудиокнигой. Скачайте EPUB и читайте в Biblyx.",
        "shelf_title": "Книги на {Language} для изучающих язык: EPUB и аудио", "shelf_title_noaudio": "Книги на {Language} для изучающих язык (EPUB)",
        "shelf_title_stories": "Рассказы на {Language} бесплатно, с аудио",
        "shelf_description": "Бесплатные книги на {Language} для изучающих язык ({levels}), всего {n}{audio}. Скачайте EPUB без регистрации и читайте в Biblyx с переводом.",
        "shelf_audio_part": ", из них с аудиокнигой: {a}", "shelf_description_more": "Первую главу можно прочитать здесь.",
        "shelf_description_stories": "Бесплатные рассказы на {Language} ({levels}), всего {n}: полный текст, значения слов на английском, вопросы и озвучка ИИ.",
        "ab_title": "Аудиокниги для изучения языков бесплатно (A1–A2)",
        "ab_description": "{n} бесплатных аудиокниг на {k} языках для уровня A1–A2. Слушайте каждую главу здесь и скачайте тот же текст в бесплатном EPUB."},
 "pl": {"hub_title": "Darmowe książki do nauki języków: EPUB i audiobooki",
        "hub_description": "{n} darmowych książek dla uczących się w {k} językach, od A1 do C1: łatwe adaptacje i klasyka, w tym {a} z audiobookiem. Pobierz EPUB i czytaj w Biblyx.",
        "shelf_title": "Książki po {Language} dla uczących się: EPUB i audio", "shelf_title_noaudio": "Książki po {Language} dla uczących się (EPUB)",
        "shelf_title_stories": "Opowiadania po {Language} za darmo, z audio",
        "shelf_description": "Darmowe książki po {Language} dla uczących się ({levels}), razem: {n}{audio}. Pobierz EPUB bez rejestracji i czytaj w Biblyx z tłumaczeniem.",
        "shelf_audio_part": ", w tym z pełnym audiobookiem: {a}", "shelf_description_more": "Pierwszy rozdział przeczytasz tutaj.",
        "shelf_description_stories": "Darmowe opowiadania po {Language} ({levels}), razem: {n}. Pełne teksty, znaczenia słów po angielsku, pytania i lektor AI. Czytaj tutaj, bez rejestracji.",
        "ab_title": "Darmowe audiobooki do nauki języków (A1–A2)",
        "ab_description": "{n} darmowych audiobooków do nauki języków na poziomie A1–A2 w {k} językach. Słuchaj każdego rozdziału tutaj i pobierz ten sam tekst jako darmowy EPUB."},
 "ja": {"hub_title": "語学学習者向けの無料の本：12言語のEPUBとオーディオブック",
        "hub_description": "語学学習者向けの無料の本{n}冊。{k}言語、A1〜C1のやさしいリライトと名作、{a}冊はオーディオブック付き。EPUBをダウンロードしてBiblyxでタップ翻訳しながら読めます。",
        "shelf_title": "学習者向けの{LanguageN}の本：無料EPUBと音声", "shelf_title_noaudio": "学習者向けの{LanguageN}の本：無料EPUB",
        "shelf_title_stories": "{LanguageN}の短編 無料：音声付き",
        "shelf_description": "学習者向けの{LanguageN}の無料の本{n}冊（{levels}）{audio}。登録不要でEPUBをダウンロードし、Biblyxで単語をタップして訳を見ながら読めます。",
        "shelf_audio_part": "、うち{a}冊はオーディオブック付き", "shelf_description_more": "第1章はこのページで読めます。",
        "shelf_description_stories": "{LanguageN}の無料短編{n}話（{levels}）。全文をこのページで読めます。各話に英語の単語の意味、内容を確かめる質問、AI音声の朗読が付いていて、登録は不要です。",
        "ab_title": "語学学習のための無料オーディオブック：{k}言語・A1〜A2",
        "ab_description": "A1〜A2の学習者向け、{k}言語の無料オーディオブック{n}冊。各章をここで聞き、同じテキストを無料EPUBでダウンロードして読みながら聞けます。"},
 "ko": {"hub_title": "언어 학습자를 위한 무료 책: 12개 언어 EPUB과 오디오북",
        "hub_description": "언어 학습자를 위한 무료 책 {n}권. {k}개 언어, A1~C1 쉬운 각색본과 고전, {a}권은 오디오북 포함. EPUB을 받아 Biblyx에서 단어를 탭해 번역을 보며 읽으세요.",
        "shelf_title": "학습자를 위한 {LanguageN} 책: 무료 EPUB과 오디오북", "shelf_title_noaudio": "학습자를 위한 {LanguageN} 책: 무료 EPUB",
        "shelf_title_stories": "무료 {LanguageN} 단편: 오디오 포함",
        "shelf_description": "학습자를 위한 무료 {LanguageN} 책 {n}권({levels}){audio}. 가입 없이 EPUB을 받아 Biblyx에서 단어를 탭해 번역을 보며 읽으세요.",
        "shelf_audio_part": ", 그중 {a}권은 오디오북 포함", "shelf_description_more": "1장은 여기서 읽을 수 있습니다.",
        "shelf_description_stories": "무료 {LanguageN} 단편 {n}편({levels}). 전문을 여기서 읽을 수 있고, 각 이야기마다 영어 단어 뜻, 내용 확인 질문, AI 음성 낭독이 있습니다. 가입은 필요 없습니다.",
        "ab_title": "언어 공부를 위한 무료 오디오북: {k}개 언어 A1~A2",
        "ab_description": "A1~A2 학습자를 위한 {k}개 언어의 무료 오디오북 {n}권. 각 장을 여기서 듣고, 같은 텍스트를 가입 없이 무료 EPUB으로 받아 따라 읽으세요."},
 "ar": {"hub_title": "كتب مجانية لتعلم اللغات: EPUB وكتب صوتية",
        "hub_description": "كتب مجانية لمتعلمي اللغات ({n}) بـ{k} لغة، من A1 إلى C1: إعادة صياغة سهلة وكلاسيكيات، ولـ{a} منها كتاب صوتي. حمّل EPUB واقرأ في Biblyx مع الترجمة.",
        "shelf_title": "كتب باللغة {Language} مجانًا: EPUB وكتب صوتية", "shelf_title_noaudio": "كتب باللغة {Language} مجانًا (EPUB)",
        "shelf_title_stories": "قصص قصيرة باللغة {Language} مجانًا مع الصوت",
        "shelf_description": "كتب مجانية باللغة {Language} للمتعلمين ({levels})، عددها {n}{audio}. حمّل ملف EPUB بلا تسجيل واقرأه في Biblyx مع الترجمة باللمس.",
        "shelf_audio_part": "، منها {a} بكتاب صوتي كامل", "shelf_audio_part_1": "، منها كتاب واحد بنسخة صوتية كاملة", "shelf_description_more": "اقرأ الفصل الأول هنا.",
        "shelf_description_stories": "قصص قصيرة مجانية باللغة {Language} ({levels})، عددها {n}، كاملة، مع معاني الكلمات بالإنجليزية وأسئلة للفهم وقراءة صوتية بالذكاء الاصطناعي لكل قصة.",
        "ab_title": "كتب صوتية مجانية لتعلم اللغات (A1–A2)",
        "ab_description": "كتب صوتية مجانية للمبتدئين بمستوى A1–A2 بـ{k} لغة، عددها {n}. استمع إلى كل فصل هنا وحمّل النص نفسه كملف EPUB مجاني لتتابع القراءة."},
}

# The localized shelves that are indexed, with the map cluster each one answers (owner 2026-12-04). A pair is here only
# if the cluster is not owned by a live page (guide, level page, audiobook hub, story library), its product fit is
# "orta" or better, and the shelf's books/stories keep the title's promise. Textbook queries (fit "aşağı": "libros para
# aprender coreano", "كتاب تعلم الاسبانية"...), textbook brands ("edito", "هيا نتعلم") and HSK/JLPT claims are not used.
# Placeholders: {n} books, {s} stories, {levels}, {audio} (shelf_audio_part).
INDEX_SHELVES = {
 "tr": {
  "Spanish": {"map": "C247 ispanyolca a1 kitap (500)",
   "title": "İspanyolca okuma kitapları A1'den C1'e: ücretsiz, sesli",
   "h1": "İspanyolca okuma kitapları: A1'den C1'e",
   "description": "İspanyolca öğrenenler için {n} ücretsiz okuma kitabı ({levels}){audio}. A1'den başla, EPUB'u indir, Biblyx'te dokunarak çevirisini gör."},
  "French": {"map": "C249 fransızca a1 kitap / başlangıç seviyesi fransızca (500; the head 'edito' is a textbook and is not used)",
   "title": "Fransızca okuma kitapları A1'den C1'e: ücretsiz, sesli",
   "h1": "Fransızca okuma kitapları: A1'den C1'e",
   "description": "Fransızca öğrenenler için {n} ücretsiz okuma kitabı ({levels}){audio}. A1'den başla, EPUB'u indir, Biblyx'te dokunarak çevirisini gör."},
  "Korean": {"map": "C251 korece okuma metinleri (500)",
   "title": "Korece okuma metinleri: kolay kitaplar ve masallar, sesli",
   "h1": "Korece okuma metinleri: kolay kitaplar ve masallar",
   "description": "Korece öğrenenler için {n} kolay kitap ({levels}){audio}; ayrıca {s} Kore masalı var. Burada oku ve dinle, Biblyx'te dokunarak çevirisini gör."},
  "Arabic": {"map": "C243 arapça okuma / arapça kolay okuma metinleri (500)",
   "title": "Arapça kolay okuma metinleri: kitaplar ve hikâyeler, sesli",
   "h1": "Arapça kolay okuma metinleri: kitaplar ve hikâyeler",
   "description": "Arapça öğrenenler için {n} kitap ({levels}){audio}; ayrıca {s} kısa hikâye var. Burada oku ve dinle, Biblyx'te dokunarak çevirisini gör."},
 },
 "de": {
  "Korean": {"map": "C146 koreanisch lesen üben (500; 'lesen lernen' 5K means learning the alphabet and is not promised)",
   "title": "Koreanisch lesen üben: leichte Bücher und Märchen mit Audio",
   "h1": "Koreanisch lesen üben: leichte Bücher und Märchen",
   "description": "{n} leichte koreanische Bücher ({levels}){audio} und {s} Märchen. Hier lesen und anhören, in Biblyx Wörter antippen und übersetzen."},
  "Russian": {"map": "C176 russisch lesen üben / russische Lektüre für Anfänger (500)",
   "title": "Russisch lesen üben: kostenlose Lektüre von A1 bis C1",
   "h1": "Russisch lesen üben: Lektüre für Lernende",
   "description": "{n} kostenlose russische Bücher ({levels}){audio}, alle im Originaltext. In Biblyx Wörter antippen und übersetzen."},
  "Arabic": {"map": "C168 arabisch lesen üben / arabisch Text Anfänger (500)",
   "title": "Arabisch lesen üben: leichte Bücher und Geschichten",
   "h1": "Arabisch lesen üben: leichte Bücher und Geschichten",
   "description": "{n} kostenlose arabische Bücher ({levels}){audio} und {s} kurze Geschichten. Hier lesen und anhören, in Biblyx Wörter antippen und übersetzen."},
 },
 "es": {
  "Korean": {"map": "C203 lectura en coreano nivel básico + C204 leer coreano / lectura en coreano para principiantes (500)",
   "title": "Lectura en coreano para principiantes: libros y cuentos",
   "h1": "Lectura en coreano para principiantes",
   "description": "{n} libros fáciles en coreano ({levels}){audio} y {s} cuentos populares. Léelos y escúchalos aquí, y toca las palabras en Biblyx para traducirlas."},
 },
 "fr": {
  "Arabic": {"map": "C208 lire l'arabe / lecture arabe débutant (500)",
   "title": "Lire l'arabe : livres et histoires avec audio",
   "h1": "Lire l'arabe : livres et histoires pour apprenants",
   "description": "{n} livres en arabe ({levels}){audio} et {s} histoires courtes. Lisez et écoutez ici, puis touchez les mots dans Biblyx pour les traduire."},
 },
 "pt": {
  "Japanese": {"map": "C159 textos em japonês para iniciantes (5K)",
   "title": "Textos em japonês para iniciantes e além, com áudio",
   "h1": "Textos em japonês do A1 ao B2: livros e contos",
   "description": "{n} livros em japonês ({levels}){audio} e {s} contos. Leia e ouça aqui e toque nas palavras no Biblyx para ver a tradução."},
  "Korean": {"map": "C238 textos em coreano para iniciantes (500)",
   "title": "Textos em coreano para iniciantes: livros e contos com áudio",
   "h1": "Textos em coreano para iniciantes",
   "description": "{n} livros fáceis em coreano ({levels}){audio} e {s} contos populares. Leia e ouça aqui e toque nas palavras no Biblyx para ver a tradução."},
 },
 "ru": {
  "Chinese": {"map": "C242 тексты на китайском (500; the 'HSK 1' part is not promised: our levels are CEFR)",
   "title": "Тексты на китайском для начинающих: книги и сказки с аудио",
   "h1": "Тексты на китайском для начинающих",
   "description": "Книги на китайском ({levels}), всего {n}{audio}. Есть и сказки. Читайте и слушайте здесь, а в Biblyx нажмите на слово, чтобы увидеть перевод."},
 },
 "ar": {
  "German": {"map": "C269 كتاب تعلم اللغة الألمانية a1 (500)",
   "title": "كتب لتعلم اللغة الألمانية من مستوى A1: قراءة مجانية",
   "h1": "كتب لتعلم الألمانية بالقراءة من مستوى A1",
   "description": "كتب مجانية باللغة الألمانية للمتعلمين ({levels})، عددها {n}{audio}. ابدأ من مستوى A1، وحمّل ملف EPUB بلا تسجيل واقرأه في Biblyx مع الترجمة باللمس."},
  "Italian": {"map": "C274 نص باللغة الايطالية (500)",
   "title": "نصوص باللغة الإيطالية للمتعلمين: كتب مجانية مع صوت",
   "h1": "نصوص باللغة الإيطالية للمتعلمين",
   "description": "كتب مجانية باللغة الإيطالية للمتعلمين ({levels})، عددها {n}{audio}. اقرأ واستمع هنا، وحمّل ملف EPUB بلا تسجيل واقرأه في Biblyx مع الترجمة باللمس."},
  "Japanese": {"map": "C275 كتب يابانية (500)",
   "title": "كتب يابانية للمتعلمين: قراءة مجانية مع صوت",
   "h1": "كتب يابانية للمتعلمين",
   "description": "كتب يابانية مجانية للمتعلمين ({levels})، عددها {n}{audio}، و{s} قصص مع معاني الكلمات. اقرأ واستمع هنا، والمس الكلمات في Biblyx للترجمة."},
  "Korean": {"map": "C276 نص باللغة الكورية (500)",
   "title": "نصوص باللغة الكورية للمبتدئين: كتب وقصص مع صوت",
   "h1": "نصوص باللغة الكورية للمبتدئين",
   "description": "كتب سهلة باللغة الكورية ({levels})، عددها {n}{audio}، و{s} قصص شعبية مع معاني الكلمات بالإنجليزية. اقرأ واستمع هنا، والمس الكلمات في Biblyx للترجمة."},
  "Chinese": {"map": "C278 كتاب اللغة الصينية للمبتدئين (the head 'هيا نتعلم' is a textbook and is not used)",
   "title": "كتب باللغة الصينية للمبتدئين: قراءة مجانية مع صوت",
   "h1": "كتب باللغة الصينية للمبتدئين",
   "description": "كتب سهلة باللغة الصينية ({levels})، عددها {n}{audio}، و{s} حكايات مع معاني الكلمات بالإنجليزية. اقرأ واستمع هنا، والمس الكلمات في Biblyx للترجمة."},
 },
 "ja": {
  "Korean": {"map": "C291 韓国語 本 初心者 (500)",
   "title": "韓国語の本 初心者向け：やさしい本と昔話、音声付き",
   "h1": "初心者向けの韓国語の本",
   "description": "初心者向けの韓国語の本{n}冊（{levels}）{audio}。英語の単語の意味が付いた昔話{s}話もあります。ここで読んで聞き、Biblyxで単語をタップして訳を確認できます。"},
 },
 "ko": {
  "Japanese": {"map": "C295 일본어 동화 / 일본어 동화 읽기 (500)",
   "title": "일본어 동화 읽기: 학습자용 책과 동화, 오디오 포함",
   "h1": "일본어 동화와 쉬운 책 읽기",
   "description": "일본어 동화와 단편 {s}편, 학습자용 일본어 책 {n}권({levels}){audio}. 여기서 읽고 들으며, Biblyx에서 단어를 탭해 번역을 확인하세요."},
  "Chinese": {"map": "C296 중국어 동화 (500)",
   "title": "중국어 동화 읽기: 쉬운 책과 동화, 오디오 포함",
   "h1": "중국어 동화와 쉬운 책 읽기",
   "description": "중국어 동화 {s}편과 학습자용 중국어 책 {n}권({levels}){audio}. 여기서 읽고 들으며, Biblyx에서 단어를 탭해 번역을 확인하세요."},
 },
}

# The shelf intro when a shelf has no easy retellings (ru, pl, ja): it must not promise "from easy retellings".
INTRO_ORIG = {
 "tr": "Öğrenenler için {n} ücretsiz {Language} kitap, hepsi özgün metniyle.",
 "az": "Öyrənənlər üçün {Language} {n} pulsuz kitab, hamısı orijinal mətnlə.",
 "de": "{n} kostenlose Bücher auf {Language} für Lernende, alle im Originaltext.",
 "es": "{n} libros gratis en {Language} para estudiantes, todos en su texto original.",
 "fr": "{n} livres gratuits en {Language} pour apprenants, tous dans leur texte original.",
 "it": "{n} libri gratis in {Language} per chi impara, tutti nel testo originale.",
 "pt": "{n} livros grátis em {Language} para estudantes, todos no texto original.",
 "ru": "Бесплатные книги на {Language} для изучающих язык, всего {n}, все в оригинальном тексте.",
 "pl": "Darmowe książki po {Language} dla uczących się ({n}), wszystkie w oryginalnym tekście.",
 "ja": "学習者向けの{Language}の無料の本{n}冊。すべて原文のままです。",
 "ko": "학습자를 위한 무료 {Language} 책 {n}권. 모두 원문 그대로입니다.",
 "ar": "كتب مجانية باللغة {Language} للمتعلمين ({n})، كلها بنصها الأصلي.",
}

# The shelf intro when a shelf stops at A2 (ko, zh): easy retellings and simple original stories (African Storybook),
# no "original classics".
INTRO_EASY = {
 "tr": "A1–A2 seviyesindeki öğrenciler için {n} ücretsiz {Language} kitap: kolay uyarlamalar ve basit özgün hikâyeler.",
 "az": "A1–A2 səviyyəsində öyrənənlər üçün {Language} {n} pulsuz kitab: asan uyğunlaşdırmalar və sadə orijinal hekayələr.",
 "de": "{n} kostenlose Bücher auf {Language} für Lernende auf A1–A2: leichte Nacherzählungen und einfache Originalgeschichten.",
 "es": "{n} libros gratis en {Language} para estudiantes de nivel A1–A2: versiones fáciles y cuentos originales sencillos.",
 "fr": "{n} livres gratuits en {Language} pour apprenants de niveau A1–A2 : versions faciles et histoires originales simples.",
 "it": "{n} libri gratis in {Language} per chi impara, livello A1–A2: versioni facili e semplici storie originali.",
 "pt": "{n} livros grátis em {Language} para estudantes de nível A1–A2: versões fáceis e histórias originais simples.",
 "ru": "Бесплатные книги на {Language} для уровня A1–A2, всего {n}: простые пересказы и несложные оригинальные истории.",
 "pl": "Darmowe książki po {Language} na poziomie A1–A2 ({n}): łatwe adaptacje i proste oryginalne opowiadania.",
 "ja": "A1〜A2の学習者向けの{Language}の無料の本{n}冊。やさしいリライトと、短いオリジナルの物語です。",
 "ko": "A1~A2 학습자를 위한 무료 {Language} 책 {n}권. 쉬운 각색본과 짧은 원작 이야기입니다.",
 "ar": "كتب مجانية باللغة {Language} لمستوى A1–A2 ({n}): إعادة صياغة سهلة وقصص أصلية بسيطة.",
}

# B10 library notice in the site languages (owner 2026-12-04: "B10 hüquqi qeydini 12 dilə tərcümə etməyə razılıq verirəm.
# Hüquqi mənası dəyişməsin"). Source: the approved English text (docs/seo/legal-drafts-website-library-2026-12-03.md §3);
# az is the approved Azerbaijani text with the quoted label as the az interface shows it. The quoted label in each language
# is that language's "retold" label, so it matches what the page shows. [heading, text]
LEGAL = {
 "tr": ["Bu kütüphanedeki kitaplar hakkında.", "Bu kitapları katı bir kurala göre seçtik: özgün metnin tüm yazarları ve çevirmenleri 1926'dan önce ölmüştür ve eser ilk kez 1930'dan önce yayımlanmıştır ya da kitap açık bir lisansla (Creative Commons CC BY veya CC0; atıf kitabın sayfasında yapılır) yayımlanmaktadır. “Biblyx uyarlaması” olarak işaretlenen kolay sürümler, bu tür eserlerin bizim kendi yeniden yazdığımız hâlleridir. Telif hakkı kuralları ülkeden ülkeye farklıdır ve değişebilir; bu bizim değerlendirmemizdir, hukuki bir güvence değildir. Bir kitabın yaşadığınız ülkede hâlâ koruma altında olduğunu ya da bir hata yaptığımızı düşünüyorsanız support@biblyx.com adresine yazın; biz kontrol ederken kitabı hemen kaldırırız."],
 "az": ["Bu kitabxanadakı kitablar haqqında.", "Bu kitabları ciddi bir qayda ilə seçmişik: orijinal mətnin bütün müəllif və tərcüməçiləri 1926-dan əvvəl vəfat edib və əsər ilk dəfə 1930-dan əvvəl nəşr olunub, ya da kitab açıq lisenziya ilə (Creative Commons CC BY və ya CC0, səhifəsində müəllifləri göstərilir) yayımlanıb. \"Biblyx tərəfindən uyğunlaşdırılıb\" işarəli asan versiyalar bu əsərlərin bizim öz yenidən yazdığımız variantlarıdır. Müəllif hüququ qaydaları ölkədən ölkəyə fərqlənir və dəyişə bilər; bu, bizim qiymətləndirməmizdir, hüquqi zəmanət deyil. Kitabın yaşadığınız ölkədə hələ qorunduğunu və ya səhv etdiyimizi düşünürsünüzsə, support@biblyx.com ünvanına yazın, yoxlayana qədər kitabı dərhal çıxaracağıq."],
 "de": ["Über die Bücher in dieser Bibliothek.", "Wir haben diese Bücher nach einer strengen Regel ausgewählt: Alle Autoren und Übersetzer des Originaltextes sind vor 1926 gestorben und das Werk wurde erstmals vor 1930 veröffentlicht, oder das Buch steht unter einer offenen Lizenz (Creative Commons CC BY oder CC0, mit Namensnennung auf seiner Seite). Die leichten Fassungen mit dem Hinweis „Bearbeitet von Biblyx“ sind unsere eigenen Nacherzählungen solcher Werke. Die Regeln des Urheberrechts unterscheiden sich von Land zu Land und können sich ändern; dies ist unsere Einschätzung, keine rechtliche Garantie. Wenn Sie glauben, dass ein Buch in Ihrem Land noch geschützt ist oder dass uns ein Fehler unterlaufen ist, schreiben Sie an support@biblyx.com. Wir nehmen das Buch dann sofort offline, während wir es prüfen."],
 "es": ["Sobre los libros de esta biblioteca.", "Elegimos estos libros con una regla estricta: todos los autores y traductores del texto original murieron antes de 1926 y la obra se publicó por primera vez antes de 1930, o bien el libro se publica con una licencia abierta (Creative Commons CC BY o CC0, con los créditos en su página). Las versiones fáciles marcadas como «Adaptado por Biblyx» son nuestras propias reescrituras de esas obras. Las normas de derechos de autor varían de un país a otro y pueden cambiar; esta es nuestra valoración, no una garantía jurídica. Si crees que un libro sigue protegido en el país donde vives o que nos hemos equivocado, escribe a support@biblyx.com y retiraremos el libro de inmediato mientras lo comprobamos."],
 "fr": ["À propos des livres de cette bibliothèque.", "Nous avons choisi ces livres selon une règle stricte : tous les auteurs et traducteurs du texte original sont morts avant 1926 et l'œuvre a été publiée pour la première fois avant 1930, ou bien le livre est publié sous une licence ouverte (Creative Commons CC BY ou CC0, avec les crédits sur sa page). Les versions faciles marquées « Adapté par Biblyx » sont nos propres réécritures de ces œuvres. Les règles du droit d'auteur varient d'un pays à l'autre et peuvent changer ; il s'agit de notre appréciation, et non d'une garantie juridique. Si vous pensez qu'un livre est encore protégé là où vous vivez, ou que nous avons commis une erreur, écrivez à support@biblyx.com : nous retirerons le livre immédiatement, le temps de vérifier."],
 "it": ["Sui libri di questa biblioteca.", "Abbiamo scelto questi libri con una regola rigorosa: tutti gli autori e i traduttori del testo originale sono morti prima del 1926 e l'opera è stata pubblicata per la prima volta prima del 1930, oppure il libro è pubblicato con una licenza aperta (Creative Commons CC BY o CC0, con i crediti nella sua pagina). Le versioni facili contrassegnate con «Adattato da Biblyx» sono nostre riscritture di queste opere. Le norme sul diritto d'autore variano da paese a paese e possono cambiare; questa è una nostra valutazione, non una garanzia legale. Se ritieni che un libro sia ancora protetto nel paese in cui vivi, o che abbiamo commesso un errore, scrivi a support@biblyx.com: ritireremo subito il libro mentre verifichiamo."],
 "pt": ["Sobre os livros desta biblioteca.", "Escolhemos estes livros com uma regra rigorosa: todos os autores e tradutores do texto original morreram antes de 1926 e a obra foi publicada pela primeira vez antes de 1930, ou o livro é publicado sob uma licença aberta (Creative Commons CC BY ou CC0, com os créditos na sua página). As versões fáceis marcadas como “Adaptado pelo Biblyx” são recontos feitos por nós dessas obras. As regras de direitos autorais variam de país para país e podem mudar; esta é a nossa avaliação, não uma garantia jurídica. Se você acredita que um livro ainda está protegido no país onde mora, ou que cometemos um erro, escreva para support@biblyx.com e retiraremos o livro imediatamente enquanto verificamos."],
 "ru": ["О книгах этой библиотеки.", "Мы отбирали эти книги по строгому правилу: все авторы и переводчики оригинального текста умерли до 1926 года, и произведение впервые опубликовано до 1930 года, либо книга распространяется по открытой лицензии (Creative Commons CC BY или CC0, с указанием авторов на её странице). Лёгкие версии с пометкой «Адаптация Biblyx» — это наши собственные пересказы таких произведений. Правила авторского права различаются в разных странах и могут меняться; это наша оценка, а не юридическая гарантия. Если вы считаете, что книга всё ещё охраняется в стране, где вы живёте, или что мы допустили ошибку, напишите на support@biblyx.com, и мы сразу уберём книгу на время проверки."],
 "pl": ["O książkach w tej bibliotece.", "Wybraliśmy te książki według ścisłej zasady: wszyscy autorzy i tłumacze tekstu oryginalnego zmarli przed 1926 rokiem, a utwór został po raz pierwszy opublikowany przed 1930 rokiem, albo książka jest udostępniona na otwartej licencji (Creative Commons CC BY lub CC0, z informacją o autorach na jej stronie). Łatwe wersje oznaczone „Adaptacja Biblyx” to nasze własne, opowiedziane na nowo wersje takich utworów. Zasady prawa autorskiego różnią się w poszczególnych krajach i mogą się zmieniać; to nasza ocena, a nie gwarancja prawna. Jeśli uważasz, że książka jest nadal chroniona w kraju, w którym mieszkasz, albo że popełniliśmy błąd, napisz na support@biblyx.com, a na czas sprawdzenia natychmiast usuniemy książkę."],
 "ja": ["このライブラリーの本について。", "これらの本は厳格な基準で選んでいます。原文の著者と翻訳者が全員1926年より前に亡くなっていて、作品が1930年より前に初めて出版されたもの、またはオープンライセンス（Creative Commons CC BY または CC0。クレジットは各本のページに記載）で公開されている本です。「Biblyxによるリライト」と表示されたやさしい版は、こうした作品を私たちが独自に書き直したものです。著作権のルールは国によって異なり、変わることもあります。これは私たちの判断であり、法的な保証ではありません。お住まいの国でまだ保護されている本がある、または私たちが誤っていると思われる場合は、support@biblyx.com までご連絡ください。確認が終わるまで、その本をすぐに公開停止します。"],
 "ko": ["이 도서관의 책에 대하여.", "이 책들은 엄격한 기준으로 골랐습니다. 원문의 모든 저자와 번역자가 1926년 이전에 사망했고 작품이 1930년 이전에 처음 출판된 경우, 또는 책이 오픈 라이선스(Creative Commons CC BY 또는 CC0, 저작자 표시는 각 책 페이지에 있음)로 공개된 경우입니다. 'Biblyx 각색'으로 표시된 쉬운 버전은 이러한 작품을 저희가 직접 다시 쓴 것입니다. 저작권 규정은 나라마다 다르고 바뀔 수 있습니다. 이는 저희의 판단이며 법적 보장이 아닙니다. 거주하는 나라에서 아직 저작권이 보호되는 책이라고 생각하시거나 저희가 실수했다고 생각하시면 support@biblyx.com으로 알려 주세요. 확인하는 동안 해당 책을 즉시 내리겠습니다."],
 "ar": ["عن الكتب في هذه المكتبة.", "اخترنا هذه الكتب وفق قاعدة صارمة: جميع مؤلفي النص الأصلي ومترجميه توفوا قبل عام 1926 ونُشر العمل لأول مرة قبل عام 1930، أو أن الكتاب منشور بترخيص مفتوح (Creative Commons CC BY أو CC0، مع ذكر الإسناد في صفحته). النسخ السهلة التي تحمل علامة «إعادة صياغة Biblyx» هي إعادة كتابة من إعدادنا لهذه الأعمال. تختلف قواعد حقوق النشر من بلد إلى آخر وقد تتغير؛ وهذا تقديرنا وليس ضمانًا قانونيًا. إذا كنت تعتقد أن كتابًا ما لا يزال محميًا في البلد الذي تعيش فيه، أو أننا أخطأنا، فاكتب إلى support@biblyx.com وسنزيل الكتاب فورًا ريثما نتحقق."],
}

# Singular counts ("1 audiobook"): languages whose plural template would read wrong with 1. The others reuse the plural.
COUNT1 = {
 "de": ("{n} Buch", "{n} Hörbuch", "{n} Geschichte"), "es": ("{n} libro", "{n} audiolibro", "{n} cuento"),
 "fr": ("{n} livre", "{n} livre audio", "{n} histoire"), "it": ("{n} libro", "{n} audiolibro", "{n} racconto"),
 "pt": ("{n} livro", "{n} audiolivro", "{n} conto"),
}

out = {}
for lang, vals in T.items():
    assert len(vals) == len(K), (lang, len(vals), len(K))
    hub, ab, sh = SLUGS[lang]
    ui = dict(zip(K, vals))
    for k, v in zip(("count_books_1", "count_audiobooks_1", "count_stories_1"), COUNT1.get(lang, ())):
        ui[k] = v
    ui["shelf_intro_orig"] = INTRO_ORIG[lang]
    ui["shelf_intro_easy"] = INTRO_EASY[lang]
    ui["legal_notice"] = LEGAL[lang]
    for k in ("count_books", "count_audiobooks", "count_stories"):
        ui.setdefault(k + "_1", ui[k])
    out[lang] = {"ui": ui, "names": names(lang), "nav": nav(lang), "seo": SEO[lang], "index_shelves": INDEX_SHELVES.get(lang, {}),
                 "slugs": {"hub": hub, "audiobooks": ab, "shelves": dict(zip(L, sh.split()))}}
p = Path(__file__).resolve().parent.parent / "library" / "ui" / "i18n.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("languages:", len(out), "keys:", len(K), "->", p)
