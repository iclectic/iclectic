# The second press was ignored

<p>
<picture>
<source media="(prefers-color-scheme: dark)" srcset="../assets/checkout-duplicate-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="../assets/checkout-duplicate-light.svg">
<img alt="Checkout state machine. Ignored: duplicate request. The checkout is now submitting." src="../assets/checkout-duplicate-light.svg" width="100%">
</picture>
</p>

A payment is already in flight, so the new request was reported as a duplicate and never started. This policy is called `firstWins`.

```dart
final payment = GuardedOperation<String>(
  name: 'payment',
  policy: OperationPolicy.firstWins,
);
```

This protects the screen. A real payment service should also refuse to charge the same order twice, because a server cannot trust that every client behaves.

## What do you do?

| Your move | Your reasoning |
| --- | --- |
| **[Change the basket while you wait](stale.md)** | Try a different kind of trouble. |
| **[Go into a tunnel](failed.md)** | Lose the signal completely. |
| **[Wait](paid.md)** | Let the first request finish. |

<sub>[Start again](README.md) · [Return to my profile](../README.md)</sub>
