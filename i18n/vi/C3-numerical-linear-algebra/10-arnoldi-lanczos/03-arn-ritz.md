---
title: Giá trị Ritz
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/03-arn-ritz.md
source_hash: "7fe60b3b"
translator: agent
reviewed_by: ""
---

Quá trình Arnoldi cho một cơ sở. Để lấy các ước lượng trị riêng từ nó, ta tìm một vectơ riêng xấp xỉ trong không gian con sao cho phần dư của nó trực giao với không gian con. Đây là điều kiện Galerkin, và nó cùng ý tưởng với phương pháp phần tử hữu hạn.

## Thủ tục Rayleigh-Ritz

::: definition def:arn-ritz (Thủ tục Rayleigh-Ritz)
Cho $\mathcal{K}$ là một không gian con của $\mathbb{R}^{n}$ có số chiều $k$ với một cơ sở trực chuẩn là các cột của $V$. **Thủ tục Rayleigh-Ritz** tìm các cặp $(\theta, y)$ với $y \in \mathcal{K}$, $y \ne 0$ và
$$ A y - \theta y \perp \mathcal{K} . $$
Với $y = V s$, điều kiện trở thành $V^{\mathsf T} A V s = \theta s$, nên $\theta$ là một trị riêng của ma trận $V^{\mathsf T} A V$ cỡ $k \times k$ và $s$ là một vectơ riêng. Mỗi $\theta$ như vậy là một **giá trị Ritz** của $A$ đối với $\mathcal{K}$, và $y$ là một **vectơ Ritz**.
:::

::: lean def:arn-ritz
:::

Với không gian con Krylov và cơ sở Arnoldi, $V_k^{\mathsf T} A V_k = H_k$ theo @thm:arn-arnoldi-relation. Vậy các giá trị Ritz là các trị riêng của ma trận Hessenberg nhỏ $H_k$, mà thuật toán QR của Chương 7 tính trong $O(k^{3})$ flop. Nếu $A$ đối xứng thì $H_k$ đối xứng, các giá trị Ritz là thực, và $\theta = y^{\mathsf T} A y / y^{\mathsf T} y$ là thương Rayleigh của vectơ Ritz của nó. Khi đó chúng nằm trong $[\lambda_{\min}, \lambda_{\max}]$.

Các vectơ Ritz không bao giờ được lập cho tới khi ta cần chúng. Phần dư của một cặp Ritz đến từ ma trận nhỏ, không tốn thêm gì.

