# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import streamlit as st
import matplotlib.pyplot as plt

# --- 1. VERİ YAPILARI ---

# Tip isimleri
type_names = {
    1: "Tip 1: Reformcu / Mükemmeliyetçi",
    2: "Tip 2: Yardımcı",
    3: "Tip 3: Başarılı",
    4: "Tip 4: Bireyci",
    5: "Tip 5: Araştırmacı",
    6: "Tip 6: Sadık",
    7: "Tip 7: Hevesli",
    8: "Tip 8: Meydan Okuyan",
    9: "Tip 9: Barışçı"
}

# Cevap seçenekleri
options = [
    "1 → Neredeyse Hiç",
    "2 → Nadiren",
    "3 → Bazen",
    "4 → Sıklıkla",
    "5 → Neredeyse Her Zaman"
]

# Sorular
questions = {
    1: [
        "Kendimi hata yaptığımda çok eleştiririm.",
        "Doğru ve yanlış konusunda güçlü bir içgüdüm vardır.",
        "Mükemmellik için çok çaba gösteririm.",
        "Disiplinli ve adil davranmaktan gurur duyarım.",
        "Kişisel bütünlük benim için çok önemlidir.",
        "Genellikle mantıklı düşünürüm, duygusal değilim.",
        "Çok ciddi olabilirim ve eğlenmeyi unuturum.",
        "Kendimi en çok ben eleştiririm.",
        "Bir şeyin yanlış olduğunu hemen fark ederim.",
        "İşlerimi mükemmel yapmaya çalışırım.",
        "Düzenli ve dakik olmayı çok önemserim.",
        "Ahlak kuralları benim için çok değerlidir.",
        "Sorunları ve eksikleri çabuk görürüm.",
        "Detayların doğru olmasını isterim.",
        "Stresli zamanlarda katı ve talepkar olurum.",
        "Rahatken daha anlayışlı ve kabul edici olurum.",
        "Başkaları tarafından yanlış anlaşılmaktan korkarım.",
        "Affetmek bana zor gelir.",
        "Her şeyi siyah-beyaz görürüm, gri alanları kabul etmekte zorlanırım.",
        "Yanlış olduğumu kabul etmek bana zor gelir."
    ],
    2: [
        "İlişkiler hayatımın en önemli parçasıdır.",
        "Başkalarına yardım etmekten ve onları mutlu etmekten keyif alırım.",
        "Hayır demek bana zor gelir.",
        "Vermek bana almaktan daha kolay gelir.",
        "İnsanlarla yakın olmak isterim.",
        "Başkalarının bana ihtiyaç duymasını severim.",
        "Dışa dönük ve sıcakkanlı bir yapım vardır.",
        "Olumsuz duygularımı pek göstermem.",
        "Takdir edilmek beni çok motive eder.",
        "Başkalarının bana bağımlı olmasını severim.",
        "Sevdiğimi söylemek ve duymak benim için önemlidir.",
        "İnsanlar bana sorunlarını rahatça anlatır.",
        "İlişkilerimi korumak için çok çaba gösteririm.",
        "Stresli zamanlarda talepkar olurum.",
        "Rahatken sevgi dolu ve destekleyici olurum.",
        "İnsanları kolayca severim.",
        "Takdir görmediğimde üzülürüm.",
        "Yardım ederken kendimi iyi hissederim.",
        "Sevilmek ve bağlantı kurmak benim için önemlidir.",
        "Endişelendiğimde fazla fedakar olurum."
    ],
    3: [
        "Kendimi iyi tanıtır ve pazarlarım.",
        "Birden fazla işi aynı anda yapmayı severim.",
        "Başarılı olmayı ve öne çıkmayı isterim.",
        "Çalışmak ve üretken olmak benim için önemlidir.",
        "Hedeflerime odaklanırım.",
        "İyi görünmeye ve iyi izlenim bırakmaya önem veririm.",
        "Rekabetten önce harekete geçmeyi tercih ederim.",
        "İnsanlarla birlikte olmayı severim.",
        "En etkili yolu bulmakta iyiyim.",
        "Bazen fazla söz veririm.",
        "Duygularımı pek göstermem.",
        "Rekabet etmek beni motive eder.",
        "Kariyerimde zirveye çıkmayı isterim.",
        "Stresli zamanlarda kendimi fazla överim.",
        "Rahatken dürüst ve çekici olurum.",
        "Olumsuz duyguları işe engel görürüm.",
        "Yeni durumlara kolay uyum sağlarım.",
        "Başarılı insanları desteklerim.",
        "En iyisi olmaya çalışırım.",
        "Başarı ile motive olurum."
    ],
    4: [
        "Yaratıcı bir yapım vardır.",
        "Kendimi başkalarından farklı hissederim.",
        "Melankolik ruh hallerim olur.",
        "Çok hassas bir insanım.",
        "Hayatımda bir şey eksikmiş gibi hissederim.",
        "Başkalarının başarılarına kıskançlık duyabilirim.",
        "Yaratıcılığımı ifade etmekten hoşlanırım.",
        "Yanlış anlaşıldığımda içe kapanırım.",
        "Romantik bir yapım vardır.",
        "Hayal kurmayı severim.",
        "Benzersiz şeylere sahip olmayı isterim.",
        "Yoğun deneyimlere çekilirim.",
        "Stresli zamanlarda huysuz olurum.",
        "Rahatken şefkatli ve destekleyici olurum.",
        "Eleştiriye çok duyarlıyım.",
        "Hayatın anlamını düşünürüm.",
        "Sıradan olmaktan kaçınırım.",
        "İyi zevklere önem veririm.",
        "Bazen dramatik davranırım.",
        "Duyguları anlamayı önemli bulurum."
    ],
    5: [
        "Duygusal ortamlardan rahatsız olurum.",
        "Analiz yapmakta ve araştırmakta iyiyim.",
        "İçe dönük ve utangaç olabilirim.",
        "Fikirlerimi duygulardan daha kolay ifade ederim.",
        "Konuşmadan önce düşünürüm.",
        "Çatışmalardan kaçınırım.",
        "Yalnız çalışmaktan zevk alırım.",
        "Eleştiriye duyarlıyım ama göstermem.",
        "Bağımsız olmayı severim.",
        "Özel hayatımı paylaşmayı pek sevmem.",
        "Düşüncelerim karmaşık olabilir.",
        "Zamanımı ve alanımı kontrol etmek isterim.",
        "Bilgisiz davranışlardan rahatsız olurum.",
        "Her konuda fikrim vardır.",
        "Benzer ilgi alanları olan insanlarla sosyalleşirim.",
        "Stresli zamanlarda mesafeli olurum.",
        "Rahatken objektif ve içgörülü olurum.",
        "Entellektüel tartışmalara girebilirim.",
        "Yalnız çalışmayı tercih ederim.",
        "Kararları mantıkla alırım."
    ],
    6: [
        "Sorumluluk bilincim yüksektir.",
        "Her ihtimale hazırlıklı olmaya çalışırım.",
        "Başkalarının niyetlerinden şüphe ederim.",
        "Karar vermekte zorlanırım.",
        "Güvenlik benim için önemlidir.",
        "Kendi kararlarımdan şüphe duyarım.",
        "Gruba ait olmayı önemserim.",
        "Her şeyin yoluna gireceğine inanırım ama endişelenirim.",
        "Aile ve arkadaşlarım bana destek olur.",
        "Küçük sorunlara fazla tepki verebilirim.",
        "Yeni insanlara hemen güvenmem.",
        "Tehlikeleri önceden fark ederim.",
        "Stresli zamanlarda kaygılı olurum.",
        "Rahatken sıcak ve sadık olurum.",
        "Kaygılı olduğumda kontrolcü olurum.",
        "Rahatken dostça davranırım.",
        "İlişkilerde bağlılığa güvenmekte zorlanırım.",
        "Korkumu yenmek için çaba gösteririm.",
        "Çoğu insandan daha fazla endişelenirim.",
        "Güvenlik ve destekle motive olurum."
    ],
    7: [
        "Hayattan keyif almayı önemserim.",
        "Neşeli ve konuşkan bir yapım vardır.",
        "Seçeneklerimi açık tutmayı severim.",
        "Çok arkadaşım vardır.",
        "Yeni ve heyecan verici şeyler severim.",
        "İyimser bir insanım.",
        "Eğlendirmeyi ve güldürmeyi severim.",
        "Çok enerjik olabilirim.",
        "Farklı şeyler denemekten hoşlanırım.",
        "Sıkılmaktan nefret ederim.",
        "Aşırıya kaçabilirim.",
        "Kısıtlanmaktan rahatsız olurum.",
        "Stresli zamanlarda disiplinsiz olurum.",
        "Rahatken eğlenceli ve hayalperest olurum.",
        "Sevdiğim işte çok üretken olurum.",
        "Acıdan kaçınırım.",
        "Yeterli zaman olmaması beni üzür.",
        "Olumsuz insanlardan hoşlanmam.",
        "Planları hemen uygulamak isterim.",
        "Heyecan ve mutlulukla motive olurum."
    ],
    8: [
        "İstediklerim için mücadele ederim.",
        "Cesur ve lider bir yapım vardır.",
        "Bağımsız ve güçlü olmayı severim.",
        "Kararsız insanlardan sabırsızlanırım.",
        "Rekabet etmeyi ve kazanmayı severim.",
        "Sevdiklerimi korurum.",
        "Kontrolü elimde tutmayı severim.",
        "Güven kazanmak gerekir.",
        "Risk almaktan hoşlanırım.",
        "Sıkı çalışırım.",
        "Meydan okumayı severim.",
        "Saygı duyulmayı tercih ederim.",
        "Grupta liderlik yaparım.",
        "Doğrudan konuşurum.",
        "Stresli zamanlarda kontrolcü olurum.",
        "Rahatken enerjik ve yardımcı olurum.",
        "Duygularımı pek göstermem.",
        "Güvendiğimde hassas olurum.",
        "Eğlenceye düşkün olabilirim.",
        "Kendimi korumakla motive olurum."
    ],
    9: [
        "Çatışmadan kaçınırım.",
        "Rahat ve iyimser bir yapım vardır.",
        "İyi bir dinleyiciyim.",
        "Ertelemeye meyilliyim.",
        "Rutinlerden hoşlanırım.",
        "Karar vermekte zorlanırım.",
        "Yapı ve rutin bana yardımcı olur.",
        "Detayları unutabilirim.",
        "Öfkemi pek göstermem.",
        "Dinlenmeyi severim.",
        "Evde vakit geçirmekten hoşlanırım.",
        "Uyum ararım.",
        "Dırdır edilmekten hoşlanmam.",
        "Önemsiz işlerle oyalanırım.",
        "Stresli zamanlarda inatçı olurum.",
        "Rahatken sabırlı ve açık fikirli olurum.",
        "Başkalarını memnun etmeye çalışırım.",
        "Çok karar vermek beni yorar.",
        "Herkesle iyi geçinirim.",
        "Huzur ve uyumla motive olurum."
    ]
}

