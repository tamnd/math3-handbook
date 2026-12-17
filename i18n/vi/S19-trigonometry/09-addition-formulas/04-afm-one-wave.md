---
title: "Hai sóng tạo thành một sóng"
source: content/S19-trigonometry/09-addition-formulas/04-afm-one-wave.md
source_hash: "908671eb"
translator: agent
reviewed_by: ""
---

Hai âm thoa có cùng cao độ vang lên cùng một lúc. Mỗi âm thoa làm không khí dao động như một sóng sin có cùng chu kỳ, nhưng chúng có thể bắt đầu ở những thời điểm khác nhau. Tổng của chúng nghe như thế nào? Trong mục này, ta chứng minh rằng tổng lại là một sóng sin có cùng chu kỳ. Các công thức cộng cho ta biết biên độ và độ dời của nó.

## Dạng một sóng

Hãy xem $y = 3\sin x + 4\cos x$ trong @fig:afm-waves. Đồ thị của nó trông giống một sóng sin có biên độ 5, dời sang trái một chút. Bây giờ ta chứng minh rằng nó đúng là một sóng như vậy.

::: figure fig:afm-waves {fig=s19-afm-waves width=1}
Đồ thị của $y = 3\sin x$ và $y = 4\cos x$ (nét chấm) và của tổng của chúng $y = 3\sin x + 4\cos x$ (nét liền). Tổng là một sóng có biên độ 5 và chu kỳ $2\pi$. Điểm cao nhất của nó ở $x = \frac{\pi}{2} - \varphi \approx 0.64$, trong đó $\cos\varphi = \frac35$ và $\sin\varphi = \frac45$.
:::

::: theorem thm:afm-harmonic (Một sóng từ hai sóng)
Cho $a$ và $b$ là các số không đồng thời bằng 0, và đặt $R = \sqrt{a^2 + b^2}$. Có một góc $\varphi$ với
$$ \cos\varphi = \frac{a}{R} \quad \text{và} \quad \sin\varphi = \frac{b}{R} , $$
và với mọi $x$
$$ a\sin x + b\cos x = R\sin(x + \varphi) . $$ {#eq:afm-harmonic}
:::

::: proof
Điểm $\left(\frac{a}{R}, \frac{b}{R}\right)$ nằm trên đường tròn đơn vị, vì $\frac{a^2}{R^2} + \frac{b^2}{R^2} = \frac{a^2 + b^2}{R^2} = 1$. Theo Chương 5, mỗi điểm của đường tròn đơn vị là điểm của một góc nào đó. Gọi $\varphi$ là một góc như vậy; khi đó $\cos\varphi = \frac{a}{R}$ và $\sin\varphi = \frac{b}{R}$. Theo @thm:afm-addition,
$$ R\sin(x + \varphi) = R\sin x \cos\varphi + R\cos x \sin\varphi = a\sin x + b\cos x . $$
:::

Vế phải của @eq:afm-harmonic là **dạng một sóng** của $a\sin x + b\cos x$. Theo Chương 7, đồ thị của nó là đồ thị của $y = \sin x$ dời sang trái $\varphi$ và giãn theo hệ số $R$ theo phương của trục $y$. Vậy biên độ của tổng là $R = \sqrt{a^2 + b^2}$, và chu kỳ là $2\pi$.

::: example ex:afm-sin-plus-cos (Sin cộng côsin)
Với $\sin x + \cos x$, ta có $a = b = 1$ và $R = \sqrt2$. Góc $\varphi$ có $\cos\varphi = \sin\varphi = \frac{1}{\sqrt2}$, nên $\varphi = \frac{\pi}{4}$. Vậy $\sin x + \cos x = \sqrt2 \sin\left(x + \frac{\pi}{4}\right)$. Giá trị lớn nhất của $\sin x + \cos x$ là $\sqrt2$, đạt tại $x = \frac{\pi}{4}$.
:::

::: example ex:afm-root3 (Một phép dời sang phải)
Viết $\sqrt3 \sin x - \cos x$ dưới dạng một sóng. Ở đây $a = \sqrt3$, $b = -1$ và $R = \sqrt{3 + 1} = 2$. Ta cần $\cos\varphi = \frac{\sqrt3}{2}$ và $\sin\varphi = -\frac12$. Điểm $\left(\frac{\sqrt3}{2}, -\frac12\right)$ là điểm của $-\frac{\pi}{6}$. Vậy
$$ \sqrt3 \sin x - \cos x = 2\sin\left(x - \frac{\pi}{6}\right) . $$
Kiểm tra tại $x = 0$: vế trái là $-1$, và vế phải là $2\sin\left(-\frac{\pi}{6}\right) = -1$.
:::

## Giá trị lớn nhất và giá trị nhỏ nhất

::: proposition prop:afm-max (Tập giá trị của $a\sin x + b\cos x$)
Cho $a$ và $b$ là các số không đồng thời bằng 0. Các giá trị của $a\sin x + b\cos x$ là đúng các số từ $-\sqrt{a^2 + b^2}$ đến $\sqrt{a^2 + b^2}$.
:::

::: proof
Theo @thm:afm-harmonic, biểu thức bằng $R\sin(x + \varphi)$. Khi $x$ chạy qua mọi số thực thì $x + \varphi$ cũng vậy, và sin nhận mọi giá trị từ $-1$ đến 1 (Chương 7). Nhân với $R > 0$.
:::

::: example ex:afm-largest (Giá trị lớn nhất của một tổng)
Với $y = 3\sin x + 4\cos x$, ta có $R = 5$, nên $-5 \le y \le 5$. Giá trị lớn nhất 5 đạt được khi $\sin(x + \varphi) = 1$, tức là tại $x = \frac{\pi}{2} - \varphi$, cộng với một bội bất kỳ của $2\pi$. Ở đây $\cos\varphi = \frac35$ và $\sin\varphi = \frac45$, nên $\varphi \approx 0.927$ và $x \approx 0.644$, như trong @fig:afm-waves.

Dự đoán giá trị lớn nhất là $3 + 4 = 7$ là sai: $\sin x$ và $\cos x$ không bao giờ cùng bằng 1 tại cùng một $x$.
:::

Cùng ý tưởng này giải được các phương trình như $3\sin x + 4\cos x = 2$: chúng trở thành $5\sin(x + \varphi) = 2$, một phương trình thuộc loại mà Chương 12 giải.

::: pitfall pit:afm-phase-quadrant (Góc phần tư của $\varphi$)
Hai điều kiện $\cos\varphi = \frac{a}{R}$ và $\sin\varphi = \frac{b}{R}$ xác định điểm của $\varphi$, nên chúng xác định góc phần tư của nó. Một điều kiện $\tan\varphi = \frac{b}{a}$ thì không. Với $-\sin x - \cos x$, nó cho $\tan\varphi = 1$, nhưng $\varphi = \frac{\pi}{4}$ là sai. Điểm $\left(-\frac{1}{\sqrt2}, -\frac{1}{\sqrt2}\right)$ là điểm của $\frac{5\pi}{4}$, nên $-\sin x - \cos x = \sqrt2 \sin\left(x + \frac{5\pi}{4}\right)$.
:::

::: check chk:afm-one-wave
1. Viết $\sin x - \cos x$ dưới dạng một sóng.
2. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $5\sin x - 12\cos x$.
3. Viết $\cos x - \sqrt3 \sin x$ dưới dạng $R\sin(x + \varphi)$ với $R > 0$.
:::
