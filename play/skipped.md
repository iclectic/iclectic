# There is no road from here to there

<p>
<picture>
<source media="(prefers-color-scheme: dark)" srcset="../assets/checkout-skipped-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="../assets/checkout-skipped-light.svg">
<img alt="Checkout state machine. Rejected: idle to paid. The checkout is now idle." src="../assets/checkout-skipped-light.svg" width="100%">
</picture>
</p>

The checkout is still **idle**. No rule allows it to move straight to **paid**, so the attempt was rejected and recorded.

Without that rule, a stray callback could show a receipt for a payment that never took place.

```dart
final result = fence.transition(const Paid('receipt'));
// TransitionRejected: idle to paid was never declared.
```

## What do you do?

| Your move | Your reasoning |
| --- | --- |
| **[Press Pay properly](submitting.md)** | Take the road that exists. |

<sub>[Start again](README.md) · [Return to my profile](../README.md)</sub>
