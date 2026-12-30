# The old answer arrived too late

<p>
<picture>
<source media="(prefers-color-scheme: dark)" srcset="../assets/checkout-stale-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="../assets/checkout-stale-light.svg">
<img alt="Checkout state machine. Ignored: stale response. The checkout is now submitting." src="../assets/checkout-stale-light.svg" width="100%">
</picture>
</p>

You changed the basket, so the checkout asked for a new price. The new price came back first. Then the old one arrived and tried to replace it.

It was ignored as stale. Under `latestWins`, only the most recent request may change what you see.

```dart
final quote = GuardedOperation<String>(
  name: 'quote',
  policy: OperationPolicy.latestWins,
);
```

Without this rule, the slowest response wins, and you might approve a price for a basket you no longer have.

## What do you do?

| Your move | Your reasoning |
| --- | --- |
| **[Press Pay again](duplicate.md)** | Impatience may yet succeed. |
| **[Go into a tunnel](failed.md)** | Lose the signal completely. |
| **[Wait](paid.md)** | Let the payment finish. |

<sub>[Start again](README.md) · [Return to my profile](../README.md)</sub>
