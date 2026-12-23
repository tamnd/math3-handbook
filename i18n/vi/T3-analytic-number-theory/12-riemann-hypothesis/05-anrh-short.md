---
title: "Số nguyên tố trong các khoảng ngắn"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/05-anrh-short.md
source_hash: "ae735f8f"
translator: agent
reviewed_by: ""
---

Một khoảng bắt đầu sau $x$ phải dài bao nhiêu để ta có thể đếm các số nguyên tố trong đó? Định lý số nguyên tố với sai số $O(x e^{-c\sqrt{\log x}})$ cần một độ dài gần bằng $x$ (@cor:anpt-short-intervals). Dưới giả thuyết Riemann, một độ dài hơi lớn hơn $\sqrt x$ là đủ: theo @thm:anxf-rh-error, ta có $\psi(x + h) - \psi(x) \sim h$ nếu $\frac{h}{\sqrt x \log^2 x} \to \infty$.

Năm 1930, Hoheisel phát hiện rằng ta có thể chứng minh được kết quả với một lũy thừa của $x$ có số mũ nhỏ hơn 1 [@hoheisel1930]. Có thể có các không điểm nằm ngoài đường tới hạn, nhưng số đó rất ít, và không có không điểm nào ở gần $\sigma = 1$.

::: theorem thm:anrh-hoheisel (Hoheisel)
Gọi $c$ là hằng số trong miền Littlewood @eq:anex-littlewood, và cho $\theta < 1$ là một số thỏa mãn
$$ \theta > 1 - \frac{c}{6 + 4c} . $$ {#eq:anrh-hoheisel-exponent}
Khi $x \to \infty$, các hệ thức sau đúng đều với $x^\theta \le h \le x$:
$$ \psi(x + h) - \psi(x) \sim h , \qquad \pi(x + h) - \pi(x) \sim \frac{h}{\log x} . $$ {#eq:anrh-hoheisel}
:::

::: proof
*Bước 1: công thức tường minh.* Chọn $a$ với $1 - \theta < a < \frac{c}{6 + 4c}$, và đặt $T = x^a$. Chú ý rằng $a < \frac14$. Áp dụng công thức @eq:anxf-short cho $x + h$ và cho $x$, ta được
$$ \psi(x + h) - \psi(x) = h - \sum_{|\gamma_\rho| \le T} \frac{(x + h)^\rho - x^\rho}{\rho} + O\Big( \frac{x \log^2 x}{T} \Big) . $$
Sai số là $O(x^{1 - a} \log^2 x) = o(h)$, vì $1 - a < \theta$. Mỗi thương trong tổng là $\int_x^{x+h} u^{\rho - 1} \, du$, nên giá trị tuyệt đối của nó không vượt quá $h x^{\beta_\rho - 1}$. Còn phải chứng minh rằng $\sum_{|\gamma_\rho| \le T} x^{\beta_\rho - 1} \to 0$.

*Bước 2: mật độ của các không điểm.* Các không điểm với $\beta_\rho \le \frac12$ đóng góp $O(T \log T \cdot x^{-1/2}) = o(1)$. Với các không điểm khác, ta viết $x^{\beta - 1} = x^{-1/2} + \log x \int_{1/2}^\beta x^{u - 1} \, du$. Theo @eq:anex-littlewood, mọi $\beta_\rho$ đều nhỏ hơn $1 - \eta$ với $\eta = c \, \frac{\log\log T}{\log T}$. Do đó
$$ \sum_{|\gamma_\rho| \le T, \ \beta_\rho > 1/2} x^{\beta_\rho - 1} \le 2 N(\tfrac12, T) \, x^{-1/2} + 2 \log x \int_{1/2}^{1 - \eta} N(u, T) \, x^{u - 1} \, du . $$
Số hạng thứ nhất là $o(1)$. Trong tích phân, ta dùng @thm:anrh-density với $4u(1 - u) \le 4(1 - u)$: ta được $N(u, T) \, x^{u - 1} = O( x^{-(1 - 4a)(1 - u)} \log^6 T )$.

*Bước 3: miền không chứa không điểm.* Vậy số hạng thứ hai là
$$ O\Big( \frac{\log^6 T}{1 - 4a} \, x^{-(1 - 4a)\eta} \Big) = O_a\big( (\log T)^{6 - (1 - 4a) c/a} \big) , $$ {#eq:anrh-hoheisel-balance}
vì $x^{\eta} = T^{\eta/a} = (\log T)^{c/a}$. Số mũ này âm: $6a + 4ac < c$ chính là điều kiện khi ta chọn $a$. Điều này chứng minh phần thứ nhất của @eq:anrh-hoheisel.

*Bước 4: từ $\psi$ tới $\pi$.* Các lũy thừa nguyên tố $p^k$ với $k \ge 2$ đóng góp $O(\sqrt x) = o(h)$ vào $\psi(x + h) - \psi(x)$. Với các số nguyên tố trong khoảng đang xét, ta có $\log p = \log x + O(1)$. Phép chia cho $\log x$ cho phần thứ hai.
:::

Thừa số $\log\log T$ trong miền Littlewood là cần thiết ở đây: với $\eta = \frac{c}{\log T}$, lũy thừa của $x$ trong @eq:anrh-hoheisel-balance chỉ là một hằng số. Các chứng minh của chúng ta không cho một con số nào cho $c$, nhưng mọi $c$ dùng được đều cho một $\theta$ theo @eq:anrh-hoheisel-exponent. Hoheisel có $\theta > 1 - \frac{1}{33\,000}$.

::: corollary cor:anrh-three-quarters (Số mũ 3/4)
Ta thừa nhận miền không chứa không điểm @eq:anzr-vinogradov-korobov của Vinogradov và Korobov, mà tập này phát biểu mà không chứng minh. Khi đó @eq:anrh-hoheisel đúng với mọi $\theta$ cố định có $\frac34 < \theta < 1$. Nói riêng, với các số nguyên tố liên tiếp $p_n < p_{n+1}$, ta có $p_{n+1} - p_n = O_\theta(p_n^\theta)$.
:::

::: proof
Chọn $a$ với $1 - \theta < a < \frac14$. Các Bước 1 và 2 không thay đổi. Bây giờ $\eta \ge c' (\log T)^{-2/3} (\log\log T)^{-1/3}$ với một hằng số $c' > 0$, nên $x^{-(1 - 4a)\eta}$ không vượt quá $\exp(-c'' (\log T)^{1/3} (\log\log T)^{-1/3})$ với $c'' > 0$. Số này nhỏ hơn mọi lũy thừa của $\frac{1}{\log T}$. Đối với các khoảng trống giữa các số nguyên tố, ta lấy $x = p_n$ và $h = p_n^\theta$: khoảng này chứa một số nguyên tố nếu $n$ lớn.
:::

Số $\frac34$ là $1 - \frac1A$ với $A = 4$ từ số mũ của Carlson. Với cùng miền đó, một cận $N(\sigma, T) = O(T^{A(1 - \sigma)} \log^B T)$ cho mọi $\theta > 1 - \frac1A$ (@exr:anrh-density-exponent). Giả thuyết mật độ sẽ cho $\theta > \frac12$, giống như giả thuyết Riemann.

| Năm | $\theta$ lớn hơn | Nguồn | $h = \lfloor x^\theta \rfloor$ | Số các số nguyên tố | Thương |
| --- | --- | --- | --- | --- | --- |
| 1936 | $\frac34$ | Tchudakoff [@tchudakoff1936] | 1 000 000 | 54 208 | 0.9985 |
| 1937 | $\frac58$ | Ingham [@ingham1937] | 100 000 | 5 411 | 0.9967 |
| 1972 | $\frac{7}{12}$ | Huxley [@huxley1972] | 46 415 | 2 531 | 1.0045 |
| 2026 | $\frac{17}{30}$ | Guth và Maynard [@guthmaynard2026] | 34 145 | 1 854 | 1.0002 |
|  | $\frac12$ | từ giả thuyết Riemann | 10 000 | 551 | 1.0150 |

Ba cột cuối ứng với $x = 10^8$ và với $h$ ở đúng số mũ đó: số các số nguyên tố trong $(x, x + h]$, và tích của nó với $\frac{\log x}{h}$. @fig:anrh-short cho thấy các số mũ.

::: figure fig:anrh-short {fig=t3-anrh-short width=0.9}
Các số mũ $\theta$ trong bảng và năm của chúng. Đường nét đứt ở $\frac12$ là số mũ mà giả thuyết Riemann cho.
:::

Nếu ta chỉ cần một số nguyên tố, các phương pháp sàng sẽ giúp ích. Năm 2001, Baker, Harman và Pintz chứng minh rằng có số nguyên tố trong $[x - x^{0.525}, x]$ với mọi $x$ lớn [@bakerharmanpintz2001].

::: check chk:anrh-short
1. Chứng minh dùng một miền không chứa không điểm ở chỗ nào, và vì sao ước lượng mật độ là chưa đủ?
2. Ta được những $\theta$ nào từ $A = \frac{12}{5}$ và từ $A = \frac{30}{13}$?
3. Giả sử $c = \frac1{10}$ dùng được trong @eq:anex-littlewood. Khi đó @thm:anrh-hoheisel cho những $\theta$ nào?
:::
