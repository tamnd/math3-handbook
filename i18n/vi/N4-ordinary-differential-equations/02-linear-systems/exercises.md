---
title: Bài tập
source: content/N4-ordinary-differential-equations/02-linear-systems/exercises.md
source_hash: "f0ab5397"
translator: agent
reviewed_by: ""
---

::: exercise exr:lsys-third-order {level=1}
Viết $y''' + y = 0$ thành một hệ $\mathbf{x}' = C\mathbf{x}$. Tìm các trị riêng của $C$, và cho một cơ sở của các nghiệm thực của phương trình.
:::

::: exercise exr:lsys-exp-simple {level=1}
Tính $e^{tA}$ với
$$ A = \begin{bmatrix} 2 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 0 \end{bmatrix} \quad \text{và} \quad A = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix} , $$
và viết ra nghiệm của $\mathbf{x}' = A\mathbf{x}$ với $\mathbf{x}(0) = (1, 1, 1)$ trong mỗi trường hợp.
:::

::: exercise exr:lsys-classify-five {level=1}
Phân loại điểm cân bằng $\mathbf{0}$ của $\mathbf{x}' = A\mathbf{x}$ theo @thm:lsys-classification, và cho biết nó có ổn định không:
$$ \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \quad \begin{bmatrix} 0 & -3 \\ 3 & 0 \end{bmatrix}, \quad \begin{bmatrix} 1 & -5 \\ 1 & -3 \end{bmatrix}, \quad \begin{bmatrix} 2 & 3 \\ 1 & 0 \end{bmatrix}, \quad \begin{bmatrix} -3 & 1 \\ -1 & -1 \end{bmatrix} . $$
Với mỗi điểm tiêu hay tâm, hãy cho biết chiều quay.
:::

::: exercise exr:lsys-order-n-solve {level=1}
Giải $y'' - 3y' + 2y = 0$ với $y(0) = 1$, $y'(0) = 0$, và $y'' + 4y = 0$ với $y(0) = 0$, $y'(0) = 2$.
:::

::: exercise exr:lsys-putzer-compute {level=2}
Tính $e^{tA}$ bằng phương pháp Putzer với
$$ A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix} , $$
với các trị riêng theo thứ tự $1, 1, 2$. Kiểm tra kết quả với cấu trúc khối của $A$.
:::

::: exercise exr:lsys-real-form {level=2}
Cho $A = \begin{bmatrix} 3 & -2 \\ 4 & -1 \end{bmatrix}$. Chứng minh rằng các trị riêng là $1 \pm 2i$, tìm cơ sở thực $(\mathbf{u}, \mathbf{w})$ của @prop:lsys-real-pair, và viết $e^{tA}$ dưới dạng đóng. Kiểm tra đáp số của bạn bằng @alg:lsys-expm2.
:::

::: exercise exr:lsys-steady {level=2}
Tìm trạng thái dừng của $x'' + x' + x = \cos \omega t$ như một hàm của $\omega$, dưới dạng $a(\omega)\cos(\omega t - \varphi(\omega))$. Biên độ lớn nhất tại $\omega$ nào, và độ trễ pha $\varphi$ tại $\omega = 1$ là bao nhiêu?
:::

::: exercise exr:lsys-laplace-tsin {level=2}
Chứng minh rằng $\mathcal{L}\{tf(t)\}(s) = -F'(s)$ với $f$ có cấp mũ, bằng cách lấy đạo hàm dưới dấu tích phân, và dùng nó để tìm $\mathcal{L}\{t\sin t\}$ và $\mathcal{L}\{t\cos t\}$.
:::

::: exercise exr:lsys-undetermined-solve {level=2}
Tìm nghiệm tổng quát của $y'' + 2y' + y = e^{-t}$ và của $y'' + y = t^2$.
:::

::: exercise exr:lsys-laplace-resonance {level=2}
Giải $y'' + y = \sin t$ với $y(0) = y'(0) = 0$ bằng phép biến đổi Laplace. Dùng @exr:lsys-laplace-tsin cho phép biến đổi ngược của $1/(s^2 + 1)^2$.
:::

::: exercise exr:lsys-picard-series {level=3}
Chứng minh phần tồn tại của @thm:lsys-exp-solution theo một cách khác. Chứng minh rằng các phép lặp Picard $\mathbf{x}_0(t) = \mathbf{x}_0$, $\mathbf{x}_{k+1}(t) = \mathbf{x}_0 + \int_0^t A\mathbf{x}_k(s) \, ds$ là các tổng riêng $\sum_{j=0}^{k} \frac{t^j A^j}{j!}\mathbf{x}_0$, và kết luận rằng chúng hội tụ tới $e^{tA}\mathbf{x}_0$, đều trên mỗi khoảng bị chặn.
:::

::: exercise exr:lsys-node-proof {level=3}
Hoàn thành chứng minh trường hợp điểm nút của @thm:lsys-classification. Cho $\lambda_1 < \lambda_2 < 0$. Chứng minh rằng mọi quỹ đạo, trừ hai nửa của đường thẳng của $\mathbf{v}_1$ và điểm $\mathbf{0}$, đều tiến tới $\mathbf{0}$ tiếp xúc với đường thẳng của $\mathbf{v}_2$. Chứng minh thêm rằng khi $t \to -\infty$, một quỹ đạo nằm ngoài đường thẳng của $\mathbf{v}_2$ trở nên song song với $\mathbf{v}_1$.
:::

::: exercise exr:lsys-companion {level=3}
Chứng minh rằng đa thức đặc trưng $\det(xI - C)$ của ma trận đồng hành @eq:lsys-companion là $p(x) = x^n + a_{n-1}x^{n-1} + \dots + a_0$. Chứng minh thêm rằng mỗi trị riêng của $C$ chỉ có một vectơ riêng độc lập, và suy ra rằng $C$ chéo hóa được đúng khi $p$ có $n$ nghiệm phân biệt.
:::

::: exercise exr:lsys-bounded {level=3}
Chứng minh rằng mọi nghiệm của $\mathbf{x}' = A\mathbf{x}$ bị chặn trên $[0, \infty)$ khi và chỉ khi hai điều kiện sau thỏa mãn. Mỗi trị riêng của $A$ có phần thực $\le 0$, và mỗi trị riêng có phần thực $0$ chỉ có các khối Jordan cỡ $1$.
:::

::: exercise exr:lsys-putzer-general {level=4 source=putzer1966}
Bài báo của Putzer [@putzer1966] đưa ra phương pháp của @prop:lsys-putzer. Chứng minh rằng hàm $r_k$ trong đó là tỉ sai phân của $\lambda \mapsto e^{\lambda t}$ tại các điểm $\lambda_1, \dots, \lambda_k$: với các điểm phân biệt,
$$ r_k(t) = \sum_{j=1}^{k} \frac{e^{\lambda_j t}}{\prod_{i \le k, \, i \ne j}(\lambda_j - \lambda_i)} . $$
Điều gì xảy ra khi hai điểm trùng nhau?
:::

::: exercise exr:lsys-dubious {level=4 source=molervanloan2003}
Bài tổng quan [@molervanloan2003] giải thích vì sao các tổng riêng của chuỗi là một cách tồi để tính $e^A$ trong số dấu phẩy động. Lấy $A = \begin{bmatrix} -49 & 24 \\ -64 & 31 \end{bmatrix}$. Tìm các trị riêng của nó và $e^A$ một cách chính xác, ước lượng độ lớn của số hạng lớn nhất $A^k/k!$ của chuỗi, và giải thích một tổng của chuỗi với độ chính xác kép có thể có bao nhiêu chữ số đúng. Sau đó giải thích vì sao phương pháp co giãn và bình phương (@alg:expm) tránh được vấn đề này.
:::

::: exercise exr:lsys-atlas {level=2 compute=true}
Viết một chương trình chọn ngẫu nhiên $25$ ma trận $2 \times 2$ với các phần tử phân phối đều trong $[-2, 2]$, phân loại mỗi ma trận theo @alg:lsys-classify, và đánh dấu nó thành một điểm trong mặt phẳng vết-định thức cùng với loại của nó. Những loại nào không bao giờ xuất hiện trong thực tế, và vì sao?
:::

::: exercise exr:lsys-lean {level=2 lean=true}
Trong Lean với Mathlib, hàm mũ của một ma trận là `NormedSpace.exp`. Chứng minh rằng hàm mũ của ma trận không cỡ $2 \times 2$ là ma trận đơn vị, và hàm mũ của một ma trận đường chéo là ma trận đường chéo của các hàm mũ, với `Matrix.exp_diagonal`. Sau đó phát biểu trường hợp $\operatorname{diag}(a, b)$ với `Real.exp`.
:::

::: lean exr:lsys-lean
:::