::: proposition prop:arn-residual (Phần dư của một cặp Ritz)
Giả sử quá trình Arnoldi chạy $k$ bước mà không dừng, và cho $H_k s = \theta s$ với $\lVert s \rVert = 1$ và $y = V_k s$. Khi đó
$$ \lVert A y - \theta y \rVert = \lvert h_{k + 1, k} \rvert \, \lvert e_k^{\mathsf T} s \rvert . $$ {#eq:arn-residual}
Nếu $A$ đối xứng thì có một trị riêng $\lambda$ nào đó của $A$ thỏa $\lvert \lambda - \theta \rvert \le \lvert h_{k + 1, k} \rvert \, \lvert e_k^{\mathsf T} s \rvert$.
:::

::: proof
Theo @eq:arn-arnoldi, $A y = A V_k s = V_k H_k s + h_{k + 1, k} v_{k + 1} e_k^{\mathsf T} s = \theta y + h_{k + 1, k} (e_k^{\mathsf T} s) \, v_{k + 1}$. Vì $\lVert v_{k + 1} \rVert = 1$, điều này cho @eq:arn-residual.

Cho $A$ đối xứng với các vectơ riêng trực chuẩn $u_i$ và các trị riêng $\lambda_i$. Vectơ $y$ là một vectơ đơn vị, vì $V_k$ có các cột trực chuẩn, nên $y = \sum_i c_i u_i$ với $\sum_i c_i^{2} = 1$. Khi đó
$$ \lVert A y - \theta y \rVert^{2} = \sum_i c_i^{2} (\lambda_i - \theta)^{2} \ge \min_i (\lambda_i - \theta)^{2} . $$
:::

::: lean prop:arn-residual
:::

Các chương trình dừng khi phần dư của mỗi cặp Ritz cần tìm nhỏ hơn một dung sai nhân với $\lvert \theta \rvert$.

## Đa thức monic tốt nhất

Mọi vectơ của $\mathcal{K}_k(A, v_1)$ có dạng $q(A) v_1$ với $q$ là một đa thức bậc nhỏ hơn $k$. Các giá trị Ritz có một mô tả bằng đa thức, và mô tả đó là cơ sở của mọi kết quả hội tụ trong chương này.

::: theorem thm:arn-minimal (Đa thức đặc trưng của $H_k$ là tối ưu) {lean="none: chứng minh dùng hệ thức Arnoldi, thm:arn-arnoldi-relation, cũng chưa được phát biểu"}
Giả sử quá trình Arnoldi chạy $k$ bước mà không dừng, và cho $p_k(t) = \det(t I - H_k)$. Khi đó với mọi đa thức monic $p$ bậc $k$,
$$ \lVert p_k(A) v_1 \rVert \le \lVert p(A) v_1 \rVert , $$
và dấu bằng chỉ xảy ra khi $p = p_k$. Hơn nữa $p_k(A) v_1 = (h_{21} h_{32} \cdots h_{k + 1, k}) \, v_{k + 1}$.
:::

::: proof
Trước hết ta chứng minh rằng $A^{j} v_1 = V_k H_k^{j} e_1$ với $0 \le j \le k - 1$, và rằng
$$ A^{k} v_1 = V_k H_k^{k} e_1 + c \, v_{k + 1} , \qquad c = h_{21} h_{32} \cdots h_{k + 1, k} . $$
Với $j = 0$ ta có $v_1 = V_k e_1$. Giả sử $A^{j} v_1 = V_k H_k^{j} e_1$ với $j \le k - 1$. Theo @eq:arn-arnoldi,
$$ A^{j + 1} v_1 = A V_k H_k^{j} e_1 = V_k H_k^{j + 1} e_1 + h_{k + 1, k} (e_k^{\mathsf T} H_k^{j} e_1) \, v_{k + 1} . $$
Vì $H_k$ là ma trận Hessenberg trên, $H_k^{j} e_1$ có các số không sau phần tử thứ $j + 1$ của nó, và phần tử đó là $h_{21} h_{32} \cdots h_{j + 1, j}$. Vậy $e_k^{\mathsf T} H_k^{j} e_1 = 0$ với $j \le k - 2$, và $e_k^{\mathsf T} H_k^{k - 1} e_1 = h_{21} \cdots h_{k, k - 1}$. Điều này chứng minh cả hai khẳng định.

Vậy $q(A) v_1 = V_k q(H_k) e_1$ với mọi đa thức $q$ bậc nhỏ hơn $k$, và $p_k(A) v_1 = V_k p_k(H_k) e_1 + c v_{k + 1}$. Theo định lý Cayley-Hamilton (@thm:minp-cayley-hamilton), $p_k(H_k) = 0$, nên $p_k(A) v_1 = c v_{k + 1}$, và vectơ này trực giao với $\mathcal{K}_k$.

Một đa thức monic $p$ bậc $k$ có dạng $p = p_k + q$ với $\deg q < k$. Khi đó $p(A) v_1 = c v_{k + 1} + q(A) v_1$, trong đó $q(A) v_1 \in \mathcal{K}_k$ trực giao với $v_{k + 1}$. Vậy
$$ \lVert p(A) v_1 \rVert^{2} = c^{2} + \lVert q(A) v_1 \rVert^{2} \ge c^{2} = \lVert p_k(A) v_1 \rVert^{2} . $$
Dấu bằng buộc $q(A) v_1 = 0$. Các vectơ $v_1, A v_1, \dots, A^{k - 1} v_1$ sinh ra $\mathcal{K}_k$, có số chiều $k$, nên chúng độc lập và $q = 0$.
:::

Vậy các giá trị Ritz là các nghiệm của đa thức monic nhỏ nhất trên $v_1$. Nếu $A$ đối xứng với $v_1 = \sum_i c_i u_i$, thì $\lVert p(A) v_1 \rVert^{2} = \sum_i c_i^{2} p(\lambda_i)^{2}$, và đa thức phải nhỏ tại mỗi trị riêng mà $v_1$ có trọng số ở đó. @fig:arn-ritz-polynomial cho thấy điều này với $A = \operatorname{diag}(1, \dots, 20)$ và $v_1$ có các phần tử bằng nhau. Sau bốn bước, các giá trị Ritz là 1.9327, 7.1256, 13.8744 và 19.0673, và $\lVert p_4(A) v_1 \rVert = h_{21} h_{32} h_{43} h_{54} = 733.4$. Bốn nghiệm tại các điểm Chebyshev của $[1, 20]$ cho 751.1, và bốn nghiệm bên trong cách đều 4.8, 8.6, 12.4 và 16.2 cho 1851.8.

::: figure fig:arn-ritz-polynomial {fig=c3-arn-ritz-polynomial width=0.85}
Đa thức monic $p_4$ có các nghiệm là bốn giá trị Ritz của bốn bước Lanczos với $A = \operatorname{diag}(1, \dots, 20)$ và $v_1$ có các phần tử bằng nhau (nét liền), và đa thức monic có bốn nghiệm cách đều trong $[1, 20]$ (nét đứt). Các trị riêng được đánh dấu trên trục. Chương trình kiểm tra rằng $\lVert p_4(A) v_1 \rVert = 733.4$, so với 1851.8 của đa thức nét đứt.
:::

Các giá trị Ritz ở ngoài nằm gần hai đầu phổ, như các điểm Chebyshev. @sec:arn-convergence biến điều này thành một cận.

## Giá trị Ritz điều hòa và ma trận không chuẩn tắc

Các giá trị Ritz xấp xỉ tốt các trị riêng ở biên, nhưng một trị riêng ở bên trong phổ thì khó đạt tới. Một **giá trị Ritz điều hòa** là một số $\theta$ với $A y - \theta y \perp A \mathcal{K}_k$ cho một $y \in \mathcal{K}_k$ khác không nào đó. Khi đó $1/\theta$ là một giá trị Ritz của $A^{-1}$ đối với không gian con $A \mathcal{K}_k$, nên $\theta$ xấp xỉ các trị riêng của $A$ gần 0 nhất. Chương 11 gặp các số này như các nghiệm của đa thức GMRES.

Với một ma trận không chuẩn tắc, các giá trị Ritz có thể ở xa các trị riêng trong nhiều bước. Một giá trị Ritz là $\theta = s^{*} H_k s = y^{*} A y$ với một vectơ riêng đơn vị $s$ của $H_k$ và $y = V_k s$. Vậy nó nằm trong miền giá trị số $W(A)$ của A2, tập các số $x^{*} A x$ với các vectơ đơn vị $x \in \mathbb{C}^{n}$ (@exr:arn-field-of-values). Với một ma trận chuẩn tắc, $W(A)$ là bao lồi của các trị riêng. Với một ma trận không chuẩn tắc, nó có thể lớn hơn nhiều.

@fig:arn-nonsymmetric cho thấy ma trận Grcar cấp 100, có 1 trên đường chéo và trên ba đường chéo phụ trên, và $-1$ trên đường chéo phụ dưới. Các trị riêng của nó có phần thực từ 0.07 đến 1.68, nhưng $W(A)$ đạt tới 2.99 trên trục thực. Các giá trị Ritz sau 20 và sau 40 bước nằm giữa các trị riêng và biên của $W(A)$. Sau 40 bước, giá trị Ritz gần nhất vẫn cách một trị riêng 0.058.

::: figure fig:arn-nonsymmetric {fig=c3-arn-nonsymmetric width=0.85}
Arnoldi cho ma trận Grcar cấp 100, từ một vectơ ban đầu có các phần tử giả ngẫu nhiên. Đường cong kín là biên của miền giá trị số $W(A)$, các chấm là các trị riêng, và các dấu xám và các dấu màu là các giá trị Ritz sau 20 và sau 40 bước. Chương trình kiểm tra rằng mọi giá trị Ritz nằm trong $W(A)$, rằng $W(A)$ đạt tới 2.99 trên trục thực, và rằng sau 40 bước giá trị Ritz gần nhất cách một trị riêng 0.058.
:::

::: check chk:arn-ritz
1. Sau $k$ bước, $h_{k + 1, k} = 10^{-3}$, và các phần tử cuối của các vectơ riêng đơn vị của $H_k$ là $0.9$, $0.1$ và $10^{-6}$. Những cặp Ritz nào có phần dư nhỏ?
2. Vì sao các giá trị Ritz của một ma trận đối xứng nằm trong $[\lambda_{\min}, \lambda_{\max}]$?
3. Với $A = \operatorname{diag}(1, \dots, 20)$, vì sao $\lVert p_4(A) v_1 \rVert$ nhiều nhất là 751.1 mà không cần tính các giá trị Ritz?
:::
