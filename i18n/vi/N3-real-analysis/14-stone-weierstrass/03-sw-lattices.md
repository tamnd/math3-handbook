---
title: Các dàn hàm
source: content/N3-real-analysis/14-stone-weierstrass/03-sw-lattices.md
source_hash: "7e4ec4ed"
translator: agent
reviewed_by: ""
---

Một đại số hàm đóng với phép cộng và phép nhân. Hóa ra bao đóng của nó còn đóng với hai phép toán nữa, giá trị lớn nhất và giá trị nhỏ nhất của hai hàm. Lý do là $|t|$ là giới hạn đều của các đa thức, và N1 đã dựng các đa thức như vậy mà không cần định lý Weierstrass.

## Giá trị tuyệt đối của một hàm

N1 định nghĩa các đa thức $p_n$ bằng @eq:fs-sqrt-iteration: $p_0 = 0$ và $p_{n+1}(t) = p_n(t) + \frac12\big(t - p_n(t)^2\big)$. Trên $[0, 1]$, chúng tăng theo $n$ và tiến tới $\sqrt t$. Theo định lý Dini (@prop:fs-dini), sự hội tụ là đều. @exr:fs-sqrt-bound cho cận
$$ 0 \le \sqrt t - p_n(t) \le \frac{2}{n + 1} \qquad (0 \le t \le 1) . $$ {#eq:sw-sqrt-bound}
Mỗi $p_n$ không có hệ số tự do. Điều này đúng với $p_0 = 0$, và nếu $p_n(0) = 0$ thì $p_{n+1}(0) = 0 + \frac12 (0 - 0) = 0$. @fig:sw-square-root cho thấy các sai số.

::: figure fig:sw-square-root {fig=n3-sw-square-root width=0.85}
Các sai số $\sqrt t - p_n(t)$ trên $[0, 1]$ với $n = 1$, $2$, $4$, $8$ và $16$, vẽ theo $\sqrt t$ để giãn các điểm gần $t = 0$ ra. Các sai số lớn nhất là $0.5$, $0.2590$, $0.1336$, $0.0681$ và $0.0344$. Với $n \ge 2$, chúng xảy ra tại các điểm dịch dần về $0$ khi $n$ tăng. Các đường nét đứt là các cận $2/(n + 1)$ của @eq:sw-sqrt-bound.
:::

::: proposition prop:sw-square-root (Bao đóng của một đại số chứa các giá trị tuyệt đối)
Cho $A$ là một đại số con của $C(K)$. Nếu $f \in \overline A$, thì $|f| \in \overline A$.
:::

::: proof
Trước hết cho $f \in A$ với $M = \lVert f \rVert_\infty > 0$. Viết $p_n(t) = \sum_{k=1}^{m} a_k t^k$, không có hệ số tự do. Khi đó
$$ g_n = M p_n\Big( \frac{f^2}{M^2} \Big) = \sum_{k=1}^{m} \frac{a_k}{M^{2k - 1}} f^{2k} $$
thuộc $A$. Tại mỗi $x \in K$, số $t = f(x)^2 / M^2$ nằm trong $[0, 1]$, và $|f(x)| = M \sqrt t$. Theo @eq:sw-sqrt-bound,
$$ 0 \le |f(x)| - g_n(x) = M \big( \sqrt t - p_n(t) \big) \le \frac{2M}{n + 1} . $$
Vậy $g_n \to |f|$ đều, và $|f| \in \overline A$. Với $f = 0$, khẳng định đúng vì $0 \in A$.

Bây giờ cho $f \in \overline A$. Theo @prop:sw-closure-algebra, $\overline A$ là một đại số, và phần thứ nhất áp dụng cho $\overline A$ cho $|f| \in \overline{\overline A} = \overline A$.
:::

::: lean prop:sw-square-root
:::

Chứng minh cho ta một thuật toán. Trên một lưới điểm $t_i$ trong $[0, 1]$, ta chạy phép lặp tại mỗi điểm và ghi lại sai số lớn nhất.

::: algorithm alg:sw-square-root (Phép lặp cho căn bậc hai)
Đầu vào: số bước $n$ và các điểm $t_1, \dots, t_m$ trong $[0, 1]$. Đầu ra: các giá trị $p_n(t_i)$ và sai số lớn nhất $\max_i \big(\sqrt{t_i} - p_n(t_i)\big)$.

1. Đặt $p(t_i) = 0$ với mỗi $i$.
2. Lặp $n$ lần: thay mỗi $p(t_i)$ bằng $p(t_i) + \frac12\big(t_i - p(t_i)^2\big)$.
3. Trả về các giá trị và sai số lớn nhất trong các sai số $\sqrt{t_i} - p(t_i)$.
:::

```go file=examples/N3/approx/approx.go region=sqrt
for k := 0; k < n; k++ {
    for i, t := range ts {
        p[i] += (t - p[i]*p[i]) / 2 // p(k+1) = p(k) + (t - p(k)^2)/2
    }
}
worst := 0.0
for i, t := range ts {
    worst = math.Max(worst, math.Sqrt(t)-p[i]) // the error is >= 0
}
```

Trên lưới $t_i = i/100000$, các sai số lớn nhất với $n = 1$, $2$, $4$, $8$, $16$, $32$ và $64$ là $0.5$, $0.25903$, $0.13357$, $0.06808$, $0.03441$, $0.01730$ và $0.00868$. Mỗi lần $n$ tăng gấp đôi thì sai số giảm một nửa, nên sai số gần $0.55/n$, khoảng một phần tư của cận $2/(n + 1)$. Sự hội tụ chậm, nhưng chứng minh chỉ cần nó là đều.

## Giá trị lớn nhất và giá trị nhỏ nhất

Với các số thực $a$ và $b$,
$$ \max(a, b) = \frac{a + b + |a - b|}{2} , \qquad \min(a, b) = \frac{a + b - |a - b|}{2} . $$ {#eq:sw-max-min}
Áp dụng công thức này tại mỗi điểm cho hai hàm $f$ và $g$. Các hàm $\max(f, g)$ và $\min(f, g)$ là các tổ hợp tuyến tính của $f$, $g$ và $|f - g|$, như @fig:sw-lattice-max cho thấy.

::: figure fig:sw-lattice-max {fig=n3-sw-lattice-max width=0.85}
Hai hàm $f$ và $g$ trên $[0, 1]$ (nét mảnh) và giá trị lớn nhất của chúng $\max(f, g) = \frac12 (f + g + |f - g|)$ (nét đậm). Hàm max đi theo $f$ ở chỗ $f \ge g$ và theo $g$ ở những chỗ còn lại. Nó có các điểm gãy tại những chỗ hai đồ thị cắt nhau, nên nó không phải là một đa thức ngay cả khi $f$ và $g$ là đa thức.
:::

::: definition def:sw-lattice (Dàn hàm)
Một tập $L \subseteq C(K)$ là một **dàn hàm** khi $\max(f, g) \in L$ và $\min(f, g) \in L$ với mọi $f, g \in L$.
:::

::: lean def:sw-lattice
:::

Bằng quy nạp, một dàn chứa giá trị lớn nhất và giá trị nhỏ nhất của mỗi họ hữu hạn các phần tử của nó. Theo @prop:sw-square-root và @eq:sw-max-min, bao đóng của một đại số con của $C(K)$ là một dàn. Các đa thức trên $[0, 1]$ không tạo thành một dàn, nhưng bao đóng của chúng thì có.

## Dạng dàn của định lý

::: theorem thm:sw-lattice (Dạng dàn của định lý Stone-Weierstrass)
Cho $K$ là một không gian mêtric compact có ít nhất hai điểm, và cho $L \subseteq C(K)$ là một dàn hàm. Giả sử với mọi $x \ne y$ trong $K$ và mọi $a, b \in \mathbb{R}$ có một $h \in L$ với $h(x) = a$ và $h(y) = b$. Khi đó $L$ trù mật trong $C(K)$.
:::

::: proof
Cho $f \in C(K)$ và $\varepsilon > 0$. Ta dựng $g \in L$ với $\lVert f - g \rVert_\infty < \varepsilon$ qua hai bước. Bước thứ nhất tạo ra các hàm nằm trên $f - \varepsilon$, và bước thứ hai đẩy chúng xuống dưới $f + \varepsilon$.

Cố định $x \in K$. Với mỗi $y \in K$, chọn $h_y \in L$ với $h_y(x) = f(x)$ và $h_y(y) = f(y)$. Với $y = x$, dùng một điểm thứ hai $z$ bất kỳ của $K$, và đòi hỏi $h_x(x) = f(x)$ và $h_x(z) = f(z)$. Tập
$$ U_y = \{ t \in K : h_y(t) > f(t) - \varepsilon \} $$
là mở, vì $h_y - f$ liên tục, và nó chứa $y$. Các tập $U_y$ phủ không gian compact $K$, nên hữu hạn tập trong số đó, $U_{y_1}, \dots, U_{y_m}$, phủ $K$ (@fig:sw-proof-cover). Đặt $g_x = \max(h_{y_1}, \dots, h_{y_m})$. Khi đó $g_x \in L$, $g_x(x) = f(x)$, và $g_x(t) > f(t) - \varepsilon$ với mọi $t \in K$, vì $t$ nằm trong một $U_{y_j}$ nào đó.

Tập
$$ V_x = \{ t \in K : g_x(t) < f(t) + \varepsilon \} $$
là mở và chứa $x$. Hữu hạn tập trong số đó, $V_{x_1}, \dots, V_{x_k}$, phủ $K$. Đặt $g = \min(g_{x_1}, \dots, g_{x_k})$. Khi đó $g \in L$. Mỗi $g_{x_i}$ lớn hơn $f - \varepsilon$, nên $g > f - \varepsilon$. Mỗi $t$ nằm trong một $V_{x_i}$ nào đó, nên $g(t) \le g_{x_i}(t) < f(t) + \varepsilon$. Vậy $|f(t) - g(t)| < \varepsilon$ với mọi $t$. Hàm liên tục $|f - g|$ đạt giá trị lớn nhất trên $K$ (@thm:mcont-extreme-value), nên $\lVert f - g \rVert_\infty < \varepsilon$.
:::

::: lean thm:sw-lattice
:::

::: figure fig:sw-proof-cover {fig=n3-sw-proof-cover width=0.85}
Bước thứ nhất của chứng minh @thm:sw-lattice trên $K = [0, 1]$, với một điểm $x$ cố định. Mỗi $h_{y_j}$ trùng với $f$ tại $x$ và tại $y_j$. Các thanh dưới trục, cùng màu với các đường, đánh dấu các tập mở $U_{y_j}$ nơi $h_{y_j} > f - \varepsilon$; dải giữa $f - \varepsilon$ và $f + \varepsilon$ được tô bóng. Ba tập này phủ $[0, 1]$, và giá trị lớn nhất của ba hàm nằm trên $f - \varepsilon$.
:::

Chứng minh dùng tính compact hai lần, và chỉ dùng tính liên tục để làm cho các tập $U_y$ và $V_x$ mở. Ngoài ra, thông tin duy nhất nó dùng là giá trị của các hàm tại từng điểm riêng lẻ.

::: check chk:sw-lattices
1. Tính $p_3$ và sai số $\sqrt t - p_3(t)$ tại $t = \frac14$.
2. Viết $\max(f, g, h)$ bằng hai lần lấy max của hai hàm. Chứng minh rằng $\min(f, g) = -\max(-f, -g)$.
3. Tập các hàm tăng trong $C[0, 1]$ có phải là một dàn không? Nó có thỏa mãn điều kiện của @thm:sw-lattice không?
:::
