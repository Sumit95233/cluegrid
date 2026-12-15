import re


LINE_PATTERN = re.compile(r"^\[(.*?)\]\s+([^:]+):\s*(.*)$")


def parse_whatsapp(text: str) -> list[dict[str, str]]:
    messages: list[dict[str, str]] = []
    for line in text.splitlines():
        match = LINE_PATTERN.match(line)
        if match:
            messages.append({"timestamp": match.group(1), "sender": match.group(2), "text": match.group(3)})
    return messages
