---
title: "Cận từ cả hai phía"
source: content/P8-high-dimensional-probability/06-random-matrices/04-rmn-two-sided.md
source_hash: "8c5e2f3b"
translator: agent
reviewed_by: ""
---

Đối với giá trị kỳ dị nhỏ nhất, ta cần chính độ dài $\lvert Ax \rvert$. Bây giờ các hàng không nhất thiết có các tọa độ độc lập. Ta đòi hỏi các hàng $A_1, \ldots, A_m$ là các vectơ đẳng hướng độc lập (@def:rvd-isotropic). Khi đó $\lvert Ax \rvert^2 = \sum_i \langle A_i, x \rangle^2$ là một tổng của các số hạng độc lập, và tổng này có kỳ vọng $m$ nếu $x$ là một vectơ đơn vị.

::: theorem thm:rmn-two-sided (Chặn các giá trị kỳ dị từ hai phía) {lean="none: Mathlib không có chuẩn dưới Gauss"}
Cho $A$ là một ma trận $m \times n$ có các hàng $A_i$ độc lập và đẳng hướng, và cho $\lVert A_i \rVert_{\psi_2} \le K$ với mọi $i$. Khi đó với mọi $t \ge 0$, với xác suất ít nhất là $1 - 2e^{-t^2}$,
$$ \sqrt m - C K^2 ( \sqrt n + t ) \le s_n(A) \le s_1(A) \le \sqrt m + C K^2 ( \sqrt n + t ) . $$ {#eq:rmn-two-sided}
Chính xác hơn, với $\delta = C K^2 ( \sqrt n + t ) / \sqrt m$ và với cùng xác suất đó
$$ \Big\lVert \frac1m A^{\mathsf T} A - I_n \Big\rVert \le \max(\delta, \delta^2) . $$ {#eq:rmn-gram}
Hằng số $C = 12$ là đủ.
:::

::: proof
Đặt $\eta = \max(\delta, \delta^2)$ và $S = \frac1m A^{\mathsf T} A - I_n$.

*Bước 1: từ @eq:rmn-gram suy ra @eq:rmn-two-sided.* Cho $x$ là một vectơ đơn vị và đặt $z = \lvert Ax \rvert / \sqrt m \ge 0$. Theo @eq:rmn-gram, $\lvert z^2 - 1 \rvert = \lvert \langle Sx, x \rangle \rvert \le \eta$. Nếu $\lvert z - 1 \rvert > \delta$ thì $\lvert z^2 - 1 \rvert = \lvert z - 1 \rvert (z + 1) \ge \lvert z - 1 \rvert \max(1, \lvert z - 1 \rvert) > \eta$, mâu thuẫn. Vậy $\big\lvert \lvert Ax \rvert - \sqrt m \big\rvert \le \delta \sqrt m$ với mọi vectơ đơn vị $x$, và @eq:rmn-extreme cho khẳng định.

*Bước 2: một hướng.* Với một vectơ đơn vị $x$, đặt $Y_i = \langle A_i, x \rangle^2 - 1$. Các biến này độc lập. Chúng có kỳ vọng $0$, vì các hàng đẳng hướng. Theo @lem:sgv-product, bình phương có chuẩn $\psi_1$ không quá $K^2$, và phép trừ kỳ vọng nhân chuẩn này lên không quá hai lần (@sec:sgv-psi1), nên $\lVert Y_i \rVert_{\psi_1} \le 2K^2$. Ta cũng có $K \ge 1$, vì $1 = \mathbb{E} \langle A_i, x \rangle^2 \le K^2$ (@prop:sgv-norm). Áp dụng bất đẳng thức Bernstein @eq:sgv-bernstein-weights cho các trọng số $\frac1m$, ta được với mọi $u \ge 0$
$$ \mathbb{P}\big( \lvert \langle Sx, x \rangle \rvert \ge u \big) \le 2 \exp\Big( - \min\Big( \frac{m u^2}{16 K^4} , \frac{mu}{4 K^2} \Big) \Big) \le 2 \exp\Big( - \frac{m}{16 K^4} \min(u^2, u) \Big) . $$ {#eq:rmn-one-direction}

*Bước 3: mọi hướng.* Cho $\mathcal N$ là một $\frac14$-lưới của $S^{n-1}$ gồm không quá $9^n$ điểm. Theo @eq:rmn-net-symmetric, chỉ cần $\lvert \langle Sx, x \rangle \rvert < \eta/2$ với mọi $x \in \mathcal N$. Với $u = \eta/2$ ta có $\min(u^2, u) \ge \frac14 \min(\eta^2, \eta) = \frac14 \delta^2$, trong cả hai trường hợp $\delta \le 1$ và $\delta > 1$. Vậy xác suất để điều kiện này không được thỏa mãn không vượt quá
$$ 9^n \cdot 2 \exp\Big( - \frac{m \delta^2}{64 K^4} \Big) = 2 \exp\Big( n \log 9 - \frac{C^2}{64} (\sqrt n + t)^2 \Big) \le 2 e^{-t^2} \quad \text{với } C = 12 , $$
vì $144/64 = 2.25 > \log 9 > 1$.
:::

Định lý chỉ cho thông tin về $s_n(A)$ khi $m$ lớn hơn $C^2 K^4 n$. Nếu $m$ lớn hơn nhiều so với số này thì $A / \sqrt m$ chỉ nhân mỗi độ dài với một hệ số gần $1$. Ta giải phương trình $\delta = C K^2 (\sqrt n + t)/\sqrt m$ theo $m$.

::: corollary cor:rmn-isometry (Các ma trận ngẫu nhiên có số hàng lớn hơn nhiều so với số cột gần như là phép đẳng cự) {lean="none: dựa trên thm:rmn-two-sided"}
Cho $A$ như trong @thm:rmn-two-sided, và cho $0 < \delta \le 1$ và $t \ge 0$. Nếu $m \ge 144 K^4 (\sqrt n + t)^2 / \delta^2$ thì với xác suất ít nhất là $1 - 2e^{-t^2}$
$$ (1 - \delta) \lvert x \rvert \le \frac{1}{\sqrt m} \lvert Ax \rvert \le (1 + \delta) \lvert x \rvert \qquad \text{với mọi } x \in \mathbb{R}^n . $$ {#eq:rmn-isometry}
:::

Điểm khác với các phép chiếu ngẫu nhiên của Chương 3 là cụm từ "với mọi": ở đó hữu hạn độ dài được giữ gần đúng (@cor:cms-few-dimensions), còn ở đây độ dài của mọi vectơ trong cả một không gian $n$ chiều được giữ gần đúng. Cuốn C5 dùng những phép nhúng như vậy của các không gian con để giải nhanh bài toán bình phương tối thiểu. Đường tròn đơn vị trong @fig:rmn-ellipse cho thấy hiệu ứng này với $n = 2$.

::: figure fig:rmn-ellipse {fig=p8-rmn-ellipse width=0.85 panels=2}
Ảnh của đường tròn đơn vị qua $A/\sqrt m$ với năm ma trận Gauss độc lập $A$ cỡ $m \times 2$. Các trục chính được quay trở lại mặt phẳng, tức là hình vẽ ảnh qua ma trận $(\frac1m A^{\mathsf T} A)^{1/2}$. Đường nét đứt là đường tròn đơn vị. (a) $m = 10$. (b) $m = 200$.
:::

Khi các phần tử là Gauss và $m \ge n$, các hằng số bằng $1$. Với xác suất ít nhất là $1 - 2e^{-t^2/2}$, mọi giá trị kỳ dị nằm giữa $\sqrt m - \sqrt n - t$ và $\sqrt m + \sqrt n + t$ [@davidsonszarek2001]. Kết quả này dựa vào các cận $\mathbb{E} s_1 \le \sqrt m + \sqrt n$ và $\mathbb{E} s_n \ge \sqrt m - \sqrt n$, và các cận đó cần sự so sánh các quá trình Gauss trong Chương 8.

Ta không thể bỏ chuẩn $K$.

::: example ex:rmn-coupon (Các hàng lấy từ một cơ sở)
Cho các hàng là các bản sao độc lập của $\sqrt n \, e_J$, trong đó $J$ có phân phối đều trên $\{1, \ldots, n\}$, như trong @ex:rvd-basis. Các hàng này đẳng hướng, và $K^2 = n/\log(n + 1)$. Nếu không có hàng nào bằng $\sqrt n \, e_k$ thì $A e_k = 0$ và $s_n(A) = 0$. Số các $k$ như vậy có kỳ vọng $n (1 - \frac1n)^m$. Hai số cho trước cùng không xuất hiện với xác suất $(1 - \frac2n)^m \le (1 - \frac1n)^{2m}$, nên phương sai không vượt quá kỳ vọng. Theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality), xác suất để $s_n(A) > 0$ không vượt quá nghịch đảo của kỳ vọng này. Với $m = an$, nghịch đảo đó vào khoảng $e^a/n$. Vậy không có bội hằng số nào của $n$ đủ dùng cho mọi phân phối đẳng hướng.
:::

::: check chk:rmn-two-sided
1. Hãy viết định lý cho $n = 1$. Đây là bất đẳng thức nào của một chương trước?
2. Các hàng của $A$ độc lập và có phân phối đều trên mặt cầu bán kính $\sqrt n$. Bạn có thể dùng $K$ nào?
3. Cho các hàng đẳng hướng, nhưng tất cả bằng cùng một vectơ ngẫu nhiên $X$. Các giá trị kỳ dị của $A$ là gì?
:::
