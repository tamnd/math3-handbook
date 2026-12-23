---
title: "Dạng toàn phương"
source: content/P8-high-dimensional-probability/06-random-matrices/05-rmn-chaos.md
source_hash: "81ced801"
translator: agent
reviewed_by: ""
---

Bình phương $\lvert Ax \rvert^2$ trong mục trước là một tổng của các số hạng độc lập. Một dạng toàn phương tổng quát $\langle X, AX \rangle = \sum_{i,j} a_{ij} X_i X_j$ của các biến độc lập thì không như vậy, vì mỗi $X_i$ có mặt trong $2n - 1$ số hạng. Bất đẳng thức Bernstein xử lý các số hạng $a_{ii} X_i^2$. Đối với các số hạng có $i \ne j$, ta thay một trong hai bản của $X$ bằng một bản độc lập. Đây là **phép tách rời**.

::: lemma lem:rmn-decoupling (Phép tách rời) {lean="none: không có trong Mathlib"}
Cho $X = (X_1, \ldots, X_n)$ có các tọa độ độc lập với kỳ vọng $0$ và phương sai hữu hạn, cho $X'$ là một bản sao độc lập của $X$, và cho $B$ là một ma trận thực $n \times n$ có các số $0$ trên đường chéo. Khi đó với mọi hàm lồi $F: \mathbb{R} \to \mathbb{R}$
$$ \mathbb{E} F( \langle X, BX \rangle ) \le \mathbb{E} F( 4 \langle X, BX' \rangle ) . $$ {#eq:rmn-decoupling}
:::

Chứng minh lấy một tập ngẫu nhiên $I$ gồm các chỉ số, trong đó mỗi chỉ số được chọn với xác suất $\frac12$. Với một cặp $i \ne j$, xác suất để $i \in I$ và $j \notin I$ là $\frac14$, và đây là nguồn gốc của số $4$. Với $I$ cố định, các thừa số thứ nhất có chỉ số trong $I$, còn các thừa số thứ hai có chỉ số ngoài $I$. Vậy hai họ này độc lập với nhau, và ta có thể thay $X_j$ bằng $X_j'$. @exr:rmn-decoupling trình bày các bước.

::: theorem thm:rmn-hanson-wright (Bất đẳng thức Hanson-Wright) {lean="none: Mathlib không có chuẩn dưới Gauss"}
Cho $X = (X_1, \ldots, X_n)$ có các tọa độ độc lập với kỳ vọng $0$ và $\lVert X_i \rVert_{\psi_2} \le K$, trong đó $K > 0$. Cho $A \ne 0$ là một ma trận thực $n \times n$. Khi đó với mọi $t \ge 0$
$$ \mathbb{P}\big( \lvert \langle X, AX \rangle - \mathbb{E} \langle X, AX \rangle \rvert \ge t \big) \le 2 \exp\Big( - c \min\Big( \frac{t^2}{K^4 \lVert A \rVert_F^2} , \frac{t}{K^2 \lVert A \rVert} \Big) \Big) . $$ {#eq:rmn-hanson-wright}
:::

Đây là **bất đẳng thức Hanson-Wright**. Ma trận không nhất thiết đối xứng, và $c$ là một hằng số tuyệt đối.

::: proof
Gọi $B$ là ma trận nhận được từ $A$ khi thay các phần tử trên đường chéo bằng $0$, và gọi $M$ là giá trị nhỏ nhất trong @eq:rmn-hanson-wright. Với $t = 0$ thì cận bằng $2$, nên ta giả sử $t > 0$. Nếu đường chéo của $A$ hoặc ma trận $B$ bằng $0$ thì phần tương ứng của dạng bằng $0$, và với phần này không có gì phải chứng minh.

*Bước 1: đường chéo.* Các biến $X_i^2 - \mathbb{E} X_i^2$ độc lập và có chuẩn $\psi_1$ không quá $2K^2$ (@lem:sgv-product, @sec:sgv-psi1). Ngoài ra $\sum_i a_{ii}^2 \le \lVert A \rVert_F^2$ và $\lvert a_{ii} \rvert = \lvert \langle A e_i, e_i \rangle \rvert \le \lVert A \rVert$. Vậy @eq:sgv-bernstein-weights cho
$$ \mathbb{P}\Big( \Big\lvert \sum_i a_{ii} (X_i^2 - \mathbb{E} X_i^2) \Big\rvert \ge \frac t2 \Big) \le 2 \exp\Big( - \min\Big( \frac{t^2}{64 K^4 \lVert A \rVert_F^2} , \frac{t}{8 K^2 \lVert A \rVert} \Big) \Big) \le 2 e^{-M/64} . $$ {#eq:rmn-diagonal}

*Bước 2: mômen mũ của phần ngoài đường chéo.* Cho $\lambda \in \mathbb{R}$. Theo @lem:rmn-decoupling, $\mathbb{E} e^{\lambda \langle X, BX \rangle} \le \mathbb{E} e^{4 \lambda \langle X, BX' \rangle}$. Với $X'$ cố định, số mũ là một tổng của các số hạng độc lập $4 \lambda (BX')_i X_i$. Theo @thm:sgv-equivalence, mỗi biến thỏa mãn $\mathbb{E} e^{s X_i} \le e^{K^2 s^2}$, nên kỳ vọng theo $X$ không vượt quá $e^{16 K^2 \lambda^2 \lvert BX' \rvert^2}$. Bây giờ ta dùng một vectơ Gauss chuẩn tắc $g$, độc lập với $X'$, để số mũ trở thành tuyến tính theo $X'$. Với $a^2 = 32 K^2 \lambda^2$ và $a \ge 0$,
$$ \mathbb{E} e^{16 K^2 \lambda^2 \lvert BX' \rvert^2} = \mathbb{E} e^{a \langle g, BX' \rangle} = \mathbb{E} e^{a \langle B^{\mathsf T} g, X' \rangle} \le \mathbb{E} e^{K^2 a^2 \lvert B^{\mathsf T} g \rvert^2} . $$
Bước cuối cùng lấy kỳ vọng theo $X'$ trước, với $g$ cố định. Mọi hàm dưới dấu tích phân đều dương, nên định lý Tonelli (@thm:fub-tonelli) cho phép lấy theo thứ tự nào cũng được.

*Bước 3: tích phân Gauss.* Gọi $s_1 \ge \cdots \ge s_n$ là các giá trị kỳ dị của $B$. Theo phân tích giá trị kỳ dị và tính bất biến của phân phối Gauss dưới các phép quay, $\lvert B^{\mathsf T} g \rvert^2$ có cùng phân phối với $\sum_k s_k^2 g_k^2$. Với $b < \frac12$ ta có $\mathbb{E} e^{b g_k^2} = (1 - 2b)^{-1/2}$, và với $0 \le y \le \frac12$ ta có $(1 - y)^{-1/2} \le e^y$. Vậy khi $64 K^4 \lambda^2 \lVert B \rVert^2 \le \frac12$
$$ \mathbb{E} e^{\lambda \langle X, BX \rangle} \le \prod_k \big( 1 - 64 K^4 \lambda^2 s_k^2 \big)^{-1/2} \le e^{64 K^4 \lambda^2 \lVert B \rVert_F^2} . $$ {#eq:rmn-chaos-moment}

*Bước 4: đuôi của phần ngoài đường chéo.* Nếu $B \ne 0$, đặt $u = t/2$ và $\lambda = \min\big( \frac{u}{128 K^4 \lVert B \rVert_F^2} , \frac{1}{12 K^2 \lVert B \rVert} \big)$. Giá trị $\lambda$ này thỏa mãn điều kiện của Bước 3. Bất đẳng thức Markov cho $\mathbb{P}( \langle X, BX \rangle \ge u ) \le e^{-\lambda u + 64 K^4 \lambda^2 \lVert B \rVert_F^2} \le e^{-\lambda u/2}$, và cận này cũng đúng với $-B$. Ở đây $\lVert B \rVert_F \le \lVert A \rVert_F$ và $\lVert B \rVert \le \lVert A \rVert + \max_i \lvert a_{ii} \rvert \le 2 \lVert A \rVert$. Vậy
$$ \mathbb{P}\Big( \lvert \langle X, BX \rangle \rvert \ge \frac t2 \Big) \le 2 \exp\Big( - \min\Big( \frac{t^2}{1{,}024 K^4 \lVert A \rVert_F^2} , \frac{t}{96 K^2 \lVert A \rVert} \Big) \Big) \le 2 e^{-M/1{,}024} . $$

*Bước 5: tổng.* Vì $\mathbb{E} \langle X, BX \rangle = 0$, xác suất trong @eq:rmn-hanson-wright không vượt quá $4 e^{-M/1{,}024}$. Một xác suất cũng không vượt quá $1$, và $\min(1, 4 e^{-y}) \le 2 e^{-y/2}$ với $y \ge 0$. Vậy $c = 1/2{,}048$ là đủ.
:::

Cận này có dạng Gauss đến $t = K^2 \lVert A \rVert_F^2 / \lVert A \rVert$, và có dạng mũ từ đó trở đi. @fig:rmn-chaos cho một ví dụ.

::: figure fig:rmn-chaos {fig=p8-rmn-chaos width=0.85}
Lôgarit của $\mathbb{P}( \langle g, Ag \rangle - \mathbb{E} \langle g, Ag \rangle \ge t )$ với một vectơ Gauss chuẩn tắc $g$ trong $\mathbb{R}^{101}$ và ma trận đường chéo $A$ có một phần tử bằng $10$ và $100$ phần tử bằng $1$: đường nét liền, tính từ phân phối chính xác. Đường nét đứt là $-t^2/(4 \lVert A \rVert_F^2)$, ứng với tốc độ giảm Gauss. Đường nét chấm có hệ số góc $-1/(2 \lVert A \rVert)$, ứng với tốc độ giảm mũ.
:::

::: example ex:rmn-chi-squared (Trở lại phân phối khi bình phương)
Lấy $A = I_n$ và $X = g$. Khi đó $\lVert A \rVert_F^2 = n$ và $\lVert A \rVert = 1$, và @eq:rmn-hanson-wright chặn $\mathbb{P}( \lvert \lvert g \rvert^2 - n \rvert \ge t )$ bởi $2 \exp(-c' \min(t^2/n, t))$. Đây là @eq:sgv-chi-squared, ở đó $c' = \frac18$. Với phép chiếu trực giao $P$ lên một không gian con $k$ chiều, ta có $\lVert P \rVert_F^2 = \operatorname{tr} P = k$ và $\lVert P \rVert = 1$. Khi đó cận nhận được là cận của một tổng gồm $k$ bình phương, mặc dù cả $n$ tọa độ đều có mặt.
:::

::: corollary cor:rmn-distance (Khoảng cách đến một không gian con) {lean="none: dựa trên thm:rmn-hanson-wright"}
Cho $X$ như trong @thm:rmn-hanson-wright, và giả sử $\mathbb{E} X_i^2 = 1$ với mọi $i$. Cho $H$ là một không gian con cố định của $\mathbb{R}^n$ có số chiều $n - k$, trong đó $k \ge 1$. Khi đó với mọi $t \ge 0$
$$ \mathbb{P}\big( \big\lvert \operatorname{dist}(X, H) - \sqrt k \big\rvert \ge t \big) \le 2 e^{-c t^2/K^4} . $$ {#eq:rmn-distance}
:::

Chứng minh là @exr:rmn-distance. Với $k = n$, hệ quả này là @thm:rvd-norm. Khi $k$ nhỏ, hệ quả cho ít thông tin: một vectơ gồm các dấu có khoảng cách $0$ đến $H = \{ x_1 = x_2 \}$ với xác suất $\frac12$.

::: check chk:rmn-chaos
1. Dùng $n = 1$ và $F(x) = x^2$, hãy chứng tỏ rằng @eq:rmn-decoupling sai với một ma trận có đường chéo khác $0$, nếu $\mathbb{E} X_1^4$ lớn.
2. Cho $X$ là một vectơ gồm các dấu ngẫu nhiên và $A$ là một ma trận đường chéo. @thm:rmn-hanson-wright nói gì, và thực tế thế nào?
3. Tính $\mathbb{E} \langle X, AX \rangle$ khi các tọa độ có kỳ vọng $0$ và phương sai $1$.
:::
