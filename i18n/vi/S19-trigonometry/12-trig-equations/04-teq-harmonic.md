---
title: "Phương trình chứa cả sin và côsin"
source: content/S19-trigonometry/12-trig-equations/04-teq-harmonic.md
source_hash: "809fbe1e"
translator: agent
reviewed_by: ""
---

Phương trình
$$ a\sin x + b\cos x = c $$
chứa sin và côsin của cùng một góc, cả hai đều ở bậc nhất. Ta giải nó theo hai cách: bằng dạng $R\sin(x + \varphi)$ của Chương 9, và bằng phép đặt $t = \tan\frac{x}{2}$ của Chương 10.

## Một làn sóng

Theo @thm:afm-harmonic, $a\sin x + b\cos x = R\sin(x + \varphi)$ với $R = \sqrt{a^2 + b^2}$. Vậy phương trình trở thành phương trình cơ bản $\sin(x + \varphi) = \frac{c}{R}$.

::: example ex:teq-harmonic (Phương trình $\sin x + \sqrt3\cos x = 1$)
Ở đây $R = \sqrt{1 + 3} = 2$, với $\cos\varphi = \frac12$ và $\sin\varphi = \frac{\sqrt3}{2}$, nên $\varphi = \frac{\pi}{3}$. Phương trình là $2\sin\left(x + \frac{\pi}{3}\right) = 1$, nên $\sin\left(x + \frac{\pi}{3}\right) = \frac12$. Theo @thm:teq-sine,
$$ x + \frac{\pi}{3} = \frac{\pi}{6} + 2k\pi \qquad \text{hoặc} \qquad x + \frac{\pi}{3} = \frac{5\pi}{6} + 2k\pi . $$
Vậy $x = -\frac{\pi}{6} + 2k\pi$ hoặc $x = \frac{\pi}{2} + 2k\pi$. Trong $[0, 2\pi)$, các nghiệm là $\frac{\pi}{2}$ và $\frac{11\pi}{6}$, như @fig:teq-harmonic cho thấy.
:::

::: figure fig:teq-harmonic {fig=s19-teq-harmonic width=0.85}
Đồ thị của $y = \sin x + \sqrt3\cos x$, tức là $y = 2\sin\left(x + \frac{\pi}{3}\right)$, và đường thẳng $y = 1$. Chúng gặp nhau tại $x = \frac{\pi}{2}$ và $x = \frac{11\pi}{6}$.
:::

Làn sóng $R\sin(x + \varphi)$ nhận mọi giá trị từ $-R$ đến $R$ và không nhận giá trị nào khác. Điều này cho ta biết ngay khi nào phương trình có nghiệm.

::: proposition prop:teq-solvable (Khi nào phương trình có nghiệm)
Cho $a$ và $b$ là các số không đồng thời bằng 0. Phương trình $a\sin x + b\cos x = c$ có nghiệm khi và chỉ khi $c^2 \le a^2 + b^2$.
:::

::: proof
Theo @thm:afm-harmonic, phương trình là $\sin(x + \varphi) = \frac{c}{R}$ với $R = \sqrt{a^2 + b^2}$. Theo @thm:teq-sine, nó có nghiệm khi và chỉ khi $-1 \le \frac{c}{R} \le 1$, tức là khi $c^2 \le R^2$.
:::

Ví dụ, $3\sin x + 4\cos x = 6$ vô nghiệm, vì $36 > 9 + 16$. Giá trị lớn nhất của $3\sin x + 4\cos x$ là 5.

## Phép đặt theo góc chia đôi

Theo @thm:dha-t, $\sin x = \frac{2t}{1 + t^2}$ và $\cos x = \frac{1 - t^2}{1 + t^2}$ với $t = \tan\frac{x}{2}$. Khi đó phương trình trở thành một phương trình theo $t$, không còn sin và côsin.

::: example ex:teq-half-angle (Phương trình $2\sin x - \cos x = 1$)
Với $t = \tan\frac{x}{2}$, nhân với $1 + t^2$:
$$ 4t - (1 - t^2) = 1 + t^2 , $$
nên $4t = 2$ và $t = \frac12$. Khi đó $\frac{x}{2} = \arctan\frac12 + k\pi$, và $x = 2\arctan\frac12 + 2k\pi \approx 0.9273 + 2k\pi$.

Giá trị $x = \pi$ không có $t$, nên ta thử riêng nó (@pit:dha-lost-pi): $2\sin\pi - \cos\pi = 0 + 1 = 1$. Vậy $x = \pi + 2k\pi$ cũng là nghiệm. Nghiệm tổng quát là $x = 2\arctan\frac12 + 2k\pi$ hoặc $x = \pi + 2k\pi$.
:::

Trong ví dụ này, phương trình theo $t$ có bậc 1, vì các số hạng $t^2$ triệt tiêu nhau. Chúng triệt tiêu nhau khi và chỉ khi $x = \pi$ là một nghiệm. Nói chung phương trình theo $t$ có bậc 2, và khi đó nó có 0, 1 hoặc 2 nghiệm.

::: pitfall pit:teq-lost-pi (Hãy thử góc mà $t$ bỏ sót)
Phép đặt $t = \tan\frac{x}{2}$ làm mất mọi nghiệm có dạng $x = \pi + 2k\pi$. Hãy thử $x = \pi$ trong phương trình trước hoặc sau khi đặt ẩn phụ.
:::

## Chọn phương pháp nào?

Dạng $R\sin(x + \varphi)$ cho thấy hình dạng của đồ thị và số nghiệm, và nó hiệu quả khi $\varphi$ là một góc của Chương 2. Phép đặt ẩn phụ không cần góc $\varphi$ nào, và nó biến phương trình thành đại số. Cả hai phương pháp cho cùng các nghiệm. Trong @ex:teq-half-angle, $2\arctan\frac12$ là góc có tang bằng $\frac43$, như ở Chương 11.

::: check chk:teq-harmonic
1. Giải $\sin x - \cos x = 1$ bằng dạng $R\sin(x + \varphi)$.
2. Với những số $c$ nào thì $5\sin x + 12\cos x = c$ có nghiệm?
3. Giải $\sin x + \cos x = -1$ bằng $t = \tan\frac{x}{2}$. Đừng quên $x = \pi$.
:::
