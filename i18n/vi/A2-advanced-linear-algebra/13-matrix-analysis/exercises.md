---
title: Bài tập
source: content/A2-advanced-linear-algebra/13-matrix-analysis/exercises.md
source_hash: "5168d0b5"
translator: agent
reviewed_by: ""
---

::: exercise exr:man-norms-compute {level=1}
Cho $x = (1, -2, 2)$ và $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$.

1. Tìm $\lVert x \rVert_1$, $\lVert x \rVert_2$ và $\lVert x \rVert_\infty$, và kiểm tra @eq:man-norm-compare.
2. Tìm $\lVert A \rVert_1$, $\lVert A \rVert_2$, $\lVert A \rVert_\infty$ và $\lVert A \rVert_F$.
3. Tìm $\rho(A)$ và so sánh nó với bốn chuẩn đó.
:::

::: exercise exr:man-gershgorin-compute {level=1}
Cho $A = \begin{bmatrix} 4 & 2 & 0 \\ 0.1 & 1 & 0.1 \\ 0 & 0.2 & 0.5 \end{bmatrix}$.

1. Vẽ các đĩa hàng và các đĩa cột. Mỗi đĩa hàng chứa bao nhiêu trị riêng?
2. Giải thích vì sao mỗi đĩa chứa đúng một trị riêng thì chứa một trị riêng thực.
3. Tìm các đĩa của $S^{-1} A S$ với $S = \operatorname{diag}(10, 1, 1)$. Chúng cho biết gì về trị riêng lớn nhất?
:::

::: exercise exr:man-cond-compute {level=1}
Cho $A = \begin{bmatrix} 7 & 10 \\ 5 & 7 \end{bmatrix}$.

1. Tìm $A^{-1}$ và $\kappa_\infty(A)$.
2. Giải $Ax = b$ với $b = (1, 0.7)$ và với $b = (1.01, 0.69)$.
3. So sánh thay đổi tương đối của nghiệm trong chuẩn max với chặn $\kappa_\infty(A) \lVert e \rVert_\infty / \lVert b \rVert_\infty$.
:::

::: exercise exr:man-interlacing-check {level=1}
Cho $A = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{bmatrix}$.

1. Tìm các trị riêng của $A$, của ma trận con đầu cỡ $2 \times 2$ của nó và của ma trận con đầu cỡ $1 \times 1$ của nó.
2. Kiểm tra các bất đẳng thức của @cor:man-interlacing.
3. Thay vào đó, hãy xóa hàng 2 và cột 2. Kiểm tra lại các bất đẳng thức.
:::

::: exercise exr:man-irreducible-check {level=1}
Vẽ đồ thị của ba ma trận sau. Ma trận nào bất khả quy, và ma trận nào nguyên thủy? Với ma trận nguyên thủy, tìm $m$ nhỏ nhất với $A^m > 0$, và chặn nghiệm Perron của nó bằng @cor:man-collatz-wielandt.
$$ \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix}, \qquad \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}, \qquad \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix} $$
:::

::: exercise exr:man-two-state-rate {level=1}
Cho $P = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$ với $0 < a, b \le 1$.

1. Tìm các trị riêng của $P$ và trạng thái dừng $q$.
2. Chứng minh rằng $P^k x - q = (1 - a - b)^k (x - q)$ với mọi vectơ xác suất $x$.
3. Với $a$ và $b$ nào thì $P$ nguyên thủy? Điều gì xảy ra khi $a = b = 1$?
:::

::: exercise exr:man-one-norm {level=2}
Chứng minh rằng $\lVert A \rVert_1$ là tổng cột lớn nhất của các $|a_{ij}|$. Sau đó chứng minh rằng $\lVert A^* \rVert_1 = \lVert A \rVert_\infty$.
:::

::: exercise exr:man-frobenius {level=2}
Cho $A$ là một ma trận cỡ $m \times n$ có hạng $r$.