# Enneagram Verileri
enneagram_data = {
    1: {
        "title": "Tip 1: Reformcu",
        "role": "Mükemmeliyetçi, Düzenleyici",
        "fear": "Hata yapmak, yozlaşmak, kusurlu olmak.",
        "desire": "Bütünlük içinde olmak, doğruyu yapmak.",
        "stress": 4, "growth": 7,
        "desc": "Sen dünyayı düzeltmeye çalışan, yüksek standartları olan bir idealistsin.",
        "strengths": ["Disiplinli", "Adil", "Detaycı", "Güvenilir", "Etik"],
        "weaknesses": ["Yargılayıcı", "Esnek olmayan", "Aşırı eleştirel", "Kaygılı"],
        "work_style": "Yapılandırılmış, net kuralları olan ve kalitenin önemsendiği işlerde parlarsın. Dağınıklığa tahammülün yoktur.",
        "relationship_style": "İlişkilerde dürüstlük ve sadakat ararsın. Partnerini de 'düzeltmeye' çalışmak en büyük tuzağındır.",
        "danger_signals": ["Sürekli başkalarının hatalarını düzeltme ihtiyacı.", "Dinlenmeyi suçluluk olarak görme.", "Öfkeyi bastırıp diş sıkma."],
        "prescription": [
            "Hata Yapma İzni: Haftada bir kez bilerek, önemsiz bir hata yap ve düzeltme (örn: bulaşığı tezgahta bırak).",
            "Gri Alanlar: Her şey siyah-beyaz değildir. Bir konuda 'belki' demeyi dene.",
            "İç Eleştirmenle Konuş: İçindeki o sert sesi duyduğunda ona 'Teşekkürler ama şu an buna ihtiyacım yok' de."
        ]
    },
    2: {
        "title": "Tip 2: Yardımcı",
        "role": "Şefkatli, İlgi Gösteren",
        "fear": "Sevilmemek, istenmemek.",
        "desire": "Sevilmek, ihtiyaç duyulmak.",
        "stress": 8, "growth": 4,
        "desc": "Başkalarının ihtiyaçlarını kendi ihtiyaçlarının önüne koyan bir fedakarsın.",
        "strengths": ["Empatik", "Cömert", "Sıcakkanlı", "Sezgileri güçlü"],
        "weaknesses": ["Hayır diyememek", "Manipülatif olabilmek", "Alınganlık"],
        "work_style": "İnsan odaklı, takım çalışmasına dayalı ve takdir gördüğün ortamlarda çalışmalısın.",
        "relationship_style": "Partnerinin ihtiyaçlarını o söylemeden anlarsın. Ancak karşılığını göremezsen küsersin.",
        "danger_signals": ["Kendini tükenmiş hissetmek ama hala yardım etmeye çalışmak.", "Aşırı sahiplenici davranmak."],
        "prescription": [
            "Sınır Koyma: Bir hafta boyunca istemediğin 3 şeye 'Hayır' de ve açıklama yapma.",
            "Kendi İhtiyaçların: Her gün kendine 'Şu an BEN ne istiyorum?' diye sor.",
            "Doğrudan İletişim: İhtiyaçlarını dolaylı yoldan (ima ederek) değil, net cümlelerle ifade et."
        ]
    },
    3: {
        "title": "Tip 3: Başarılı",
        "role": "Odaklı, Performansçı",
        "fear": "Değersiz olmak, başarısızlık.",
        "desire": "Değerli hissetmek, hayranlık uyandırmak.",
        "stress": 9, "growth": 6,
        "desc": "Başarıyı kimliğinin bir parçası yapmış, hedeflerle beslenen birisin.",
        "strengths": ["Verimli", "Motive edici", "Adapte olabilir", "Karizmatik"],
        "weaknesses": ["İşkoliklik", "Rekabetçilik", "Duygulardan kaçış", "İmaj odaklılık"],
        "work_style": "Hedeflerin net olduğu, performansın ölçüldüğü ve yükselme şansı olan yerler sana göredir.",
        "relationship_style": "İlişkiyi de bir 'proje' gibi görebilirsin. Duygusal derinleşmekten korkabilirsin.",
        "danger_signals": ["Tükenmişlik (Burnout) sendromu.", "Başarısızlık korkusuyla yalan söylemek.", "Duygularını hissetmemek."],
        "prescription": [
            "Durma Egzersizi: Günde 15 dakika hiçbir şey üretmeden sadece dur.",
            "Maskesiz Olmak: Güvendiğin birine 'Şu an kendimi yetersiz hissediyorum' itirafında bulun.",
            "Hobi Edin: İçinde rekabet olmayan, sadece keyif için yaptığın bir hobi bul."
        ]
    },
    4: {
        "title": "Tip 4: Bireyci",
        "role": "Romantik, Özgün",
        "fear": "Kimliksiz veya önemsiz olmak.",
        "desire": "Kendini bulmak, eşsiz olmak.",
        "stress": 2, "growth": 1,
        "desc": "Derin duygulara sahip, anlaşılmadığını hisseden hassas birisin.",
        "strengths": ["Yaratıcı", "Otantik", "Duygusal derinlik", "Estetik algı"],
        "weaknesses": ["Melankoliye bağımlılık", "Kıskançlık", "Aşırı alınganlık"],
        "work_style": "Yaratıcılığını kullanabildiğin, rutin olmayan ve duygusal ifadenin bastırılmadığı işler.",
        "relationship_style": "Derin, tutkulu ve ruhsal bir bağ ararsın. Sıradanlık seni boğar.",
        "danger_signals": ["Depresif ruh haline sıkışıp kalmak.", "Her şeyi kişisel algılamak.", "Gerçek hayattan kopup hayale sığınmak."],
        "prescription": [
            "Rutin Oluştur: İlham gelmesini bekleme, disiplinle çalış (Tip 1'e git).",
            "Bedenle Bağ Kur: Duygular çok yoğunlaştığında yürüyüş yap veya spor yap.",
            "Kıskançlık Yönetimi: Başkalarında imrendiğin özelliklerin aslında kendi potansiyelin olduğunu fark et."
        ]
    },
    5: {
        "title": "Tip 5: Araştırmacı",
        "role": "Gözlemci, Uzman",
        "fear": "İşe yaramaz veya yetersiz olmak.",
        "desire": "Yetkin olmak, dünyayı anlamak.",
        "stress": 7, "growth": 8,
        "desc": "Enerjisini korumaya çalışan, mahremiyetine düşkün bir zihinsin.",
        "strengths": ["Analitik", "Objektif", "Soğukkanlı", "Bilgili"],
        "weaknesses": ["Sosyal izolasyon", "Duygusal kopukluk", "Cimrilik (zaman/enerji)"],
        "work_style": "Kendi alanının olduğu, kesintiye uğramadığın, uzmanlık gerektiren işler.",
        "relationship_style": "Bağımsızlığına saygı duyulmasını istersin. Aşırı duygusal talepler seni kaçırır.",
        "danger_signals": ["İnsanlardan tamamen kopmak.", "Fiziksel ihtiyaçları (yemek, uyku) ihmal etmek."],
        "prescription": [
            "Eyleme Geç: Sadece okuma/izleme, öğrendiğin bir şeyi uygula (Tip 8'e git).",
            "Duygusal Risk: Bir arkadaşına bir hissini veya endişeni aç.",
            "Beden Farkındalığı: Zihninden çıkıp bedenine dönmek için yoga veya nefes egzersizi yap."
        ]
    },
    6: {
        "title": "Tip 6: Sadık",
        "role": "Sorgulayıcı, Güvenilir",
        "fear": "Desteksiz ve güvensiz kalmak.",
        "desire": "Güvende olmak, desteklenmek.",
        "stress": 3, "growth": 9,
        "desc": "Her senaryoyu düşünen, tetikte, sadık ama şüpheci birisin.",
        "strengths": ["Sorumlu", "Sadık", "Problem çözücü", "Hazırlıklı"],
        "weaknesses": ["Paranoya", "Kararsızlık", "Aşırı kaygı", "Pesimizm"],
        "work_style": "Risk analizinin önemli olduğu, ekip ruhunun bulunduğu güvenli ortamlar.",
        "relationship_style": "Güven en önemli şeydir. Güvendiğinde sonuna kadar sadıksındır.",
        "danger_signals": ["Sürekli en kötü senaryoyu düşünmek.", "Otoriteye aşırı bağımlılık veya aşırı isyan."],
        "prescription": [
            "Düşünceyi Durdur: 'Ya şöyle olursa?' döngüsüne girdiğinde 'Olasılık değil, gerçeğe odaklan' de.",
            "Kendi Rehberin: Karar verirken başkasına sorma, içgüdüne güven.",
            "Gevşeme: Fiziksel olarak gerginliğini atmak için meditasyon yap."
        ]
    },
    7: {
        "title": "Tip 7: Hevesli",
        "role": "Maceracı, Vizyoner",
        "fear": "Acı çekmek, yoksun kalmak.",
        "desire": "Mutlu olmak, tatmin olmak.",
        "stress": 1, "growth": 5,
        "desc": "Acıdan kaçıp hazza koşan, zihni sürekli yeni projelerle meşgul birisin.",
        "strengths": ["İyimser", "Enerjik", "Yaratıcı", "Hızlı öğrenen"],
        "weaknesses": ["Odaklanma sorunu", "Maymun iştahlılık", "Sözünü tutamama"],
        "work_style": "Çeşitlilik sunan, seyahat içeren, rutini olmayan hızlı tempolu işler.",
        "relationship_style": "Eğlenceli ve spontane bir partnersin. Ancak ilişki ciddileşince kısıtlanmış hissedebilirsin.",
        "danger_signals": ["Sürekli plan yapıp hiçbirini bitirememek.", "Olumsuz duygulardan kaçmak için aşırı tüketim."],
        "prescription": [
            "Tek Şey: Bir projeyi bitirmeden diğerine başlama.",
            "Negatifte Kal: Üzüntü veya sıkıntı geldiğinde hemen telefonuna sarılma, o duyguda 5 dakika kal.",
            "Derinleş: Bir konuda yüzeysel bilgi yerine uzmanlaşmayı dene (Tip 5'e git)."
        ]
    },
    8: {
        "title": "Tip 8: Meydan Okuyan",
        "role": "Lider, Koruyucu",
        "fear": "Zarar görmek, kontrol edilmek.",
        "desire": "Kendini korumak, kontrol etmek.",
        "stress": 5, "growth": 2,
        "desc": "Güçlü, iradeli ve kontrolü elinde tutan doğal bir lidersin.",
        "strengths": ["Cesur", "Adil", "Doğrudan", "Koruyucu"],
        "weaknesses": ["Baskıcı", "Öfke kontrolsüzlüğü", "İntikamcı"],
        "work_style": "İnisiyatif alabildiğin, liderlik yapabildiğin ve otonominin olduğu yerler.",
        "relationship_style": "Tutkulu ve koruyucusundur. Ancak güç savaşına girmemeye dikkat etmelisin.",
        "danger_signals": ["İnsanları düşman gibi görmek.", "Duygusal olarak tamamen kapanmak."],
        "prescription": [
            "Kırılganlık: Güvendiğin birine zayıf bir yanını göster, dünya yıkılmaz.",
            "Dinleme: Bir tartışmada karşıdakinin sözünü kesmeden, cevabı düşünmeden sadece dinle.",
            "Merhamet: Gücünü başkalarını ezmek için değil, yükseltmek için kullan (Tip 2'ye git)."
        ]
    },
    9: {
        "title": "Tip 9: Barışçı",
        "role": "Uzlaştırıcı, Diplomat",
        "fear": "Çatışma, ayrılık.",
        "desire": "İç huzur, denge.",
        "stress": 6, "growth": 3,
        "desc": "Uyum arayan, çatışmadan kaçınan sakin bir limansın.",
        "strengths": ["Sabırlı", "Kabul edici", "İyi dinleyici", "Arabulucu"],
        "weaknesses": ["Erteleme", "İnatçılık", "Kendi isteklerini yok sayma"],
        "work_style": "Rekabetin düşük olduğu, uyumlu ve huzurlu ofis ortamları.",
        "relationship_style": "Uyumlu ve destekleyicisin. Ancak sorunları halı altına süpürme eğilinin var.",
        "danger_signals": ["Pasif-agresif davranışlar.", "Önemli kararları sürekli ertelemek."],
        "prescription": [
            "Önceliklendir: Bugün yapman gereken EN ÖNEMLİ tek işi seç ve bitir (Tip 3'e git).",
            "Ben Dili: 'Fark etmez' deme. Küçük konularda bile (ne yiyeceğiniz gibi) tercihini söyle.",
            "Öfke İyidir: Öfke bir enerji kaynağıdır, onu bastırmak yerine seni harekete geçirmesine izin ver."
        ]
    }
}

