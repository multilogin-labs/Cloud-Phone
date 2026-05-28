# Architecture Blueprint

## Core Layers
- `core`: polymorphic orchestration and provider adapters.
- `validator`: in-device stealth checks and HTML reporting.
- `flows`: reusable production automation classes.
- `config`: runtime behavior + centralized affiliate metadata.

## UML (Polymorphic SDK Wrapper)

```mermaid
classDiagram
    class Device {
      +tap(selector)
      +type_text(selector, text)
      +scroll(start, end, total_ms)
    }
    class DriverFactory {
      +create(ctx) AbstractDriver
    }
    class AbstractDriver {
      <<interface>>
      +connect()
      +find(selector)
      +tap(x, y)
      +type_text(text, interval)
      +swipe_path(points, total_ms)
    }
    class AppiumDriver
    class ADBDriver
    class HumanDriver {
      +random_touch_point(bounds)
      +typing_interval(text)
      +bezier_scroll_path(start, end)
    }
    class MultiloginCloudDriver {
      +start(profile_id, session_id)
      +stop(session_id)
    }
    class MultiloginClient {
      +start_cloud_phone(profile_id, session_id)
    }
    Device --> AbstractDriver
    Device --> HumanDriver
    DriverFactory --> AbstractDriver
    AppiumDriver ..|> AbstractDriver
    ADBDriver ..|> AbstractDriver
    DriverFactory --> MultiloginCloudDriver
    MultiloginCloudDriver --> MultiloginClient
```
