# You lost the signal

<p>
<picture>
<source media="(prefers-color-scheme: dark)" srcset="../assets/checkout-failed-dark.svg">
<source media="(prefers-color-scheme: light)" srcset="../assets/checkout-failed-light.svg">
<img alt="Checkout state machine. Accepted: submitting to failed. The checkout is now failed." src="../assets/checkout-failed-light.svg" width="100%">
</picture>
</p>

The request ran out of time, and the checkout moved to **failed**. That is a state in its own right, with a rule leading into it, so the screen can say something honest and offer a way back.

There is a catch. Giving up on a request does not cancel it, and the payment may still have reached the server. A careful application checks before it charges again.

## What do you do?

| Your move | Your reasoning |
| --- | --- |
| **[Leave the tunnel and try again](submitting.md)** | Return to submitting. |
| **[Start from the beginning](README.md)** | Reset the checkout. |

<sub>[Start again](README.md) · [Return to my profile](../README.md)</sub>
