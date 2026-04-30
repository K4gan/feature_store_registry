from src.core import build_projection, detect_outliers, sample_events


def main() -> None:
    events = sample_events()
    projection = build_projection(events)
    print(f"latency_avg={projection.average('latency'):.2f}")
    for event in detect_outliers(events):
        print(f"outlier key={event.key} value={event.value}")


if __name__ == "__main__":
    main()
