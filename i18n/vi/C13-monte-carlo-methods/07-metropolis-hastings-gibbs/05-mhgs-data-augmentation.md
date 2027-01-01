---
title: "Hai khối và bổ sung dữ liệu"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/05-mhgs-data-augmentation.md
source_hash: "ce5699c3"
translator: agent
reviewed_by: ""
---

Thường thì mục tiêu $\pi_X$ mà ta quan tâm khó lấy mẫu, nhưng nó là biên của một phân phối đồng thời có các phân phối có điều kiện đơn giản. Trong một mô hình có dữ liệu bị thiếu, $x$ là tham số và $y$ là phần bị thiếu. Khi đó bộ lấy mẫu Gibbs trên cặp này cho một xích của $x$, và xích này có một cấu trúc mà một xích Metropolis-Hastings tổng quát không có.

## Xích biên

Cho $\pi(x, y)$ là một mật độ xác suất trên $E_X \times E_Y$ đối với $\lambda_X \otimes \lambda_Y$, cả hai đều σ-hữu hạn. Cho $\pi_X$ và $\pi_Y$ là các mật độ biên của nó, và cho $\pi(y \mid x)$ và $\pi(x \mid y)$ là các mật độ có điều kiện của nó như trong @eq:mhgs-conditional.

::: definition def:mhgs-data-augmentation (Bổ sung dữ liệu) {lean="none: Mathlib has no Gibbs sampler"}
Xích **bổ sung dữ liệu** (data augmentation) cho $\pi_X$ với phép bổ sung $\pi$ có hạch
$$ P(x, dx') = \Bigl( \int \pi(y \mid x) \, \pi(x' \mid y) \, \lambda_Y(dy) \Bigr) \lambda_X(dx') . $$ {#eq:mhgs-da-kernel}
Một bước từ $x$ rút $Y$ từ $\pi(\cdot \mid x)$ rồi rút $X'$ từ $\pi(\cdot \mid Y)$.
:::

Các cặp của phép quét tuần tự hai khối tạo thành một bộ lấy mẫu Gibbs trên $E_X \times E_Y$, và các tọa độ $x$ của nó tạo thành xích bổ sung dữ liệu. Thật vậy, $X_{k+1}$ được rút từ $\pi(\cdot \mid Y_k)$, và $Y_k$ đã được rút từ $\pi(\cdot \mid X_k)$. Khi biết $X_k$, cặp lần rút này không phụ thuộc vào các trạng thái trước đó. Vậy $(X_k)$ là một xích Markov với hạch @eq:mhgs-da-kernel.

Với một hàm $\varphi$ trên $E_X$, cho $(E\varphi)(y) = \int \varphi(x) \, \pi(x \mid y) \, \lambda_X(dx)$, tức là kỳ vọng có điều kiện của $\varphi(X)$ khi biết $Y = y$ khi $(X, Y)$ có phân phối $\pi$. Ta viết $\langle \varphi, \psi \rangle_{\pi_X} = \int \varphi \psi \, \pi_X \, d\lambda_X$ và $L^2(\pi_X)$ cho tập các hàm có $\langle \varphi, \varphi \rangle_{\pi_X} < \infty$.

::: theorem thm:mhgs-two-block (Xích hai khối là dương) {lean="none: Mathlib has no Gibbs sampler"}
Hạch bổ sung dữ liệu $P$ khả nghịch đối với $\pi_X$. Với mọi $\varphi, \psi \in L^2(\pi_X)$,
$$ \langle \varphi, P\psi \rangle_{\pi_X} = \int (E\varphi)(y) \, (E\psi)(y) \, \pi_Y(y) \, \lambda_Y(dy) , $$ {#eq:mhgs-two-block}
và nói riêng $\langle \varphi, P\varphi \rangle_{\pi_X} \ge 0$.
:::

::: proof
Trước hết cho $\varphi, \psi \ge 0$. Ta khẳng định rằng $\pi_X(x) \pi(y \mid x) = \pi_Y(y) \pi(x \mid y)$ với hầu mọi $(x, y)$. Theo @eq:mhgs-conditional, cả hai vế bằng $\pi(x, y)$ khi $\pi_X(x)$ và $\pi_Y(y)$ dương và hữu hạn. Khi $\pi_X(x) = 0$, vế trái bằng $0$, và $\pi(x, \cdot) = 0$ hầu khắp nơi, nên vế phải bằng $0$ với hầu mọi $y$. Trường hợp $\pi_Y(y) = 0$ cũng vậy khi đổi vai trò cho nhau, và các điểm nơi $\pi_X$ hoặc $\pi_Y$ bằng vô cùng tạo thành một tập có độ đo không. Theo @eq:mhgs-da-kernel và định lý Tonelli,
$$ \begin{aligned} \langle \varphi, P\psi \rangle_{\pi_X} &= \int \varphi(x) \, \pi_X(x) \int \pi(y \mid x) \, (E\psi)(y) \, \lambda_Y(dy) \, \lambda_X(dx) \\ &= \int \pi_Y(y) \, (E\psi)(y) \int \varphi(x) \, \pi(x \mid y) \, \lambda_X(dx) \, \lambda_Y(dy) , \end{aligned} $$
và tích phân bên trong là $(E\varphi)(y)$. Đây là @eq:mhgs-two-block cho các hàm không âm.

Với $\varphi, \psi \in L^2(\pi_X)$ tổng quát, bất đẳng thức Cauchy-Schwarz cho xác suất $\pi(x \mid y) \lambda_X(dx)$ cho $(E|\varphi|)(y)^2 \le (E\varphi^2)(y)$, và trường hợp trên với $\varphi^2$ và $\psi = 1$ cho $\int (E\varphi^2) \pi_Y \, d\lambda_Y = \langle \varphi, \varphi \rangle_{\pi_X}$. Vậy $E|\varphi|$ và $E|\psi|$ nằm trong $L^2(\pi_Y)$. Khi đó trường hợp trên, áp dụng cho $|\varphi|$ và $|\psi|$, chỉ ra rằng mọi tích phân đều hội tụ tuyệt đối, và phép tính vẫn đúng theo định lý Fubini.

Vế phải của @eq:mhgs-two-block đối xứng theo $\varphi$ và $\psi$. Với $\varphi = \mathbf{1}_A$ và $\psi = \mathbf{1}_B$, đây là tính khả nghịch của $P$. Với $\psi = \varphi$, vế phải là $\int (E\varphi)^2 \pi_Y \, d\lambda_Y \ge 0$.
:::

Tính dương có một hệ quả trực tiếp cho các tự hiệp phương sai. Cho $\varphi \in L^2(\pi_X)$ với $\pi_X(\varphi) = 0$, và cho $X_0$ có phân phối $\pi_X$. Khi đó $\operatorname{Cov}(\varphi(X_0), \varphi(X_k)) = \langle \varphi, P^k \varphi \rangle_{\pi_X}$. Tính khả nghịch làm cho $P$ tự liên hợp trên $L^2(\pi_X)$. Vậy với $k = 2m$, đại lượng này là $\langle P^m \varphi, P^m \varphi \rangle_{\pi_X} \ge 0$, và với $k = 2m + 1$, nó là $\langle P^m \varphi, P P^m \varphi \rangle_{\pi_X} \ge 0$. Mọi tự hiệp phương sai của một xích bổ sung dữ liệu dừng đều không âm.

## Ví dụ Gauss

Lấy phân phối chuẩn hai chiều @eq:mhgs-bivariate. Theo @eq:mhgs-gibbs-normal, một bước của xích biên từ $x$ là
$$ x' = \rho y + \sqrt{1 - \rho^2} \, \xi_1 = \rho^2 x + \rho \sqrt{1 - \rho^2} \, \xi_2 + \sqrt{1 - \rho^2} \, \xi_1 , $$
trong đó $y = \rho x + \sqrt{1 - \rho^2} \, \xi_2$. Nhiễu có phân phối chuẩn với kỳ vọng $0$ và phương sai $\rho^2 (1 - \rho^2) + (1 - \rho^2) = 1 - \rho^4$. Vậy xích biên là xích AR(1) $X_{k+1} = \rho^2 X_k + \sqrt{1 - \rho^4} \, \zeta_{k+1}$ với các $\zeta_k$ chuẩn tắc độc lập. Phân phối chuẩn tắc là bất biến, như phải thế. Nếu $X_0$ chuẩn tắc, thì $\operatorname{Cov}(X_0, X_k) = \rho^{2k}$, một giá trị không âm, như định lý dự đoán.

Một quỹ đạo $n$ lượt quét có giá trị bằng bao nhiêu lần rút độc lập? Với $f(x) = x$ và $X_0$ chuẩn tắc,
$$ \begin{aligned} n \operatorname{Var}\Bigl( \frac{1}{n} \sum_{k=0}^{n-1} X_k \Bigr) &= 1 + 2 \sum_{k=1}^{n-1} \Bigl( 1 - \frac{k}{n} \Bigr) \rho^{2k} \\ &\to 1 + 2 \sum_{k \ge 1} \rho^{2k} = \frac{1 + \rho^2}{1 - \rho^2} , \end{aligned} $$ {#eq:mhgs-gibbs-variance}
trong đó giới hạn đúng theo định lý hội tụ bị trội, vì $\sum_k \rho^{2k} < \infty$. Giới hạn này là *phương sai tiệm cận* của $f$. Chương 8 định nghĩa nó cho các xích tổng quát trong Mục 8.8 và chứng minh định lý giới hạn trung tâm đứng sau nó; ở đây ta chỉ cần chuỗi số. Với $\rho = 0.9$, nó bằng $1.81/0.19 \approx 9.53$. Vậy trung bình của $n$ lượt quét có phương sai của trung bình của khoảng $n/9.53$ lần rút độc lập. Với $\rho = 0.99$, thừa số này là $99.50$.

Chương trình chạy $10^6$ lượt quét từ $(0, 0)$ với hạt giống $(2026, 75)$ và ước lượng phương sai tiệm cận bằng phương pháp trung bình theo lô với $100$ lô. Cho $s^2$ là phương sai mẫu của $b$ trung bình theo lô. Nếu chúng độc lập và chuẩn với phương sai $v$, thì $(b - 1) s^2 / v$ sẽ có phân phối khi bình phương với $b - 1$ bậc tự do, có phương sai $2(b - 1)$. Ước lượng của phương sai tiệm cận tỉ lệ với $s^2$, nên sai số chuẩn tương đối của nó vào khoảng $\sqrt{2/(b - 1)}$. Với $b = 100$, giá trị này là $0.14$.

Chương trình nhận được $10.26$ với $\rho = 0.9$ và $108.6$ với $\rho = 0.99$, với các sai số chuẩn $1.5$ và $15$ theo quy tắc này. Với một tự tương quan mẫu $r_k = c_k / c_0$ của một quỹ đạo $x_0, \ldots, x_{n-1}$ có trung bình $m$, sai số của $r_k$, xét tới bậc nhất, là trung bình của các số hạng $((x_i - m)(x_{i+k} - m) - r_k (x_i - m)^2) / c_0$. Các trung bình theo lô của các số hạng này cho một sai số chuẩn của $r_k$. Các tự tương quan mẫu tại các độ trễ $1$ và $2$ với $\rho = 0.9$ là $0.810$ và $0.657$, với các sai số chuẩn $0.0006$ và $0.0010$, so với $\rho^2 = 0.81$ và $\rho^4 = 0.6561$.

Quét ngẫu nhiên với $p_1 = p_2 = 1/2$ cũng có một phương sai tiệm cận chính xác. Cho $Z_k = (X_k, Y_k)$ sau $k$ lần cập nhật đơn. Một lần cập nhật rút $x$ hoặc $y$ từ phân phối có điều kiện của nó, mỗi khả năng với xác suất $1/2$. Theo @eq:mhgs-gibbs-normal, kỳ vọng có điều kiện của $x$ mới là $\rho Y_k$, và của $y$ mới là $\rho X_k$. Vậy
$$ \mathbb{E}[Z_{k+1} \mid Z_k] = A Z_k , \qquad A = \frac{1}{2} \begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix} , $$
và $\mathbb{E}[Z_k \mid Z_0] = A^k Z_0$. Cho $Z_0$ có phân phối $\pi$, với ma trận hiệp phương sai $S = 2A$, và cho $e_1 = (1, 0)^\top$. Khi đó $\operatorname{Cov}(X_0, X_k) = \mathbb{E}[X_0 \, e_1^\top A^k Z_0] = e_1^\top A^k S e_1$. Ma trận $A$ có các trị riêng $\lambda_\pm = (1 \pm \rho)/2$ với các vectơ riêng $(1, \pm 1)^\top$, và $S e_1 = (1, \rho)^\top = \frac{1 + \rho}{2} (1, 1)^\top + \frac{1 - \rho}{2} (1, -1)^\top$. Do đó
$$ \operatorname{Cov}(X_0, X_k) = \frac{1 + \rho}{2} \lambda_+^k + \frac{1 - \rho}{2} \lambda_-^k . $$
Tổng theo mọi $k \in \mathbb{Z}$, như trong @eq:mhgs-gibbs-variance, là phương sai tiệm cận trên mỗi lần cập nhật đơn:
$$ \frac{1 + \rho}{2} \cdot \frac{1 + \lambda_+}{1 - \lambda_+} + \frac{1 - \rho}{2} \cdot \frac{1 + \lambda_-}{1 - \lambda_-} = \frac{(1 + \rho)^2 (3 + \rho) + (1 - \rho)^2 (3 - \rho)}{2 (1 - \rho^2)} = \frac{3 + 5 \rho^2}{1 - \rho^2} . $$ {#eq:mhgs-random-scan-variance}
Với $\rho = 0.9$, giá trị này là $7.05/0.19 = 705/19 \approx 37.1$ trên mỗi lần cập nhật đơn, hay khoảng $18.6$ trên mỗi hai lần cập nhật, so với $9.53$ cho một lượt quét của quét tuần tự. Vậy với cùng chi phí, quét ngẫu nhiên kém hơn quét tuần tự. Với hạt giống $(2026, 75)$ và $100$ lô, chương trình ước lượng được $28.97$ trên mỗi lần cập nhật đơn, với sai số chuẩn khoảng $4.1$. Qua $30$ hạt giống từ $(2026, 75)$ đến $(2026, 104)$, các ước lượng có trung bình $38.4$ và độ lệch chuẩn $5.7$, nên trung bình có sai số chuẩn $1.0$.

::: check chk:mhgs-data-augmentation

1. Với ví dụ Gauss và $\rho = 0.5$, phương sai tiệm cận của $f(x) = x$ bằng bao nhiêu?
2. Vì sao @thm:mhgs-two-block loại trừ một xích bổ sung dữ liệu có $X_1 = -X_0$ với mọi $X_0$?
3. Cho $Y$ độc lập với $X$ dưới $\pi$. Hạch bổ sung dữ liệu là gì?
:::