1. Chứng minh $\lVert A \rVert_2 \le \lVert A \rVert_F \le \sqrt{r} \, \lVert A \rVert_2$ từ các giá trị kỳ dị.
2. Chứng minh $\lVert AB \rVert_F \le \lVert A \rVert_2 \lVert B \rVert_F$.
3. Chứng minh rằng $\lVert \cdot \rVert_F$ không phải là một chuẩn toán tử khi $n \ge 2$.
:::

::: exercise exr:man-normal-powers {level=2}
Cho $A$ chuẩn tắc.

1. Chứng minh $\lVert A \rVert_2 = \rho(A)$, và từ đó $\lVert A^k \rVert_2 = \rho(A)^k$ với mọi $k \ge 1$.
2. Tìm $\lVert A^k \rVert_2$ với $A = \begin{bmatrix} 0.9 & 2 \\ 0 & 0.8 \end{bmatrix}$ khi $k = 1$ và $k = 2$, và giải thích vì sao $A$ này không tuân theo phần 1.
:::

::: exercise exr:man-iteration {level=2}
Cho $A = D + R$, với $D$ là đường chéo của $A$. Phương pháp Jacobi giải $Ax = b$ bằng $x_{k+1} = D^{-1}(b - R x_k)$.

1. Chứng minh rằng phương pháp có dạng $x_{k+1} = B x_k + c$ của @sec:man-spectral-radius với $B = -D^{-1} R$.
2. Nếu $A$ trội đường chéo ngặt, chứng minh rằng $\lVert B \rVert_\infty < 1$, nên phương pháp hội tụ từ mọi điểm xuất phát.
3. Thực hiện ba bước từ $x_0 = 0$ với $A = \begin{bmatrix} 4 & 1 \\ 1 & 3 \end{bmatrix}$ và $b = (5, 4)$.
:::

::: exercise exr:man-diag-dominant {level=2}
Cho $A$ Hermite và trội đường chéo ngặt, với $a_{ii} > 0$ với mọi $i$. Dùng @thm:man-gershgorin để chứng minh rằng $A$ xác định dương. Điều ngược lại có đúng không?
:::

::: exercise exr:man-row-sums {level=2}
Cho $A \ge 0$ bất khả quy.

1. Nếu mọi tổng hàng của $A$ đều bằng $c$, chứng minh rằng nghiệm Perron là $c$ và tìm vectơ Perron.
2. Dùng phần 1 cho $A^{\mathsf T}$ để tìm $\rho(P)$ với một ma trận ngẫu nhiên bất khả quy $P$.
3. Tìm nghiệm Perron của $\begin{bmatrix} 1 & 2 & 1 \\ 3 & 0 & 1 \\ 0 & 2 & 2 \end{bmatrix}$ mà không dùng đa thức đặc trưng.
:::

::: exercise exr:man-steady-exists {level=2}
Cho $P$ là một ma trận ngẫu nhiên bất khả quy.

1. Dùng @thm:man-perron-frobenius để chứng minh rằng $P$ có đúng một trạng thái dừng, và nó dương.
2. Tìm trạng thái dừng của bước đi ngẫu nhiên đơn giản trên một chu trình 4 trạng thái, và chứng minh rằng $P^k e_1$ không hội tụ.
:::

::: exercise exr:man-hilbert-digits {level=2 compute=true}
Dùng `Cond1Estimate` và `Hilbert` của `examples/A2/cond`.

1. Ước lượng $\kappa_1(H_n)$ với $n = 4$, $8$ và $12$.
2. Giải $H_n y = H_n (1, \dots, 1)$ bằng `Factor` và `Solve`, và tìm sai số lớn nhất $|y_i - 1|$.
3. So sánh sai số với $\kappa_1(H_n) u$, trong đó $u \approx 1.1 \times 10^{-16}$. $y$ có bao nhiêu chữ số đúng?
:::

::: exercise exr:man-weyl-general {level=3}
Cho $A$ và $B$ là các ma trận Hermite cỡ $n \times n$. Chứng minh rằng $\lambda_{i + j - 1}(A + B) \le \lambda_i(A) + \lambda_j(B)$ khi $i + j - 1 \le n$. Chứng minh rằng @cor:man-weyl là trường hợp $j = 1$.
:::