# Kanat açıklamaları
wing_descriptions = {
    "1w9": "9 kanadı sana daha sakin, kabul edici ve rahat bir enerji katar. Mükemmeliyetçiliğin daha içe dönük ve filozofik olur. Olaylara daha geniş bakış açısıyla yaklaşırsın, daha az öfkelenirsin. Bu kanat seni daha barışçı ve huzurlu yapar, katılığını yumuşatır.",
    "1w2": "2 kanadı seni daha dışa dönük, yardımsever ve duygusal yapar. Mükemmeliyetçiliğin başkalarını geliştirmeye yönelir. Arkadaşlarına rehberlik etmekten hoşlanırsın. Bu kanat seni daha sıcak ve insan odaklı kılar.",
    "2w1": "1 kanadı sana daha prensipli ve idealist bir yan katar. Yardımseverliğin daha yapılandırılmış ve etik olur. Doğru olduğuna inandığın şekilde yardım edersin. Bu kanat seni daha disiplinli ve sorumlu yapar.",
    "2w3": "3 kanadı seni daha karizmatik, başarılı ve sosyal yapar. Yardımseverliğin daha görünür ve takdir toplamak ister. Grup içinde popüler olabilirsin. Bu kanat seni daha hırslı ve dışa dönük kılar.",
    "3w2": "2 kanadı seni daha sıcakkanlı ve ilişkisel yapar. Başarı odaklılığın insanlara yardım etme ve sevilme üzerine kurulur. Bu kanat seni daha empati dolu ve destekleyici yapar.",
    "3w4": "4 kanadı sana daha derin, yaratıcı ve bireysel bir tat katar. Başarıların daha özgün ve sanatsal olur. Kendini farklı göstermek istersin. Bu kanat seni daha duygusal ve otantik kılar.",
    "4w3": "3 kanadı seni daha hırslı, dışa dönük ve performans odaklı yapar. Bireyselliğin daha gösterişli ve başarıyla desteklenir. Bu kanat seni daha motive ve sosyal kılar.",
    "4w5": "5 kanadı sana daha analitik, yalnız ve derin düşünceli bir yan katar. Duygusal derinliğin zihinsel analizle birleşir. Bu kanat seni daha içe dönük ve gözlemci yapar.",
    "5w4": "4 kanadı seni daha duygusal, yaratıcı ve bireysel yapar. Araştırmacılığın daha sanatsal ve iç dünyasına dönük olur. Bu kanat seni daha hassas ve hayalperest kılar.",
    "5w6": "6 kanadı sana daha pratik, sorumlu ve kaygılı bir enerji verir. Araştırmaların daha güvenlik ve hazırlık odaklı olur. Bu kanat seni daha planlı ve güvenilir yapar.",
    "6w5": "5 kanadı seni daha bağımsız, analitik ve mesafeli yapar. Sadakatin daha zihinsel ve gözlemci olur. Bu kanat seni daha objektif kılar.",
    "6w7": "7 kanadı seni daha iyimser, sosyal ve maceracı yapar. Kaygıların daha eğlenceli yollarla yönetilir. Bu kanat seni daha neşeli ve esnek kılar.",
    "7w6": "6 kanadı seni daha sadık, sorumlu ve planlı yapar. Hevesliliğin daha gerçekçi ve grup odaklı olur. Bu kanat seni daha güvenilir kılar.",
    "7w8": "8 kanadı seni daha güçlü, kararlı ve lider yapar. Macera arayışın daha cesur ve kontrolcü olur. Bu kanat seni daha iddialı kılar.",
    "8w7": "7 kanadı seni daha neşeli, enerjik ve maceracı yapar. Güçlülüğün daha eğlenceli ve spontan olur. Bu kanat seni daha dışa dönük kılar.",
    "8w9": "9 kanadı seni daha sakin, kabul edici ve koruyucu yapar. Liderliğin daha barışçı ve dengeli olur. Bu kanat seni daha huzurlu kılar.",
    "9w8": "8 kanadı seni daha güçlü, kararlı ve koruyucu yapar. Barışçılığın daha sınır koyucu olur. Bu kanat seni daha iddialı kılar.",
    "9w1": "1 kanadı seni daha prensipli, idealist ve eleştirel yapar. Uyum arayışın daha etik ve doğru odaklı olur. Bu kanat seni daha disiplinli kılar."
}

