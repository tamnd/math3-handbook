---
title: "So sánh"
source: content/N24-integral-equations/01-volterra-equations/05-volt-comparison.md
source_hash: "881ea8f5"
translator: agent
reviewed_by: ""
---

Thường ta chỉ có một bất đẳng thức cho một hàm $v$: giá trị $v(t)$ không vượt quá $g(t)$ cộng với một tích phân của chính quá khứ của $v$. Khi đó $v$ không vượt quá nghiệm của phương trình, nếu nhân không âm.

Trong mục này $k$ là một nhân như trong @thm:volt-resolvent (liên tục trên $\Delta$) hoặc như trong @thm:volt-weak-resolvent (kỳ dị yếu). Gọi $R$ là toán tử với nhân giải $r$.

::: theorem thm:volt-comparison (So sánh) {lean="none: Mathlib chỉ có bất đẳng thức Grönwall ở dạng vi phân"}
Cho $k$ và $g, v \in L^1(0, T)$ nhận giá trị thực, và cho $k \ge 0$. Nếu
$$ v(t) \le g(t) + \int_0^t k(t, s) v(s) \, ds $$ {#eq:volt-inequality}
với hầu khắp $t \in [0, T]$, thì $v \le g + Rg$ hầu khắp nơi. Vậy $v \le u$, trong đó $u$ là nghiệm của $u = g + Ku$. Nếu $g$ và $v$ liên tục, thì $v \le u$ trên $[0, T]$.
:::

::: proof
Đặt $d = g + Kv - v$. Hàm này thuộc $L^1(0, T)$, và $d \ge 0$. Định nghĩa của $d$ nói rằng $v = (g - d) + Kv$. Vậy $v$ là nghiệm ứng với vế phải $g - d$, và $v = (g - d) + R(g - d) = u - d - Rd$. Mọi nhân lặp đều là tích phân của các tích của $k$, nên $r = \sum k_n \ge 0$, và $Rd \ge 0$. Do đó $v \le u$ hầu khắp nơi. Khi $g$ và $v$ liên tục, hàm $u$ liên tục, và bất đẳng thức đúng khắp nơi.
:::

Đây là **nguyên lý so sánh cho phương trình Volterra**. Nguyên lý này không cần $g \ge 0$. Khoảng cách giữa $u$ và $v$ là $d + Rd$, nên $r(t, s)$ cho biết một khoảng cách $d$ tại thời điểm $s$ đóng góp thêm bao nhiêu tại thời điểm $t$. @fig:volt-comparison cho một ví dụ.

::: figure fig:volt-comparison {fig=n24-volt-comparison width=0.72}
Trường hợp $g = 1$ và $k = 1$ với $u = e^t$. Hàm $v$ thỏa mãn $v \le g + Kv$ (nét đứt).
:::

::: pitfall pit:volt-negative-kernel (Một nhân âm)
Cho $k = -1$ và $g = 0$, nên $u = 0$. Hàm $v(t) = t - 1$ thỏa mãn $v(t) \le -\int_0^t v(s) \, ds = t - \frac{t^2}{2}$ với $0 \le t \le \sqrt2$. Nhưng $v > 0 = u$ với $t > 1$. Vậy hãy kiểm tra dấu của $k$ trước khi so sánh.
:::

## Bất đẳng thức Grönwall

Với một nhân đơn giản, ta tính được $r$.

::: corollary cor:volt-gronwall (Hai bất đẳng thức kiểu Grönwall) {lean="none: Mathlib có dạng vi phân của bất đẳng thức này"}
Cho $g$ và $v$ nhận giá trị thực và liên tục trên $[0, T]$.

1. Nếu $v(t) \le g(t) + \int_0^t b(s) v(s) \, ds$ với một hàm liên tục $b \ge 0$, thì
$$ v(t) \le g(t) + \int_0^t b(s) \, g(s) \exp \Big( \int_s^t b(x) \, dx \Big) \, ds . $$ {#eq:volt-gronwall}
2. Cho $c \ge 0$ và $0 < \beta \le 1$, và cho $g \ge 0$ tăng, tức là $g(s) \le g(t)$ với $s \le t$. Nếu $v(t) \le g(t) + c \int_0^t (t - s)^{\beta - 1} v(s) \, ds$, thì
$$ v(t) \le g(t) \, E_\beta \big( c \, \Gamma(\beta) \, t^\beta \big) . $$ {#eq:volt-weak-gronwall}
:::

::: proof
*Phần 1.* Với $k(t, s) = b(s)$, đặt $r(t, s) = b(s) \exp \int_s^t b(x) \, dx$. Với $s$ cố định, hàm $x \mapsto e^{\int_s^x b}$ có đạo hàm $b(x) e^{\int_s^x b}$. Vậy $\int_s^t b(x) r(x, s) \, dx = b(s) (e^{\int_s^t b} - 1) = r(t, s) - b(s)$, và $r = k + k \circ r$. Theo phần 4 của @thm:volt-resolvent, $r$ là nhân giải, và @thm:volt-comparison cho khẳng định cần tìm.

*Phần 2.* Đặt $k(t, s) = c (t - s)^{\beta - 1}$. Đây là nhân của @prop:volt-mittag-leffler với $\lambda = c \Gamma(\beta)$, và $r \ge 0$. Vì $g(s) \le g(t)$ với $s \le t$, ta có $v(t) \le g(t) + \int_0^t r(t, s) g(s) \, ds \le g(t) (1 + \int_0^t r(t, s) \, ds)$. Biểu thức trong ngoặc là nghiệm ứng với vế phải 1, tức là $E_\beta(\lambda t^\beta)$.
:::

Phần 1 là @thm:dep-gronwall của N4, với một chứng minh khác. Khi $g$ là hằng số và $b = L$, phần này nói rằng $v \le g e^{Lt}$.

## Nghiệm phụ thuộc vào dữ kiện như thế nào

Thường ta chỉ biết $g$ và $k$ với một sai số. Khi đó nghiệm sai bao nhiêu? Ta ký hiệu giá trị tuyệt đối lớn nhất trên $[0, T]$ là $\lVert \cdot \rVert_\infty$.

::: corollary cor:volt-stability (Các thay đổi nhỏ của dữ kiện) {lean="none: Mathlib không có phương trình Volterra"}
Cho $0 < \beta \le 1$, cho $k = m \cdot (t - s)^{\beta - 1}$ và $\tilde k = \tilde m \cdot (t - s)^{\beta - 1}$ với $m$ và $\tilde m$ liên tục trên $\Delta$, và cho $|m| \le M$. Cho $u, \tilde u \in C[0, T]$ là các nghiệm của $u = g + Ku$ và $\tilde u = \tilde g + \tilde K \tilde u$ với $g, \tilde g \in C[0, T]$. Khi đó
$$ \lVert u - \tilde u \rVert_\infty \le \Big( \lVert g - \tilde g \rVert_\infty + \lVert \tilde u \rVert_\infty \max_{0 \le t \le T} \int_0^t |k(t, s) - \tilde k(t, s)| \, ds \Big) \, E_\beta \big( M \, \Gamma(\beta) \, T^\beta \big) . $$ {#eq:volt-stability}
Với $\beta = 1$, trường hợp của các nhân liên tục, thừa số cuối là $e^{MT}$.
:::

::: proof
Trừ hai phương trình cho nhau: $u - \tilde u = (g - \tilde g) + (K - \tilde K) \tilde u + K(u - \tilde u)$. Gọi $\varepsilon$ là biểu thức trong ngoặc lớn của @eq:volt-stability. Khi đó $v = |u - \tilde u|$ liên tục và thỏa mãn $v(t) \le \varepsilon + M \int_0^t (t - s)^{\beta - 1} v(s) \, ds$. Áp dụng phần 2 của @cor:volt-gronwall với hằng số $g = \varepsilon$ và với $c = M$.
:::

::: example ex:volt-frozen (Một cận lớn hơn mức cần thiết rất nhiều)
Cho $u = 1 + \int_0^t u(s) \, ds$, nên $u = e^t$ và $M = 1$. Cho $\tilde u = 1 + 1.01 \int_0^t \tilde u(s) \, ds$, nên $\tilde u = e^{1.01 t}$. Với $T = 5$, tích phân của $|k - \tilde k|$ không vượt quá $0.05$, và cận là $e^{5.05} \cdot 0.05 \cdot e^5 = 1158$. Sai số thật là $e^{5.05} - e^5 = 7.6$. Cận này đúng, nhưng nó xem như sai số đã đạt giá trị lớn nhất ngay từ đầu.
:::

Thừa số $E_\beta(M \Gamma(\beta) T^\beta)$ tăng nhanh theo $T$. Với thời gian dài, các cận như vậy nói được rất ít, và @sec:volt-paley-wiener tìm ra một cách để nói được nhiều hơn.

::: check chk:volt-comparison
1. Cho $v$ liên tục với $v(t) \le 2 + 3 \int_0^t v(s) \, ds$. Chặn $v(t)$.
2. Phát biểu @thm:volt-comparison cho một bất đẳng thức $v \ge g + Kv$ với $k \ge 0$. Làm thế nào để suy ra phát biểu ấy từ định lý?
3. Cho $k \ge 0$ và $k \le \tilde k$, cả hai liên tục, và cho $g \ge 0$. Chỉ ra rằng các nghiệm thỏa mãn $u \le \tilde u$.
:::
