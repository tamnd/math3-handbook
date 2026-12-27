---
title: Các hệ đối xứng không xác định
source: content/C3-numerical-linear-algebra/11-gmres/06-gmr-minres.md
source_hash: "b1b35cc6"
translator: agent
reviewed_by: ""
---

Phương pháp gradient liên hợp cần một ma trận đối xứng xác định dương. Với một ma trận đối xứng có trị riêng mang cả hai dấu, bước lặp của nó có thể không tồn tại, vì $T_k$ có thể suy biến. GMRES vẫn chạy được, và với một ma trận đối xứng nó có một hệ thức truy hồi ngắn.

## MINRES

Cho $A$ đối xứng. Khi đó $H_k = V_k^{\mathsf T} A V_k$ vừa đối xứng vừa Hessenberg, nên nó là ma trận ba đường chéo $T_k$ của quá trình Lanczos (@def:arn-lanczos). Hệ thức Arnoldi trở thành $A V_k = V_{k + 1} \tilde{T}_k$, trong đó $\tilde{T}_k$ là $T_k$ thêm hàng $\beta_k e_k^{\mathsf T}$. Mỗi cột của $\tilde{T}_k$ có nhiều nhất ba phần tử, nên sau các phép quay, ma trận tam giác $R_k$ chỉ có đường chéo của nó và hai đường chéo phía trên.

::: definition def:gmr-minres (MINRES) {lean="none: một định nghĩa không hình thức của một thuật toán dựa vào GMRES, quá trình Lanczos và một phép cập nhật bằng mã giả"}
**MINRES** là GMRES cho một ma trận đối xứng, được thực hiện với quá trình Lanczos thay cho Arnoldi và với phép cập nhật dưới đây.
:::

