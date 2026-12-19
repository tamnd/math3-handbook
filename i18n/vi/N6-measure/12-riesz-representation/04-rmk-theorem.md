---
title: "Định lý biểu diễn Riesz"
source: content/N6-measure/12-riesz-representation/04-rmk-theorem.md
source_hash: "c1598095"
translator: agent
reviewed_by: ""
---

::: theorem thm:rmk-riesz (Định lý biểu diễn Riesz cho các phiếm hàm dương)
Cho $\Lambda$ là một phiếm hàm tuyến tính dương trên $C_c(X)$. Có đúng một độ đo Radon $\mu$ trên $X$ với
$$ \Lambda f = \int f \, d\mu \qquad \text{với mọi } f \in C_c(X) . $$
Với $U$ mở và $K$ compact, nó thỏa mãn
$$ \mu(U) = \sup \{ \Lambda f : f \prec U \} , \qquad \mu(K) = \inf \{ \Lambda f : K \prec f \} . $$ {#eq:rmk-formulas}
:::

**Định lý biểu diễn Riesz cho phiếm hàm dương** cũng được gọi theo tên Riesz, Markov và Kakutani. Các công thức cho biết cách tìm $\mu$. Trong @fig:rmk-opening, các hàm lều $t_h \prec (1, 2)$ cho các giá trị $\Lambda t_h$ tăng tới $\mu((1, 2))$, và các hàm lều $T_h$ với $[1, 2] \prec T_h$ cho các giá trị giảm tới $\mu([1, 2])$.

::: proof
Tính duy nhất. Cho $\mu$ là một độ đo Radon với $\Lambda f = \int f \, d\mu$ trên $C_c(X)$. Nếu $f \prec U$, thì $f \le \mathbf{1}_U$, nên $\Lambda f \le \mu(U)$. Nếu $K \subseteq U$ là compact, @thm:rmk-urysohn-lch cho $f$ với $K \prec f \prec U$, và $\Lambda f \ge \mu(K)$. Tính chính quy trong trên $U$ bây giờ cho công thức thứ nhất của @eq:rmk-formulas. Vậy $\Lambda$ xác định $\mu$ trên các tập mở, và nhờ tính chính quy ngoài, trên mọi tập Borel.

Sự tồn tại. Định nghĩa $\mu(U)$ với $U$ mở bằng @eq:rmk-formulas. Nếu $U \subseteq V$, thì $f \prec U$ cho $f \prec V$, nên $\mu(U) \le \mu(V)$. Với mọi tập $E \subseteq X$ đặt
$$ \mu^*(E) = \inf \{ \mu(U) : U \supseteq E, \ U \text{ mở} \} . $$
Khi đó $\mu^* = \mu$ trên các tập mở. Ta chứng minh năm khẳng định.

(1) $\mu^*$ là một độ đo ngoài. Chỉ $f = 0$ có $f \prec \varnothing$, nên $\mu^*(\varnothing) = 0$, và $\mu^*$ đơn điệu. Cho $U = \bigcup_j U_j$ với các $U_j$ mở, và $f \prec U$. Hữu hạn tập $U_j$ phủ tập compact $\operatorname{supp} f$, chẳng hạn $U_1, \dots, U_n$. @prop:rmk-partition-unity cho $h_j \prec U_j$ với $\sum_j h_j = 1$ trên $\operatorname{supp} f$. Khi đó $f = \sum_j f h_j$ và $f h_j \prec U_j$, nên $\Lambda f = \sum_j \Lambda(f h_j) \le \sum_j \mu(U_j)$. Do đó $\mu(U) \le \sum_j \mu(U_j)$. Với các tập $E_j$ bất kỳ, chọn các tập mở $U_j \supseteq E_j$ với $\mu(U_j) \le \mu^*(E_j) + \varepsilon 2^{-j}$. Khi đó $\mu^*(\bigcup_j E_j) \le \sum_j \mu^*(E_j) + \varepsilon$.

(2) Các tập mở đo được theo nghĩa Carathéodory. Cho $V$ mở. Ta chứng tỏ $\mu^*(E) \ge \mu^*(E \cap V) + \mu^*(E \setminus V)$ khi $\mu^*(E) < \infty$. Trước hết cho $E = U$ mở. Lấy $f \prec U \cap V$ với $\Lambda f > \mu(U \cap V) - \varepsilon$, và sau đó $g \prec U \setminus \operatorname{supp} f$ với $\Lambda g > \mu(U \setminus \operatorname{supp} f) - \varepsilon$. Giá của $f$ và của $g$ rời nhau, nên $f + g \prec U$, và
$$ \mu(U) \ge \Lambda f + \Lambda g > \mu(U \cap V) + \mu^*(U \setminus V) - 2 \varepsilon , $$
vì $U \setminus V \subseteq U \setminus \operatorname{supp} f$. Với một $E$ tổng quát, lấy một tập mở $U \supseteq E$ với $\mu(U) < \mu^*(E) + \varepsilon$, và áp dụng trường hợp của $U$. Theo @thm:omeas-caratheodory, $\mu^*$ là một độ đo trên một $\sigma$-đại số chứa các tập mở, và do đó chứa các tập Borel. Cho $\mu$ là thu hẹp của nó lên $\mathcal{B}(X)$. Nó chính quy ngoài theo định nghĩa của nó.

(3) Công thức thứ hai của @eq:rmk-formulas đúng, nên $\mu(K) < \infty$. Cho $K \prec f$ và $0 < \varepsilon < 1$. Tập mở $U_\varepsilon = \{f > 1 - \varepsilon\}$ chứa $K$. Nếu $g \prec U_\varepsilon$, thì $g \le f/(1 - \varepsilon)$, nên $\mu(K) \le \mu(U_\varepsilon) \le \Lambda f/(1 - \varepsilon)$. Cho $\varepsilon \to 0$. Ngược lại, với một tập mở $U \supseteq K$, lấy $f$ với $K \prec f \prec U$. Khi đó $\Lambda f \le \mu(U)$, và tính chính quy ngoài cho cận dưới đúng.

(4) $\mu$ chính quy trong trên các tập mở. Cho $c < \mu(U)$, và lấy $f \prec U$ với $\Lambda f > c$. Cho $K = \operatorname{supp} f$. Với mọi tập mở $V \supseteq K$ ta có $f \prec V$, nên $\Lambda f \le \mu(V)$. Theo tính chính quy ngoài, $\mu(K) \ge \Lambda f > c$. Vậy $\mu$ là một độ đo Radon.

(5) $\Lambda f = \int f \, d\mu$. Cả hai vế đều tuyến tính, và $f = f^+ - f^-$ với $f^\pm \in C_c(X)$. Vậy ta có thể lấy $0 \le f \le 1$. Cố định $N \ge 1$. Cho $K_0 = \operatorname{supp} f$, $K_j = \{f \ge j/N\}$ với $j = 1, \dots, N$, và
$$ f_j = \min\Big( \max\Big( f - \frac{j - 1}{N}, 0 \Big), \frac1N \Big) , \qquad j = 1, \dots, N . $$
Khi đó $f = f_1 + \dots + f_N$, hàm $N f_j$ bằng $1$ trên $K_j$, và giá của nó nằm trong $K_{j-1}$. Vậy $K_j \prec N f_j$, và $N f_j \prec U$ với mọi tập mở $U \supseteq K_{j-1}$. Theo (3) và tính chính quy ngoài, $\mu(K_j) \le N \Lambda f_j \le \mu(K_{j-1})$. Các cận này cũng đúng cho $N \int f_j \, d\mu$, vì $\mathbf{1}_{K_j} \le N f_j \le \mathbf{1}_{K_{j-1}}$. Cộng theo $j$: cả $\Lambda f$ và $\int f \, d\mu$ đều nằm giữa $\frac1N \sum_{j=1}^{N} \mu(K_j)$ và $\frac1N \sum_{j=0}^{N-1} \mu(K_j)$. Vậy $|\Lambda f - \int f \, d\mu| \le (\mu(K_0) - \mu(K_N))/N \le \mu(\operatorname{supp} f)/N$. Cho $N \to \infty$.
:::

@fig:rmk-construction cho thấy các hàm $f \prec U$ tiến tới $\mu(U)$ từ dưới lên.

::: figure fig:rmk-construction {fig=n6-rmk-construction width=0.95}
Tập mở $U = (0, 1) \cup (1.5, 3)$ (tô bóng) và $\Lambda f = \int f \, dx$. Hàm $f_r$ bằng $0$ ở ngoài $[a + r, b - r]$, bằng $1$ trên $[a + 2r, b - 2r]$ và tuyến tính ở giữa, trên mỗi khoảng $(a, b)$ của $U$, nên $f_r \prec U$. Nó được vẽ với $r = 0.1, 0.05, 0.02$, với $\Lambda f_r = 2.5 - 6r = 1.9, 2.2, 2.38$. Các giá trị này tăng tới $\mu(U) = 2.5$.
:::

Với một phiếm hàm trên $C_c(\mathbb{R})$ được cho dưới dạng một chương trình, các hàm lều của @fig:rmk-opening cho các cận của độ đo của một khoảng.

::: algorithm alg:rmk-measure (Các cận của độ đo của một khoảng)
1. cho một phiếm hàm dương $\Lambda$ trên $C_c(\mathbb{R})$, một khoảng $[a, b]$ và các độ rộng $h$ với $4h < b - a$
2. với mỗi độ rộng $h$
3. | cho $t_h$ bằng $0$ ở ngoài $[a + h, b - h]$, bằng $1$ trên $[a + 2h, b - 2h]$ và tuyến tính ở giữa
4. | cho $T_h$ bằng $1$ trên $[a, b]$, bằng $0$ ở ngoài $(a - h, b + h)$ và tuyến tính ở giữa
5. | ghi lại $\Lambda t_h \le \mu((a, b))$ và $\mu([a, b]) \le \Lambda T_h$
6. trả về các cận đã ghi lại
:::

```go file=examples/N6/riesz/riesz.go region=bounds
for _, h := range hs {
    lower = append(lower, L(InnerTent(a, b, h)))
    upper = append(upper, L(OuterTent(a, b, h)))
}
return lower, upper
```

Vì $t_h \prec (a, b)$ và $[a, b] \prec T_h$, các cận đúng theo @eq:rmk-formulas. Khi $h$ giảm, $t_h$ tăng tới $\mathbf{1}_{(a, b)}$ và $T_h$ giảm tới $\mathbf{1}_{[a, b]}$. Vậy các cận dần tới $\mu((a, b))$ và $\mu([a, b])$, theo định lý hội tụ đơn điệu và định lý hội tụ bị chặn. Các bài kiểm thử Go kiểm tra các giá trị của @fig:rmk-opening, $1 - 3h$ và $\frac32 + h$, tới $10^{-9}$.

::: check chk:rmk-theorem
1. Cho $\Lambda f = f(0)$ trên $C_c(\mathbb{R})$. Tìm $\mu((-1, 1))$ và $\mu((0, 1))$ từ @eq:rmk-formulas.
2. Trong khẳng định (2), vì sao $f + g \le 1$?
3. Lấy $\Lambda f = \int f \, dx$ trên $C_c(\mathbb{R})$, $f(x) = \max(0, 1 - |x|)$ và $N = 2$ trong khẳng định (5). Tìm $K_0$, $K_1$, $K_2$ và hai cận của $\Lambda f$.
:::