# --- 2. UYGULAMA MANTIĞI ---

# Session state başlatma
if 'current_page' not in st.session_state:
    st.session_state.current_page = 0
    st.session_state.answers = {t: [None] * 20 for t in range(1, 10)}

# Giriş ekranı
if st.session_state.current_page == 0:
    st.markdown("<h1 style='text-align: center;'>🎓 ENNEAGRAM KİŞİLİK TESTİ 🎓</h1>", unsafe_allow_html=True)
    st.markdown("""
    <p style='text-align: center; font-size: 18px;'>Bu test sana kendini daha iyi tanıma fırsatı veriyor. Toplam 180 soru var, 9 bölümde.</p>
    
    **Cevap seçenekleri:**
    - 1 → Neredeyse Hiç
    - 2 → Nadiren
    - 3 → Bazen
    - 4 → Sıklıkla
    - 5 → Neredeyse Her Zaman
    
    **İpuçları:**
    - İlk aklına geleni seç, fazla düşünme.
    - Dürüst ol, sonuç daha doğru olur.
    - Rahat ol ve eğlen! 😊
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("Teste Başla", type="primary", use_container_width=True):
            st.session_state.current_page = 1
            st.rerun()

# Test ekranları (1-9)
elif st.session_state.current_page in range(1, 10):
    typ = st.session_state.current_page
    st.markdown(f"<h2 style='text-align: center;'>{type_names[typ]} Bölümü (20 soru)</h2>", unsafe_allow_html=True)
    
    progress_value = typ / 9
    st.progress(progress_value, text=f"İlerleme: {typ}/9 bölüm tamamlandı")
    
    st.info("Lütfen her soruyu dürüstçe cevapla. Cevaplarını değiştirebilirsin.")
    
    for i, question in enumerate(questions[typ]):
        key = f"q_{typ}_{i}"
        current_answer = st.session_state.answers[typ][i]
        index = current_answer - 1 if current_answer is not None else None
        
        answer = st.radio(
            f"**Soru {i+1}:** {question}",
            options=options,
            index=index,
            key=key
        )
        if answer:
            value = int(answer.split(" → ")[0])
            st.session_state.answers[typ][i] = value
    
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("İleri →", type="primary", use_container_width=True):
            if all(a is not None for a in st.session_state.answers[typ]):
                if typ < 9:
                    st.session_state.current_page += 1
                else:
                    st.session_state.current_page = 10
                st.rerun()
            else:
                st.error("Bu bölümdeki tüm soruları cevaplamalısın!")

# Sonuç ekranı
elif st.session_state.current_page == 10:
    st.markdown("<h2 style='text-align: center; color: #2E8B57;'>🎉 TEBRİKLER! TESTİ TAMAMLADIN 🎉</h2>", unsafe_allow_html=True)
    
    # Skor hesaplama
    scores = {t: sum(a or 0 for a in st.session_state.answers[t]) for t in range(1, 10)}
    normalized = {t: round(scores[t] / 100 * 100, 1) for t in range(1, 10)}
    
    main_type = max(scores, key=scores.get)
    main_score = normalized[main_type]
    
    if main_type == 1:
        wings = [9, 2]
    elif main_type == 9:
        wings = [8, 1]
    else:
        wings = [main_type - 1, main_type + 1]
    
    wing_type = max(wings, key=lambda w: normalized[w])
    wing_score = normalized[wing_type]
    
    if wing_score > main_score * 0.7:
        full_type = f"{main_type}w{wing_type}"
    else:
        full_type = f"{main_type} (saf tip)"
    
    # Grafik
    fig, ax = plt.subplots(figsize=(12, 8))
    type_labels = [type_names[t].split(':')[1].strip() for t in range(1, 10)]
    values = [normalized[t] for t in range(1, 10)]
    colors = ['#FF4444' if t == main_type else '#FF8844' if t == wing_type else '#88CCFF' for t in range(1, 10)]
    
    bars = ax.bar(type_labels, values, color=colors)
    ax.set_ylabel('Puan (%)', fontsize=14)
    ax.set_title(f'Enneagram Sonuçların – Baskın Tip: {full_type}', fontsize=16)
    ax.set_ylim(0, 100)
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{height}%',
                ha='center', fontweight='bold', fontsize=12)
    
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    st.pyplot(fig)
    
    # Rapor
    data = enneagram_data[main_type]
    wing_key = full_type.split(' (saf tip)')[0].strip()
    wing_desc = wing_descriptions.get(wing_key, "Kanadın dengeli.")
    
    st.markdown(f"<p style='font-size: 18px; text-align: center;'><b>{data['desc']}</b> Bu tanım sana uyuyor mu?</p>", unsafe_allow_html=True)
    
    st.markdown(f"<h3 style='color: #2E8B57;'>Baskın Tipin: {data['title']} ({main_score}% puan)</h3>", unsafe_allow_html=True)
    st.markdown(f"<h3 style='color: #2E8B57;'>Tam Tipin (Kanatla Birlikte): {full_type}</h3>", unsafe_allow_html=True)
    
    st.markdown("### Kanat Nedir ve Senin Kanadın Ne Anlama Geliyor?")
    st.markdown(f"""
    Kanat, baskın tipine komşu olan tiptir ve kişiliğine ek bir boyut katar. Kanadın Tip {wing_type} ({wing_score}% puan). 
    Bu kanat, ana tipini yumuşatır veya güçlendirir. Kanat puanı yüksekse bu özellikler daha belirgin olur.
    """)
    st.markdown(f"**Detaylı Kanat Etkisi:** {wing_desc}")
    
    st.success("#### Güçlü Yönlerin (Süper Güçlerin!):")
    for s in data['strengths']:
        st.markdown(f"- {s} – Bu özellik seni özel ve başarılı kılıyor.")
    
    st.warning("#### Gelişim Alanların (Herkesin Var, Sen Yalnız Değilsin):")
    for w in data['weaknesses']:
        st.markdown(f"- {w} – Bu alanları geliştirmek seni daha dengeli yapacak.")
    
    st.info(f"**Okul ve İş Tarzın:** {data['work_style']}")
    st.info(f"**İlişki ve Arkadaşlık Tarzın:** {data['relationship_style']}")
    
    st.error("#### Dikkat Etmen Gereken Sinyaller (Tükenmişlik İşaretleri):")
    for d in data['danger_signals']:
        st.markdown(f"- {d}")
    
    st.success("#### Kişisel Gelişim Reçeten (Sana Özel Öneriler):")
    for p in data['prescription']:
        st.markdown(f"- {p}")
    
    st.markdown(f"""
    **Stres ve Büyüme Yönün:** Stres altında Tip {data['stress']} gibi davranabilirsin. Büyüme yolunda ise Tip {data['growth']} özelliklerini kazanırsın. 
    Her gün küçük bir adım atarak büyüme yönüne yaklaş.
    
    **Son Söz:** Bu test bir ayna gibi – seni yansıtıyor ama seni tanımlamıyor. Sen zaten çok değerli ve özelsin. 🌟
    """)
    
    if st.button("Testi Baştan Başlat"):
        st.session_state.current_page = 0
        st.session_state.answers = {t: [None] * 20 for t in range(1, 10)}
        st.rerun()

