---
title: "Hai nhóm trong một mạng"
source: content/P8-high-dimensional-probability/06-random-matrices/06-rmn-communities.md
source_hash: "acfef512"
translator: agent
reviewed_by: ""
---

Một mạng gồm $n$ người là một bảng: $a_{ij} = 1$ nếu $i$ và $j$ quen nhau, và $a_{ij} = 0$ nếu không. Giả sử những người này thuộc hai nhóm, và hai người cùng nhóm quen nhau với xác suất lớn hơn. Ta thấy bảng nhưng không thấy các nhóm. Ta có thể tìm ra các nhóm không?

::: definition def:rmn-block-model (Hai nhóm có cùng số người) {lean="none: Mathlib không có đồ thị ngẫu nhiên với hai nhóm"}
Cho $n$ chẵn, cho $0 < q < p \le 1$, và cho $v \in \{-1, 1\}^n$ có tổng các tọa độ bằng $0$. Hai nhóm là $\{ i : v_i = 1 \}$ và $\{ i : v_i = -1 \}$. **Mô hình khối ngẫu nhiên** là ma trận đối xứng ngẫu nhiên $A$ có các phần tử $a_{ij} \in \{0, 1\}$ với $i \le j$ độc lập, trong đó $\mathbb{P}(a_{ij} = 1)$ bằng $p$ nếu $i$ và $j$ thuộc cùng một nhóm, và bằng $q$ nếu không.
:::

Các phần tử trên đường chéo cũng có xác suất $p$, để kỳ vọng của ma trận có dạng đơn giản. Trong một mạng không có khuyên, đường chéo bằng $0$. Khi đó ma trận chỉ sai khác một ma trận đường chéo có chuẩn không quá $1$.

