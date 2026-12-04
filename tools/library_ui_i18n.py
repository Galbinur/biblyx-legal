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
 "az": ("İngilis Fransız İspan Alman İtalyan Portuqal Rus Polyak Yapon Koreya Çin Ərəb Türk Azərbaycan", "suffix: dili|dilində"),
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
        own, inside = mode.split(": ")[1].split("|")
        t = [x + " " + inside for x in n]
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
 "İngilizce anlamlarıyla {Language} kısa hikâyeler", "Öğrenenler için {n} ücretsiz {Language} kitap: kolay uyarlamalardan özgün klasiklere.",
 "{Language} {n} kısa hikâye: tamamı burada ücretsiz, her birinde İngilizce kelime anlamları ve seslendirme var.",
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
 "İngilis dilində mənaları ilə {Language} qısa hekayələr", "Öyrənənlər üçün {Language} {n} pulsuz kitab: sadələşdirilmiş uyğunlaşdırmalardan orijinal klassiklərə qədər.",
 "{Language} {n} qısa hekayə: hamısı tam və burada pulsuz, hər birində ingiliscə söz mənaları və səsləndirmə var.",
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
 "{n} Kurzgeschichten auf {Language}, vollständig und hier kostenlos zu lesen, jeweils mit englischen Wortbedeutungen und Vertonung.",
 "Niveau {lv}", "Hörbücher", "Zu diesen Büchern gibt es ein vollständiges Hörbuch. Hör es hier Kapitel für Kapitel oder lies im EPUB mit.",
 "Kurzgeschichten auf {Language}", "Kurzgeschichten", "Kurze Texte mit englischen Wortbedeutungen, Fragen und einer Vertonung, die du beim Lesen abspielen kannst.",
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
 "Hörbücher auf {Language}", "{min} Min.", "Anhören", "Tempo", "Anhören", "Alle Kapitel, mit Text", "Zurück zur Vorlesestelle",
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
 "Audiolivro", "Audiolivro · {min} min · narração por IA", "Adaptado pela Biblyx", "Baseado em",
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
 "Бесплатные книги EPUB для изучающих языки, по языкам и уровням. У некоторых из них ({a}) есть полная аудиокнига, которую можно послушать здесь. Откройте любую книгу в Biblyx, нажмите на слово или предложение и увидите перевод в контексте.",
 "Я изучаю:", "Книги на {Language} для изучающих язык: бесплатный EPUB и аудио", "Книги на {Language} для изучающих язык: бесплатный EPUB",
 "Рассказы на {Language} со значениями на английском", "Бесплатные книги на {Language} для изучающих ({n}): от простых пересказов до оригинальной классики.",
 "Рассказы на {Language} ({n}): полностью и бесплатно здесь, у каждого значения слов на английском и озвучка.",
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
 "Простые книги с полной аудиокнигой на разных языках ({k}). Слушайте каждую главу на странице книги, скачайте тот же текст бесплатно в EPUB и следите за чтением: в Biblyx можно нажать на любое слово и увидеть его значение.",
 "Аудиокниги на {Language}", "{min} мин", "Слушать", "Скорость", "Слушать", "Все главы с текстом", "Вернуться к чтению",
 "Читайте дальше: вся книга в бесплатном EPUB",
 "Откройте его в Biblyx и нажмите на любое слово, чтобы увидеть его значение в этом предложении на вашем языке. Сохраняйте новые слова и повторяйте их позже."]