Đặt $D_k = V_k R_k^{-1}$, với các cột $d_1, \dots, d_k$. Khi đó $D_k R_k = V_k$, và vì $R_k$ có ba đường chéo, cột $j$ của đẳng thức này cho
$$ d_j = \bigl( v_j - r_{j - 1, j} \, d_{j - 1} - r_{j - 2, j} \, d_{j - 2} \bigr) / r_{jj} . $$ {#eq:gmr-minres-d}
Các phần tử $g_1, \dots, g_{k - 1}$ không đổi ở bước $k$ (@prop:gmr-givens-residual), nên $x_k = x_0 + D_k g = x_{k - 1} + g_k d_k$.

::: algorithm alg:gmr-minres (MINRES)
1. $\gamma_1 \leftarrow \lVert r_0 \rVert$, $v_1 \leftarrow r_0 / \gamma_1$, $d_0 = d_{-1} \leftarrow 0$
2. với $k = 1, 2, \dots$
3. | một bước Lanczos: $\alpha_k$, $\beta_k$, $v_{k + 1}$
4. | áp dụng $G_{k - 2}$, $G_{k - 1}$ cho cột $(\beta_{k - 1}, \alpha_k, \beta_k)$; chọn $G_k$ đưa $\beta_k$ về không
5. | $d_k$ theo @eq:gmr-minres-d; $\ x_k \leftarrow x_{k - 1} + c_k \gamma_k d_k$; $\ \gamma_{k + 1} \leftarrow -s_k \gamma_k$
6. | nếu $\lvert \gamma_{k + 1} \rvert \le \mathrm{tol} \cdot \lVert b \rVert$, dừng
:::

Một bước tốn một phép nhân và khoảng $15 n$ phép toán, và MINRES lưu vài vectơ (khoảng bảy). Trong số học chính xác, các bước lặp của nó là các bước lặp của GMRES, và phép kiểm thử Go `TestMINRES` thấy hai đường cong phần dư bằng nhau đến $10^{-12}$. MINRES là của Paige và Saunders [@paige1975].

## Hai khoảng

Với $A$ đối xứng, @thm:gmr-diagonalizable đúng với $\kappa(X) = 1$, nên bài toán là xấp xỉ bằng đa thức trên các trị riêng. Cho chúng nằm trong $[-b, -a] \cup [a, b]$ với $0 < a < b$, và đặt $\kappa = b / a$. Viết $C_l$ cho đa thức Chebyshev bậc $l$ (@def:bap-chebyshev-t), vì $T_k$ là ma trận Lanczos.

::: proposition prop:gmr-minres-intervals (MINRES trên hai khoảng) {lean="none: cận cần cận theo giá trị riêng, thm:gmr-diagonalizable, và một đa thức của bài toán Chebyshev trên hai khoảng, và cả hai đều chưa được phát biểu ở đây"}
Nếu các trị riêng của ma trận đối xứng $A$ nằm trong $[-b, -a] \cup [a, b]$ thì
$$ \frac{\lVert r_k \rVert}{\lVert r_0 \rVert} \le 2 \Bigl( \frac{\kappa - 1}{\kappa + 1} \Bigr)^{\lfloor k / 2 \rfloor} . $$ {#eq:gmr-two-intervals}
:::

::: proof
Đặt $l = \lfloor k / 2 \rfloor$ và $t_0 = (b^2 + a^2) / (b^2 - a^2)$. Đa thức
$$ q(x) = \frac{C_l \bigl( (b^2 + a^2 - 2 x^2) / (b^2 - a^2) \bigr)}{C_l(t_0)} $$
có bậc $2 l \le k$ và $q(0) = 1$, nên $q \in \mathcal{P}_k^0$. Với $a^2 \le x^2 \le b^2$, đối số của $C_l$ nằm trong $[-1, 1]$, nên $\lvert q(x) \rvert \le 1 / C_l(t_0)$. Theo @eq:bap-chebyshev-outside, $C_l(t_0) \ge \frac12 \bigl( t_0 + \sqrt{t_0^2 - 1} \bigr)^l$, và
$$ t_0 + \sqrt{t_0^2 - 1} = \frac{\kappa^2 + 1 + 2 \kappa}{\kappa^2 - 1} = \frac{\kappa + 1}{\kappa - 1} . $$
Bây giờ dùng @thm:gmr-diagonalizable với $\kappa(X) = 1$.
:::

Phép thế $x \mapsto x^2$ ánh xạ cả hai khoảng lên $[a^2, b^2]$, có số điều kiện là $\kappa^2$. Vậy hai bước trên hai khoảng được lợi bằng một bước trên một khoảng với số điều kiện $\kappa^2$. Với một ma trận xác định dương có trị riêng trong $[a, b]$, tốc độ mỗi bước là $(\sqrt{\kappa} - 1) / (\sqrt{\kappa} + 1)$; trên hai khoảng nó vào khoảng $((\kappa - 1) / (\kappa + 1))^{1/2}$, chậm hơn nhiều. Với hai khoảng có cùng độ dài, $[\alpha, \beta] \cup [\gamma, \delta]$ với $\alpha < \beta < 0 < \gamma < \delta$, cùng ý tưởng đó cho cận [@greenbaum1997]
$$ 2 \Bigl( \frac{\sqrt{\lvert \alpha \delta \rvert} - \sqrt{\lvert \beta \gamma \rvert}}{\sqrt{\lvert \alpha \delta \rvert} + \sqrt{\lvert \beta \gamma \rvert}} \Bigr)^{\lfloor k / 2 \rfloor} . $$

@fig:gmr-minres-intervals cho thấy trường hợp $a = 1$, $b = 2$, khi cận là $2 (1/3)^{\lfloor k / 2 \rfloor}$. Phần dư bám sát cận, và nó không đổi ở các bước lẻ. Phổ đối xứng qua 0 và $r_0$ có trọng số bằng nhau trên $\pm \lambda$, nên phần chẵn $(p(x) + p(-x))/2$ của một đa thức tốt ngang đa thức đó. MINRES cần 26 bước để giảm phần dư đi một thừa số $10^{-6}$. Trên $[1, 2]$ nó cần 8 bước.

::: figure fig:gmr-minres-intervals {fig=c3-gmr-minres-intervals width=0.9}
MINRES trên một ma trận đường chéo có 100 trị riêng cách đều trong mỗi khoảng $[-2, -1]$ và $[1, 2]$. (a) Đa thức $q$ của chứng minh với $k = 6$. (b) Các phần dư, cận $2 (1/3)^{\lfloor k / 2 \rfloor}$, và MINRES trên 200 trị riêng trong $[1, 2]$.
:::

::: check chk:gmr-minres
1. Vì sao $H_k$ là ma trận ba đường chéo khi $A$ đối xứng?
2. Vì sao MINRES chỉ cần lưu vài vectơ?
3. Vì sao một phổ ở cả hai phía của 0 khó hơn một phổ ở một phía?
:::
