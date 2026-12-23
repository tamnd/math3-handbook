---
title: "Bài toán hoàn thiện"
source: content/C5-data-analysis/12-matrix-completion/04-mcp-problem.md
source_hash: "68c7bb5b"
translator: agent
reviewed_by: ""
---

Mục này phát biểu bài toán, chỉ ra rằng hạng thấp là chưa đủ, và phát biểu khi nào chuẩn hạt nhân tìm ra chính xác các phần tử bị ẩn.

## Lấy mẫu

::: definition def:mcp-sampling (Toán tử lấy mẫu)
Cho $\Omega \subseteq \{1, \dots, m\} \times \{1, \dots, n\}$ là một tập các vị trí. **Toán tử lấy mẫu** $P_\Omega$ giữ các phần tử trong $\Omega$ và đặt các phần tử còn lại bằng không: $P_\Omega(A)_{ij} = A_{ij}$ với $(i, j) \in \Omega$ và bằng $0$ trong trường hợp còn lại. Phần bù của nó là $P_{\Omega^\perp} = I - P_\Omega$. Trong mô hình Bernoulli mỗi vị trí nằm trong $\Omega$ một cách độc lập với xác suất $q$.
:::

::: lean def:mcp-sampling
:::

$P_\Omega$ là phép chiếu trực giao của $\mathbb{R}^{m \times n}$ lên các ma trận triệt tiêu bên ngoài $\Omega$: $P_\Omega^2 = P_\Omega$ và $\langle P_\Omega(A), B \rangle = \langle A, P_\Omega(B) \rangle$. Các mặt nạ của @sec:mcp-opening tuân theo mô hình Bernoulli với $q = f$.

Cho $P_\Omega(M)$ với một $M$ chưa biết có hạng thấp, bài toán tự nhiên đòi hỏi ma trận có hạng nhỏ nhất khớp với các mẫu. Hạng không lồi, và nói chung bài toán này khó. Nới lỏng lồi của nó là
$$ \text{minimize } \lVert Z \rVert_* \quad \text{subject to} \quad P_\Omega(Z) = P_\Omega(M) . $$ {#eq:mcp-nuclear-min}

## Những ma trận không thể hoàn thiện

::: proposition prop:mcp-unrecoverable (Các ma trận không khôi phục được)
Cho $\Omega$ tuân theo mô hình Bernoulli với $q < 1$ trong $\mathbb{R}^{m \times n}$.

1. Với $M = e_1 e_1^{\mathsf T}$, với xác suất $1 - q$ ta có $P_\Omega(M) = P_\Omega(0)$. Trên biến cố này không có quy tắc nào ánh xạ các mẫu thành một ma trận mà trả về cả $M$ cho $M$ lẫn $0$ cho $0$.
2. Nếu $\Omega$ không có vị trí nào trong hàng $i$ và hàng $i$ của $M$ khác không, thì ma trận $M'$ nhân đôi hàng $i$ của $M$ thỏa mãn $M' \ne M$, $\operatorname{rank} M' = \operatorname{rank} M$ và $P_\Omega(M') = P_\Omega(M)$. Hàng $i$ rỗng với xác suất $(1 - q)^n$.
:::

::: lean prop:mcp-unrecoverable
:::

Chứng minh là @exr:mcp-unrecoverable. Phần 1 nói rằng một ma trận có khối lượng tập trung ở một vài phần tử cần gần như mọi phần tử. Phần 2 nói rằng mỗi hàng và mỗi cột phải chứa một mẫu. Theo cận hợp, mọi $m$ hàng đều chứa một mẫu với xác suất ít nhất $1 - m (1 - q)^n \ge 1 - m e^{-q n}$, và điều này đòi hỏi $q n$ cỡ $\log m$. Vậy cần khoảng $n \log n$ mẫu ngay cả với hạng một, như trong bài toán người sưu tầm phiếu.

@fig:mcp-coherent cho thấy cả hai loại ma trận hạng một trên mặt nạ $10 \times 10$ của hạt giống 12 tại $f = \frac12$. Mặt nạ này quan sát 47 phần tử, và không quan sát phần tử $(1, 1)$. Ma trận $e_1 e_1^{\mathsf T}$ trông giống như ma trận không. Ma trận $x y^{\mathsf T}$ với các phần tử $\pm 1$ có một mẫu trong mỗi hàng và mỗi cột. Các mẫu của nó cố định các tích $x_i y_j$, và dọc theo một chuỗi mẫu chúng cố định mỗi dấu của $x$ và $y$ sai khác một dấu chung, dấu này không làm thay đổi $x y^{\mathsf T}$.

::: figure fig:mcp-coherent {fig=c5-mcp-coherent width=0.9}
Hai ma trận $10 \times 10$ hạng một, với các chấm trên 47 phần tử quan sát được. (a) $e_1 e_1^{\mathsf T}$, có phần tử khác không duy nhất bị ẩn. (b) $x y^{\mathsf T}$ với các phần tử $+1$ (xanh lam) và $-1$ (cam), các dấu được rút với hạt giống 7.
:::

## Tính phi kết hợp

Khác biệt giữa hai ma trận là khoảng cách từ không gian hàng và không gian cột của chúng tới các vectơ tọa độ.

