---
title: "Các hàm gamma không đầy đủ và hàm sai số"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/08-gmfn-incomplete.md
source_hash: "a28267fa"
translator: agent
reviewed_by: ""
---

## Định nghĩa và chuỗi

Nhiều tích phân của xác suất và vật lý là tích phân của $e^{-t} t^{a-1}$ trên một phần của nửa đường thẳng.

::: definition def:gmfn-incomplete (Các hàm gamma không đầy đủ) {lean="none: Mathlib không có tên cho hàm gamma không đầy đủ trên"}
Cho $x > 0$. **Hàm gamma không đầy đủ** dưới và trên là
$$ \gamma(a, x) = \int_0^x e^{-t} t^{a-1} \, dt \quad (\operatorname{Re} a > 0) , \qquad \Gamma(a, x) = \int_x^\infty e^{-t} t^{a-1} \, dt \quad (a \in \mathbb{C}) . $$ {#eq:gmfn-incomplete}
:::

Chữ $\gamma$ với hai đối số là một hàm, và chữ $\gamma$ không có đối số vẫn là hằng số Euler. Với $\operatorname{Re} a > 0$ ta có
$$ \gamma(a, x) + \Gamma(a, x) = \Gamma(a) . $$ {#eq:gmfn-incomplete-sum}
Vì $-e^{-t} t^a$ có đạo hàm $e^{-t} t^a - a e^{-t} t^{a-1}$, một lần lấy tích phân cho hai hệ thức truy hồi
$$ \gamma(a + 1, x) = a \, \gamma(a, x) - x^a e^{-x} , \qquad \Gamma(a + 1, x) = a \, \Gamma(a, x) + x^a e^{-x} . $$ {#eq:gmfn-incomplete-recurrence}

Với $a \in \mathbb{C}$ và một số nguyên $n \ge 0$, **ký hiệu Pochhammer** là
$$ (a)_n = a (a + 1) \cdots (a + n - 1) , \qquad (a)_0 = 1 . $$ {#eq:gmfn-pochhammer}
Vậy $(1)_n = n!$, và $(a)_n = \Gamma(a + n)/\Gamma(a)$ nếu $a$ không thuộc $\{0, -1, -2, \dots\}$. Các thừa số của tích này tăng dần. Các cuốn khác của bộ sách viết tích này theo cách khác, và một số sách dùng cùng ký hiệu ấy cho tích $a (a - 1) \cdots (a - n + 1)$.

::: proposition prop:gmfn-incomplete-series (Chuỗi cho hàm gamma không đầy đủ dưới) {lean="none: Mathlib không có chuỗi này"}
Với $\operatorname{Re} a > 0$ và $x > 0$,
$$ \gamma(a, x) = x^a e^{-x} \sum_{n=0}^{\infty} \frac{x^n}{(a)_{n+1}} . $$ {#eq:gmfn-incomplete-series}
:::

::: proof
Hệ thức truy hồi thứ nhất nói rằng $\gamma(a, x) = \frac1a \big( x^a e^{-x} + \gamma(a + 1, x) \big)$. Ta dùng hệ thức này $N$ lần:
$$ \gamma(a, x) = x^a e^{-x} \sum_{n=0}^{N-1} \frac{x^n}{(a)_{n+1}} + \frac{\gamma(a + N, x)}{(a)_N} . $$
Đặt $\alpha = \operatorname{Re} a > 0$. Khi đó $|\gamma(a + N, x)| \le \int_0^x t^{\alpha + N - 1} \, dt = \frac{x^{\alpha + N}}{\alpha + N}$, và $|(a)_N| \ge (\alpha)_N$, vì $|a + k| \ge \alpha + k$. Vậy môđun của số hạng cuối không vượt quá $x^{\alpha + N} / (\alpha)_{N+1}$. Cận này tiến tới 0, vì thương của hai số hạng liên tiếp là $\frac{x}{\alpha + N + 1} \to 0$.
:::

Với một số nguyên $a = n \ge 1$, hàm gamma không đầy đủ trên là hàm sơ cấp. Từ $\Gamma(1, x) = e^{-x}$ và hệ thức truy hồi thứ hai, phép quy nạp cho
$$ \Gamma(n, x) = (n - 1)! \, e^{-x} \sum_{k=0}^{n-1} \frac{x^k}{k!} . $$ {#eq:gmfn-incomplete-integer}

::: example ex:gmfn-incomplete-numbers (Hai cách tính cùng một số)
Với $n = 3$ và $x = 2$, @eq:gmfn-incomplete-integer cho $\Gamma(3, 2) = 2 e^{-2} (1 + 2 + 2) = 10 e^{-2} = 1.3533528$. Vậy $\gamma(3, 2) = 2 - 10 e^{-2} = 0.6466472$. Chuỗi @eq:gmfn-incomplete-series cho $8 e^{-2} \big( \frac13 + \frac{2}{12} + \frac{4}{60} + \frac{8}{360} + \cdots \big)$. Với bốn số hạng này giá trị là $0.6375796$, và với mười số hạng giá trị là $0.6466468$.
:::

## Hàm sai số

::: definition def:gmfn-erf (Hàm sai số) {lean="none: Mathlib không có tên cho hàm này"}
Với $x \in \mathbb{R}$, **hàm sai số** và hàm sai số bù là
$$ \operatorname{erf}(x) = \frac{2}{\sqrt\pi} \int_0^x e^{-t^2} \, dt , \qquad \operatorname{erfc}(x) = 1 - \operatorname{erf}(x) = \frac{2}{\sqrt\pi} \int_x^\infty e^{-t^2} \, dt . $$ {#eq:gmfn-erf}
:::

Hai biểu thức của $\operatorname{erfc}$ bằng nhau theo @thm:gaussian-integral. Hàm $\operatorname{erf}$ lẻ và tăng từ $-1$ đến $1$. Với $x > 0$, phép đổi biến $s = t^2$ cho
$$ \operatorname{erf}(x) = \frac{1}{\sqrt\pi} \, \gamma \big( \tfrac12, x^2 \big) , \qquad \operatorname{erfc}(x) = \frac{1}{\sqrt\pi} \, \Gamma \big( \tfrac12, x^2 \big) . $$ {#eq:gmfn-erf-gamma}
Ta thay vào @eq:gmfn-incomplete-series, với $(\frac12)_{n+1} = \frac{1 \cdot 3 \cdots (2n + 1)}{2^{n+1}}$:
$$ \operatorname{erf}(x) = \frac{2}{\sqrt\pi} \, e^{-x^2} \sum_{n=0}^{\infty} \frac{2^n \, x^{2n+1}}{1 \cdot 3 \cdots (2n + 1)} , \qquad x \in \mathbb{R} . $$ {#eq:gmfn-erf-series}
Mọi số hạng có cùng dấu, nên không có sự triệt tiêu nào. Chuỗi lũy thừa của hàm dưới dấu tích phân cho một chuỗi thứ hai, $\operatorname{erf}(x) = \frac{2}{\sqrt\pi} \sum_{n \ge 0} \frac{(-1)^n x^{2n+1}}{n! \, (2n + 1)}$. Các số hạng của chuỗi này đổi dấu luân phiên, và với $x = 5$ số hạng lớn nhất, kể cả thừa số $\frac{2}{\sqrt\pi}$, vượt $6 \cdot 10^8$, trong khi tổng nhỏ hơn 1.

Với $x$ lớn, số $\operatorname{erfc}(x)$ nhỏ đến mức phép tính $1 - \operatorname{erf}(x)$ làm mất các chữ số đúng của kết quả. Hai hàm đơn giản kẹp số này.

::: proposition prop:gmfn-erfc-bounds (Các cận cho hàm sai số bù) {lean="none: Mathlib không có hàm sai số"}
Với mọi $x > 0$,
$$ \frac{x \, e^{-x^2}}{\sqrt\pi \, (x^2 + \frac12)} < \operatorname{erfc}(x) < \frac{e^{-x^2}}{x \sqrt\pi} . $$ {#eq:gmfn-erfc-bounds}
:::

::: proof
Cả ba hàm tiến tới 0 khi $x \to \infty$. Ta chỉ ra rằng hai hiệu đều giảm ngặt trên $(0, \infty)$. Một hàm giảm ngặt có giới hạn 0 là hàm dương.

Gọi $V(x)$ là vế phải. Khi đó $V'(x) = -\frac{e^{-x^2}}{\sqrt\pi} \big( 2 + \frac{1}{x^2} \big)$, và $\operatorname{erfc}'(x) = -\frac{2 e^{-x^2}}{\sqrt\pi}$. Vậy $(V - \operatorname{erfc})'(x) = -\frac{e^{-x^2}}{\sqrt\pi \, x^2} < 0$.

Gọi $W(x)$ là vế trái. Đạo hàm của $W$ là
$$ W'(x) = \frac{e^{-x^2}}{\sqrt\pi} \Big( \frac{\frac12 - x^2}{(x^2 + \frac12)^2} - \frac{2x^2}{x^2 + \frac12} \Big) = \frac{e^{-x^2}}{\sqrt\pi} \Big( \frac{1}{(x^2 + \frac12)^2} - 2 \Big) . $$
Để có đẳng thức thứ hai ta viết $\frac{2x^2}{x^2 + 1/2} = 2 - \frac{1}{x^2 + 1/2}$. Vậy $(\operatorname{erfc} - W)'(x) = -\frac{e^{-x^2}}{\sqrt\pi \, (x^2 + \frac12)^2} < 0$.
:::

Cận trên chia cho cận dưới bằng $1 + \frac{1}{2x^2}$. Vậy sai số tương đối của mỗi cận nhỏ hơn $\frac{1}{2x^2}$. @fig:gmfn-erfc cho thấy điều này trên thang lôgarit.

::: figure fig:gmfn-erfc {fig=n23-gmfn-erfc width=0.92}
Bên trái: $\log_{10}$ của $\operatorname{erfc}(x)$ (nét liền) và của hai cận của nó (nét đứt) với $0.3 \le x \le 4$. Bên phải: thương của mỗi cận chia cho $\operatorname{erfc}(x)$. Hai thương này tiến tới 1 từ hai phía.
:::

::: example ex:gmfn-erfc-three (Giá trị tại 3)
Với $x = 3$ ta có $e^{-9} = 1.2340980 \cdot 10^{-4}$. Các cận là $2.19873 \cdot 10^{-5}$ và $2.32088 \cdot 10^{-5}$, và giá trị là $\operatorname{erfc}(3) = 2.20905 \cdot 10^{-5}$. Cận dưới nhỏ hơn giá trị này $0.47\%$, và cận trên lớn hơn giá trị này $5.1\%$.
:::

::: check chk:gmfn-incomplete
1. Tính $(\frac12)_3$ và $(-2)_4$.
2. Biểu diễn $\int_0^\infty e^{-t^2} \, dt$ và $\int_x^\infty e^{-t^2/2} \, dt$ qua $\operatorname{erfc}$.
3. Vì sao $\Gamma(0, x)$ được xác định, mặc dù $\Gamma$ có một cực điểm tại 0? Điều gì xảy ra khi $x \to 0^+$?
:::
