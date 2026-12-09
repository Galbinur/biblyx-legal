#!/usr/bin/env python3
"""Write guides/whats-new/<lang>.md from the app's Google Play release notes.

    python3 tools/whatsnew.py ../dil-okuma-app/docs

Each release-notes-<name>+<build>.txt in that folder holds ten <xx-XX>…</xx-XX> blocks:
a header line and "• " bullets. RELEASES says which build's notes stand for a version
name and the day that version reached production (docs/changelog.md in the app repo),
newest first. Re-run after every production release, then `python3 build.py`.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "guides" / "whats-new"

FIRST_PUBLISHED = "2026-11-09"  # the page's datePublished; dateModified comes from git

RELEASES = [  # version name, release-notes file stem, production date
    ("1.6.2", "1.6.2", "2026-12-08"),
    ("1.6.0", "1.6.0", "2026-11-28"),
    ("1.5.0", "1.5.0", "2026-11-19"),
    ("1.4.0", "1.4.0-production", "2026-11-11"),
    ("1.3.0", "1.3.0+42", "2026-11-07"),
    ("1.2.1", "1.2.1+40", "2026-11-01"),
    ("1.2.0", "1.2.0+37", "2026-10-28"),
    ("1.1.0", "1.1.0+35", "2026-10-21"),
]
FIXUPS = {  # grammar fixes to the Play notes as published (the Play text itself is corrected at the next release)
    "es": {"Sincronización e inicio con Google más fiables": "Sincronización e inicio de sesión con Google más fiables"},
}
TAGS = {"en": "en-US", "az": "az-AZ", "tr": "tr-TR", "de": "de-DE", "es": "es-ES",
        "fr": "fr-FR", "it": "it-IT", "ru": "ru-RU", "pl": "pl-PL", "pt": "pt-BR",
        "ja": "ja-JP", "ko": "ko-KR", "ar": "ar"}
MONTHS = {
    "en": "January February March April May June July August September October November December",
    "az": "yanvar fevral mart aprel may iyun iyul avqust sentyabr oktyabr noyabr dekabr",
    "tr": "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık",
    "de": "Januar Februar März April Mai Juni Juli August September Oktober November Dezember",
    "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre",
    "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre",
    "it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre",
    "ru": "января февраля марта апреля мая июня июля августа сентября октября ноября декабря",
    "pl": "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia",
    "pt": "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro",
}


AR_MONTHS = "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر"


def fmt_date(lang: str, iso: str) -> str:
    y, m, d = (int(x) for x in iso.split("-"))
    if lang == "ja":
        return f"{y}年{m}月{d}日"
    if lang == "ko":
        return f"{y}년 {m}월 {d}일"
    if lang == "ar":
        return f"{d} {AR_MONTHS.split()[m - 1]} {y}"
    month = MONTHS[lang].split()[m - 1]
    if lang == "de":
        return f"{d}. {month} {y}"
    if lang in ("es", "pt"):
        day = "1º" if (d == 1 and lang == "pt") else str(d)
        return f"{day} de {month} de {y}"
    if lang == "fr":
        return f"{'1er' if d == 1 else d} {month} {y}"
    if lang == "it":
        return f"{'1º' if d == 1 else d} {month} {y}"
    return f"{d} {month} {y}"


T = {
 "en": dict(
    title="What's new in Biblyx: version history", h1="What's new in Biblyx", path="whats-new",
    description="Every Biblyx update since 1.1.0, in the words of its Google Play release notes, with the day it reached users. Current version: {v} ({date}).",
    slogan="Learn languages by reading your own books",
    cta="Open an EPUB, PDF or TXT, or paste a text. Tap a word, see what it means in that sentence, save it and review it later.",
    intro="Biblyx ships a new version about once a month. This page lists what each version brought, in the words of its Google Play release notes, with the day it reached everyone. The current version is **{v}**, in production since {date}. What the app is for doesn't change between versions: **Learn languages by reading your own books**.",
    version="Version {v}, {date}", how_h="How updates arrive",
    how="The App Store and Google Play install updates by themselves when automatic updates are on; otherwise the Biblyx page in the store shows an Update button. The version on your phone is shown on the About screen inside the app. Updating never touches your saved words, flashcards, progress, bookmarks or highlights.",
    faq_h="Frequently asked questions",
    faq=[("How often is Biblyx updated?", "About once a month; an urgent fix can come sooner. A version's notes appear here on the day it reaches Google Play."),
         ("Do I lose my saved words when I update?", "No. Saved words, flashcards, review progress, bookmarks and highlights stay on your device, and with an account they are synced as well."),
         ("Where do I report a problem or ask for a feature?", "Write to support@biblyx.com. Every message is read, and fixes usually go into the next version."),
         ("Is there an iPhone version?", "Yes. Biblyx is on the App Store for iPhone and on Google Play for Android.")]),
 "az": dict(
    title="Biblyx-də yeniliklər: versiya tarixçəsi", h1="Biblyx-də yeniliklər", path="yenilikler",
    description="1.1.0-dan bəri hər Biblyx yeniləməsi, Google Play buraxılış qeydlərinin öz sözləri ilə və istifadəçilərə çatdığı günlə. Hazırkı versiya: {v} ({date}).",
    slogan="Öz kitablarını oxuyaraq dil öyrən",
    cta="EPUB, PDF və ya TXT faylını aç, ya da bir mətni yapışdır. Sözə toxun, həmin cümlədəki mənasını gör, saxla və sonra təkrar et.",
    intro="Biblyx təxminən ayda bir dəfə yeni versiya çıxarır. Bu səhifədə hər versiyanın nə gətirdiyi Google Play buraxılış qeydlərinin öz sözləri ilə, hamıya çatdığı günlə birlikdə yazılıb. Hazırkı versiya **{v}**-dır, {date} tarixindən istehsaldadır. Tətbiqin məqsədi versiyadan versiyaya dəyişmir: **Öz kitablarını oxuyaraq dil öyrən**.",
    version="Versiya {v}, {date}", how_h="Yeniləmələr necə gəlir",
    how="Avtomatik yeniləmə açıqdırsa, App Store və Google Play yeniləməni özləri quraşdırır; deyilsə, mağazadakı Biblyx səhifəsində “Yenilə” düyməsi görünür. Telefonundakı versiya tətbiqin içindəki “Haqqında” ekranında yazılıb. Yeniləmə saxladığın sözlərə, kartlara, gedişata, əlfəcinlərə və işarələmələrə toxunmur.",
    faq_h="Tez-tez verilən suallar",
    faq=[("Biblyx nə qədər tez-tez yenilənir?", "Təxminən ayda bir dəfə; təcili düzəliş daha tez gələ bilər. Versiyanın qeydləri Google Play-ə çatdığı gün burada görünür."),
         ("Yeniləyəndə saxladığım sözlər itirmi?", "Yox. Saxlanan sözlər, kartlar, təkrar gedişatı, əlfəcinlər və işarələmələr cihazında qalır, hesabla isə həm də sinxronlaşır."),
         ("Problemi hara yazım, təklifi necə göndərim?", "support@biblyx.com ünvanına yaz. Hər məktub oxunur, düzəlişlər adətən növbəti versiyaya düşür."),
         ("iPhone versiyası varmı?", "Bəli. Biblyx iPhone üçün App Store-da, Android üçün Google Play-də var.")]),
 "tr": dict(
    title="Biblyx'teki yenilikler: sürüm geçmişi", h1="Biblyx'teki yenilikler", path="yenilikler",
    description="1.1.0'dan bu yana her Biblyx güncellemesi, Google Play sürüm notlarının kendi sözleriyle ve kullanıcılara ulaştığı günle. Güncel sürüm: {v} ({date}).",
    slogan="Kendi kitaplarını okuyarak dil öğren",
    cta="EPUB, PDF ya da TXT dosyanı aç veya bir metin yapıştır. Kelimeye dokun, o cümledeki anlamını gör, kaydet ve sonra tekrar et.",
    intro="Biblyx yaklaşık ayda bir yeni sürüm çıkarır. Bu sayfa her sürümün ne getirdiğini Google Play sürüm notlarının kendi sözleriyle, herkese ulaştığı günle birlikte listeler. Güncel sürüm **{v}**, {date} tarihinden beri yayında. Uygulamanın amacı sürümden sürüme değişmez: **Kendi kitaplarını okuyarak dil öğren**.",
    version="Sürüm {v}, {date}", how_h="Güncellemeler nasıl gelir",
    how="Otomatik güncelleme açıksa App Store ve Google Play güncellemeyi kendileri kurar; değilse mağazadaki Biblyx sayfasında “Güncelle” düğmesi görünür. Telefonundaki sürüm, uygulamanın içindeki “Hakkında” ekranında yazar. Güncelleme kayıtlı kelimelerine, kartlarına, ilerlemene, yer imlerine ve vurgularına dokunmaz.",
    faq_h="Sık sorulan sorular",
    faq=[("Biblyx ne sıklıkla güncellenir?", "Yaklaşık ayda bir; acil bir düzeltme daha erken gelebilir. Bir sürümün notları Google Play'e ulaştığı gün burada görünür."),
         ("Güncelleyince kayıtlı kelimelerim silinir mi?", "Hayır. Kayıtlı kelimeler, kartlar, tekrar ilerlemesi, yer imleri ve vurgular cihazında kalır; hesapla ayrıca eşitlenir."),
         ("Bir sorunu nereye bildiririm, özellik nasıl isterim?", "support@biblyx.com adresine yaz. Her mesaj okunur, düzeltmeler genellikle bir sonraki sürüme girer."),
         ("iPhone sürümü var mı?", "Evet. Biblyx iPhone için App Store'da, Android için Google Play'de.")]),
 "de": dict(
    title="Neu in Biblyx: alle Versionen", h1="Neu in Biblyx", path="neuigkeiten",
    description="Jedes Biblyx-Update seit 1.1.0 im Wortlaut der Google-Play-Versionshinweise, mit dem Tag, an dem es die Nutzer erreicht hat. Aktuell: {v} ({date}).",
    slogan="Sprachen lernen beim Lesen deiner eigenen Bücher",
    cta="Öffne eine EPUB-, PDF- oder TXT-Datei oder füge einen Text ein. Tippe auf ein Wort, sieh seine Bedeutung in diesem Satz, speichere es und wiederhole es später.",
    intro="Biblyx bekommt etwa einmal im Monat eine neue Version. Diese Seite listet, was jede Version gebracht hat, im Wortlaut der Versionshinweise bei Google Play und mit dem Tag, an dem sie alle Nutzer erreicht hat. Die aktuelle Version ist **{v}**, in Produktion seit dem {date}. Wozu die App da ist, ändert sich von Version zu Version nicht: **Sprachen lernen beim Lesen deiner eigenen Bücher**.",
    version="Version {v}, {date}", how_h="Wie Updates ankommen",
    how="App Store und Google Play installieren Updates von selbst, wenn automatische Updates eingeschaltet sind; sonst zeigt die Biblyx-Seite im Store einen Knopf „Aktualisieren“. Welche Version auf deinem Telefon ist, steht auf dem Bildschirm „Über“ in der App. Ein Update rührt deine gespeicherten Wörter, Karten, Fortschritte, Lesezeichen und Markierungen nicht an.",
    faq_h="Häufige Fragen",
    faq=[("Wie oft wird Biblyx aktualisiert?", "Etwa einmal im Monat; eine dringende Fehlerbehebung kann früher kommen. Die Hinweise einer Version erscheinen hier an dem Tag, an dem sie Google Play erreicht."),
         ("Verliere ich beim Update meine gespeicherten Wörter?", "Nein. Gespeicherte Wörter, Karten, Lernfortschritt, Lesezeichen und Markierungen bleiben auf deinem Gerät, mit einem Konto werden sie zusätzlich abgeglichen."),
         ("Wo melde ich ein Problem oder wünsche mir eine Funktion?", "Schreib an support@biblyx.com. Jede Nachricht wird gelesen, Korrekturen kommen meist in die nächste Version."),
         ("Gibt es eine iPhone-Version?", "Ja. Biblyx gibt es für das iPhone im App Store und für Android bei Google Play.")]),
 "es": dict(
    title="Novedades de Biblyx: historial de versiones", h1="Novedades de Biblyx", path="novedades",
    description="Cada actualización de Biblyx desde la 1.1.0, con sus notas de Google Play y el día en que llegó. Versión actual: {v} ({date}).",
    slogan="Aprende idiomas leyendo tus propios libros",
    cta="Abre un EPUB, PDF o TXT, o pega un texto. Toca una palabra, mira qué significa en esa frase, guárdala y repásala después.",
    intro="Biblyx publica una versión nueva aproximadamente una vez al mes. Esta página recoge lo que trajo cada versión, con las palabras de sus notas en Google Play y el día en que llegó a todo el mundo. La versión actual es la **{v}**, en producción desde el {date}. Para qué sirve la app no cambia de una versión a otra: **Aprende idiomas leyendo tus propios libros**.",
    version="Versión {v}, {date}", how_h="Cómo llegan las actualizaciones",
    how="El App Store y Google Play instalan las actualizaciones solos si tienes activada la actualización automática; si no, la página de Biblyx en la tienda muestra el botón Actualizar. La versión que tienes aparece en la pantalla Acerca de, dentro de la app. Actualizar no toca tus palabras guardadas, tarjetas, progreso, marcadores ni subrayados.",
    faq_h="Preguntas frecuentes",
    faq=[("¿Cada cuánto se actualiza Biblyx?", "Aproximadamente una vez al mes; una corrección urgente puede llegar antes. Las notas de una versión aparecen aquí el día en que llega a Google Play."),
         ("¿Pierdo mis palabras guardadas al actualizar?", "No. Las palabras guardadas, las tarjetas, el progreso de repaso, los marcadores y los subrayados se quedan en tu dispositivo, y con una cuenta además se sincronizan."),
         ("¿Dónde informo de un problema o pido una función?", "Escribe a support@biblyx.com. Se lee cada mensaje, y las correcciones suelen entrar en la siguiente versión."),
         ("¿Hay versión para iPhone?", "Sí. Biblyx está en el App Store para iPhone y en Google Play para Android.")]),
 "fr": dict(
    title="Nouveautés de Biblyx : historique des versions", h1="Nouveautés de Biblyx", path="nouveautes",
    description="Chaque mise à jour de Biblyx depuis la 1.1.0, avec ses notes Google Play et sa date de sortie. Version actuelle : {v} ({date}).",
    slogan="Apprenez les langues en lisant vos propres livres",
    cta="Ouvrez un EPUB, un PDF ou un TXT, ou collez un texte. Touchez un mot, voyez son sens dans cette phrase, enregistrez-le et révisez-le plus tard.",
    intro="Biblyx sort une nouvelle version environ une fois par mois. Cette page liste ce que chaque version a apporté, dans les mots de ses notes de version sur Google Play, avec le jour où elle a atteint tout le monde. La version actuelle est la **{v}**, en production depuis le {date}. Ce à quoi sert l'application ne change pas d'une version à l'autre : **Apprenez les langues en lisant vos propres livres**.",
    version="Version {v}, {date}", how_h="Comment arrivent les mises à jour",
    how="L'App Store et Google Play installent les mises à jour tout seuls si la mise à jour automatique est activée ; sinon, la page de Biblyx dans la boutique affiche un bouton Mettre à jour. La version installée sur votre téléphone est indiquée sur l'écran À propos, dans l'application. Une mise à jour ne touche ni vos mots enregistrés, ni vos cartes, ni votre progression, ni vos signets, ni vos surlignages.",
    faq_h="Questions fréquentes",
    faq=[("À quelle fréquence Biblyx est-il mis à jour ?", "Environ une fois par mois ; un correctif urgent peut arriver plus tôt. Les notes d'une version paraissent ici le jour où elle atteint Google Play."),
         ("Est-ce que je perds mes mots enregistrés en mettant à jour ?", "Non. Mots enregistrés, cartes, progression des révisions, signets et surlignages restent sur votre appareil, et avec un compte ils sont aussi synchronisés."),
         ("Où signaler un problème ou demander une fonction ?", "Écrivez à support@biblyx.com. Chaque message est lu, et les correctifs arrivent le plus souvent dans la version suivante."),
         ("Existe-t-il une version iPhone ?", "Oui. Biblyx est sur l'App Store pour iPhone et sur Google Play pour Android.")]),
 "it": dict(
    title="Novità di Biblyx: cronologia delle versioni", h1="Novità di Biblyx", path="novita",
    description="Ogni aggiornamento di Biblyx dalla 1.1.0, con le sue note su Google Play e il giorno in cui è arrivato agli utenti. Versione attuale: {v} ({date}).",
    slogan="Impara le lingue leggendo i tuoi libri",
    cta="Apri un EPUB, PDF o TXT, oppure incolla un testo. Tocca una parola, guarda cosa significa in quella frase, salvala e ripassala più tardi.",
    intro="Biblyx esce con una versione nuova circa una volta al mese. Questa pagina elenca cosa ha portato ogni versione, con le parole delle sue note su Google Play e il giorno in cui è arrivata a tutti. La versione attuale è la **{v}**, in produzione dal {date}. A cosa serve l'app non cambia da una versione all'altra: **Impara le lingue leggendo i tuoi libri**.",
    version="Versione {v}, {date}", how_h="Come arrivano gli aggiornamenti",
    how="L'App Store e Google Play installano gli aggiornamenti da soli se l'aggiornamento automatico è attivo; altrimenti la pagina di Biblyx nello store mostra il pulsante Aggiorna. La versione sul tuo telefono è indicata nella schermata Informazioni dentro l'app. Un aggiornamento non tocca parole salvate, carte, progressi, segnalibri ed evidenziazioni.",
    faq_h="Domande frequenti",
    faq=[("Ogni quanto si aggiorna Biblyx?", "Circa una volta al mese; una correzione urgente può arrivare prima. Le note di una versione compaiono qui il giorno in cui arriva su Google Play."),
         ("Perdo le parole salvate aggiornando?", "No. Parole salvate, carte, progressi del ripasso, segnalibri ed evidenziazioni restano sul tuo dispositivo, e con un account vengono anche sincronizzati."),
         ("Dove segnalo un problema o chiedo una funzione?", "Scrivi a support@biblyx.com. Ogni messaggio viene letto, e le correzioni di solito entrano nella versione successiva."),
         ("Esiste una versione per iPhone?", "Sì. Biblyx è sull'App Store per iPhone e su Google Play per Android.")]),
 "ru": dict(
    title="Что нового в Biblyx: история версий", h1="Что нового в Biblyx", path="chto-novogo",
    description="Каждое обновление Biblyx начиная с 1.1.0 — словами его заметок в Google Play и с днём, когда оно дошло до пользователей. Текущая версия: {v} ({date}).",
    slogan="Учите языки, читая свои книги",
    cta="Откройте EPUB, PDF или TXT либо вставьте текст. Нажмите на слово, посмотрите его значение в этом предложении, сохраните и повторите позже.",
    intro="Новая версия Biblyx выходит примерно раз в месяц. На этой странице перечислено, что принесла каждая версия, словами её заметок о выпуске в Google Play и с днём, когда она дошла до всех. Текущая версия — **{v}**, доступна в Google Play с {date}. Назначение приложения от версии к версии не меняется: **Учите языки, читая свои книги**.",
    version="Версия {v}, {date}", how_h="Как приходят обновления",
    how="App Store и Google Play устанавливают обновления сами, если включено автообновление; иначе на странице Biblyx в магазине появляется кнопка «Обновить». Какая версия стоит на вашем телефоне, видно на экране «О приложении» внутри Biblyx. Обновление не трогает сохранённые слова, карточки, прогресс, закладки и выделения.",
    faq_h="Частые вопросы",
    faq=[("Как часто обновляется Biblyx?", "Примерно раз в месяц; срочное исправление может выйти раньше. Заметки о выпуске появляются здесь в день, когда она доходит до Google Play."),
         ("Пропадут ли сохранённые слова при обновлении?", "Нет. Сохранённые слова, карточки, прогресс повторения, закладки и выделения остаются на устройстве, а с аккаунтом ещё и синхронизируются."),
         ("Куда сообщить о проблеме или попросить функцию?", "Напишите на support@biblyx.com. Каждое письмо читается, исправления обычно попадают в следующую версию."),
         ("Есть ли версия для iPhone?", "Да. Biblyx есть в App Store для iPhone и в Google Play для Android.")]),
 "pl": dict(
    title="Nowości w Biblyx: historia wersji", h1="Nowości w Biblyx", path="nowosci",
    description="Każda aktualizacja Biblyx od wersji 1.1.0, słowami opisu z Google Play i z dniem, w którym dotarła do użytkowników. Aktualna: {v} ({date}).",
    slogan="Ucz się języków, czytając własne książki",
    cta="Otwórz plik EPUB, PDF lub TXT albo wklej tekst. Dotknij słowa, zobacz jego znaczenie w tym zdaniu, zapisz je i powtórz później.",
    intro="Nowa wersja Biblyx wychodzi mniej więcej raz w miesiącu. Ta strona wymienia, co przyniosła każda wersja, słowami jej opisu w Google Play i z dniem, w którym dotarła do wszystkich. Aktualna wersja to **{v}**, w produkcji od {date}. To, do czego służy aplikacja, nie zmienia się z wersji na wersję: **Ucz się języków, czytając własne książki**.",
    version="Wersja {v}, {date}", how_h="Jak przychodzą aktualizacje",
    how="App Store i Google Play instalują aktualizacje same, jeśli włączone są aktualizacje automatyczne; w przeciwnym razie na stronie Biblyx w sklepie pojawia się przycisk Aktualizuj. Którą wersję masz w telefonie, widać na ekranie „O aplikacji” w Biblyx. Aktualizacja nie rusza zapisanych słów, fiszek, postępów, zakładek ani zakreśleń.",
    faq_h="Częste pytania",
    faq=[("Jak często Biblyx jest aktualizowany?", "Mniej więcej raz w miesiącu; pilna poprawka może przyjść wcześniej. Opis wersji pojawia się tutaj w dniu, w którym trafia do Google Play."),
         ("Czy przy aktualizacji stracę zapisane słowa?", "Nie. Zapisane słowa, fiszki, postęp powtórek, zakładki i zakreślenia zostają na urządzeniu, a z kontem są też synchronizowane."),
         ("Gdzie zgłosić problem albo poprosić o funkcję?", "Napisz na support@biblyx.com. Każda wiadomość jest czytana, a poprawki zwykle trafiają do następnej wersji."),
         ("Czy jest wersja na iPhone'a?", "Tak. Biblyx jest w App Store na iPhone'a i w Google Play na Androida.")]),
 "pt": dict(
    title="Novidades do Biblyx: histórico de versões", h1="Novidades do Biblyx", path="novidades",
    description="Cada atualização do Biblyx desde a 1.1.0, com as notas do Google Play e o dia em que chegou. Versão atual: {v} ({date}).",
    slogan="Aprenda idiomas lendo seus próprios livros",
    cta="Abra um EPUB, PDF ou TXT, ou cole um texto. Toque em uma palavra, veja o que ela significa naquela frase, salve e revise depois.",
    intro="O Biblyx lança uma versão nova mais ou menos uma vez por mês. Esta página lista o que cada versão trouxe, nas palavras das notas de lançamento do Google Play, com o dia em que chegou a todo mundo. A versão atual é a **{v}**, em produção desde {date}. A finalidade do app não muda de uma versão para outra: **Aprenda idiomas lendo seus próprios livros**.",
    version="Versão {v}, {date}", how_h="Como as atualizações chegam",
    how="A App Store e o Google Play instalam as atualizações sozinhos quando a atualização automática está ligada; senão, a página do Biblyx na loja mostra o botão Atualizar. A versão no seu celular aparece na tela Sobre, dentro do app. Atualizar não mexe nas suas palavras salvas, cards, progresso, marcadores ou destaques.",
    faq_h="Perguntas frequentes",
    faq=[("Com que frequência o Biblyx é atualizado?", "Mais ou menos uma vez por mês; uma correção urgente pode chegar antes. As notas de uma versão aparecem aqui no dia em que ela chega ao Google Play."),
         ("Perco minhas palavras salvas ao atualizar?", "Não. Palavras salvas, cards, progresso de revisão, marcadores e destaques ficam no seu aparelho, e com uma conta também são sincronizados."),
         ("Onde relato um problema ou peço uma função?", "Escreva para support@biblyx.com. Toda mensagem é lida, e as correções costumam entrar na versão seguinte."),
         ("Tem versão para iPhone?", "Sim. O Biblyx está na App Store para iPhone e no Google Play para Android.")]),
 "ja": dict(
    title="Biblyxの新着情報：バージョン履歴", h1="Biblyxの新着情報", path="shinchaku-joho",
    description="1.1.0以降のBiblyxのすべてのアップデートを、リリースノートの言葉と、ユーザーに届いた日付とともに紹介します。最新バージョン：{v}（{date}）。",
    slogan="自分の本を読んで、外国語を学ぼう",
    cta="EPUB、PDF、TXTファイルを開くか、テキストを貼り付けましょう。単語をタップしてその文での意味を確認し、保存してあとで復習できます。",
    intro="Biblyxはおよそ月に一度、新しいバージョンを公開しています。このページでは、各バージョンで何が変わったかを、リリースノートの言葉と、すべてのユーザーに届いた日付とともに紹介します。最新バージョンは **{v}** で、{date}から公開中です。アプリの目的はバージョンが変わっても同じです：**自分の本を読んで、外国語を学ぼう**。",
    version="バージョン {v}（{date}）", how_h="アップデートの届き方",
    how="自動アップデートがオンなら、App StoreとGoogle Playがアップデートを自動でインストールします。オフの場合は、ストアのBiblyxのページに「アップデート」ボタンが表示されます。お使いのバージョンはアプリ内で確認できます。アップデートしても、保存した単語、カード、進み具合、しおり、ハイライトは消えません。",
    faq_h="よくある質問",
    faq=[("Biblyxはどのくらいの頻度で更新されますか？", "およそ月に一度です。急ぎの修正はそれより早く届くこともあります。各バージョンの内容は、ストアで公開された日にこのページに掲載されます。"),
         ("アップデートすると保存した単語は消えますか？", "いいえ。保存した単語、カード、復習の進み具合、しおり、ハイライトは端末に残り、アカウントがあれば同期もされます。"),
         ("不具合の報告や機能のリクエストはどこに送ればいいですか？", "support@biblyx.com までご連絡ください。すべてのメッセージに目を通しており、修正はたいてい次のバージョンに入ります。"),
         ("iPhone版はありますか？", "はい。BiblyxはiPhone向けにApp Store、Android向けにGoogle Playで公開されています。")]),
 "ko": dict(
    title="Biblyx 업데이트 소식: 버전 기록", h1="Biblyx 업데이트 소식", path="eopdeiteu-sosik",
    description="1.1.0 이후 Biblyx의 모든 업데이트를 릴리스 노트의 표현 그대로, 사용자에게 제공된 날짜와 함께 정리했습니다. 현재 버전: {v} ({date}).",
    slogan="내 책을 읽으며 외국어를 배우세요",
    cta="EPUB, PDF, TXT 파일을 열거나 텍스트를 붙여 넣으세요. 단어를 탭해 그 문장에서의 뜻을 보고, 저장한 뒤 나중에 복습하세요.",
    intro="Biblyx는 대략 한 달에 한 번 새 버전을 내놓습니다. 이 페이지에는 각 버전에서 무엇이 바뀌었는지를 릴리스 노트의 표현 그대로, 모든 사용자에게 제공된 날짜와 함께 적었습니다. 현재 버전은 **{v}**이며 {date}부터 제공되고 있습니다. 앱의 목적은 버전이 바뀌어도 그대로입니다: **내 책을 읽으며 외국어를 배우세요**.",
    version="버전 {v}, {date}", how_h="업데이트는 이렇게 받습니다",
    how="자동 업데이트가 켜져 있으면 App Store와 Google Play가 알아서 설치합니다. 꺼져 있으면 스토어의 Biblyx 페이지에 '업데이트' 버튼이 보입니다. 휴대폰에 설치된 버전은 앱 안에서 확인할 수 있습니다. 업데이트해도 저장한 단어, 카드, 진도, 책갈피, 하이라이트는 그대로입니다.",
    faq_h="자주 묻는 질문",
    faq=[("Biblyx는 얼마나 자주 업데이트되나요?", "대략 한 달에 한 번입니다. 급한 수정은 더 빨리 나올 수 있습니다. 각 버전의 내용은 스토어에 나온 날 이 페이지에 올라갑니다."),
         ("업데이트하면 저장한 단어가 사라지나요?", "아니요. 저장한 단어, 카드, 복습 진도, 책갈피, 하이라이트는 기기에 남고, 계정이 있으면 동기화도 됩니다."),
         ("문제 신고나 기능 요청은 어디로 하나요?", "support@biblyx.com으로 보내 주세요. 모든 메시지를 읽으며, 수정 사항은 보통 다음 버전에 들어갑니다."),
         ("iPhone 버전이 있나요?", "네. Biblyx는 iPhone용은 App Store, Android용은 Google Play에서 받을 수 있습니다.")]),
 "ar": dict(
    title="ما الجديد في Biblyx: سجل الإصدارات", h1="ما الجديد في Biblyx", path="ma-aljadid",
    description="كل تحديث لتطبيق Biblyx منذ الإصدار 1.1.0 بكلمات ملاحظات الإصدار نفسها، مع اليوم الذي وصل فيه إلى المستخدمين. الإصدار الحالي: {v} ({date}).",
    slogan="تعلم اللغات بقراءة كتبك الخاصة",
    cta="افتح ملف EPUB أو PDF أو TXT، أو الصق نصًا. اضغط على كلمة لترى معناها في تلك الجملة، واحفظها وراجعها لاحقًا.",
    intro="يصدر Biblyx إصدارًا جديدًا مرة في الشهر تقريبًا. تعرض هذه الصفحة ما جاء به كل إصدار، بكلمات ملاحظات الإصدار نفسها، مع اليوم الذي وصل فيه إلى الجميع. الإصدار الحالي هو **{v}**، متاح منذ {date}. أما الغاية من التطبيق فلا تتغير من إصدار إلى آخر: **تعلم اللغات بقراءة كتبك الخاصة**.",
    version="الإصدار {v}، {date}", how_h="كيف تصل التحديثات",
    how="إذا كان التحديث التلقائي مفعّلًا، يثبّت App Store وGoogle Play التحديثات تلقائيًا؛ وإلا فستجد زر «تحديث» في صفحة Biblyx على المتجر. يمكنك معرفة الإصدار المثبّت على هاتفك من داخل التطبيق. التحديث لا يمسّ كلماتك المحفوظة ولا بطاقاتك ولا تقدّمك ولا إشاراتك المرجعية ولا تظليلاتك.",
    faq_h="الأسئلة الشائعة",
    faq=[("كم مرة يُحدَّث Biblyx؟", "مرة في الشهر تقريبًا، وقد يصل إصلاح عاجل في وقت أبكر. تظهر ملاحظات كل إصدار هنا في اليوم الذي يصل فيه إلى المتجر."),
         ("هل أفقد كلماتي المحفوظة عند التحديث؟", "لا. تبقى الكلمات المحفوظة والبطاقات وتقدّم المراجعة والإشارات المرجعية والتظليلات على جهازك، ومع الحساب تُزامَن أيضًا."),
         ("أين أبلّغ عن مشكلة أو أطلب ميزة؟", "راسلنا على support@biblyx.com. نقرأ كل رسالة، وتدخل الإصلاحات عادةً في الإصدار التالي."),
         ("هل يوجد إصدار لأجهزة iPhone؟", "نعم. يتوفر Biblyx على App Store لأجهزة iPhone وعلى Google Play لأجهزة Android.")]),
}


# Release notes for versions before ja/ko/ar existed in the app (their Play notes had no such blocks):
# translated from the English notes, same bullets, same order (2026-12-09).
EXTRA = {
 ("1.6.0", "ja"): ["日本語・中国語・韓国語・アラビア語に対応：アプリをこれらの言語で使えるようになり、音声つきのスターターストーリーが12話追加",
                   "単語の翻訳がより速く、より正確に",
                   "読みながら翻訳を修正し、必要ならその誤りを私たちに報告できるように",
                   "EPUBのしおり、TXTの取り込み、Word Labのまとめを修正"],
 ("1.6.0", "ko"): ["일본어·중국어·한국어·아랍어: 앱을 이 언어로 사용할 수 있고, 음성 낭독이 있는 스타터 이야기 12편 추가",
                   "더 빠르고 정확해진 단어 번역",
                   "읽으면서 번역을 고치고, 원하면 오류를 저희에게 알릴 수 있음",
                   "EPUB 책갈피, TXT 가져오기, Word Lab 요약 관련 수정"],
 ("1.6.0", "ar"): ["اليابانية والصينية والكورية والعربية: التطبيق بهذه اللغات و12 قصة جديدة للمبتدئين مع قراءة صوتية",
                   "ترجمات أسرع وأدق للكلمات",
                   "صحّح الترجمة أثناء القراءة، وأبلغنا بالخطأ إن أردت",
                   "إصلاحات في إشارات EPUB المرجعية واستيراد ملفات TXT وملخص Word Lab"],
 ("1.5.0", "ja"): ["スターターストーリーを聴けるように：自然な声で朗読し、読んでいる部分がハイライトされ、ページも自動で進みます",
                   "長い文はフレーズごとにハイライト。速度は0.75×〜1.25×。一度聴けばオフラインでも再生可能",
                   "スターターストーリーを開き、横のパネルの🎧をタップ",
                   "修正：同期中にバックアップと同期の画面を離れても、アプリが閉じなくなりました"],
 ("1.5.0", "ko"): ["스타터 이야기 듣기: 자연스러운 목소리로 읽어 주고, 읽는 부분이 강조되며 페이지도 따라 넘어갑니다",
                   "긴 문장은 구절별로 강조, 속도 0.75×~1.25×, 한 번 들은 뒤에는 오프라인에서도 재생",
                   "스타터 이야기를 열고 옆 패널의 🎧를 탭하세요",
                   "수정: 동기화 중에 백업 및 동기화 화면을 나가도 더 이상 앱이 종료되지 않음"],
 ("1.5.0", "ar"): ["استمع إلى قصص المبتدئين: صوت طبيعي يقرؤها، ويُظلَّل الجزء المقروء وتتقدّم الصفحة معه",
                   "تُظلَّل الجمل الطويلة عبارةً عبارة؛ السرعة من 0.75× إلى 1.25×؛ وتعمل دون اتصال بعد الاستماع الأول",
                   "افتح قصة للمبتدئين واضغط 🎧 في اللوحة الجانبية",
                   "إصلاح: مغادرة شاشة النسخ الاحتياطي والمزامنة أثناء المزامنة لم تعد تغلق التطبيق"],
 ("1.4.0-production", "ja"): ["初心者向けのA1ストーリーを9話追加。すべてのスターターブックに新しい表紙、レベル順（A1〜B2）に並べ替え",
                   "スターターストーリーにいつでもアクセス：＋をタップしてスターターストーリーを選択",
                   "貼り付けたテキストの表紙を選べるように",
                   "Word Lab、同期、リマインダーを改善"],
 ("1.4.0-production", "ko"): ["초보자를 위한 A1 이야기 9편 추가, 모든 스타터 책에 새 표지, 레벨별(A1~B2) 정렬",
                   "언제든 스타터 이야기: +를 탭하고 스타터 이야기를 선택",
                   "붙여 넣은 텍스트의 표지 선택",
                   "Word Lab, 동기화, 알림 개선"],
 ("1.4.0-production", "ar"): ["9 قصص جديدة بمستوى A1 للمبتدئين وأغلفة جديدة لكل كتب البداية، مرتبة حسب المستوى (A1–B2)",
                   "قصص المبتدئين في أي وقت: اضغط + واختر قصص المبتدئين",
                   "اختيار غلاف للنصوص الملصقة",
                   "تحسينات في Word Lab والمزامنة والتذكيرات"],
 ("1.3.0+42", "ja"): ["記事・物語・メッセージなど、どんなテキストも貼り付けて本のように読めます",
                   "最初の本で、意味を見るためにタップする単語を案内",
                   "翻訳を読み込めないときの「再試行」ボタン",
                   "好きな時刻に届く毎日の読書リマインダー（任意。最初の読書のあとに一度だけ提案）",
                   "保存した単語の行き先（Word Labの単語カード）を示すヒント"],
 ("1.3.0+42", "ko"): ["기사, 이야기, 메시지 등 어떤 텍스트든 붙여 넣어 책처럼 읽기",
                   "첫 책에서 뜻을 보려면 어떤 단어를 탭하면 되는지 안내",
                   "번역을 불러오지 못할 때 '다시 시도' 버튼",
                   "원하는 시간에 받는 일일 독서 알림(선택 사항, 첫 독서 후 한 번 제안)",
                   "저장한 단어가 어디로 가는지 보여 주는 팁: Word Lab의 플래시카드"],
 ("1.3.0+42", "ar"): ["الصق أي نص (مقالة أو قصة أو رسالة) واقرأه ككتاب",
                   "يُريك كتابك الأول أي كلمة تضغط عليها لترى معناها",
                   "زر «إعادة المحاولة» عندما يتعذّر تحميل الترجمة",
                   "تذكير يومي اختياري بالقراءة في الوقت الذي تختاره، يُعرض مرة واحدة بعد أول قراءة",
                   "تلميحات توضّح أين تذهب كلماتك المحفوظة: البطاقات التعليمية في Word Lab"],
 ("1.2.1+40", "ja"): ["大きなTXTの本もスムーズに開き、リーダーが固まらなくなりました",
                   "Ankiへの書き出し：下部にBiblyxのロゴだけを入れた、すっきりしたカードに",
                   "通知アイコンを表示できなかった端末でもリマインダーが届くように",
                   "安定性の向上と不具合の修正"],
 ("1.2.1+40", "ko"): ["큰 TXT 책도 매끄럽게 열리고 리더가 멈추지 않음",
                   "Anki 내보내기: 하단에 Biblyx 로고만 있는 깔끔한 카드",
                   "알림 아이콘을 표시하지 못하던 기기에서도 알림 작동",
                   "안정성 향상 및 버그 수정"],
 ("1.2.1+40", "ar"): ["كتب TXT الكبيرة تُفتح بسلاسة ولم تعد تُجمّد القارئ",
                   "التصدير إلى Anki: بطاقات أنظف مع شعار Biblyx فقط في الأسفل",
                   "التذكيرات تعمل الآن على الأجهزة التي لم تكن تعرض أيقونة الإشعار",
                   "تحسينات في الثبات وإصلاح أخطاء"],
 ("1.2.0+37", "ja"): ["アプリと同じ言語の本を読むとき、単語をどの言語に翻訳するか選べるように",
                   "Word Lab：保存した表現だけを練習できる「表現だけを復習」",
                   "読書位置が2台目の端末や再インストール後にも引き継がれるように",
                   "ライブラリにある本をもう一度追加すると、コピーを作らずにその本を開きます",
                   "Ankiへの書き出しがアプリの言語に対応し、各単語をその言語の音声で読み上げ",
                   "同期とGoogleログインの安定性向上、不具合の修正"],
 ("1.2.0+37", "ko"): ["앱 언어와 같은 언어의 책을 읽나요? 단어를 어떤 언어로 번역할지 선택",
                   "Word Lab: 저장한 표현만 연습하는 '표현만 복습'",
                   "읽던 위치가 두 번째 기기나 재설치 후에도 이어짐",
                   "이미 서재에 있는 책을 추가하면 사본을 만들지 않고 그 책을 엶",
                   "앱 언어로 Anki 내보내기, 각 단어는 해당 언어의 음성으로 읽기",
                   "더 안정적인 동기화와 Google 로그인, 버그 수정"],
 ("1.2.0+37", "ar"): ["تقرأ كتابًا بلغة التطبيق نفسها؟ اختر اللغة التي تُترجم إليها كلماته",
                   "Word Lab: «مراجعة العبارات فقط» لتتدرّب على عباراتك المحفوظة وحدها",
                   "موضع القراءة ينتقل إلى جهاز ثانٍ أو بعد إعادة التثبيت",
                   "إضافة كتاب موجود في مكتبتك تفتحه بدل إنشاء نسخة منه",
                   "التصدير إلى Anki بلغة التطبيق، وكل كلمة تُقرأ بصوتها الخاص",
                   "مزامنة وتسجيل دخول بحساب Google أكثر موثوقية، مع إصلاح أخطاء"],
 ("1.1.0+35", "ja"): ["より賢い翻訳：単語が表現の一部なら、両方の意味を表示",
                   "EPUB・TXT・PDFの本に目次",
                   "単語カード：カードへのメモ、翻訳の編集、「もう知っている」、元に戻す矢印",
                   "単語をAnki（発音つきの完成カード）やExcel用のCSVに書き出し",
                   "本の名前の変更、単語と表現を別々に絞り込み",
                   "新しいベータ版の本の言語：スウェーデン語、オランダ語、ウクライナ語、タジク語",
                   "不具合の修正と改善"],
 ("1.1.0+35", "ko"): ["더 똑똑한 번역: 단어가 표현의 일부이면 두 가지 뜻을 모두 표시",
                   "EPUB, TXT, PDF 책의 목차",
                   "플래시카드: 카드 메모, 번역 편집, '이미 알아요', 되돌리기 화살표",
                   "단어를 Anki(발음이 포함된 완성 카드)나 Excel용 CSV로 내보내기",
                   "책 이름 바꾸기, 단어와 표현을 따로 필터링",
                   "새 베타 책 언어: 스웨덴어, 네덜란드어, 우크라이나어, 타지크어",
                   "버그 수정 및 개선"],
 ("1.1.0+35", "ar"): ["ترجمات أذكى: عندما تكون الكلمة جزءًا من تعبير، ترى المعنيين معًا",
                   "فهرس للكتب بصيغ EPUB وTXT وPDF",
                   "البطاقات التعليمية: ملاحظات على البطاقات، وتعديل الترجمات، و«أعرف هذه الكلمة» وسهم للتراجع",
                   "صدّر كلماتك إلى Anki (بطاقات جاهزة مع النطق) أو إلى CSV لبرنامج Excel",
                   "إعادة تسمية الكتب، وتصفية الكلمات والتعبيرات كلٌّ على حدة",
                   "لغات كتب تجريبية جديدة: السويدية والهولندية والأوكرانية والطاجيكية",
                   "إصلاح أخطاء وتحسينات"],
}


def bullets(notes_dir: Path, stem: str, lang: str) -> list:
    if (stem, lang) in EXTRA:
        return EXTRA[(stem, lang)]
    text = (notes_dir / f"release-notes-{stem}.txt").read_text(encoding="utf-8")
    tag = TAGS[lang]
    m = re.search(rf"<{tag}>\n(.*?)</{tag}>", text, re.S)
    if not m:
        sys.exit(f"no <{tag}> block in release-notes-{stem}.txt")
    lines = [l.strip() for l in m.group(1).splitlines() if l.strip()]
    items = [l[1:].strip() for l in lines if l.startswith("•")]
    for a, b in FIXUPS.get(lang, {}).items():
        items = [i.replace(a, b) for i in items]
    if not items:
        sys.exit(f"no bullets for {tag} in release-notes-{stem}.txt")
    return items


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    notes_dir = Path(sys.argv[1]).resolve()
    OUT.mkdir(parents=True, exist_ok=True)
    cur_v, _, cur_date = RELEASES[0]
    for lang, t in T.items():
        date = fmt_date(lang, cur_date)
        fm = "\n".join([
            "---",
            f"title: {t['title']}",
            f"h1: {t['h1']}",
            f"description: {t['description'].format(v=cur_v, date=date)}",
            f"path: {t['path']}",
            f"date: {FIRST_PUBLISHED}",
            f"slogan: {t['slogan']}",
            f"cta: {t['cta']}",
            "short: yes",
            "---",
        ])
        parts = [fm, "", t["intro"].format(v=cur_v, date=date), ""]
        for v, stem, iso in RELEASES:
            parts.append("## " + t["version"].format(v=v, date=fmt_date(lang, iso)))
            parts.append("")
            parts.extend(f"- {b}" for b in bullets(notes_dir, stem, lang))
            parts.append("")
        parts += ["## " + t["how_h"], "", t["how"], "", "## " + t["faq_h"], ""]
        for q, a in t["faq"]:
            parts += [f"### {q}", "", a, ""]
        (OUT / f"{lang}.md").write_text("\n".join(parts), encoding="utf-8")
        print(f"wrote guides/whats-new/{lang}.md")


if __name__ == "__main__":
    main()