::: definition def:mcp-incoherence (Độ kết hợp)
Cho $\mathcal{U}$ là một không gian con của $\mathbb{R}^n$ có số chiều $r \ge 1$, với phép chiếu trực giao $P_{\mathcal U}$. Độ kết hợp của nó là
$$ \mu(\mathcal{U}) = \frac{n}{r} \max_{1 \le i \le n} \lVert P_{\mathcal U} e_i \rVert^2 . $$
Nó thỏa mãn $1 \le \mu(\mathcal{U}) \le n / r$. Một không gian con có độ kết hợp nhỏ được gọi là **phi kết hợp**, và độ kết hợp nhỏ của không gian hàng và không gian cột của một ma trận được gọi là **tính phi kết hợp**.
:::

::: lean def:mcp-incoherence
:::

Các cận này đúng vì $\sum_i \lVert P_{\mathcal U} e_i \rVert^2 = \operatorname{tr} P_{\mathcal U} = r$, nên số hạng lớn nhất ít nhất bằng $r / n$, và $\lVert P_{\mathcal U} e_i \rVert \le 1$. Bao tuyến tính của $e_1$ có độ kết hợp lớn nhất $n$. Bao tuyến tính của $(1, \dots, 1)$, chứa các cột của $x y^{\mathsf T}$, có độ kết hợp nhỏ nhất 1.

## Định lý khôi phục

Định lý tiếp theo là dạng do Recht đưa ra cho kết quả của Candès và Recht. Ta phát biểu nó mà không chứng minh. Trong định lý, $M$ có SVD rút gọn $U \Sigma V^{\mathsf T}$, và $\lVert A \rVert_\infty$ là $|A_{ij}|$ lớn nhất.

::: theorem thm:mcp-recovery (Khôi phục chính xác) {lean="none: chứng minh dùng bất đẳng thức Bernstein phi giao hoán và lược đồ golfing, và Mathlib không có các bất đẳng thức tập trung cho ma trận ngẫu nhiên"}
Cho $M \in \mathbb{R}^{n_1 \times n_2}$ có hạng $r$, với $n_1 \le n_2$. Giả sử không gian cột và không gian hàng của nó có độ kết hợp không quá $\mu_0$, và $\lVert U V^{\mathsf T} \rVert_\infty \le \mu_1 \sqrt{r / (n_1 n_2)}$. Cho $\Omega$ chứa $m$ vị trí được chọn ngẫu nhiên đều. Nếu, với một $\beta > 1$ nào đó,
$$ m \ge 32 \max(\mu_1^2, \mu_0) \, r (n_1 + n_2) \, \beta \log^2 (2 n_2) , $$
thì $M$ là nghiệm duy nhất của @eq:mcp-nuclear-min với xác suất ít nhất $1 - 6 \log(n_2) (n_1 + n_2)^{2 - 2\beta} - n_2^{2 - 2\sqrt\beta}$ [@recht2011].
:::

Số mẫu cần có là $r (n_1 + n_2)$, cỡ của số bậc tự do, nhân với $\log^2 n_2$ và các độ kết hợp. Phần 2 của @prop:mcp-unrecoverable cho thấy không thể bỏ đi một thừa số $\log n_2$. Candès và Tao đã chỉ ra rằng với $n_1 = n_2 = n$ thì cần cỡ $\mu_0 n r \log n$ mẫu, nên định lý gần với mức tốt nhất có thể [@candes2010]. Định lý lấy mẫu $m$ vị trí một cách đều, còn các mặt nạ của ta giữ mỗi vị trí một cách độc lập với xác suất $q$. Nếu $q$ lớn hơn $m / (n_1 n_2)$ một chút, chẳng hạn $q n_1 n_2 \ge 2 m$, thì với xác suất cao các mặt nạ chứa ít nhất $m$ vị trí. Khi đó định lý đúng với chúng với một xác suất nhỏ hơn một chút [@candes2010].

@fig:mcp-phase kiểm tra định lý trên các ma trận mô phỏng $30 \times 30$ dạng $A B^{\mathsf T}$ có hạng $r$, với $A$ và $B$ có các phần tử phân phối chuẩn tắc được rút với hạt giống $1000 r + t$ và các mặt nạ có hạt giống $2000 r + t$, cho các lần thử $t = 0, \dots, 4$. Thuật toán soft-impute của @sec:mcp-soft-impute với tham số phạt cuối cùng nhỏ xấp xỉ @eq:mcp-nuclear-min. Một ma trận hạng 1 được khôi phục trong cả năm lần thử kể từ $f = 0.5$. Một ma trận hạng 6 chỉ được khôi phục trong cả năm lần tại $f = 0.9$. Đường biên nằm ở bên phải của số bậc tự do, như định lý khẳng định.

::: figure fig:mcp-phase {fig=c5-mcp-phase width=0.95}
Khôi phục mô phỏng các ma trận $30 \times 30$ hạng $r$ tại tỉ lệ quan sát được $f$: số lần trong năm lần thử có sai số tương đối dưới $10^{-3}$. Đường cong nét đứt là $r (2n - r) / n^2$, tỉ lệ của số bậc tự do.
:::

::: check chk:mcp-problem
1. Hãy tìm độ kết hợp của bao tuyến tính của $e_1 + e_2$ trong $\mathbb{R}^4$.
2. Một mặt nạ $100 \times 100$ có $q = 0.05$. Hãy chặn trên xác suất để có một hàng rỗng.
3. Vì sao định lý cần một điều kiện trên cả không gian hàng lẫn không gian cột?
:::
