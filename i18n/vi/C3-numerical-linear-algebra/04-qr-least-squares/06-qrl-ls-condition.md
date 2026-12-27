---
title: Tính điều kiện của bài toán bình phương tối thiểu
source: content/C3-numerical-linear-algebra/04-qr-least-squares/06-qrl-ls-condition.md
source_hash: "a43a254e"
translator: agent
reviewed_by: ""
---

Cho $A$ là ma trận cỡ $m \times n$ có hạng cột đầy đủ, và cho $x$ cực tiểu hóa $\lVert b - A x \rVert_2$. Theo A1, $x$ là nghiệm của [[normal-equations|hệ phương trình chuẩn]] $A^{\mathsf T} A x = A^{\mathsf T} b$ (@thm:normal-equations) và của $R x = Q^{\mathsf T} b$ (@thm:least-squares-qr), và @prop:lsq-sensitivity đã chặn sự thay đổi của $x$ khi $b$ thay đổi. Mục này thêm các thay đổi của $A$ và so sánh ba cách tính $x$.

## Góc giữa b và miền giá trị

Cho $r = b - A x$ là phần dư. Nó trực giao với miền giá trị của $A$, nên $b = A x + r$ là một tổng trực giao, và ta định nghĩa góc $\theta \in [0, \pi/2]$ giữa $b$ và miền giá trị bởi
$$ \cos \theta = \frac{\lVert A x \rVert_2}{\lVert b \rVert_2} , \qquad \sin \theta = \frac{\lVert r \rVert_2}{\lVert b \rVert_2} . $$ {#eq:qrl-theta}
Một $\theta$ nhỏ nghĩa là một phép khớp tốt. @fig:qrl-ls-geometry cho thấy hình ảnh này.

::: figure fig:qrl-ls-geometry {fig=c3-qrl-ls-geometry width=0.85}
Bài toán bình phương tối thiểu trong $\mathbb{R}^3$ với $n = 2$. Mặt phẳng là miền giá trị của $A$. Vectơ $b$ (đen) tách thành hình chiếu $A x$ của nó lên mặt phẳng (màu nhấn) và phần dư $r = b - A x$ (xám), trực giao với mặt phẳng. Góc $\theta$ giữa $b$ và mặt phẳng đo mức độ dữ liệu được khớp tốt.
:::

## Các thay đổi của A và b

::: theorem thm:qrl-ls-perturbation (Độ nhạy của bài toán bình phương tối thiểu) {lean="none: khai triển bậc một dùng giả nghịch đảo và một số hạng O(epsilon^2), và Mathlib không có giả nghịch đảo của ma trận thực"}
Cho $A \in \mathbb{R}^{m \times n}$ có hạng cột đầy đủ, cho $x$ là nghiệm bình phương tối thiểu với $b$, có phần dư $r$ và góc $\theta < \pi/2$, và cho $\kappa = \kappa_2(A)$. Với một ma trận $E$ và một vectơ $f$ thỏa $\lVert E \rVert_2 \le \varepsilon \lVert A \rVert_2$ và $\lVert f \rVert_2 \le \varepsilon \lVert b \rVert_2$, cho $x + \delta x$ là nghiệm bình phương tối thiểu với $A + E$ và $b + f$. Khi đó
$$ \delta x = A^{+} (f - E x) + (A^{\mathsf T} A)^{-1} E^{\mathsf T} r + O(\varepsilon^{2}) , $$ {#eq:qrl-ls-first-order}
trong đó $A^{+} = (A^{\mathsf T} A)^{-1} A^{\mathsf T}$, và
$$ \frac{\lVert \delta x \rVert_2}{\lVert x \rVert_2} \le \varepsilon \Bigl( \frac{2 \kappa}{\cos \theta} + \kappa^{2} \tan \theta \Bigr) + O(\varepsilon^{2}) . $$ {#eq:qrl-ls-perturbation}
:::

::: proof
Với $0 \le t \le 1$ và $\varepsilon$ nhỏ, ma trận $A + t E$ có hạng cột đầy đủ, nên nghiệm $x(t)$ với $A + t E$ và $b + t f$ là duy nhất. Nó là nghiệm của hệ phương trình chuẩn $(A + t E)^{\mathsf T} (A + t E) x(t) = (A + t E)^{\mathsf T} (b + t f)$, có các hệ số là đa thức theo $t$, nên $x(t)$ là một hàm trơn của $t$ gần 0. Lấy đạo hàm tại $t = 0$ cho
$$ A^{\mathsf T} A \, x'(0) + (E^{\mathsf T} A + A^{\mathsf T} E) x = A^{\mathsf T} f + E^{\mathsf T} b . $$
Vì $b - A x = r$, đây là $A^{\mathsf T} A \, x'(0) = A^{\mathsf T} (f - E x) + E^{\mathsf T} r$, và $\delta x = x(1) - x(0) = x'(0) + O(\varepsilon^{2})$ cho @eq:qrl-ls-first-order.

Về cận, $\lVert A^{+} \rVert_2 = 1/\sigma_n$ và $\lVert (A^{\mathsf T} A)^{-1} \rVert_2 = 1/\sigma_n^{2}$, với $\sigma_n$ là giá trị kỳ dị nhỏ nhất của $A$. Vậy
$$ \lVert x'(0) \rVert_2 \le \frac{\varepsilon \lVert b \rVert_2 + \varepsilon \lVert A \rVert_2 \lVert x \rVert_2}{\sigma_n} + \frac{\varepsilon \lVert A \rVert_2 \lVert r \rVert_2}{\sigma_n^{2}} . $$
Chia cho $\lVert x \rVert_2$ và dùng $\kappa = \lVert A \rVert_2 / \sigma_n$. Theo @eq:qrl-theta, $\lVert b \rVert_2 \cos \theta = \lVert A x \rVert_2 \le \lVert A \rVert_2 \lVert x \rVert_2$ và $\lVert r \rVert_2 = \lVert b \rVert_2 \sin \theta$. Vậy ba số hạng lần lượt không quá $\varepsilon \kappa / \cos \theta$, $\varepsilon \kappa$ và $\varepsilon \kappa^{2} \tan \theta$. Vì $\kappa \le \kappa / \cos \theta$, tổng không quá vế phải của @eq:qrl-ls-perturbation.
:::

Số hạng $\kappa^{2} \tan \theta$ đến từ $E^{\mathsf T} r$: một thay đổi của $A$ làm quay miền giá trị, và phần dư có thêm một thành phần trong miền giá trị mới. Khi phép khớp tốt, cận vào khoảng $\kappa \varepsilon$. Khi phần dư lớn, $\kappa^{2}$ xuất hiện với mọi phương pháp, vì nó nằm trong chính bài toán.

## Bình phương tối thiểu bằng QR Householder

::: algorithm alg:qrl-lsq (Bình phương tối thiểu bằng QR Householder)
1. phân tích $A$ bằng @alg:qrl-householder-qr, giữ lại các vectơ $v_k$ và các số $\beta_k$
2. $c \leftarrow b$; với $k = 1, \dots, n$: áp dụng $I - \beta_k v_k v_k^{\mathsf T}$ vào $c$
3. giải $R x = c_{1 : n}$ bằng phép thế ngược
4. chuẩn của phần dư là $\lVert c_{n + 1 : m} \rVert_2$
:::

Ma trận $Q$ không bao giờ được tạo ra, và chi phí là $2 m n^{2} - \tfrac23 n^{3}$ flop tới bậc cao nhất. Hệ phương trình chuẩn tốn $m n^{2} + \tfrac13 n^{3}$, khoảng một nửa khi $m \gg n$.

::: theorem thm:qrl-ls-backward-stable (Bình phương tối thiểu bằng QR Householder ổn định ngược) {lean="none: mô hình làm tròn là một giả thiết về phần cứng, như trong A2"}
Cho $A \in \mathbb{R}^{m \times n}$ có hạng cột đầy đủ, và cho $\hat{x}$ được tính bằng @alg:qrl-lsq theo @eq:bks-model. Khi đó $\hat{x}$ là nghiệm bình phương tối thiểu chính xác của
$$ \min_{y} \lVert (b + \Delta b) - (A + \Delta A) y \rVert_2 , \qquad \lVert \Delta a_j \rVert_2 \le \tilde{\gamma}_{mn} \lVert a_j \rVert_2 , \quad \lVert \Delta b \rVert_2 \le \tilde{\gamma}_{mn} \lVert b \rVert_2 . $$ {#eq:qrl-ls-backward}
:::

::: proof
Bước 2 áp dụng vào $b$ cùng các phép phản xạ được tính mà bước 1 áp dụng vào các cột của $A$. Vậy $b$ là thêm một cột cho chứng minh của @thm:qrl-householder-stable, với cùng ma trận trực giao $Q$:
$$ A + \Delta A_1 = Q \begin{bmatrix} \hat{R} \\ 0 \end{bmatrix} , \qquad b + \Delta b = Q \hat{c} , $$
với $\lVert \Delta a_j^{(1)} \rVert_2 \le \tilde{\gamma}_{mn} \lVert a_j \rVert_2$ và $\lVert \Delta b \rVert_2 \le \tilde{\gamma}_{mn} \lVert b \rVert_2$. Theo @thm:dls-triangular-backward, $\hat{x}$ được tính ở bước 3 thỏa mãn $(\hat{R} + \Delta R) \hat{x} = \hat{c}_{1 : n}$ với $\lvert \Delta R \rvert \le \gamma_n \lvert \hat{R} \rvert$. Đặt
$$ \Delta A = \Delta A_1 + Q \begin{bmatrix} \Delta R \\ 0 \end{bmatrix} , \qquad \text{nên} \qquad A + \Delta A = Q \begin{bmatrix} \hat{R} + \Delta R \\ 0 \end{bmatrix} . $$
Với mọi $y$,
$$ \lVert (b + \Delta b) - (A + \Delta A) y \rVert_2^{2} = \lVert \hat{c}_{1 : n} - (\hat{R} + \Delta R) y \rVert_2^{2} + \lVert \hat{c}_{n + 1 : m} \rVert_2^{2} , $$
vì $Q$ trực giao, và số hạng đầu bằng 0 với $y = \hat{x}$. Cột $j$ của $Q [\Delta R; 0]$ có chuẩn không quá $\gamma_n \lVert \hat{r}_j \rVert_2 \le \gamma_n (1 + \tilde{\gamma}_{mn}) \lVert a_j \rVert_2$, và điều này cho cận của $\Delta a_j$.
:::

Cùng với @eq:qrl-ls-perturbation, định lý chặn sai số của $\hat{x}$ bởi một bội của $u (\kappa / \cos \theta + \kappa^{2} \tan \theta)$ tới bậc một. Hệ phương trình chuẩn kém hơn khi phần dư nhỏ. Việc tạo $A^{\mathsf T} A$ trong dấu phẩy động gây ra một sai số có cỡ tương đối $u$ trong một ma trận có điều kiện $\kappa^{2}$ (@prop:dls-normal-equations-condition), nên sai số của chúng có cỡ $u \kappa^{2}$ bất kể $\theta$ là bao nhiêu.

## Thí nghiệm

Phép kiểm thử `TestLeastSquares` dựng các bài toán với $m = 40$, $n = 10$, $\lVert A \rVert_2 = 1$, $\kappa_2(A) = \kappa$, một nghiệm $x$ có chuẩn 1, và một phần dư $r$ có chuẩn $\rho$, trực giao với miền giá trị của $A$. Nó đặt $b = A x + r$, nên nghiệm chính xác đã biết. @fig:qrl-ls-sensitivity cho thấy các sai số tương đối với $\rho = 10^{-10}$ và $\rho = 1$.

Với phần dư nhỏ, QR đi theo $u \kappa$ và hệ phương trình chuẩn đi theo $u \kappa^{2}$: tại $\kappa = 10^{6}$, các sai số là $4.0 \cdot 10^{-12}$ và $1.3 \cdot 10^{-5}$. Tại $\kappa = 10^{9}$, $u \kappa^{2} \approx 10^{2}$, ma trận $A^{\mathsf T} A$ được tính không xác định dương, và Cholesky dừng lại. Với phần dư lớn, cả hai phương pháp đều đi theo $u \kappa^{2}$, và QR tốt hơn với một thừa số từ 1.3 tới 20. Phép kiểm thử kiểm tra rằng sai số của QR giữ dưới $100 u (\kappa + \kappa^{2} \rho)$.

::: figure fig:qrl-ls-sensitivity {fig=c3-qrl-ls-sensitivity width=0.95}
Sai số tương đối của nghiệm bình phương tối thiểu theo $\kappa_2(A)$, cả hai trên thang lũy thừa của mười, với $m = 40$ và $n = 10$. (a) Phần dư có chuẩn $10^{-10}$. (b) Phần dư có chuẩn 1. Chấm đen: QR Householder. Chấm màu nhấn: hệ phương trình chuẩn với Cholesky. Các đường xám là $u \kappa$ và $u \kappa^{2}$. Các chấm màu nhấn bị thiếu đánh dấu các ma trận mà Cholesky thất bại.
:::

## Hệ mở rộng

Phần dư và nghiệm cùng thỏa mãn $r + A x = b$ và $A^{\mathsf T} r = 0$. Đây là một hệ tuyến tính vuông.

::: definition def:qrl-augmented-system (Hệ mở rộng)
Cho $A \in \mathbb{R}^{m \times n}$ và $\alpha > 0$. **Hệ mở rộng** của bài toán bình phương tối thiểu với $A$ và $b$ là
$$ K_\alpha \begin{bmatrix} r / \alpha \\ x \end{bmatrix} = \begin{bmatrix} b \\ 0 \end{bmatrix} , \qquad K_\alpha = \begin{bmatrix} \alpha I_m & A \\ A^{\mathsf T} & 0 \end{bmatrix} . $$ {#eq:qrl-augmented}
:::

::: lean def:qrl-augmented-system
:::

Hàng khối thứ nhất là $r + A x = b$, và hàng thứ hai là $A^{\mathsf T} r / \alpha = 0$. Vậy $(r/\alpha, x)$ là nghiệm của @eq:qrl-augmented khi và chỉ khi $x$ là một nghiệm bình phương tối thiểu với phần dư $r$ (@thm:normal-equations).

::: proposition prop:qrl-augmented (Phổ của ma trận mở rộng) {lean="none: các giá trị riêng cần các giá trị kỳ dị của một ma trận chữ nhật cùng với bội của chúng, mà Mathlib không có"}
Cho $A \in \mathbb{R}^{m \times n}$ với $m \ge n$ có các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_n$, và cho $\alpha > 0$. Ma trận đối xứng $K_\alpha$ có trị riêng $\alpha$ với bội ít nhất $m - n$, và $2n$ trị riêng
$$ \lambda_i^{\pm} = \frac{\alpha}{2} \pm \sqrt{\frac{\alpha^{2}}{4} + \sigma_i^{2}} \qquad (i = 1, \dots, n) . $$ {#eq:qrl-augmented-eigenvalues}
Vậy $K_\alpha$ khả nghịch khi và chỉ khi $A$ có hạng cột đầy đủ, và khi đó nó có $m$ trị riêng dương và $n$ trị riêng âm.
:::

::: proof
Cho $A = U \Sigma V^{\mathsf T}$ là một SVD đầy đủ, với các cột $u_i$ của $U$ và $v_i$ của $V$. Với $i > n$, $A^{\mathsf T} u_i = 0$, nên $K_\alpha (u_i, 0) = (\alpha u_i, 0)$: đây là $m - n$ vectơ riêng độc lập ứng với $\alpha$. Với $i \le n$, thử $(s u_i, t v_i)$. Vì $A v_i = \sigma_i u_i$ và $A^{\mathsf T} u_i = \sigma_i v_i$,
$$ K_\alpha \begin{bmatrix} s u_i \\ t v_i \end{bmatrix} = \begin{bmatrix} (\alpha s + \sigma_i t) u_i \\ \sigma_i s v_i \end{bmatrix} . $$
Vectơ này bằng $\lambda (s u_i, t v_i)$ khi $\alpha s + \sigma_i t = \lambda s$ và $\sigma_i s = \lambda t$, tức là khi $(s, t)$ là một vectơ riêng của $\begin{bmatrix} \alpha & \sigma_i \\ \sigma_i & 0 \end{bmatrix}$. Các trị riêng của ma trận này là các nghiệm của $\lambda^{2} - \alpha \lambda - \sigma_i^{2} = 0$, chính là @eq:qrl-augmented-eigenvalues. $m - n + 2n = m + n$ vectơ riêng tìm được trực giao với nhau, nên đó là tất cả. Nghiệm $\lambda_i^{-}$ bằng 0 khi và chỉ khi $\sigma_i = 0$, và ngược lại thì $\lambda_i^{-} < 0 < \alpha < \lambda_i^{+}$.
:::

Việc chọn $\alpha$ là quan trọng. Với $\alpha = 1$ và $\lVert A \rVert_2 = 1$, $\lambda_1^{+} \approx 1.618$ và $\lvert \lambda_n^{-} \rvert \approx \sigma_n^{2}$, nên $\kappa_2(K_1) \approx 1.618 \kappa^{2}$, tệ như hệ phương trình chuẩn. Với $\alpha = \sigma_n / \sqrt{2}$, $\lambda_n^{-} = -\alpha$ và $\kappa_2(K_\alpha) \approx \sqrt{2} \kappa$ [@bjorck1996, Chapter 2]. Phép kiểm thử `TestAugmentedEigenvalues` tìm được $\kappa_2(K_\alpha) = 141.9$ với $\kappa = 100$.

Hệ mở rộng không tạo ra $A^{\mathsf T} A$. Với $A$ thưa, $K_\alpha$ vẫn thưa, và một phân tích $L D L^{\mathsf T}$ thưa với cách chọn trụ của Chương 3 giải được nó.

::: check chk:qrl-ls-condition
1. Với $b \in \operatorname{range}(A)$, $\theta$ và cận @eq:qrl-ls-perturbation bằng bao nhiêu?
2. Tại sao chứng minh của @thm:qrl-ls-backward-stable cần cùng một $Q$ cho các cột của $A$ và cho $b$?
3. Với $\alpha = 1$ và $\sigma_n = 10^{-3}$, trị riêng $\lambda_n^{-}$ bằng bao nhiêu, với hai chữ số?
:::
