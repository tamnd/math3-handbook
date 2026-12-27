---
title: "Các cận dưới cho phương pháp bậc nhất"
source: content/C4-optimization/07-acceleration/02-nest-lower-bounds.md
source_hash: "22a966e7"
translator: agent
reviewed_by: ""
---

Phương pháp hạ gradient đạt khoảng cách giá trị $\varepsilon$ trên một hàm lồi L-trơn sau khoảng $1/\varepsilon$ bước (@thm:gdes-convex-rate), còn phương pháp Nesterov của @sec:nest-method sau khoảng $1/\sqrt{\varepsilon}$ bước. Ta cố định một mô hình của các phương pháp dùng gradient, do Nemirovski và Yudin đưa ra [@nemirovski1983], và xây dựng một hàm mà trên đó mọi phương pháp như vậy đều chậm.

## Mô hình của một phương pháp bậc nhất

Một [[first-order-method|phương pháp bậc nhất]] chỉ biết về $f$ qua các gradient tại những điểm nó chọn, và ta đo công việc của nó bằng số gradient.

::: definition def:nest-first-order-model (Phương pháp bậc nhất)
Cho $f : \mathbb{R}^n \to \mathbb{R}$ khả vi. Một phương pháp xuất phát tại $x_0$ là một phương pháp bậc nhất nếu nó tính gradient tại các điểm $y_0 = x_0, y_1, y_2, \dots$, và nếu với mỗi $k \ge 1$ điểm truy vấn $y_k$ và điểm lặp $x_k$ nằm trong
$$ x_0 + \operatorname{span} \{ \nabla f(y_0), \dots, \nabla f(y_{k-1}) \} . $$ {#eq:nest-krylov}
Các hệ số của tổ hợp có thể phụ thuộc theo bất kỳ cách nào vào mọi thứ mà phương pháp đã thấy.
:::

::: lean def:nest-first-order-model
:::

Phương pháp hạ gradient với các bước bất kỳ thỏa định nghĩa, với $y_k = x_k$, và quả cầu nặng của @def:nest-heavy-ball cùng phương pháp Nesterov cũng vậy. Một phương pháp có tiền điều kiện không thỏa định nghĩa, nhưng Nemirovski và Yudin chứng minh các cận cùng bậc cho mọi phương pháp tất định chỉ dùng giá trị và gradient [@nemirovski1983].

Với một hàm bậc hai có gradient $A x - b$, tập @eq:nest-krylov là $x_0$ cộng với [[krylov-subspace|không gian con Krylov]] $\mathcal{K}_k(A, r_0)$ của phần dư $r_0 = b - A x_0$ (@def:nla-krylov-subspace). [[conjugate-gradient|Phương pháp gradient liên hợp]] chọn điểm tốt nhất của tập này theo chuẩn A (@thm:nla-cg-optimal).

Cố định một lớp hàm, chẳng hạn các hàm lồi L-trơn có một điểm cực tiểu cách $x_0$ không quá $R$. Trường hợp xấu nhất của một phương pháp sau $k$ bước là khoảng cách giá trị $f(x_k) - f^*$ lớn nhất trên lớp. Một hàm của $k$ nằm dưới trường hợp xấu nhất của mọi phương pháp bậc nhất là một **cận dưới độ phức tạp** cho lớp. Một phương pháp có cận trên cùng bậc là tối ưu cho lớp, sai khác một hằng số.

## Hàm xấu nhất

Cận đến từ một chuỗi: mỗi tọa độ được ghép với hai tọa độ láng giềng, và chỉ tọa độ đầu tiên cảm nhận số hạng tuyến tính.

::: proposition prop:nest-worst-function (Hàm xấu nhất) {lean="none: các cận giá trị riêng và công thức của điểm cực tiểu của hàm bậc hai này cần đại số ma trận dài"}
Cho $L > 0$ và $n \ge 1$, và cho
$$ f_n(x) = \frac{L}{4} \Big( \frac12 \Big( x_1^2 + \sum_{i=1}^{n-1} (x_i - x_{i+1})^2 + x_n^2 \Big) - x_1 \Big) , \qquad x \in \mathbb{R}^n . $$ {#eq:nest-worst}

1. $f_n(x) = \frac12 x^{\mathsf T} A_n x - b^{\mathsf T} x$, trong đó $A_n = \frac{L}{4} T_n$, ma trận $T_n$ là ma trận ba đường chéo với $2$ trên đường chéo và $-1$ bên cạnh, và $b = \frac{L}{4} e_1$.
2. $0 \le x^{\mathsf T} A_n x \le L \lVert x \rVert^2$ với mọi $x$, nên $f_n$ lồi và L-trơn.
3. Điểm cực tiểu duy nhất là $x^*_i = 1 - \frac{i}{n+1}$ với $i = 1, \dots, n$, và $f_n^* = \frac{L}{8} \big( \frac{1}{n+1} - 1 \big)$.
4. $\lVert x^* \rVert^2 = \frac{n(2n+1)}{6(n+1)} \le \frac{n+1}{3}$.
5. Nếu $k < n$ và $x_{k+1} = \dots = x_n = 0$, thì $f_n(x) = f_k(x_1, \dots, x_k)$. Vậy giá trị nhỏ nhất của $f_n$ trên các vectơ này là $f_k^*$.
:::

::: proof
1. Khai triển các bình phương: $x_1^2 + \sum_{i=1}^{n-1} (x_i - x_{i+1})^2 + x_n^2 = 2 \sum_{i=1}^n x_i^2 - 2 \sum_{i=1}^{n-1} x_i x_{i+1} = x^{\mathsf T} T_n x$. Số hạng tuyến tính là $\frac{L}{4} x_1 = b^{\mathsf T} x$.
2. Dạng $x^{\mathsf T} T_n x$ là một tổng các bình phương, nên nó không nhỏ hơn $0$, và $(s - t)^2 \le 2s^2 + 2t^2$ cho $x^{\mathsf T} T_n x \le 4 \lVert x \rVert^2$. @exr:nest-worst-smooth chứng minh rằng điều này làm $f_n$ lồi và L-trơn.
3. Dạng $x^{\mathsf T} T_n x$ bằng không chỉ khi $x_1 = 0$ và $x_i = x_{i+1}$ với mọi $i$, nên $T_n$ xác định dương và điểm cực tiểu là nghiệm duy nhất của $T_n x = e_1$. Đặt $x^*_i = 1 - i/(n+1)$ cả với $i = 0$ và $i = n + 1$. Các phần tử này tuyến tính theo $i$, nên $-x^*_{i-1} + 2x^*_i - x^*_{i+1} = 0$ với $1 \le i \le n$, và $x^*_0 = 1$, $x^*_{n+1} = 0$ biến các phương trình này thành $T_n x^* = e_1$. Vì $A_n x^* = b$, giá trị là $f_n^* = -\frac12 b^{\mathsf T} x^* = -\frac{L}{8} x^*_1 = \frac{L}{8} \big( \frac{1}{n+1} - 1 \big)$.
4. Với $j = n + 1 - i$, $\lVert x^* \rVert^2 = \sum_{j=1}^n \frac{j^2}{(n+1)^2} = \frac{n(n+1)(2n+1)}{6(n+1)^2} = \frac{n(2n+1)}{6(n+1)}$. Vì $n(2n+1) = 2n^2 + n \le 2(n+1)^2$, giá trị này không quá $\frac{n+1}{3}$.
5. Khi $x_{k+1} = \dots = x_n = 0$, bình phương $(x_k - x_{k+1})^2$ là $x_k^2$, các bình phương sau đó và $x_n^2$ bằng $0$, và @eq:nest-worst trở thành công thức của $f_k$.
:::

::: algorithm alg:nest-worst (Hàm xấu nhất và điểm cực tiểu của nó) {lean="none: thủ tục dựng ma trận và điểm cực tiểu với số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: một số chiều $n$ và một hằng số $L > 0$.
1. đặt $A$ là ma trận không cỡ $n \times n$
2. với $i = 1, \dots, n$:
3. | đặt $A_{ii} = L/2$, và $A_{i,i-1} = A_{i,i+1} = -L/4$ khi các phần tử này tồn tại
4. đặt $b = (L/4) e_1$
5. với $i = 1, \dots, n$: đặt $x^*_i = 1 - i/(n+1)$
6. đặt $f^* = (L/8)(1/(n+1) - 1)$
7. trả về $A$, $b$, $x^*$ và $f^*$
:::

Các hàm `Worst` và `WorstMin` trong `examples/C4/accel/` làm theo thuật toán. Phép kiểm thử `TestWorst` kiểm tra, với $n = 201$ và $L = 1$, rằng gradient tại $x^*$ bằng không và $f(x^*) = f^*$.

## Mỗi gradient một tọa độ

::: proposition prop:nest-krylov-zeros (Mỗi gradient làm lộ ra một tọa độ) {lean="none: chứng minh cần cấu trúc dải của ma trận cùng điều kiện bao tuyến tính, điều dài để viết trong Lean"}
Cho $f = f_n$ là hàm @eq:nest-worst, và cho một phương pháp bậc nhất xuất phát tại $x_0 = 0$. Khi đó với mỗi $k < n$ các điểm $y_k$ và $x_k$ có các phần tử bằng không ở các tọa độ $k + 1, \dots, n$.
:::

::: proof
Cho $V_j$ là tập các vectơ có các phần tử sau tọa độ $j$ bằng không, nên $V_0 = \{0\}$. Hàng $i$ của $A_n$ chỉ có các phần tử khác không ở các cột $i - 1$, $i$ và $i + 1$. Vậy nếu $x \in V_j$ với $j < n$, thì $A_n x \in V_{j+1}$, và vì $b \in V_1$, cũng có $\nabla f_n(x) = A_n x - b \in V_{j+1}$.

Ta chứng minh bằng quy nạp theo $k$ rằng $y_k \in V_k$. Với $k = 0$, $y_0 = x_0 = 0 \in V_0$. Giả sử $y_j \in V_j$ với mọi $j < k$. Khi đó $\nabla f_n(y_j) \in V_{j+1} \subseteq V_k$ với $j < k$, nên bao tuyến tính trong @eq:nest-krylov nằm trong $V_k$. Vì $x_0 = 0$, các điểm $y_k$ và $x_k$ nằm trong $V_k$.
:::

Nói cách khác $\mathcal{K}_k(A_n, b) = V_k$: thông tin lan dọc theo chuỗi mỗi gradient một mắt xích, bất kể phương pháp làm gì với nó (@fig:nest-lower-bound).

::: figure fig:nest-lower-bound {fig=c4-nest-lower-bound width=0.8}
Các phần tử $x_k(i)$ của phương pháp Nesterov (@sec:nest-method) trên hàm xấu nhất $f_{20}$ với $L = 1$, từ $x_0 = 0$, theo chỉ số $i$, với $k = 2$, $5$ và $10$. Các chấm là điểm cực tiểu $x^*_i = 1 - i/21$. Mỗi điểm lặp bằng không sau tọa độ $k$, chẳng hạn $x_2 = (0.375, 0.0625, 0, \dots, 0)$, trong khi $x^*$ dương ở cả $20$ tọa độ. Các khoảng cách giá trị $f(x_k) - f^*$ là $0.0556$, $0.0304$ và $0.0154$, và mỗi giá trị không nhỏ hơn $f_k^* - f_{20}^*$.
:::

`TestWorst` kiểm tra các số không này cho phương pháp Nesterov trên $f_{201}$ với $k \le 100$.

## Cận cho các hàm lồi

::: theorem thm:nest-lower-convex (Cận dưới cho các hàm lồi) {lean="none: Mathlib không có cận dưới về độ phức tạp cho các phương pháp bậc một"}
Cho $L > 0$, cho $k \ge 1$ và $n \ge 2k + 1$, và cho $x_0 \in \mathbb{R}^n$. Có một hàm lồi L-trơn $f$ trên $\mathbb{R}^n$ với một điểm cực tiểu $x^*$ sao cho mọi phương pháp bậc nhất xuất phát tại $x_0$ thỏa
$$ f(x_k) - f^* \ge \frac{3L \lVert x_0 - x^* \rVert^2}{32 (k + 1)^2} . $$ {#eq:nest-lower-convex}
:::

Đây là [@nesterov2018, Theorem 2.1.7]. Hàm phụ thuộc vào $k$, nhưng không phụ thuộc vào phương pháp.

::: proof
Cho $m = 2k + 1$ và $f(x) = f_m(P(x - x_0))$, trong đó $P$ giữ lại $m$ tọa độ đầu. Theo @prop:nest-worst-function, $f$ lồi và L-trơn, với $f^* = f_m^*$ tại $x^* = x_0 + (x^*_1, \dots, x^*_m, 0, \dots, 0)$. Chứng minh có ba bước.

1. Các số không. Như trong @prop:nest-krylov-zeros, $x_k - x_0$ bằng không ở các tọa độ $k + 1, \dots, n$.
2. Giá trị. Theo phần 5 của @prop:nest-worst-function, $f(x_k) \ge f_k^* = \frac{L}{8} \big( \frac{1}{k+1} - 1 \big)$.
3. So sánh. Với $m = 2k + 1$, các phần 3 và 4 cho $f_k^* - f_m^* = \frac{L}{16 (k+1)}$ và $\lVert x_0 - x^* \rVert^2 \le \frac{m+1}{3} = \frac{2(k+1)}{3}$, và hai sự kiện này cho @eq:nest-lower-convex.

@exr:nest-lower-convex-proof thực hiện phần đại số của từng bước.
:::

Phương pháp Nesterov thỏa $f(x_k) - f^* \le 2L \lVert x_0 - x^* \rVert^2 / (k+1)^2$ (@thm:nest-convex-rate). Hai cận khác nhau hệ số $64/3$, nên phương pháp Nesterov tối ưu trên lớp, sai khác hệ số này. Phương pháp hạ gradient, với cận $L R^2 / (2k)$ của @thm:gdes-convex-rate và $R = \lVert x_0 - x^* \rVert$, chỉ bảo đảm khoảng cách giá trị $\varepsilon$ sau khoảng $L R^2 / (2\varepsilon)$ bước, so với bậc $\sqrt{L R^2 / \varepsilon}$.

Điều kiện $n \ge 2k + 1$ là quan trọng: trên một hàm bậc hai trong $\mathbb{R}^n$, gradient liên hợp đạt $x^*$ sau không quá $n$ bước (@thm:nla-cg-optimal). Định lý nói về $n/2$ bước đầu, và đó là tất cả các bước ta có thể trả được khi $n$ lên tới hàng triệu.

## Cận cho các hàm lồi mạnh

Với các hàm lồi mạnh, cùng chuỗi đó, dịch đi một bội của ma trận đơn vị, cho cận tương ứng. Điểm cực tiểu của nó có vô số phần tử khác không, nên ta làm việc trong không gian $\ell^2$ các dãy số thực $x = (x_1, x_2, \dots)$ với $\sum x_i^2 < \infty$.

::: theorem thm:nest-lower-strong (Cận dưới cho các hàm lồi mạnh) {lean="none: Mathlib không có cận dưới về độ phức tạp cho các phương pháp bậc một"}
Cho $0 < \mu < L$, $\kappa = L/\mu$ và $q = (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$. Có một hàm lồi mạnh $f$ trên $\ell^2$ với môđun $\mu$, L-trơn, với điểm cực tiểu $x^*$, sao cho mọi phương pháp bậc nhất xuất phát tại $x_0 = 0$ thỏa, với mọi $k \ge 0$,
$$ \lVert x_k - x^* \rVert^2 \ge q^{2k} \lVert x_0 - x^* \rVert^2 , \qquad f(x_k) - f^* \ge \frac{\mu}{2} q^{2k} \lVert x_0 - x^* \rVert^2 . $$ {#eq:nest-lower-strong}
:::

Đây là [@nesterov2018, Theorem 2.1.13]; ta chỉ đưa ra ý tưởng. Hàm là
$$ f(x) = \frac{L - \mu}{8} \Big( x_1^2 + \sum_{i \ge 1} (x_i - x_{i+1})^2 - 2x_1 \Big) + \frac{\mu}{2} \lVert x \rVert^2 . $$
Ma trận Hesse của nó là $\frac{L - \mu}{4} T + \mu I$ với ma trận ba đường chéo vô hạn $T$, nên phổ của nó nằm trong $[\mu, L]$. Phương trình $\nabla f(x) = 0$ là một hệ thức truy hồi với hệ số hằng, có nghiệm $x^*_i = q^i$, trong đó $q$ là nghiệm nhỏ hơn $1$ của $q^2 - 2 \frac{\kappa + 1}{\kappa - 1} q + 1 = 0$. Như trong @prop:nest-krylov-zeros, $x_k$ bằng không sau tọa độ $k$, nên $\lVert x_k - x^* \rVert^2 \ge \sum_{i > k} q^{2i} = q^{2k} \lVert x^* \rVert^2$. Cận cho khoảng cách giá trị suy ra từ @eq:cvxf-strong-lower tại $x^*$.

Hệ số $q$ là tốc độ của quả cầu nặng trong @thm:nest-heavy-ball-quadratic, nên trên các hàm bậc hai quả cầu nặng là tối ưu. Vì $-\log q \approx 2/\sqrt{\kappa}$, cận buộc phải có khoảng $\frac{\sqrt{\kappa}}{4} \log \frac{1}{\varepsilon}$ bước để đạt khoảng cách giá trị $\varepsilon \mu R^2 / 2$, so với khoảng $\kappa \log \frac{1}{\varepsilon}$ của phương pháp hạ gradient (@cor:gdes-iteration-count): một hệ số khoảng $400$ với $\kappa = 10^4$. @sec:nest-strong lấp khoảng cách này cho mọi hàm lồi mạnh L-trơn.

::: check chk:nest-lower-bounds
Lấy $L = 4$ và $n = 3$ trong @eq:nest-worst. Viết ma trận $A_3$ và vectơ $b$, tìm điểm cực tiểu $x^*$ và $f_3^*$, và kiểm tra các công thức của @prop:nest-worst-function. Rồi cho một phương pháp bậc nhất xuất phát tại $x_0 = 0$. Những phần tử nào của $x_1$ có thể khác không, và giá trị nhỏ nhất mà $f_3$ có thể có tại $x_1$ là bao nhiêu?
:::