T["pl"] = [
 "Darmowe książki", "Audiobooki", "Darmowe książki dla uczących się języków",
 "Darmowe książki EPUB dla uczących się, według języka i poziomu. Część z nich ({a}) ma pełny audiobook do wysłuchania tutaj. Otwórz dowolną książkę w Biblyx, dotknij słowa lub zdania i zobacz tłumaczenie w kontekście.",
 "Uczę się:", "Książki po {Language} dla uczących się: darmowy EPUB i audio", "Książki po {Language} dla uczących się: darmowy EPUB",
 "Opowiadania po {Language} ze znaczeniami po angielsku", "Darmowe książki po {Language} dla uczących się ({n}): od łatwych adaptacji po oryginalną klasykę.",
 "Opowiadania po {Language} ({n}): całe i za darmo do czytania tutaj, każde ze znaczeniami słów po angielsku i nagraniem lektora.",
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
 "Łatwe książki z pełnym audiobookiem w różnych językach ({k}). Słuchaj każdego rozdziału na stronie książki, pobierz ten sam tekst jako darmowy EPUB i czytaj równolegle: w Biblyx dotykasz słowa i widzisz jego znaczenie.",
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
 "كتب EPUB مجانية للمتعلمين، مرتبة حسب اللغة والمستوى. لعدد منها ({a}) كتاب صوتي كامل يمكنك الاستماع إليه هنا. افتح أي كتاب في Biblyx، والمس كلمة أو جملة لترى ترجمتها في سياقها.",
 "أتعلّم:", "كتب باللغة {Language} للمتعلمين: EPUB وصوت مجانًا", "كتب باللغة {Language} للمتعلمين: EPUB مجانًا",
 "قصص قصيرة باللغة {Language} مع معاني الكلمات بالإنجليزية", "كتب مجانية باللغة {Language} للمتعلمين ({n})، من إعادة صياغة سهلة إلى الكلاسيكيات الأصلية.",
 "قصص قصيرة باللغة {Language} ({n})، كاملة ومجانية للقراءة هنا، ولكل منها معاني الكلمات بالإنجليزية وقراءة صوتية.",
 "المستوى {lv}", "كتب صوتية", "لهذه الكتب كتاب صوتي كامل. استمع هنا فصلًا فصلًا أو تابع القراءة في ملف EPUB.",
 "قصص قصيرة باللغة {Language}", "قصص قصيرة", "نصوص قصيرة مع معاني الكلمات بالإنجليزية وأسئلة وقراءة صوتية يمكنك تشغيلها أثناء القراءة.",
 "كل القصص باللغة {Language} ←", "صوت", "الكتب: {n}", "الكتب الصوتية: {n}", "القصص: {n}", "المستوى", "الكلمات: {n}", "الحروف: {n}", "الفصول: {n}",
 "كتاب صوتي", "كتاب صوتي · {min} د · صوت بالذكاء الاصطناعي", "إعادة صياغة Biblyx", "مأخوذ عن",
 "حمّل ملف EPUB المجاني", "EPUB، {mb} م.ب · بلا تسجيل", "اقرأه مع الترجمة باللمس",
 "على Android: حمّل ملف EPUB وافتحه واختر Biblyx.", "على iPhone: حمّل ملف EPUB، ثم في Biblyx المس + واختر الملف.",
 "على الكمبيوتر: ثبّت Biblyx على هاتفك وافتح ملف EPUB هناك.", "امسح الرمز لفتح هذه الصفحة على هاتفك وتحميل ملف EPUB هناك وفتحه في Biblyx.",
 "رمز QR: هذه الصفحة", "أجهزة أخرى", "اقرأ البداية", "المحتويات", "كل الفصول ({n})", "استمع إلى الكتاب الصوتي",
 "صوت بالذكاء الاصطناعي. النص الذي تسمعه هو نص هذه الطبعة.", "مزيد من الكتب باللغة {Language}", "عن هذا الكتاب", "ملاحظة عن المحتوى",
 "المس كلمة تحتها خط لتجرّب.", "المعاني باللغة",
 "في تطبيق Biblyx يعمل هذا مع كل كلمة في كتبك أنت، وبلغتك.",
 "كتب صوتية مجانية لمتعلمي اللغات",
 "كتب سهلة مع كتاب صوتي كامل بعدة لغات ({k}). استمع إلى كل فصل في صفحة الكتاب، وحمّل النص نفسه كملف EPUB مجاني وتابع القراءة: في Biblyx يمكنك لمس أي كلمة لترى معناها.",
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


out = {}
for lang, vals in T.items():
    assert len(vals) == len(K), (lang, len(vals), len(K))
    out[lang] = {"ui": dict(zip(K, vals)), "names": names(lang), "nav": nav(lang)}
p = Path(__file__).resolve().parent.parent / "library" / "ui" / "i18n.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("languages:", len(out), "keys:", len(K), "->", p)