::: exercise exr:man-jordan-split {level=3}
Cho $A = J_n(0) + \varepsilon E$, trong đó $E$ có phần tử $1$ tại $(n, 1)$ và $0$ ở những chỗ khác, như trong @prop:jor-perturbation.

1. Tìm một $V$ với $A = V \Lambda V^{-1}$, và chứng minh rằng $\kappa_2(V)$ tăng như $|\varepsilon|^{-(n-1)/n}$ khi $\varepsilon \to 0$.
2. Áp dụng @prop:man-bauer-fike cho $A$ và thay đổi $-\varepsilon E$, cho ta $J_n(0)$. So sánh chặn với thay đổi thực sự của các trị riêng.
:::

::: exercise exr:man-periodic {level=3}
Cho $A \ge 0$ bất khả quy với nghiệm Perron $r$, và cho $\lambda = r e^{i\theta}$ là một trị riêng. Chứng minh rằng $e^{i\theta} \mu$ là một trị riêng mỗi khi $\mu$ là trị riêng, với cùng bội. Kết luận rằng các trị riêng có độ lớn $r$ là $r$ nhân với các căn của đơn vị bậc $h$ nào đó.
:::

::: exercise exr:man-huang {level=4 source=huang2019}
Năm 2019 H. Huang đã chứng minh giả thuyết độ nhạy của khoa học máy tính bằng tính đan xen. Cho $A_1 = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ và $A_n = \begin{bmatrix} A_{n-1} & I \\ I & -A_{n-1} \end{bmatrix}$.

1. Chứng minh rằng $A_n^2 = nI$, và rằng $A_n$ có các trị riêng $\sqrt{n}$ và $-\sqrt{n}$, mỗi trị riêng $2^{n-1}$ lần.
2. Chứng minh rằng các phần tử khác không của $A_n$, là $\pm 1$, nằm trên các cạnh của đồ thị lập phương trên $\{0, 1\}^n$.
3. Dùng @cor:man-interlacing để chứng minh rằng mỗi ma trận con chính cấp $2^{n-1} + 1$ có $\lambda_1 \ge \sqrt{n}$.
4. Kết luận rằng mọi tập gồm $2^{n-1} + 1$ đỉnh của hình lập phương chứa một đỉnh có ít nhất $\sqrt{n}$ láng giềng trong tập đó.
:::

::: exercise exr:man-hoffman-wielandt {level=4 source=hoffman1953}
A. Hoffman và H. Wielandt đã chứng minh rằng với $A$ và $B$ chuẩn tắc có các trị riêng $\lambda_i$ và $\mu_i$, có một cách sắp thứ tự các $\mu_i$ sao cho
$$ \sum_i |\lambda_i - \mu_{\pi(i)}|^2 \le \lVert A - B \rVert_F^2 . $$
Hãy đọc chứng minh của họ, trong đó dùng các ma trận ngẫu nhiên kép. Sau đó chứng minh rằng với $A$ và $B$ Hermite, việc sắp cả hai danh sách từ lớn nhất đến nhỏ nhất là một lựa chọn tốt, và so sánh kết quả với @cor:man-weyl.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao một phần dư nhỏ không có nghĩa là một sai số nhỏ, với @fig:man-error-bound và các con số của @exr:man-cond-compute.
- @thm:man-gelfand nói rằng $\rho(A) < 1$ làm cho $A^k \to 0$, nhưng @fig:man-gelfand cho thấy lúc đầu có sự tăng trưởng. Hãy thảo luận xem mỗi sự kiện cho một kỹ sư chạy một phép lặp trong 20 bước biết điều gì.
- Vectơ Perron của ma trận liên kết của web xếp hạng các trang trong một công cụ tìm kiếm. Hãy thảo luận vì sao công cụ đó cộng một ma trận dương nhỏ vào ma trận liên kết trước khi tính vectơ.
- Dự án nhỏ: vẽ các đĩa Gershgorin của một ma trận cỡ $3 \times 3$ trên giấy, rồi dịch chuyển một phần tử từng bước bằng `examples/A2/gershgorin` và quan sát hai đĩa hợp lại thành một nhóm.
