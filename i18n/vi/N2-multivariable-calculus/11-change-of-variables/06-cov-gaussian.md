---
title: Tích phân Gauss trong n chiều
source: content/N2-multivariable-calculus/11-change-of-variables/06-cov-gaussian.md
source_hash: "e24cbcf5"
translator: agent
reviewed_by: ""
---

Các phân phối chuẩn của xác suất có hàm mật độ dạng $e^{-q(\mathbf{x})}$, trong đó $q$ là một dạng toàn phương. Để có một hàm mật độ, ta phải chia cho tích phân của $e^{-q}$ trên $\mathbb{R}^n$. Mục này tính tích phân đó bằng một phép đổi biến tuyến tính. Cùng ý tưởng đó, chọn các tọa độ trong đó một dạng toàn phương là tổng các bình phương, đã xuất hiện trong A1 dưới dạng chéo hóa một ma trận đối xứng.

## Trường hợp chuẩn

Tích phân suy rộng trên $\mathbb{R}^n$ của các hàm không âm là giới hạn trên các hình lập phương $Q_a = [-a, a]^n$, như trong @sec:mult-improper. Mọi họ tăng khác gồm các tập đo được Jordan lấp đầy $\mathbb{R}^n$ đều cho cùng giới hạn, miễn là mỗi tập của họ này nằm trong một tập của họ kia. Chứng minh giống như với các hình vuông và các hình tròn trong mặt phẳng.

