import re
import pandas as pd


def preprocess(data):
    # Match Android and iOS WhatsApp export timestamps.
    pattern = re.compile(
        r'^[ \t]*[\u200e\u200f\ufeff]*\[?'
        r'(?P<date>\d{1,2}[/. -]\d{1,2}[/. -]\d{2,4})'
        r',[ \t]*(?P<time>\d{1,2}:\d{2}(?::\d{2})?'
        r'(?:[ \t\u202f]*(?:AM|PM))?)'
        r'(?:\][ \t]*|[ \t]+-[ \t]+)',
        re.MULTILINE | re.IGNORECASE
    )

    matches = list(pattern.finditer(data))
    if not matches:
        raise ValueError("No valid WhatsApp timestamps found. Check the chat export format.")

    rows = []
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(data)
        date_text = match.group('date').replace('.', '/').replace('-', '/').replace(' ', '/')
        time_text = re.sub(r'\s+', ' ', match.group('time')).strip().upper()
        rows.append({
            'user_message': data[match.end():end].rstrip('\r\n'),
            'date': f'{date_text}, {time_text}'
        })

    df = pd.DataFrame(rows)

    # Parse each timestamp independently; supports seconds and AM/PM.
    def parse_date(value):
        date_part, time_part = value.split(', ', 1)
        dayfirst = True
        parts = date_part.split('/')
        if int(parts[1]) > 12 and int(parts[0]) <= 12:
            dayfirst = False
        return pd.to_datetime(
            f'{date_part} {time_part}',
            dayfirst=dayfirst,
            errors='coerce'
        )

    df['date'] = pd.to_datetime(df['date'].map(parse_date), errors='coerce')
    df = df.dropna(subset=['date']).reset_index(drop=True)
    if df.empty:
        raise ValueError("No valid dates could be parsed from this chat export.")

    # Separate users and messages — supports multi-word usernames
    users = []
    messages = []

    for message in df['user_message']:
        # Match "Name Name Name: message" — greedy match up to first colon+space
        entry = re.split(r'^(.+?):\s', message, maxsplit=1)
        if len(entry) > 2:
            users.append(entry[1].strip())
            messages.append(entry[2])
        else:
            users.append('group_notification')
            messages.append(entry[0])

    df['user'] = users
    df['message'] = messages
    df.drop(columns=['user_message'], inplace=True)

    # Time features
    df['year']      = df['date'].dt.year
    df['month_num'] = df['date'].dt.month
    df['month']     = df['date'].dt.month_name()
    df['only_date'] = df['date'].dt.date
    df['day']       = df['date'].dt.day
    df['day_name']  = df['date'].dt.day_name()
    df['hour']      = df['date'].dt.hour
    df['minute']    = df['date'].dt.minute

    # Hour period label
    period = []
    for hour in df['hour']:
        if hour == 23:
            period.append('23-00')
        elif hour == 0:
            period.append('00-01')
        else:
            period.append(f'{hour:02d}-{hour+1:02d}')

    df['period'] = period
    return df