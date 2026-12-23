---
title: "Các giá trị trên một mặt cầu"
source: content/N13-harmonic-analysis/11-restriction/01-hrs-opening.md
source_hash: "3a236cbb"
translator: agent
reviewed_by: ""
---

Với $f \in L^1(\mathbb{R}^n)$ biến đổi $\hat f$ liên tục, nên nó có giá trị tại mỗi điểm của mặt cầu đơn vị $S^{n-1}$. Với $f \in L^2(\mathbb{R}^n)$ nó không có giá trị ở đó. Mỗi hàm trong $L^2$ là biến đổi của một $f \in L^2$ nào đó (@thm:plch-plancherel), và một hàm trong $L^2$ chỉ được xác định sai khác các tập có độ đo $0$. Mặt cầu là một tập như vậy. Điều gì xảy ra với $1 < p < 2$?

Theo bất đẳng thức Hausdorff-Young (@cor:hip-hausdorff-young) $\hat f \in L^{p'}(\mathbb{R}^n)$. Điều này cũng không cho giá trị nào trên một mặt cầu. Nhưng một cận cho các hàm tốt thì cho.

::: definition def:hrs-restriction (Bài toán hạn chế) {lean="none: Mathlib has no restriction estimates"}
Cho $\mu$ là một độ đo Borel hữu hạn trên $\mathbb{R}^n$ và $1 \le p, q \le \infty$. **Bài toán hạn chế biến đổi Fourier** hỏi có hay không một hằng số $C$ với
$$ \lVert \hat f \rVert_{L^q(\mu)} \le C \, \lVert f \rVert_p \qquad (f \in \mathcal{S}(\mathbb{R}^n)) . $$ {#eq:hrs-restriction}
:::

Giả sử @eq:hrs-restriction đúng với một $p < \infty$ nào đó. Không gian $\mathcal{S}(\mathbb{R}^n)$ trù mật trong $L^p$, nên ánh xạ $f \mapsto \hat f$ mở rộng thành một ánh xạ bị chặn từ $L^p(\mathbb{R}^n)$ đến $L^q(\mu)$ (@thm:cmpl-extension). Với $f \in L^1 \cap L^p$ mở rộng này cho các giá trị của hàm liên tục $\hat f$. Để thấy điều này, ta cắt bỏ $f$ ở ngoài một hình cầu lớn và lấy tích chập với một hàm làm trơn. Ta được các hàm của $\mathcal{S}(\mathbb{R}^n)$ dần tới $f$ trong $L^1$ và trong $L^p$ (@prop:lsp-mollify). Vậy với mỗi $f \in L^p$ ta có các giá trị của $\hat f$ hầu khắp nơi đối với $\mu$.

Trong chương này $\mu$ tập trung trên một siêu mặt trơn. Ví dụ đầu tiên là độ đo mặt $\sigma$ của mặt cầu đơn vị.

Với hàm $f$ trong @fig:hrs-opening không có gì phải hỏi, vì $f$ khả tích. Bài toán hạn chế đòi hỏi một cận chỉ dùng độ lớn của $f$ trong $L^p$. Với $p$ lớn, nhiều bướu ở xa nhau có chuẩn nhỏ trong $L^p$ so với số bướu. Nếu các sóng của chúng cộng lại với nhau trên một phần lớn của đường tròn, thì cận không còn đúng.

::: example ex:hrs-two (Các số mũ từ 2 trở lên)
Không có cận @eq:hrs-restriction nào đúng cho mặt cầu và $p \ge 2$. Cho $\chi \in C_c^\infty(\mathbb{R})$ với $\chi(0) = 1$, và với $0 < \delta < 1$ gọi $f_\delta$ là hàm có $\hat f_\delta(\xi) = \chi(\frac{|\xi|^2 - 1}{\delta})$. Khi đó $\hat f_\delta = 1$ trên $S^{n-1}$, và $\hat f_\delta$ bằng $0$ ở ngoài một lớp vỏ có bề dày $C\delta$. Số mũ liên hợp thỏa mãn $1 \le p' \le 2$. Vậy @cor:hip-hausdorff-young cho biến đổi ngược suy ra $\lVert f_\delta \rVert_p \le \lVert \hat f_\delta \rVert_{p'} \le C \delta^{1/p'}$, và đại lượng này dần tới $0$ khi $\delta \to 0$.
:::

Vậy ta cần $p < 2$. Có thể có một $p > 1$ nào không? Với một mặt phẳng dẹt thì không.

::: proposition prop:hrs-hyperplane (Không có hạn chế lên một siêu phẳng) {lean="none: Mathlib has no restriction estimates"}
Cho $n \ge 2$, cho $S = \{\xi \in \mathbb{R}^n : \xi_n = 0\}$, và cho $\mu = \psi\sigma$ với một hàm liên tục $\psi \ge 0$ trên $S$ có giá compact và khác hàm $0$. Nếu @eq:hrs-restriction đúng với một $q \ge 1$ nào đó, thì $p = 1$.
:::

Lý do là một hàm mà ta kéo dài theo một phương. Cho $f_N(x) = g(x_1, \dots, x_{n-1}) \, h(\frac{x_n}{N})$ với $\int h = 1$. Chuẩn của nó trong $L^p$ tăng như $N^{1/p}$, nhưng trên $S$ biến đổi của nó là $N \hat g$, và bạn kiểm tra điều này trong @exr:hrs-hyperplane. Biến đổi của $f_N$ tập trung ở gần siêu phẳng, và cả $S$ cùng lúc thấy sự tập trung ấy. Trên một mặt cầu chỉ một phần nhỏ của mặt ở gần một siêu phẳng cho trước. Vậy độ cong hẳn phải giúp ích.

Quả thật như vậy: với mặt cầu có những số mũ $p > 1$ cho ta cận @eq:hrs-restriction. Phần còn lại của chương tìm chúng với $q = 2$, và trong mặt phẳng với mọi $q$.

::: check chk:hrs-opening
1. Cho $f \in L^p(\mathbb{R}^n)$ với $1 < p < 2$. Biến đổi $\hat f$ tồn tại theo nghĩa nào, và vì sao điều này không cho giá trị nào trên $S^{n-1}$?
2. Cận @eq:hrs-restriction đúng với những $p$ nào nếu $\mu$ là khối lượng đơn vị tại một điểm?
3. Cho $\mu$ có một mật độ bị chặn với giá compact trong $\mathbb{R}^n$. Với những $1 \le p \le 2$ nào thì @eq:hrs-restriction đúng khi $q = 2$?
:::
