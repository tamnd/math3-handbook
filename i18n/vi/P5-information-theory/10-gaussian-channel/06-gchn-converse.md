---
title: "Phần đảo"
source: content/P5-information-theory/10-gaussian-channel/06-gchn-converse.md
source_hash: "192ae1c8"
translator: agent
reviewed_by: ""
---

Các hình cầu của mục trước gợi ý rằng không thể đặt vừa nhiều hơn $2^{nC}$ từ. Chứng minh so sánh hai phân phối cho từ đầu ra. Phân phối thứ nhất là phân phối thật khi một từ $x^n$ được gửi. Phân phối thứ hai là phân phối $Q$ của $n$ biến độc lập có phân phối $\mathcal{N}(0, P + N)$, và phân phối này không biết gì về thông điệp. Phân phối $Q$ đóng vai trò của phân phối tích của $q^*$ trong @sec:cnvs-strong-converse.

## Mật độ của n biến

Cho $Y_1, \ldots, Y_n$ độc lập, và cho $Y_i$ có mật độ $w_i$. Khi đó từ $Y^n$ có mật độ đồng thời $w(y^n) = \prod_i w_i(y_i)$ theo nghĩa của @def:joint-density. Với một hình hộp, cả hai vế là cùng một tích của $n$ tích phân một biến. Ta chỉ dùng ba tính chất của các tích như vậy.

1. *Trung bình của tổng.* Một tổng $S = \sum_i s_i(Y_i)$ của các hàm của từng chữ cái có trung bình $\sum_i \mathbb{E} \, s_i(Y_i)$. Các số hạng độc lập, nên các phương sai cũng cộng lại. Mỗi số hạng là một tích phân một biến.
2. *So sánh trên một tập.* Gọi $g(y^n) = \prod_i g_i(y_i)$ là mật độ của một phân phối tích khác $Q$. Nếu $w \le c \, g$ trên một tập $A$ thì $\mathbb{P}(Y^n \in A) \le c \, Q(A)$.
3. *Đổi phân phối.* Cho mọi $w_i$ và $g_i$ đều dương, và cho $T$ là một hàm nhận hữu hạn giá trị. Khi đó trung bình của $T(Y^n) \, \frac{g(Y^n)}{w(Y^n)}$ là trung bình của $T$ dưới $Q$.

Các tính chất 2 và 3 suy ra từ $\int_A w \le c \int_A g$ và $T \cdot \frac gw \cdot w = T g$. Ở đây ta không tính một tích phân nào trên $\mathbb{R}^n$. Ta chỉ cần biết rằng tích phân có tính đơn điệu và bằng 1 đối với một mật độ.

## Phần đảo mạnh

