---
title: "Phân tích thành thừa số"
source: content/N13-harmonic-analysis/09-weights/05-hwt-factors.md
source_hash: "48af1034"
translator: agent
reviewed_by: ""
---

Nếu $w_1$ và $w_2$ là các trọng $A_1$, thì $w_1 w_2^{1-p}$ là một trọng $A_p$. Jones chứng minh rằng mọi trọng $A_p$ đều có dạng này. Chứng minh cần một phương pháp tạo ra các trọng $A_1$ có độ lớn cho trước.

## Một thuật toán cho các hàm trội

::: lemma lem:hwt-algorithm (Thuật toán Rubio de Francia) {lean="none: new; the series is not in Mathlib"}
Cho $\mu$ là một độ đo và $1 \le p < \infty$. Cho $S$ ánh xạ các hàm $h \ge 0$ của $L^p(\mu)$ vào các hàm $Sh \ge 0$ của $L^p(\mu)$, sao cho hầu khắp nơi $S(h_1 + h_2) \le S h_1 + S h_2$ và $S(ch) = c \, S h$ với $c \ge 0$. Giả sử $\lVert Sh \rVert_p \le B \lVert h \rVert_p$ với $B > 0$. Với $h \ge 0$ trong $L^p(\mu)$ đặt
$$ \mathcal{R} h = \sum_{k=0}^\infty \frac{S^k h}{(2B)^k} , \qquad S^0 h = h . $$ {#eq:hwt-algorithm}
Chuỗi hội tụ hầu khắp nơi và trong $L^p(\mu)$, và

1. $h \le \mathcal{R} h$;
2. $\lVert \mathcal{R} h \rVert_p \le 2 \lVert h \rVert_p$;
3. $S(\mathcal{R} h) \le 2B \, \mathcal{R} h$ hầu khắp nơi.
:::

Đây là **thuật toán Rubio de Francia**. Với $S = M$ trên $L^p(\mathbb{R}^n)$, $p > 1$, tính chất 3 là điều kiện @eq:hwt-a1-maximal. Vậy $\mathcal{R} h$ là một trọng $A_1$ nếu $h$ không bằng $0$ hầu khắp nơi (@fig:hwt-algorithm).

::: proof
Ta có $\lVert S^k h \rVert_p \le B^k \lVert h \rVert_p$, nên tổng các chuẩn của các số hạng không quá $\sum_k 2^{-k} \lVert h \rVert_p = 2 \lVert h \rVert_p$. Theo bất đẳng thức Minkowski và định lý hội tụ đơn điệu, chuỗi hội tụ trong $L^p(\mu)$ và hầu khắp nơi. Điều này cho 2, và 1 đúng vì mọi số hạng đều $\ge 0$.

Để chứng minh 3, gọi $h_N$ là tổng các số hạng có $k \le N$. Vì $S$ dưới cộng tính,
$$ S(\mathcal{R} h) \le S(h_N) + S(\mathcal{R} h - h_N) \le \sum_{k=0}^N \frac{S^{k+1} h}{(2B)^k} + S(\mathcal{R} h - h_N) \le 2B \, \mathcal{R} h + S(\mathcal{R} h - h_N) . $$
Chuẩn của số hạng cuối không quá $B \lVert \mathcal{R} h - h_N \rVert_p$, và số này dần tới $0$. Vậy một dãy con của các số hạng này dần tới $0$ hầu khắp nơi.
:::

::: figure fig:hwt-algorithm {fig=n13-hwt-algorithm width=0.95}
Trái: một hàm $h$ trên $[0, 1]$ (xám) và các tổng riêng của $\mathcal{R} h$ với hai đến năm số hạng, với hàm cực đại của một bảng và $B = 4$. Phải: $\mathcal{R} h$ và, nét đứt, $\frac18 M(\mathcal{R} h)$, hàm sau không lớn hơn hàm trước tại bất kỳ điểm nào.
:::

## Định lý Jones

::: theorem thm:hwt-jones (Phân tích Jones) {lean="none: new; Mathlib has no classes of weights"}
Cho $1 < p < \infty$ và cho $w$ là một hàm trọng. Khi đó $w \in A_p$ khi và chỉ khi có các trọng $A_1$ là $w_1$ và $w_2$ với $w = w_1 w_2^{1 - p}$. Với $w_1$ và $w_2$ là các trọng $A_1$ bất kỳ
$$ [w_1 w_2^{1-p}]_{A_p} \le [w_1]_{A_1} \, [w_2]_{A_1}^{p-1} . $$ {#eq:hwt-jones}
:::

Đây là **phân tích Jones** của $w$. Trong chứng minh một hàm $g$ phải thỏa mãn hai điều kiện kiểu $A_1$. Ta đưa cả hai vào cùng một toán tử $S$.

::: proof
*Các tích.* Cho $w = w_1 w_2^{1-p}$ và $v = w^{1 - p'} = w_1^{1 - p'} w_2$. Trên một hình lập phương $Q$ ta có $\frac{1}{w_i} \le \frac{[w_i]_{A_1}}{(w_i)_Q}$ hầu khắp nơi. Vậy
$$ w_Q \le (w_1)_Q \Big( \frac{[w_2]_{A_1}}{(w_2)_Q} \Big)^{p-1} , \qquad v_Q \le \Big( \frac{[w_1]_{A_1}}{(w_1)_Q} \Big)^{p' - 1} (w_2)_Q . $$
Trong $w_Q (v_Q)^{p-1}$ mọi trung bình triệt tiêu nhau, và đây là @eq:hwt-jones. Nói riêng, $w$ khả tích địa phương.

*Các thừa số với $p \ge 2$.* Cho $w \in A_p$ và $s = p - 1 \ge 1$. Với $f \ge 0$ trong $L^p(dx)$ đặt
$$ S_1 f = \Big( w^{-1/p} \, M(f^s w^{1/p}) \Big)^{1/s} , \qquad S_2 f = w^{1/p} \, M(f w^{-1/p}) . $$ {#eq:hwt-two-operators}
Theo @thm:hwt-muckenhoupt, $M$ bị chặn trên $L^p(w)$, và $\int (S_2 f)^p \, dx = \int M(f w^{-1/p})^p \, w \, dx \le C \int f^p \, dx$. Toán tử $M$ cũng bị chặn trên $L^{p'}(v)$, vì $v \in A_{p'}$. Vì $\frac ps = p'$ và $w^{-p'/p} = v$, ta được
$$ \int (S_1 f)^p \, dx = \int M(f^s w^{1/p})^{p'} \, v \, dx \le C \int f^{s p'} \, w^{p'/p} \, v \, dx = C \int f^p \, dx . $$
Với cả hai toán tử, ta có thể đưa một thừa số $c \ge 0$ ra ngoài. Toán tử $S_2$ dưới cộng tính, vì $M$ dưới cộng tính. Với $S_1$ đặt $u = w^{1/p}$. Với mỗi hình cầu $B_r(x)$ số $\big( \frac{1}{|B_r|} \int_{B_r(x)} f^s u \, dy \big)^{1/s}$ là một chuẩn của $f$ trong không gian $L^s$ của một độ đo. Nó dưới cộng tính theo $f$ nhờ bất đẳng thức Minkowski, vì $s \ge 1$. Cận trên đúng theo $r$ cũng dưới cộng tính, và do đó $S_1 f = w^{-1/(ps)} M(f^s u)^{1/s}$ cũng vậy.

Vậy @lem:hwt-algorithm đúng với $S = S_1 + S_2$ trên $L^p(dx)$ với một cận $B$ nào đó. Cho $h(x) = e^{-|x|^2}$ và $g = \mathcal{R} h$. Khi đó $0 < h \le g < \infty$ hầu khắp nơi, và $Sg \le 2B g$. Do đó $S_1 g \le 2B g$ và $S_2 g \le 2B g$, tức là
$$ M(g^{p-1} w^{1/p}) \le (2B)^{p-1} \, g^{p-1} w^{1/p} , \qquad M(g w^{-1/p}) \le 2B \, g w^{-1/p} . $$
Cả hai vế phải đều hữu hạn hầu khắp nơi, nên các hàm $w_1 = g^{p-1} w^{1/p}$ và $w_2 = g w^{-1/p}$ khả tích địa phương. Theo @eq:hwt-a1-maximal chúng là các trọng $A_1$. Các lũy thừa của $g$ triệt tiêu nhau trong $w_1 w_2^{1-p}$, và $\frac1p + \frac{p-1}{p} = 1$. Vậy $w_1 w_2^{1-p} = w$.

*Các thừa số với $p < 2$.* Khi đó $p' > 2$, và $v \in A_{p'}$. Theo trường hợp trên $v = u_1 u_2^{1 - p'}$ với $u_1, u_2$ là các trọng $A_1$. Vì $(1-p)(1-p') = 1$, ta được $w = v^{1-p} = u_2 \, u_1^{1-p}$.
:::

Trường hợp $p < 2$ cần hàm trọng đối ngẫu, vì với $s < 1$ toán tử $S_1$ không dưới cộng tính. Với $p = 2$ định lý nói rằng $w$ là một thương $\frac{w_1}{w_2}$.

::: example ex:hwt-factor-power (Các thừa số của một lũy thừa)
Cho $w = |x|^a$ với $0 < a < n(p - 1)$. Khi đó $w = 1 \cdot \big( |x|^{-a/(p-1)} \big)^{1-p}$, và $-\frac{a}{p-1} > -n$. Vậy $w_1 = 1$ và $w_2 = |x|^{-a/(p-1)}$, một khi ta biết rằng $|x|^{-b} \in A_1$ với $0 \le b < n$. Với $-n < a \le 0$ lấy $w_1 = |x|^a$ và $w_2 = 1$.
:::

## Lôgarit của một hàm trọng

::: proposition prop:hwt-log (Hàm trọng và BMO) {lean="none: Mathlib has neither BMO nor classes of weights"}
1. Cho $w \in A_2$. Khi đó $\log w \in \mathrm{BMO}(\mathbb{R}^n)$ với $\lVert \log w \rVert_{\mathrm{BMO}} \le \log (2 [w]_{A_2})$.
2. Cho $b \in \mathrm{BMO}(\mathbb{R}^n)$ là hàm thực, và cho $c > 0$ với $a = 2^n e \, c \, \lVert b \rVert_{\mathrm{BMO}} < 1$. Khi đó $e^{cb} \in A_2$ với $[e^{cb}]_{A_2} \le \big( 1 + \frac{ea}{1 - a} \big)^2$.
:::

Phần thứ nhất là bất đẳng thức Jensen, và phần thứ hai là tính khả tích hàm mũ @eq:hbm-exponential. Ở @exr:hwt-log có chứng minh. Với $w \in A_p$ và $p < \infty$ bất kỳ, lôgarit cũng thuộc BMO. Thật vậy, nếu $p > 2$, thì $v \in A_{p'} \subseteq A_2$ và $\log w = -(p - 1) \log v$.

Điều kiện về $c$ là cần thiết. Với $b = \log |x|$ trên đường thẳng hàm $e^{cb} = |x|^c$ chỉ thuộc $A_2$ với $|c| < 1$.

::: check chk:hwt-factors
1. Khi áp dụng @lem:hwt-algorithm cho $S = 0$, và cho $Sh = h$ với $B = 1$, ta được gì?
2. Viết $|x|^{1/2}$ trên đường thẳng thành một thương của hai trọng $A_1$.
3. Vì sao trong chứng minh của @thm:hwt-jones không được lấy $h = 0$?
:::