Trên hình lập phương $Q_a$, hàm $e^{-\lVert \mathbf{x} \rVert^2} = e^{-x_1^2} \cdots e^{-x_n^2}$ là một tích, nên theo định lý Fubini (@cor:mult-iterated)
$$ \int_{Q_a} e^{-\lVert \mathbf{x} \rVert^2} \, d\mathbf{x} = \Big( \int_{-a}^a e^{-t^2} \, dt \Big)^n \to \pi^{n/2} , $$
theo @prop:gaussian-integral-polar. Vậy
$$ \int_{\mathbb{R}^n} e^{-\lVert \mathbf{x} \rVert^2} \, d\mathbf{x} = \pi^{n/2} . $$ {#eq:cov-gauss-standard}

## Dạng xác định dương

Cho $A$ là một ma trận đối xứng cỡ $n \times n$. Dạng toàn phương $\mathbf{x} \cdot A\mathbf{x}$ là xác định dương nếu $\mathbf{x} \cdot A\mathbf{x} > 0$ với mọi $\mathbf{x} \ne \mathbf{0}$. Theo định lý phổ của A1 (@thm:spectral-real), $A = Q \Lambda Q^{\mathsf{T}}$ với một ma trận trực giao $Q$ và một ma trận chéo $\Lambda$ gồm các trị riêng $\lambda_1, \dots, \lambda_n$. Dạng toàn phương xác định dương khi và chỉ khi mọi $\lambda_i > 0$, và khi đó $\det A = \lambda_1 \cdots \lambda_n > 0$.

::: proposition prop:gaussian-integral-rn (Tích phân Gauss trong $\mathbb{R}^n$) {lean="none: thư viện này chỉ có trường hợp ma trận là bội dương của ma trận đơn vị, chưa có trường hợp ma trận xác định dương bất kỳ"}
Cho $A$ là một ma trận đối xứng xác định dương cỡ $n \times n$. Khi đó
$$ \int_{\mathbb{R}^n} e^{-\mathbf{x} \cdot A\mathbf{x}} \, d\mathbf{x} = \frac{\pi^{n/2}}{\sqrt{\det A}} . $$ {#eq:cov-gauss-rn}
:::

::: proof
Gọi $\Lambda^{-1/2}$ là ma trận chéo với các phần tử $1/\sqrt{\lambda_i}$, và đặt $B = Q \Lambda^{-1/2}$. Khi đó
$$ B^{\mathsf{T}} A B = \Lambda^{-1/2} Q^{\mathsf{T}} Q \Lambda Q^{\mathsf{T}} Q \Lambda^{-1/2} = \Lambda^{-1/2} \Lambda \Lambda^{-1/2} = I , $$
nên với $\mathbf{x} = B\mathbf{u}$ ta được $\mathbf{x} \cdot A\mathbf{x} = \mathbf{u} \cdot B^{\mathsf{T}} A B \mathbf{u} = \lVert \mathbf{u} \rVert^2$. Định thức của $Q$ bằng $\pm 1$, nên $|\det B| = 1/\sqrt{\lambda_1 \cdots \lambda_n} = 1/\sqrt{\det A}$. Theo @thm:linear-change-volume,
$$ \int_{B(Q_a)} e^{-\mathbf{x} \cdot A\mathbf{x}} \, d\mathbf{x} = \frac{1}{\sqrt{\det A}} \int_{Q_a} e^{-\lVert \mathbf{u} \rVert^2} \, d\mathbf{u} . $$
Các hình hộp bình hành $B(Q_a)$ lớn dần theo $a$ và lấp đầy $\mathbb{R}^n$. Mỗi hình nằm trong một hình lập phương $Q_b$, và mỗi hình lập phương $Q_b$ nằm trong một $B(Q_a)$ nào đó, vì $B$ và $B^{-1}$ làm thay đổi độ dài nhiều nhất với các hệ số $\lVert B \rVert$ và $\lVert B^{-1} \rVert$. Vậy khi $a \to \infty$, vế trái dần tới tích phân trên $\mathbb{R}^n$, và vế phải dần tới $\pi^{n/2} / \sqrt{\det A}$ theo @eq:cov-gauss-standard.
:::

@fig:cov-ellipse-area cho thấy phép đổi biến với $n = 2$. Các tập mức của $\mathbf{x} \cdot A\mathbf{x}$ là các elip, với các trục dọc theo các vectơ riêng của $A$. Ánh xạ $B$ biến các đường tròn thành các elip đó, và hệ số $1/\sqrt{\det A}$ là diện tích của elip $\mathbf{x} \cdot A\mathbf{x} \le 1$ chia cho $\pi$.

::: figure fig:cov-ellipse-area {fig=n2-ellipse-area width=0.85}
Dạng toàn phương $x^2 + xy + y^2 = \mathbf{x} \cdot A\mathbf{x}$ với $A = \begin{bmatrix} 1 & 1/2 \\ 1/2 & 1 \end{bmatrix}$. (a) Các đường tròn $\lVert \mathbf{u} \rVert = 0.5, 1, 1.5$ trong mặt phẳng $\mathbf{u}$. (b) Ảnh của chúng qua $B = Q\Lambda^{-1/2}$ là các đường mức $x^2 + xy + y^2 = 0.25, 1, 2.25$. Các trị riêng là $\frac32$ theo hướng $(1, 1)$ và $\frac12$ theo hướng $(1, -1)$, nên các elip dài theo hướng $(1, -1)$. Elip được tô $x^2 + xy + y^2 \le 1$ có diện tích $\pi/\sqrt{\det A} = 2\pi/\sqrt3 \approx 3.628$.
:::

::: example ex:cov-gauss-2d (Một hàm Gauss trong mặt phẳng)
Với $q(x, y) = x^2 + xy + y^2$, ma trận là $A = \begin{bmatrix} 1 & 1/2 \\ 1/2 & 1 \end{bmatrix}$ với $\det A = \frac34$. Vậy
$$ \iint_{\mathbb{R}^2} e^{-(x^2 + xy + y^2)} \, dA = \frac{\pi}{\sqrt{3/4}} = \frac{2\pi}{\sqrt3} \approx 3.6276 . $$
Để kiểm tra điều này mà không dùng vectơ riêng, hãy bổ sung thành bình phương: $x^2 + xy + y^2 = (x + y/2)^2 + \frac34 y^2$. Tích phân trong theo $x$ bằng $\sqrt\pi$ với mọi $y$, và tích phân ngoài là $\int e^{-3y^2/4} \, dy = \sqrt{4\pi/3}$. Tích của chúng là $\pi \cdot 2/\sqrt3$.
:::

## Phân phối chuẩn

Cho $\Sigma$ là một ma trận đối xứng xác định dương và $\boldsymbol{\mu}$ là một vectơ trong $\mathbb{R}^n$. Áp dụng @eq:cov-gauss-rn với $A = \frac12 \Sigma^{-1}$, ma trận có $\det A = 2^{-n} / \det\Sigma$, và dời tâm đến $\boldsymbol{\mu}$, điều này không làm thay đổi tích phân. Kết quả là
$$ \int_{\mathbb{R}^n} \exp\Big( -\frac12 (\mathbf{x} - \boldsymbol{\mu}) \cdot \Sigma^{-1} (\mathbf{x} - \boldsymbol{\mu}) \Big) \, d\mathbf{x} = (2\pi)^{n/2} \sqrt{\det\Sigma} . $$
Vậy hàm
$$ \frac{1}{(2\pi)^{n/2} \sqrt{\det\Sigma}} \exp\Big( -\frac12 (\mathbf{x} - \boldsymbol{\mu}) \cdot \Sigma^{-1} (\mathbf{x} - \boldsymbol{\mu}) \Big) $$
có tích phân bằng 1. Đó là hàm mật độ của phân phối chuẩn trên $\mathbb{R}^n$ với kỳ vọng $\boldsymbol{\mu}$ và ma trận hiệp phương sai $\Sigma$. Với $n = 1$ và $\Sigma = (\sigma^2)$, đó là hàm mật độ $\frac{1}{\sigma\sqrt{2\pi}} e^{-(x - \mu)^2 / (2\sigma^2)}$ của P1. Thừa số $\sqrt{\det\Sigma}$ là hệ số thể tích của ánh xạ tuyến tính biến một vectơ chuẩn tắc thành vectơ này.

::: pitfall pit:cov-gauss-positive
Công thức cần $A$ xác định dương. Nếu một trị riêng bằng 0 hoặc âm, hàm dưới dấu tích phân không dần tới 0 dọc theo vectơ riêng tương ứng, và tích phân bằng vô cùng. Chẳng hạn, $x^2 + 3xy + y^2$ có ma trận với $\det A = 1 - \frac94 < 0$, và @eq:cov-gauss-rn sẽ phải lấy căn bậc hai của một số âm. Dọc theo đường thẳng $y = -x$, dạng toàn phương bằng $-x^2$, và hàm dưới dấu tích phân tăng lên.
:::

::: check chk:cov-gaussian
1. Tính $\iint_{\mathbb{R}^2} e^{-(2x^2 + 3y^2)} \, dA$.
2. Tính $\int_{\mathbb{R}^3} e^{-(x^2 + y^2 + z^2 + 2xy)} \, d\mathbf{x}$ nếu nó hữu hạn, hoặc giải thích vì sao nó không hữu hạn.
:::