Với $e = (1, \ldots, 1)$, kỳ vọng là
$$ \bar A = \mathbb{E} A = \frac{p + q}{2} \, e e^{\mathsf T} + \frac{p - q}{2} \, v v^{\mathsf T} . $$ {#eq:rmn-mean-matrix}
Các vectơ $e$ và $v$ trực giao, và $\lvert e \rvert^2 = \lvert v \rvert^2 = n$. Vậy $\bar A$ có các giá trị riêng $n \frac{p+q}{2}$ và $n \frac{p-q}{2}$, còn mọi giá trị riêng khác bằng $0$. Các dấu của vectơ riêng thứ hai $v / \sqrt n$ cho đúng hai nhóm. Bảng mà ta thấy là $\bar A$ cộng với nhiễu. Khi nào thì một vectơ riêng của $A$ gần với vectơ riêng tương ứng của $\bar A$?

::: theorem thm:rmn-davis-kahan (Định lý Davis-Kahan cho một vectơ riêng) {lean="none: không có trong Mathlib"}
Cho $S$ và $T$ là các ma trận thực đối xứng $n \times n$, với $\lambda_1 \ge \cdots \ge \lambda_n$ là các giá trị riêng của $S$ và $\lambda_1' \ge \cdots \ge \lambda_n'$ là các giá trị riêng của $T$. Cố định $k$, và giả sử $\gamma = \min_{j \ne k} \lvert \lambda_j - \lambda_k \rvert > 0$. Cho $x$ và $y$ là các vectơ đơn vị với $Sx = \lambda_k x$ và $Ty = \lambda_k' y$, và gọi $\alpha \in [0, \frac\pi2]$ là góc giữa đường thẳng qua $x$ và đường thẳng qua $y$. Khi đó
$$ \sin \alpha \le \frac{2 \lVert S - T \rVert}{\gamma} , \qquad \min_{s \in \{-1, 1\}} \lvert x - s y \rvert \le \frac{2 \sqrt2 \, \lVert S - T \rVert}{\gamma} . $$ {#eq:rmn-davis-kahan}
:::

Đây là một dạng của **định lý Davis-Kahan**. Một vectơ riêng chỉ được xác định sai khác dấu, nên cận thứ hai dùng dấu tốt hơn trong hai dấu.

::: proof
Theo bất đẳng thức Weyl (@cor:man-weyl), $\lvert \lambda_k' - \lambda_k \rvert \le \lVert S - T \rVert$. Vậy
$$ \lvert (S - \lambda_k) y \rvert \le \lvert (S - T) y \rvert + \lvert (T - \lambda_k') y \rvert + \lvert \lambda_k' - \lambda_k \rvert \le 2 \lVert S - T \rVert . $$
Viết $y = \langle y, x \rangle x + h$ với $h$ trực giao với $x$. Khi đó $\lvert \langle y, x \rangle \rvert = \cos \alpha$ và $\lvert h \rvert = \sin \alpha$. Vectơ $h$ là một tổ hợp của các vectơ riêng của $S$ ứng với các giá trị riêng khác (@thm:spectral-real), nên $\lvert (S - \lambda_k) y \rvert = \lvert (S - \lambda_k) h \rvert \ge \gamma \lvert h \rvert$. Đây là cận thứ nhất. Với dấu $s$ sao cho $s \langle x, y \rangle = \cos \alpha$, ta có $\lvert x - s y \rvert^2 = 2 - 2 \cos \alpha \le 2 (1 - \cos^2 \alpha) = 2 \sin^2 \alpha$.
:::

Khe $\gamma$ là cần thiết. Với $\gamma = 0$, ngay cả vectơ riêng $x$ cũng không được xác định, và một thay đổi nhỏ của $S$ có thể quay vectơ này đi một góc bất kỳ. @fig:rmn-angle cho một ví dụ với $\gamma = 1$.

::: figure fig:rmn-angle {fig=p8-rmn-angle width=0.85 panels=2}
(a) Các vectơ riêng đơn vị $x$ của $S = \operatorname{diag}(2, 1)$ và $y$ của $T = S + E$ ứng với giá trị riêng lớn nhất, trong đó $E$ có các số $0$ trên đường chéo và số $0.3$ ở hai vị trí còn lại. Góc là $\alpha = 15.5$ độ, và đường màu xám là một phần của đường tròn đơn vị. (b) Đường nét liền là $\sin \alpha$ khi phần tử của $E$ là $r$ thay cho $0.3$, và khi đó $\lVert E \rVert = r$. Đường nét đứt là cận $2r$.
:::

::: theorem thm:rmn-communities (Tìm hai nhóm) {lean="none: dựa trên thm:rmn-upper"}
Cho $A$ là bảng của @def:rmn-block-model, và đặt $\mu = \min(q, p - q)$. Cho $w$ là một vectơ riêng đơn vị của $A$ ứng với giá trị riêng lớn thứ hai. Với một dấu $s \in \{-1, 1\}$, hãy đếm những người $i$ mà $s w_i$ không cùng dấu với $v_i$. Với xác suất ít nhất là $1 - 2e^{-n}$, số lượng này không vượt quá $C / \mu^2$ đối với một trong hai dấu $s$. Hằng số $C = 1{,}152$ là đủ.
:::

::: proof
*Bước 1: nhiễu.* Đặt $E = A - \bar A$ và cho $x$ là một vectơ đơn vị. Khi đó
$$ \langle Ex, x \rangle = \sum_i E_{ii} x_i^2 + \sum_{i < j} 2 E_{ij} x_i x_j $$
là một tổng của các số hạng độc lập có kỳ vọng $0$. Mỗi $E_{ij}$ nằm trong một đoạn có độ dài $1$. Tổng các bình phương của các trọng số là $\sum_i x_i^4 + 4 \sum_{i<j} x_i^2 x_j^2 \le 2 \lvert x \rvert^4 = 2$. Theo bất đẳng thức Hoeffding (@thm:hoeffding), $\mathbb{P}( \lvert \langle Ex, x \rangle \rvert \ge u ) \le 2e^{-u^2}$. Lập luận như trong chứng minh của @thm:rmn-upper, bây giờ với một lưới gồm $9^n$ điểm, $u^2 = n \log 9 + t^2$ và @eq:rmn-net-symmetric, ta được
$$ \mathbb{P}\big( \lVert E \rVert \le 3 (\sqrt n + t) \big) \ge 1 - 2e^{-t^2} \qquad (t \ge 0) , $$ {#eq:rmn-noise}
vì $2 \sqrt{\log 9} < 3$. Với $t = \sqrt n$, ta có $\lVert E \rVert \le 6 \sqrt n$ với xác suất ít nhất là $1 - 2e^{-n}$.

*Bước 2: khe.* Giá trị riêng thứ hai $n \frac{p-q}{2}$ của $\bar A$ cách giá trị riêng thứ nhất một khoảng $nq$, và cách $0$ một khoảng $n \frac{p-q}{2}$. Vậy $\gamma \ge n \mu / 2$, và $\gamma > 0$.

*Bước 3: đếm.* Theo @thm:rmn-davis-kahan, có một dấu $s$ thỏa mãn $\big\lvert \frac{v}{\sqrt n} - s w \big\rvert \le 2 \sqrt2 \cdot \frac{6 \sqrt n}{n \mu/2} = \frac{24 \sqrt2}{\mu \sqrt n}$. Ta nhân với $\sqrt n$ rồi bình phương:
$$ \sum_{i=1}^n \big( v_i - s \sqrt n \, w_i \big)^2 \le \frac{1{,}152}{\mu^2} . $$
Nếu $s w_i$ không cùng dấu với $v_i = \pm 1$ thì số hạng thứ $i$ ít nhất là $1$. Vậy có nhiều nhất $1{,}152/\mu^2$ chỉ số $i$ như vậy.
:::

Số lỗi không tăng theo $n$ khi $p$ và $q$ cố định. Hằng số này quá lớn đối với các mạng nhỏ: với $\mu = 0.1$, cận là $115200$ người. Trong một mẫu cụ thể, phương pháp cho kết quả tốt hơn nhiều.

::: example ex:rmn-network (Bốn trăm người)
Đặt $n = 400$, $p = 0.3$ và $q = 0.1$. Các giá trị riêng khác $0$ của $\bar A$ là $400 \cdot 0.2 = 80$ và $400 \cdot 0.1 = 40$. Trong mẫu của @fig:rmn-network, ba giá trị riêng lớn nhất của $A$ là $81.3$, $41.3$ và $15.2$, còn nhiễu có chuẩn $\lVert E \rVert = 15.3$. Các dấu của vectơ riêng thứ hai cho hai nhóm mà không có lỗi nào. @exr:rmn-errors đếm các lỗi khi $p - q$ nhỏ hơn.
:::

::: figure fig:rmn-network {fig=p8-rmn-network width=1.0 panels=3}
Một bảng với $n = 400$, $p = 0.3$ và $q = 0.1$. (a) Phần của bảng ứng với $100$ người đầu tiên, với một chấm cho mỗi số $1$. (b) Cũng phần đó sau khi sắp xếp những người này theo các tọa độ của vectơ riêng thứ hai $w$. (c) Các tọa độ đã sắp xếp của $\sqrt n \, w$ cho tất cả mọi người. Các đường nét đứt nằm tại $-1$ và $1$, là các giá trị ứng với $\bar A$.
:::

Nhiều mạng lớn có các xác suất $p$ và $q$ tiến tới $0$ khi $n$ tăng. Với những mạng này, cận @eq:rmn-noise quá yếu, vì cận không dùng đến việc các phần tử có phương sai nhỏ. Chương 7 khắc phục điều này.

::: check chk:rmn-communities
1. Chứng minh dùng $q > 0$ ở chỗ nào? Vectơ riêng nào gây khó khăn khi $q = 0$?
2. Vì sao định lý không thể cho biết nhóm nào là nhóm nào?
3. Cho $S = \operatorname{diag}(1, 1)$. Với mỗi vectơ đơn vị $y$, hãy tìm một ma trận $T$ gần $S$ nhận $y$ làm vectơ riêng ứng với giá trị riêng lớn nhất của $T$.
:::
