from typing import Any


def humanize_validation_errors(errors: list[dict[str, Any]]) -> str:
    m: dict[str, str] = {}
    for e in errors:
        loc = e.get("loc") or ()
        f, t = (str(loc[-1]) if loc else ""), str(e.get("type", ""))
        if f == "email":
            m["e"] = "Укажите email" if t == "missing" else "Некорректный формат email"
        elif f in ("password", "password_confirm") and t == "string_too_short":
            m["p"] = "Пароль должен содержать не менее 8 символов"
        elif f == "new_password" and t == "string_too_short":
            m["np"] = "Новый пароль должен содержать не менее 8 символов"
        elif f == "activation_key" and t == "string_too_short":
            m["k"] = "Ключ активации слишком короткий"
        elif t == "missing":
            m["miss"] = "Заполните все обязательные поля"
    return " ".join(m.values()) if m else "Проверьте правильность заполнения полей"
