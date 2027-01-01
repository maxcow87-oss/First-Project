import math

MAX_DISTANCE_KM = 1000
MAX_DURATION_SECONDS = 7 * 24 * 60 * 60


def parse_duration(value):
    """Parse a duration in minutes, MM:SS, or HH:MM:SS."""
    value = value.strip()
    try:
        if ":" not in value:
            seconds = float(value) * 60
        else:
            parts = value.split(":")
            if len(parts) == 2:
                minutes, seconds_part = map(int, parts)
                if minutes < 0 or not 0 <= seconds_part < 60:
                    raise ValueError
                seconds = minutes * 60 + seconds_part
            elif len(parts) == 3:
                hours, minutes, seconds_part = map(int, parts)
                if hours < 0 or not 0 <= minutes < 60 or not 0 <= seconds_part < 60:
                    raise ValueError
                seconds = hours * 3600 + minutes * 60 + seconds_part
            else:
                raise ValueError
    except ValueError as error:
        raise ValueError("請輸入分鐘數、分:秒，或時:分:秒。") from error

    if not math.isfinite(seconds) or not 0 < seconds <= MAX_DURATION_SECONDS:
        raise ValueError("時間必須大於 0，且不可超過 7 天。")
    return seconds


def format_clock(total_seconds):
    total_seconds = round(total_seconds)
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def format_pace(total_seconds):
    total_seconds = round(total_seconds)
    minutes, seconds = divmod(total_seconds, 60)
    return f"{minutes}:{seconds:02d}"


def cumulative_splits(distance_km, pace_seconds_per_km):
    distances = list(range(1, int(distance_km) + 1))
    if not distance_km.is_integer():
        distances.append(distance_km)
    return [(distance, distance * pace_seconds_per_km) for distance in distances]


def read_distance():
    while True:
        raw_distance = input("請輸入跑步距離（公里）：").strip()
        try:
            distance = float(raw_distance)
            if not math.isfinite(distance) or not 0 < distance <= MAX_DISTANCE_KM:
                raise ValueError
            return distance
        except ValueError:
            print(f"距離必須是大於 0 且不超過 {MAX_DISTANCE_KM} 公里的數字，請重新輸入。")


def read_duration():
    while True:
        try:
            return parse_duration(input(
                "請輸入目標完賽時間（分鐘、分:秒或時:分:秒，例如 100 或 1:40:00）："
            ))
        except ValueError as error:
            print(f"時間格式或數值不合理：{error}")


def main():
    distance_km = read_distance()
    duration_seconds = read_duration()
    pace_seconds_per_km = duration_seconds / distance_km
    speed_kmh = distance_km / (duration_seconds / 3600)

    print("\n--- 跑步配速計算結果 ---")
    print(f"跑步距離：{distance_km:g} 公里")
    print(f"目標完賽時間：{format_clock(duration_seconds)}")
    print(f"平均配速：{format_pace(pace_seconds_per_km)} 分/公里")
    print(f"平均速度：{speed_kmh:.2f} 公里/小時")
    print("\n每公里累積時間表：")
    for distance, elapsed_seconds in cumulative_splits(distance_km, pace_seconds_per_km):
        distance_label = f"{distance:g}"
        print(f"  {distance_label:>8} 公里：{format_clock(elapsed_seconds)}")


if __name__ == "__main__":
    main()
