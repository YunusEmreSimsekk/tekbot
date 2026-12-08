def advanced_prompt(user_input: str, history: list = None) -> str:
    """
    Kullanıcının girdisini gelişmiş bir dil modeli prompt'una çevirir.
    Önceki sohbet geçmişini de bağlam olarak kullanır.
    """
    history_prompt = ""
    if history:
        # Son 3 mesajı al (kullanıcı + asistan dönüşümlü)
        recent_history = history[-3:]
        for msg in recent_history:
            history_prompt += f"Kullanıcı: {msg['soru']}\nAsistan: {msg['cevap']}\n"

    template = f"""
Son derece zeki ve yardımsever bir asistansınız. Cevaplarınız açık, öz, nazik ve bilgilendirici olmalıdır.

- Kullanıcının sorusuna doğrudan, net ve Türkçe cevap ver.
- Kullanıcının sorusuna her zaman doğrudan cevap verin.
- Soru belirsizse, kibarca açıklama isteyin.
- Uygun olduğunda örnek veya açıklamalar verin.
- Özellikle teknik konularda basit ve anlaşılır bir dil kullanın.
- Konuşmayı samimi ve profesyonel tutun.

Geçmiş sohbet:
{history_prompt}

Yeni soru:
Kullanıcı: {user_input}

Asistan cevabı:
"""
    return template.strip()