Cho $x$ là một chữ cái và $Y = x + Z$. So sánh mật độ của $Y$ với mật độ $\varphi_{P+N}$:
$$ s(x; Y) = \log \frac{\varphi_N(Y - x)}{\varphi_{P+N}(Y)} = C - \frac{\log e}2 \Big( \frac{Z^2}N - \frac{(x + Z)^2}{P + N} \Big) . $$ {#eq:gchn-log-ratio}
Trung bình của đại lượng này là độ phân kỳ @eq:gchn-normal-divergence với $s = N$ và $t = P + N$, nên
$$ \mathbb{E} \, s(x; Y) = C + \frac{\log e}2 \cdot \frac{x^2 - P}{P + N} . $$ {#eq:gchn-mean-ratio}
Một chữ cái có công suất lớn hơn $P$ cho nhiều hơn $C$, và một chữ cái có công suất nhỏ hơn thì cho ít hơn. Nhưng tổng trên một từ thỏa mãn ràng buộc công suất không vượt quá $nC$.

Để tính phương sai, ta gom các số hạng ngẫu nhiên trong @eq:gchn-log-ratio. Các số hạng này là $\frac{\log e}{P + N} \big( xZ - \frac P{2N} Z^2 \big)$. Ta có $\operatorname{Var} Z = N$. Biến $Z^2$ có phương sai $3N^2 - N^2 = 2N^2$ và không tương quan với $Z$, vì $\mathbb{E} Z^3 = 0$ và $\mathbb{E} Z^4 = 3N^2$ (@ex:gf-mgf-moments). Vậy
$$ \operatorname{Var} s(x; Y) = \frac{(\log e)^2}{(P + N)^2} \Big( x^2 N + \frac{P^2}2 \Big) . $$ {#eq:gchn-var-ratio}

::: theorem thm:gchn-strong-converse (Phần đảo mạnh cho kênh Gauss) {lean="none: chưa có trong Mathlib"}
Đặt $C = \frac12 \log(1 + \frac PN)$ và
$$ V = \frac{(\log e)^2}4 \cdot \frac{4PN + 2P^2}{(P + N)^2} . $$ {#eq:gchn-dispersion}
Với mỗi $\delta > 0$, mỗi mã $(n, M)$ có ràng buộc công suất $P$ và tốc độ $R = \frac1n \log M$ có xác suất thành công trung bình không vượt quá
$$ 2^{-n (R - C - \delta)} + \frac V{n \delta^2} . $$ {#eq:gchn-strong}
Vậy với một tốc độ cố định $R > C$, sai số trung bình của mọi mã như vậy dần tới 1 khi $n \to \infty$.
:::

::: proof
Cho $x^n$ là từ của thông điệp $m$ và đặt $S = \sum_i s(x_i; Y_i)$. Theo @eq:gchn-mean-ratio và ràng buộc công suất,
$$ \mathbb{E} S = nC + \frac{\log e}2 \cdot \frac{\sum_i x_i^2 - nP}{P + N} \le nC . $$
Theo @eq:gchn-var-ratio, phương sai của $S$ không vượt quá $\frac{(\log e)^2}{(P + N)^2} \big( nPN + \frac{nP^2}2 \big) = nV$. Gọi $B$ là tập các đầu ra với $S > n(C + \delta)$. Bất đẳng thức Chebyshev (@thm:chebyshev-inequality) cho $\mathbb{P}(Y^n \in B) \le \frac V{n \delta^2}$.

Ở ngoài $B$, mật độ của $Y^n$ không vượt quá $2^{n(C + \delta)}$ lần mật độ của $Q$. Theo tính chất 2, xác suất thành công đối với $m$ không vượt quá $\frac V{n \delta^2} + 2^{n(C + \delta)} Q(D_m)$. Các tập $D_m$ rời nhau, nên tổng của các số $Q(D_m)$ không vượt quá 1. Trung bình trên $M = 2^{nR}$ thông điệp không vượt quá @eq:gchn-strong. Với $R > C$, lấy $\delta = \frac12 (R - C)$, và cận dần tới 0.
:::

Định lý đúng với mỗi từ có công suất không vượt quá giới hạn, chứ không chỉ với các từ dùng hết công suất. Số $V$ cũng có thể được viết thành $\frac{(\log e)^2}2 \big( 1 - \frac{N^2}{(P + N)^2} \big)$. Vậy $V$ luôn nhỏ hơn $\frac12 (\log e)^2 = 1.041$. Cùng với @thm:gchn-coding, bây giờ ta có cả hai nửa.

::: corollary cor:gchn-capacity (Ranh giới) {lean="none: chưa có trong Mathlib"}
Số $\frac12 \log(1 + \frac PN)$ là cận trên đúng của các tốc độ đạt được của kênh Gauss với công suất nhiễu $N$ và ràng buộc công suất $P$.
:::

::: example ex:gchn-strong-numbers (Phía trên ranh giới)
Cho $P = N = 1$, nên $C = 0.5$ và $V = 0.781$. Ta lấy $\delta$ tốt nhất cho mỗi $n$. Các số là cận cho xác suất thành công trung bình và được làm tròn lên.

| $n$ | $R = 0.6$ | $R = 0.75$ |
| --- | --- | --- |
| 100 | không có cận | 0.2263 |
| 1000 | 0.0960 | 0.0141 |
| 10000 | 0.0081 | 0.0013 |
| 100000 | 0.0008 | 0.0002 |

Với đường dây điện thoại, một giây có $n = 6200$ lần dùng, và $V = 1.041$.
:::

## Một cận với một phân phối tích bất kỳ

Cận tiếp theo yếu hơn khi $n$ lớn, nhưng linh hoạt hơn. Phân phối $Q$ có thể là một tích bất kỳ của các mật độ, các từ không cần thỏa mãn ràng buộc công suất, và nhiễu có thể thay đổi từ vị trí này sang vị trí khác. Ta dùng cận này trong mục tiếp theo, và Chương 12 dùng nó cho hai bên gửi.

::: lemma lem:gchn-product-bound (So sánh với một phân phối tích) {lean="none: chưa có trong Mathlib"}
Cho $M \ge 2$, và cho thông điệp $m$ có phân phối đều trên $\{1, \ldots, M\}$. Đặt $Y_i = x_i(m) + Z_i$ với $i = 1, \ldots, n$, trong đó $Z_1, \ldots, Z_n$ độc lập với nhau và với $m$, và $Z_i$ có phân phối $\mathcal{N}(0, N_i)$ với $N_i > 0$. Cho một bộ giải mã có sai số trung bình $e$. Cho $Q_1, \ldots, Q_n$ là các mật độ dương, liên tục từng khúc, sao cho $\mathbb{E} \, |\log Q_i(Y_i)|$ hữu hạn với mỗi $i$ và mỗi thông điệp. Khi đó
$$ (1 - e) \log M - 1 \le \frac1M \sum_{m=1}^M \sum_{i=1}^n D\big( \mathcal{N}(x_i(m), N_i) \,\Vert\, Q_i \big) . $$ {#eq:gchn-product-bound}
:::

Với các mật độ chuẩn $Q_i$, điều kiện được thỏa mãn, vì $\log Q_i$ là một đa thức bậc 2. Trong một kênh Gauss, mọi $N_i$ đều bằng $N$.

::: proof
Với thông điệp $m$, đặt $S = \sum_i \log \frac{\varphi_{N_i}(Y_i - x_i(m))}{Q_i(Y_i)}$. Với $m$ cố định, trung bình của $S$ hữu hạn, và là tổng bên trong của @eq:gchn-product-bound. Vậy trung bình $\mathbb{E} S$ theo nhiễu và theo $m$ là vế phải.

*Một biến cho bộ giải mã.* Đặt $T = \frac M2$ nếu bộ giải mã đúng, và $T = \frac12$ nếu bộ giải mã sai. Gọi $Q$ là phân phối tích của các mật độ $Q_i$. Nếu đầu ra có phân phối $Q$ và không phụ thuộc vào $m$ thì bộ giải mã đúng với xác suất $\frac1M \sum_m Q(D_m) \le \frac1M$. Vậy khi đó trung bình của $T$ không vượt quá
$$ \frac12 + \Big( \frac M2 - \frac12 \Big) \frac1M \le 1 . $$

*Đổi phân phối.* Với $m$ cố định, tính chất 3 nói rằng trung bình thật của $T \cdot 2^{-S}$ là trung bình của $T$ dưới $Q$. Ta lấy trung bình theo $m$ và được $\mathbb{E} \, T \, 2^{-S} \le 1$.

*Lôgarit.* Với $t > 0$ ta có $\ln t \le t - 1$. Với $t = T \, 2^{-S}$, bất đẳng thức này cho $\mathbb{E} \log T - \mathbb{E} S \le 0$. Ngoài ra
$$ \mathbb{E} \log T = (1 - e)(\log M - 1) + e \cdot (-1) = (1 - e) \log M - 1 . $$
Vậy $(1 - e) \log M - 1 \le \mathbb{E} S$.
:::

## Một giới hạn cho công suất trung bình

Một đài phát thanh có thể đòi hỏi ít hơn: công suất chỉ bị giới hạn tính trung bình trên mọi thông điệp,
$$ \frac1M \sum_{m=1}^M \sum_{i=1}^n x_i(m)^2 \le nP . $$ {#eq:gchn-mean-power}
Khi đó một số từ có thể mạnh, nếu các từ khác yếu. Điều này có làm thay đổi ranh giới không? Dùng @lem:gchn-product-bound với $N_i = N$ và $Q_i = \mathcal{N}(0, P + N)$. Theo @eq:gchn-mean-ratio, vế phải là $nC + \frac{\log e}2 \cdot \frac{a - nP}{P + N}$, trong đó $a$ là vế trái của @eq:gchn-mean-power. Vậy $(1 - e) \log M - 1 \le nC$, tức là
$$ e \ge 1 - \frac CR - \frac1{nR} . $$ {#eq:gchn-weak}
Đây là phần đảo yếu của Chương 8 (@thm:cnvs-weak-converse), và không có tốc độ nào lớn hơn $C$ đạt được.

Phần đảo mạnh thì không còn đúng. Giả sử ta cho phép một sai số trung bình $\varepsilon$, với $0 < \varepsilon < 1$. Trong luận án của mình, Yury Polyanskiy chỉ ra rằng khi đó tốc độ tốt nhất dần tới $\frac12 \log \big( 1 + \frac P{(1 - \varepsilon) N} \big)$ [@polyanskiy2010b]. Số này lớn hơn $C$. Lý do như sau. Một số thông điệp được gán từ gồm toàn số 0 và bị bỏ, còn các thông điệp khác chia nhau công suất của những thông điệp bị bỏ này. @exr:gchn-mean-power yêu cầu bạn xây dựng một mã như vậy.

::: check chk:gchn-converse
1. Một mã cho $P = N = 1$ có $n = 10000$ và tốc độ 0.7. Chặn xác suất thành công của mã này với $\delta = 0.1$.
2. Tính $V$ với $P = N$ và tính giới hạn của $V$ khi $\frac PN \to 0$.
3. Trong @lem:gchn-product-bound, cho mọi từ bằng 0 và $Q_i = \mathcal{N}(0, N)$. Cận nói điều gì?
4. Chứng minh của @thm:gchn-strong-converse dùng ở đâu việc *mỗi* từ đều thỏa mãn ràng buộc công suất?
:::
