---
title: "Hai hàm một biến"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/03-otex-functions.md
source_hash: "70934bc7"
translator: agent
reviewed_by: ""
---

Trong chứng minh của @thm:otex-extension, ta giải một phương trình $\bar\partial$ với hai trọng, và cả hai trọng đều là hàm của $t = -2 G_D(z_n, 0)$. Số này dương, và dần đến $\infty$ tại mặt cắt $z_n = 0$. Trong mục này ta chọn hai hàm đó. Hai hàm được chọn để có một đồng nhất thức, và đồng nhất thức này loại mọi thừa số ra khỏi đánh giá cuối cùng.

## Đồng nhất thức

Với $t > 0$, đặt
$$ s(t) = t + e^{-t} - 1 , \qquad h(t) = - \log s(t) , \qquad g(t) = h(t) + \log(1 - e^{-t}) . $$ {#eq:otex-hg}
Vì $s(0) = 0$ và $s'(t) = 1 - e^{-t} > 0$ nên $s(t) > 0$ với $t > 0$. Vậy $g = \log(s'/s)$.

::: lemma lem:otex-ode (Đồng nhất thức cho h và g) {lean="none: thư viện không có bổ đề này; bài tập ở cuối chương chứng minh bổ đề trong Lean"}
Với mọi $t > 0$, ta có $h' < 0$, $h'' > 0$ và $0 < 1 - (g')^2 / h'' < 1$, và
$$ \Bigl( 1 - \frac{g'(t)^2}{h''(t)} \Bigr) \, e^{2 g(t) - h(t) + t} = 1 . $$ {#eq:otex-ode}
Hơn nữa, $e^{h(t) - 2 g(t)} < e^{t}$.
:::

::: proof
Ta dùng hai đẳng thức $s'' = e^{-t}$ và $s' = 1 - e^{-t}$. Từ $h = -\log s$ ta được $h' = -s'/s < 0$ và
$$ h'' = \frac{(s')^2 - s s''}{s^2} , \qquad (s')^2 - s s'' = 1 - (1 + t) e^{-t} > 0 , $$ {#eq:otex-second}
vì $e^t > 1 + t$. Từ $g = \log s' - \log s$ ta được
$$ g' = \frac{s''}{s'} - \frac{s'}{s} = - \frac{(s')^2 - s s''}{s s'} = - h'' \, \frac{s}{s'} . $$
Do đó $(g')^2 / h'' = h'' s^2 / (s')^2 = 1 - s s'' / (s')^2$. Vậy thừa số thứ nhất của @eq:otex-ode là $s s'' / (s')^2$. Thừa số này dương, và nhỏ hơn 1 vì $h'' > 0$. Thừa số thứ hai là $\frac{(s')^2}{s^2} \cdot s \cdot e^t = (s')^2 e^t / s$. Tích của chúng là $s'' e^t = 1$. Khẳng định cuối cùng là $s / (s')^2 < 1 / s'' = e^t$.
:::

Chứng minh cho thấy cách tìm ra cặp hàm này. Với $g = \log(s'/s)$, đồng nhất thức nói rằng $s'' = e^{-t}$. Ta được tự do chọn hai hằng số tích phân, và @exr:otex-constants chỉ ra rằng cách chọn của ta là tốt nhất.

::: example ex:otex-values (Ba giá trị)
Tại $t = 1$, ta có $s = e^{-1}$, nên $h(1) = 1$ và $g(1) = 1 + \log(1 - e^{-1}) = 0.5413$. Tại $t = 4$, các giá trị là $h = -1.1047$ và $g = -1.1232$. Tại $t = 10$, các giá trị là $-2.19723$ và $-2.19728$. Với $t$ lớn, cả hai hàm đều gần với $-\log t$, và hiệu của chúng xấp xỉ $e^{-t}$.
:::

## Sự thay đổi ở gần mặt cắt

Khi $t \to \infty$, hàm $h$ vẫn giảm, và $h''$ nhỏ. Ở gần mặt cắt, ta cần điều ngược lại: một khoảng ngắn mà trên đó $h''$ lớn, và $g$ không đổi. Vì vậy ta thay đổi cả hai hàm ở sau một số $T$. Cũng ở đó, ta chọn hàm cắt $\chi$ của chứng minh.

::: lemma lem:otex-tail (Phần đuôi) {lean="none: thư viện không có bổ đề này"}
Với mỗi $T > 0$ tồn tại các hàm $h_T, \chi_T \in C^\infty(0, \infty)$ có các tính chất sau. Ta đặt $g_T = g$ trên $(0, T]$ và $g_T = g(T)$ trên $[T, \infty)$.

1. Ta có $h_T = h$ trên $(0, T]$, và $h_T$ không đổi trên $[T + 1, \infty)$. Tại mọi điểm, $h_T' \le 0$ và $h_T'' \ge 0$.
2. Ta có $h_T(t) \le t + 2 g(T)$ với $t \ge T$.
3. Ta có $\chi_T = 0$ trên $(0, T]$, $\chi_T = 1$ trên $[T + 1, \infty)$ và $0 \le \chi_T \le 1$. Tại mỗi điểm có $\chi_T' \ne 0$, ta có $h_T'' > 0$ và $t > T$.
4. Nếu coi hàm dưới dấu tích phân bằng 0 tại các điểm có $\chi_T' = 0$ thì
$$ \int_T^\infty \frac{\chi_T'(t)^2}{h_T''(t)} \, e^{2 g(T) - h_T(t)} \, dt \le 1 . $$ {#eq:otex-tail}
:::

Trong @fig:otex-functions, hàm $h_T$ uốn cong trong một khoảng ngắn và không đổi sau khoảng đó.

::: figure fig:otex-functions {fig=n15-otex-functions width=0.95 panels=2}
Bên trái: các hàm $h$ và $g$ trên khoảng từ 0.5 đến 8. Bên phải: sự thay đổi ở sau $T = 3$. Hàm $h_T$ rời khỏi $h$ tại $T$, uốn cong trên một khoảng có độ dài 0.4 và không đổi sau khoảng đó. Hàm $g_T$ không đổi từ $T$ trở đi và có một điểm góc tại $T$.
:::

::: proof
Cho $0 < \eta < 1$. Chọn $k \in C^\infty(\mathbb{R})$ sao cho $0 \le k \le 1$, $k = 1$ trên $(-\infty, T]$ và $k = 0$ trên $[T + \eta, \infty)$. Chọn $b \in C^\infty(\mathbb{R})$ sao cho $b > 0$ trên $(T, T + \eta)$, $b = 0$ ở ngoài khoảng này và $\int b \, dt = 1$. Đặt $\mu = \lvert h'(T) \rvert - \int_T^{T + \eta} h'' k \, dt$. Vì $h''> 0$ nên tích phân này không vượt quá $h'(T + \eta) - h'(T)$, do đó
$$ \mu \ge \lvert h'(T + \eta) \rvert > 0 . $$ {#eq:otex-mu}
Gọi $h_T$ là hàm thỏa mãn $h_T'' = h'' k + \mu b$ và $h_T = h$ trên $(0, T]$. Có một hàm như vậy, vì $k = 1$ và $b = 0$ trên $(0, T]$, và $h_T$ trơn. Với $t \ge T + \eta$, ta được $h_T'(t) = h'(T) + \int_T^{T+\eta} h'' k \, dt + \mu = 0$. Vì $h_T'$ tăng nên $h_T'$ không vượt quá 0 tại mọi điểm. Đây là phần 1.

*Phần 2.* Với $t \ge T$, ta có $h_T(t) \le h(T)$. Theo khẳng định cuối cùng của @lem:otex-ode, $h(T) < T + 2 g(T) \le t + 2 g(T)$.

*Phần 3 và 4.* Đặt
$$ q = \mu \int_T^{T + \eta} b \, e^{h_T - 2 g(T)} \, dt , \qquad \chi_T(t) = \frac{\mu}{q} \int_T^t b \, e^{h_T - 2 g(T)} \, d\tau \ \text{ với } t \ge T , $$
và $\chi_T = 0$ trên $(0, T]$. Hàm này trơn, và phần 3 đúng vì $h_T'' \ge \mu b > 0$ trên $(T, T + \eta)$. Trong @eq:otex-tail, hàm dưới dấu tích phân là
$$ \frac{\mu^2 b^2}{q^2 \, h_T''} \, e^{2 (h_T - 2 g(T))} \, e^{2 g(T) - h_T} \le \frac{\mu b}{q^2} \, e^{h_T - 2 g(T)} , $$
và tích phân của hàm này không vượt quá $1/q$. Vậy ta cần $q \ge 1$.

*Độ lớn của q.* Trên $[T, T + \eta]$, ta có $h_T(t) \ge h(T) - \eta \lvert h'(T) \rvert$, vì $\lvert h_T' \rvert \le \lvert h'(T) \rvert$ trên đoạn này. Cùng với @eq:otex-mu, ta được
$$ q \ge \lvert h'(T + \eta) \rvert \, e^{- \eta \lvert h'(T) \rvert} \, e^{h(T) - 2 g(T)} . $$
Khi $\eta \to 0$, vế phải dần đến $\lvert h'(T) \rvert \, e^{h(T) - 2 g(T)}$. Tại $T$, số này là $\frac{s'}{s} \cdot \frac1s \cdot \frac{s^2}{(s')^2} = \frac{1}{s'(T)} = \frac{1}{1 - e^{-T}} > 1$. Vậy $q \ge 1$ với $\eta$ đủ nhỏ.
:::

Số $1/s'(T)$ gần với 1 khi $T$ lớn. Vậy cận 1 trong @eq:otex-tail hầu như không làm mất gì, và vì thế ta thu được hằng số tốt nhất của định lý. Cách chọn $\chi_T$ gần như là cách chọn tốt nhất. Theo bất đẳng thức Cauchy-Schwarz,
$$ 1 = \Bigl( \int \chi' \, dt \Bigr)^2 \le \int \frac{(\chi')^2}{h''} \, e^{2 g(T) - h} \, dt \cdot \int h'' \, e^{h - 2 g(T)} \, dt , $$
và đẳng thức xảy ra nếu $\chi'$ tỉ lệ với $h'' e^{h - 2 g(T)}$. Với $\eta$ nhỏ, số hạng $\mu b$ chiếm gần như toàn bộ tích phân của $h_T''$ trên $(T, T + \eta)$, và hàm $\chi_T$ của ta được xây dựng từ số hạng này.

::: check chk:otex-functions
1. Tính $h$ và $g$ tại $t = 2$ đến bốn chữ số thập phân.
2. Các giới hạn của $h(t)$ và của $s'(t)$ khi $t \to 0$ là gì? Trong chứng minh, ta có $t \ge t_0 > 0$. Vì sao khi đó dạng chính xác của $h$ ở gần $t = 0$ không gây khó khăn?
3. Chỉ ra rằng $\int_T^\infty e^{-h_T(t)} \, dt = \infty$. Điều này có còn đúng với $h$ không?
:::
