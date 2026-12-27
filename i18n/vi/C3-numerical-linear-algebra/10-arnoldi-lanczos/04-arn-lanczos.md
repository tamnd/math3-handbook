---
title: Quá trình Lanczos
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/04-arn-lanczos.md
source_hash: "e90ea05f"
translator: agent
reviewed_by: ""
---

Với một ma trận đối xứng, quá trình Arnoldi đơn giản đi rất nhiều. Ma trận Hessenberg trở thành ma trận ba đường chéo, và mỗi vectơ mới chỉ cần hai vectơ trước nó.

## Ba số hạng

::: proposition prop:arn-lanczos-recurrence (Hệ thức truy hồi Lanczos) {lean="none: kết quả suy ra từ hệ thức Arnoldi, thm:arn-arnoldi-relation, cũng chưa được phát biểu"}
Cho $A$ đối xứng, và giả sử quá trình Arnoldi chạy $k$ bước mà không dừng. Khi đó $H_k$ là một ma trận ba đường chéo đối xứng $T_k$ với đường chéo $\alpha_j = h_{jj}$ và các phần tử $\beta_j = h_{j + 1, j} = h_{j, j + 1} > 0$ bên cạnh nó, và
$$ \beta_j v_{j + 1} = A v_j - \alpha_j v_j - \beta_{j - 1} v_{j - 1} \qquad (1 \le j \le k) , $$ {#eq:arn-lanczos}
với $\beta_0 v_0 = 0$.
:::

::: proof
Theo @thm:arn-arnoldi-relation, $H_k = V_k^{\mathsf T} A V_k$, và ma trận này đối xứng. Một ma trận Hessenberg trên đối xứng có các số không dưới đường chéo phụ dưới thứ nhất và, do tính đối xứng, trên đường chéo phụ trên thứ nhất, nên nó là ma trận ba đường chéo. Các phần tử $h_{j + 1, j}$ là các chuẩn, nên chúng dương khi quá trình không dừng, và $h_{j, j + 1} = h_{j + 1, j}$. Cột $j$ của @eq:arn-arnoldi giờ đọc là $A v_j = \beta_{j - 1} v_{j - 1} + \alpha_j v_j + \beta_j v_{j + 1}$.
:::

Vậy ta không cần các tích trong với $v_1, \dots, v_{j - 2}$: chúng bằng không trong số học chính xác. Điều này cho phương pháp của Lanczos [@lanczos1950].

::: definition def:arn-lanczos (Quá trình Lanczos)
Cho $A$ là một ma trận đối xứng cỡ $n \times n$ và $v \ne 0$. **Quá trình Lanczos** đặt $v_0 = 0$, $\beta_0 = 0$, $v_1 = v / \lVert v \rVert$, và với $j = 1, 2, \dots$
$$ w = A v_j - \beta_{j - 1} v_{j - 1} , \quad \alpha_j = v_j^{\mathsf T} w , \quad w \leftarrow w - \alpha_j v_j , \quad \beta_j = \lVert w \rVert , \quad v_{j + 1} = w / \beta_j . $$
Nó dừng khi $\beta_j = 0$. Sau $k$ bước, $T_k$ là ma trận ba đường chéo đối xứng cỡ $k \times k$ với đường chéo $\alpha_1, \dots, \alpha_k$ và các phần tử $\beta_1, \dots, \beta_{k - 1}$ bên cạnh nó, và
$$ A V_k = V_k T_k + \beta_k v_{k + 1} e_k^{\mathsf T} . $$ {#eq:arn-lanczos-relation}
:::

::: lean def:arn-lanczos
:::

Quá trình tính $\alpha_j$ sau khi trừ $\beta_{j - 1} v_{j - 1}$. Trong số học chính xác điều này không thay đổi gì, vì $v_j \perp v_{j - 1}$, và trong dấu phẩy động đây là thứ tự chính xác hơn, như Paige đã chỉ ra. Hàm Go `Lanczos` của `examples/C3/krylov` thêm phép trực giao hóa lại của @sec:arn-finite như một tùy chọn.

::: algorithm alg:arn-lanczos (Quá trình Lanczos)
1. $v_1 \leftarrow v / \lVert v \rVert$, $\beta_0 \leftarrow 0$
2. với $j = 1, 2, \dots, k$
3. | $w \leftarrow A v_j - \beta_{j - 1} v_{j - 1}$
4. | $\alpha_j \leftarrow v_j^{\mathsf T} w$, $\ w \leftarrow w - \alpha_j v_j$
5. | nếu muốn, trực giao hóa $w$ với các vectơ trước (@sec:arn-finite)
6. | $\beta_j \leftarrow \lVert w \rVert$; nếu $\beta_j = 0$, dừng
7. | $v_{j + 1} \leftarrow w / \beta_j$
:::

Một bước tốn một phép nhân và khoảng $9n$ flop, bất kể $j$ là bao nhiêu. Nếu ta chỉ muốn các trị riêng, quá trình giữ hai vectơ và $w$. Các vectơ Ritz $y = V_k s$ cần toàn bộ $V_k$, hoặc một lần chạy thứ hai của hệ thức truy hồi để lập $y$ khi các vectơ được tạo lại.

## Đa thức trực giao

Cho $A = \sum_{i} \lambda_i u_i u_i^{\mathsf T}$ với các vectơ riêng trực chuẩn $u_i$, và cho $v_1$ là một vectơ đơn vị. Với các đa thức $f$ và $g$, đặt
$$ \langle f, g \rangle = v_1^{\mathsf T} f(A) \, g(A) \, v_1 = \sum_{i = 1}^{n} w_i f(\lambda_i) g(\lambda_i) , \qquad w_i = (u_i^{\mathsf T} v_1)^{2} . $$ {#eq:arn-spectral-measure}
Đây là tích trong của một độ đo rời rạc, độ đo phổ của $A$ và $v_1$. Nó đặt trọng số $w_i$ tại $\lambda_i$, và tổng các trọng số của nó bằng $\lVert v_1 \rVert^{2} = 1$.

Cho $\pi_j(t) = \det(t I - T_j)$, với $\pi_0 = 1$. Khai triển định thức theo hàng cuối của nó cho
$$ \pi_j(t) = (t - \alpha_j) \, \pi_{j - 1}(t) - \beta_{j - 1}^{2} \, \pi_{j - 2}(t) , $$ {#eq:arn-pi-recurrence}
với $\pi_{-1} = 0$. So sánh với @eq:arn-lanczos, viết dưới dạng $\beta_j v_{j + 1} = (A - \alpha_j I) v_j - \beta_{j - 1} v_{j - 1}$. Quy nạp theo $j$ với @eq:arn-pi-recurrence cho
$$ v_{j + 1} = \frac{\pi_j(A) \, v_1}{\beta_1 \beta_2 \cdots \beta_j} . $$

Vậy tính trực chuẩn của các vectơ Lanczos nói rằng $\langle \pi_i, \pi_j \rangle = 0$ với $i \ne j$, và $\langle \pi_j, \pi_j \rangle = (\beta_1 \cdots \beta_j)^{2}$. Các đa thức đặc trưng của các $T_j$ là các đa thức trực giao monic của độ đo phổ, và @eq:arn-pi-recurrence là hệ thức truy hồi ba số hạng của @thm:bap-three-term. Các hệ số khớp nhau: $\alpha_k$ của C1 là $\alpha_{k + 1}$ của ta, và $\beta_k$ của C1 là $\beta_k^{2} = \langle \pi_k, \pi_k \rangle / \langle \pi_{k - 1}, \pi_{k - 1} \rangle$ của ta. Quá trình Lanczos tính hệ thức truy hồi của một độ đo mà nó không bao giờ thấy, với các phép nhân với $A$ thay cho các tích phân.

## Lanczos như cầu phương Gauss

Viết $T_k = S \Theta S^{\mathsf T}$ với $\Theta = \operatorname{diag}(\theta_1, \dots, \theta_k)$ và $S$ trực giao, và cho $s_{1i}$ là phần tử đầu của cột $i$ của $S$. Các giá trị Ritz $\theta_i$ là các nghiệm của $\pi_k$, và đó là các nút của công thức Gauss của C1.

::: theorem thm:arn-gauss-quadrature (Lanczos và cầu phương Gauss) {lean="none: phát biểu cần độ đo phổ của A tại v_1 và quy tắc Gauss cho độ đo đó, và Mathlib không có cầu phương Gauss"}
Cho $A$ đối xứng, và giả sử quá trình Lanczos chạy $k$ bước từ vectơ đơn vị $v_1$ với $\beta_1, \dots, \beta_{k - 1} > 0$. Khi đó với mọi đa thức $p$ bậc nhiều nhất $2k - 1$,
$$ v_1^{\mathsf T} p(A) \, v_1 = e_1^{\mathsf T} p(T_k) \, e_1 = \sum_{i = 1}^{k} s_{1i}^{2} \, p(\theta_i) . $$ {#eq:arn-gauss}
Vế phải là công thức Gauss với $k$ nút cho độ đo phổ @eq:arn-spectral-measure.
:::

::: proof
Phép chứng minh của @thm:arn-minimal, với $H_k = T_k$, cho thấy $A^{a} v_1 = V_k T_k^{a} e_1$ với $a \le k - 1$, và $A^{k} v_1 = V_k T_k^{k} e_1 + c \, v_{k + 1}$ với $v_{k + 1} \perp V_k$ (nếu $\beta_k = 0$, lấy $c = 0$). Cho $m \le 2k - 1$, và viết $m = a + b$ với $0 \le a \le k - 1$ và $0 \le b \le k$. Khi đó
$$ v_1^{\mathsf T} A^{m} v_1 = (A^{a} v_1)^{\mathsf T} (A^{b} v_1) = e_1^{\mathsf T} T_k^{a} V_k^{\mathsf T} \bigl( V_k T_k^{b} e_1 + c' v_{k + 1} \bigr) = e_1^{\mathsf T} T_k^{m} e_1 , $$
trong đó $c' = 0$ trừ khi $b = k$. Cả hai vế của @eq:arn-gauss tuyến tính theo $p$, nên đẳng thức thứ nhất đúng. Với đẳng thức thứ hai, $e_1^{\mathsf T} p(T_k) e_1 = e_1^{\mathsf T} S p(\Theta) S^{\mathsf T} e_1 = \sum_i s_{1i}^{2} p(\theta_i)$.

Các nút $\theta_i$ là các nghiệm của $\pi_k$, đa thức trực giao bậc $k$ của độ đo. Công thức tính đúng tích phân của mọi đa thức bậc nhỏ hơn $k$, nên nó là công thức nội suy với các nút này, tức là công thức Gauss của @def:qdr-gauss.
:::

Các trọng số $s_{1i}^{2}$ dương và có tổng bằng $\lVert S^{\mathsf T} e_1 \rVert^{2} = 1$, như với mọi công thức Gauss. Công thức đúng với bậc $2k - 1$ và không hơn. Với $p = \pi_k^{2}$, vế phải của @eq:arn-gauss bằng 0, trong khi vế trái bằng $(\beta_1 \cdots \beta_k)^{2}$ (@exr:arn-gauss-degree). @fig:arn-gauss cho thấy công thức với $A = \operatorname{diag}(1, \dots, 20)$ và $v_1$ có các phần tử bằng nhau, khi đó độ đo phổ đặt trọng số $1/20$ tại mỗi số nguyên từ 1 đến 20. Với năm bước, công thức cho $v_1^{\mathsf T} A^{j} v_1$ đúng tới sai số làm tròn khi $j \le 9$, và với sai số tương đối $1.05 \cdot 10^{-5}$ khi $j = 10$.

::: figure fig:arn-gauss {fig=c3-arn-gauss width=0.85}
Lanczos như cầu phương Gauss với $A = \operatorname{diag}(1, \dots, 20)$ và $v_1$ có các phần tử bằng nhau. Các thanh mảnh là độ đo phổ, với trọng số $1/20$ tại mỗi trị riêng. Các thanh dày là các nút $\theta_i$ và các trọng số $s_{1i}^{2}$ của năm bước Lanczos. Các trọng số là 0.1227, 0.2368, 0.2811, 0.2368 và 0.1227 tại 1.5091, 5.1774, 10.5, 15.8226 và 19.4909. Công thức đúng với $v_1^{\mathsf T} A^{j} v_1$ khi $j \le 9$.
:::

Cách nhìn này cho các ước lượng $e_1^{\mathsf T} f(T_k) e_1$ của các dạng toàn phương $v_1^{\mathsf T} f(A) v_1$, chẳng hạn với $f(t) = 1/t$ [@golubmeurant2010]. Nó cũng cho các ước lượng sai số của phương pháp gradient liên hợp mà Chương 12 dùng [@meurantstrakos2006].

## Tính đan xen

Ma trận $T_k$ là $T_{k + 1}$ bỏ đi hàng và cột cuối. Vậy định lý đan xen Cauchy áp dụng được.

::: proposition prop:arn-ritz-interlace (Các giá trị Ritz đan xen) {lean="none: chứng minh là định lý xen kẽ Cauchy cho T_k nằm trong T_(k+1), và Mathlib không có định lý xen kẽ cho giá trị riêng của ma trận đối xứng"}
Cho $A$ đối xứng, và cho $\theta_1^{(k)} \ge \dots \ge \theta_k^{(k)}$ là các giá trị Ritz sau $k$ bước Lanczos. Nếu quá trình chạy $k + 1$ bước thì
$$ \theta_1^{(k + 1)} \ge \theta_1^{(k)} \ge \theta_2^{(k + 1)} \ge \theta_2^{(k)} \ge \dots \ge \theta_k^{(k)} \ge \theta_{k + 1}^{(k + 1)} . $$
:::

Phép chứng minh là @exr:arn-ritz-interlace. Vậy giá trị Ritz lớn nhất tăng theo $k$ và giá trị nhỏ nhất giảm, như hình quạt của @fig:arn-opening cho thấy.

::: check chk:arn-lanczos
1. Tính $\alpha_1$, $\beta_1$ và $\alpha_2$ với $A = \operatorname{diag}(1, 3)$ và $v = (1, 1)^{\mathsf T}$, và tìm các giá trị Ritz của $T_2$.
2. Vì sao quá trình Lanczos không cần các tích trong $v_i^{\mathsf T} A v_j$ với $i \le j - 2$?
3. Công thức Gauss của 10 bước Lanczos tính đúng tích phân của đa thức bậc bao nhiêu?
:::
