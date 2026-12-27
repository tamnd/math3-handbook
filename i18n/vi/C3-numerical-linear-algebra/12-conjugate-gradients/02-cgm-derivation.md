---
title: CG từ Lanczos
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/02-cgm-derivation.md
source_hash: "b8efcd77"
translator: agent
reviewed_by: ""
---

C1 đã giới thiệu phương pháp gradient liên hợp như một phiên bản tốt hơn của phương pháp đường dốc nhất, và A2 đã chứng minh tính tối ưu của nó bằng quy nạp. Ở đây ta suy ra phương pháp từ quá trình Lanczos của Chương 10. Cách suy ra này giải thích các hệ thức truy hồi ngắn đến từ đâu, và nó cho ta ma trận Lanczos của một lần chạy CG mà không tốn thêm gì.

## Chuẩn năng lượng

::: definition def:cgm-energy-norm (Chuẩn năng lượng)
Cho $A$ đối xứng xác định dương. **Chuẩn năng lượng** hay chuẩn A của một vectơ $x$ là $\lVert x \rVert_A = (x^{\mathsf T} A x)^{1/2}$. Nó sinh ra từ tích trong $\langle x, y \rangle_A = x^{\mathsf T} A y$.
:::

::: lean def:cgm-energy-norm
:::

Cái tên này đến từ cơ học. Với $f(x) = \tfrac12 x^{\mathsf T} A x - b^{\mathsf T} x$, là năng lượng của một hệ đàn hồi rời rạc, ta có $2(f(x) - f(x^{*})) = \lVert x - x^{*} \rVert_A^{2}$. Vậy làm cho $\lVert x - x^{*} \rVert_A$ nhỏ cũng là làm cho năng lượng nhỏ, và ta làm được điều đó mà không cần biết $x^{*}$.

::: definition def:cgm-conjugate (Các hướng liên hợp)
Hai vectơ $p$ và $q$ là liên hợp theo A khi $p^{\mathsf T} A q = 0$, nghĩa là khi chúng trực giao theo $\langle \cdot , \cdot \rangle_A$. Các vectơ khác không $p_0, \dots, p_{k - 1}$ đôi một liên hợp theo A là **các hướng liên hợp**.
:::

::: lean def:cgm-conjugate
:::

Các hướng liên hợp độc lập tuyến tính, như mọi tập trực giao. Chúng biến việc cực tiểu hóa theo chuẩn năng lượng thành một tổng các bài toán một chiều.

::: proposition prop:cgm-conjugate-directions (Cực tiểu hóa dọc các hướng liên hợp) {lean="none: phép cực tiểu hóa trên x_0 cộng bao tuyến tính của các hướng cần một lập luận chiếu trong tích vô hướng A và các phần dư của hệ thức truy hồi, một chứng minh dài chưa được làm ở đây"}
Cho $p_0, \dots, p_{k - 1}$ là các hướng liên hợp, $x_0$ là một vectơ, và
$$ x_{j + 1} = x_j + \alpha_j p_j , \qquad \alpha_j = \frac{p_j^{\mathsf T} r_j}{p_j^{\mathsf T} A p_j} , \qquad r_j = b - A x_j . $$
Khi đó $x_k$ cực tiểu hóa $\lVert x^{*} - x \rVert_A$ trên $x_0 + \operatorname{span} \{ p_0, \dots, p_{k - 1} \}$.
:::

::: proof
Điểm cực tiểu của $\lVert x^{*} - x_0 - \sum_j c_j p_j \rVert_A$ là hình chiếu trực giao theo A của $e_0 = x^{*} - x_0$, với $c_j = p_j^{\mathsf T} A e_0 / p_j^{\mathsf T} A p_j$, vì các $p_j$ trực giao theo $\langle \cdot , \cdot \rangle_A$. Mà $A e_j = r_j$ và $e_j = e_0 - \sum_{i < j} \alpha_i p_i$, nên $p_j^{\mathsf T} r_j = p_j^{\mathsf T} A e_j = p_j^{\mathsf T} A e_0$ nhờ tính liên hợp. Vậy $\alpha_j = c_j$ với mỗi $j$.
:::

Câu hỏi là làm sao tạo ra các hướng liên hợp với chi phí thấp. Phép Gram-Schmidt theo $\langle \cdot , \cdot \rangle_A$ sẽ cần mọi hướng trước đó. Quá trình Lanczos cho thấy hai vectơ là đủ.

## Galerkin và Lanczos

Chạy quá trình Lanczos (@def:arn-lanczos) trên $A$ từ $v_1 = b / \lVert b \rVert$. Trong chương này $T_k$ là đa thức Chebyshev, nên ta viết $J_k$ cho ma trận Lanczos, với đường chéo $\delta_1, \dots, \delta_k$ và các phần tử $\eta_1, \dots, \eta_{k - 1}$ nằm cạnh nó. Các chữ $\alpha$ và $\beta$ được để dành cho các hệ số của CG. Hệ thức Lanczos @eq:arn-lanczos-relation viết thành
$$ A V_k = V_k J_k + \eta_k v_{k + 1} e_k^{\mathsf T} . $$ {#eq:cgm-lanczos}
$J_k = V_k^{\mathsf T} A V_k$ xác định dương, vì $y^{\mathsf T} J_k y = \lVert V_k y \rVert_A^{2}$.

Điều kiện Galerkin đòi $x_k \in \mathcal{K}_k(A, b)$ với $r_k = b - A x_k$ trực giao với $\mathcal{K}_k(A, b)$. Với $x_k = V_k y_k$, điều này là $V_k^{\mathsf T} (b - A V_k y_k) = 0$, nghĩa là
$$ J_k y_k = \lVert b \rVert e_1 , \qquad r_k = - \eta_k (e_k^{\mathsf T} y_k) \, v_{k + 1} . $$ {#eq:cgm-galerkin}
Ở đây $e_1$ và $e_k$ là các vectơ đơn vị, không phải sai số. Công thức thứ hai suy ra từ @eq:cgm-lanczos và $b = \lVert b \rVert V_k e_1$. Vậy mỗi phần dư là một bội của một vectơ Lanczos, và các phần dư trực giao với nhau.

Vectơ Galerkin là tối ưu. Cho $d \in \mathcal{K}_k$. Khi đó $x^{*} - (x_k + d) = e_k - d$, và $d^{\mathsf T} A e_k = d^{\mathsf T} r_k = 0$, nên
$$ \lVert e_k - d \rVert_A^{2} = \lVert e_k \rVert_A^{2} + \lVert d \rVert_A^{2} . $$ {#eq:cgm-pythagoras}
Giá trị nhỏ nhất của $\lVert x^{*} - x \rVert_A$ trên $x \in \mathcal{K}_k$ đạt tại $d = 0$ và chỉ tại đó. Đây là @thm:nla-cg-optimal, được chứng minh lại từ điều kiện Galerkin.

## Hệ thức truy hồi ngắn từ $L D L^{\mathsf T}$

Giải lại $J_k y_k = \lVert b \rVert e_1$ ở mỗi bước sẽ cần toàn bộ $V_k$. Phân tích của $J_k$ tránh được điều này.

::: theorem thm:cgm-lanczos-cg (CG từ Lanczos) {lean="none: phát biểu so sánh các vectơ Galerkin của quá trình Lanczos với các bước lặp của thuật toán Hestenes và Stiefel, vốn là mã giả, và Mathlib không có quá trình nào trong hai quá trình đó"}
Cho $A$ đối xứng xác định dương, $b \ne 0$, và giả sử quá trình Lanczos từ $b / \lVert b \rVert$ chạy $k$ bước mà không dừng. Cho $x_j$ là các vectơ Galerkin của @eq:cgm-galerkin với $j \le k$, và $x_0 = 0$.

1. Các $x_j$ và $r_j = b - A x_j$ chính là các vectơ của @alg:cgm-cg, phương pháp của Hestenes và Stiefel, và $r_j = (-1)^j \lVert r_j \rVert v_{j + 1}$.
2. Các phần tử của $J_k$ là $\delta_1 = 1/\alpha_0$, và $\delta_{j + 1} = 1/\alpha_j + \beta_{j - 1}/\alpha_{j - 1}$ và $\eta_j = \sqrt{\beta_{j - 1}}/\alpha_{j - 1}$ với $1 \le j < k$.
:::

::: proof
Ta chứng minh phần 1; phần 2 là @exr:cgm-lanczos-cg. Vì $J_k$ xác định dương nên $J_k = L_k D_k L_k^{\mathsf T}$ với $L_k$ là ma trận song chéo dưới có đường chéo đơn vị và $D_k$ là ma trận đường chéo có các phần tử dương. Khối $(k - 1) \times (k - 1)$ ở góc trên bên trái của $J_k$ là $J_{k - 1}$, nên $L_{k - 1}$ và $D_{k - 1}$ là các khối ở góc trên bên trái của $L_k$ và $D_k$.

Đặt $P_k = V_k L_k^{-\mathsf T}$ với các cột $\tilde p_1, \dots, \tilde p_k$. Khi đó $P_k^{\mathsf T} A P_k = L_k^{-1} J_k L_k^{-\mathsf T} = D_k$, nên các $\tilde p_j$ là các hướng liên hợp. Cột $k$ của $V_k = P_k L_k^{\mathsf T}$ cho $\tilde p_k = v_k - l_{k - 1} \tilde p_{k - 1}$, trong đó $l_{k - 1}$ là phần tử của $L_k$ nằm dưới đường chéo ở cột $k - 1$. Vậy $P_{k - 1}$ là phần đầu của $P_k$.

Tiếp theo, $x_k = V_k J_k^{-1} \lVert b \rVert e_1 = P_k z_k$ với $z_k = D_k^{-1} L_k^{-1} \lVert b \rVert e_1$. Vì $L_k$ là ma trận tam giác dưới nên $k - 1$ phần tử đầu của $z_k$ là $z_{k - 1}$. Vậy $x_k = x_{k - 1} + \zeta_k \tilde p_k$ với $\zeta_k$ là phần tử cuối của $z_k$.

Theo @eq:cgm-galerkin, $v_k$ là một bội của $r_{k - 1}$, và $\tilde p_k = v_k - l_{k - 1} \tilde p_{k - 1}$. Chuẩn hóa $\tilde p_k$ thành $p_{k - 1}$ sao cho hệ số của $r_{k - 1}$ bằng 1. Khi đó $p_{k - 1} = r_{k - 1} + \beta_{k - 2} p_{k - 2}$ với một số $\beta_{k - 2}$ nào đó, $x_k = x_{k - 1} + \alpha_{k - 1} p_{k - 1}$ với một số $\alpha_{k - 1}$ nào đó, và $r_k = r_{k - 1} - \alpha_{k - 1} A p_{k - 1}$.

Hai số này suy ra từ tính trực giao. Từ $r_k^{\mathsf T} r_{k - 1} = 0$ ta được $\alpha_{k - 1} = \lVert r_{k - 1} \rVert^{2} / r_{k - 1}^{\mathsf T} A p_{k - 1}$, và $r_{k - 1}^{\mathsf T} A p_{k - 1} = p_{k - 1}^{\mathsf T} A p_{k - 1}$ nhờ tính liên hợp. Từ $p_k^{\mathsf T} A p_{k - 1} = 0$ và $A p_{k - 1} = (r_{k - 1} - r_k)/\alpha_{k - 1}$ ta được $\beta_{k - 1} = \lVert r_k \rVert^{2} / \lVert r_{k - 1} \rVert^{2}$. Đây là các công thức của @alg:cgm-cg. Dấu của các phần dư thuộc về @exr:cgm-lanczos-cg.
:::

::: algorithm alg:cgm-cg (Phương pháp gradient liên hợp)
1. $x_0 \leftarrow 0$, $r_0 \leftarrow b$, $p_0 \leftarrow b$
2. với $k = 0, 1, 2, \dots$ cho đến khi $\lVert r_k \rVert \le \mathrm{tol} \, \lVert b \rVert$
3. | $q \leftarrow A p_k$, $\ \alpha_k \leftarrow \lVert r_k \rVert^{2} / p_k^{\mathsf T} q$
4. | $x_{k + 1} \leftarrow x_k + \alpha_k p_k$, $\ r_{k + 1} \leftarrow r_k - \alpha_k q$
5. | $\beta_k \leftarrow \lVert r_{k + 1} \rVert^{2} / \lVert r_k \rVert^{2}$, $\ p_{k + 1} \leftarrow r_{k + 1} + \beta_k p_k$
:::

Một bước tốn một phép nhân với $A$, hai tích trong và ba phép cập nhật, khoảng $10 n$ flop ngoài phép nhân. Nó lưu bốn vectơ. Hàm Go `CG` giữ lại $\alpha_k$ và $\lVert r_k \rVert^{2}$, là những đại lượng mà @sec:cgm-finite cần.

```go file=examples/C3/cg/cg.go region=cg
for k := 0; k < maxIter && rr[k] > stop; k++ {
    if iterates != nil {
        iterates(k, x)
    }
    q := A(p)
    a := rr[k] / dot(p, q)
    axpy(a, p, x)
    axpy(-a, q, r)
    alpha = append(alpha, a)
    rr = append(rr, dot(r, r))
    beta := rr[k+1] / rr[k]
    for i := range p {
        p[i] = r[i] + beta*p[i]
    }
}
```

Hestenes và Stiefel dựng mỗi hướng liên hợp từ phần dư mới [@hestenes1952]. @fig:cgm-conjugate cho thấy sự khác biệt mà tính liên hợp tạo ra trong mặt phẳng.

::: figure fig:cgm-conjugate {fig=c3-cgm-conjugate width=0.85}
Các đường mức của $f(x) = \tfrac12 x^{\mathsf T} A x$ với $A = R \operatorname{diag}(1, 8) R^{\mathsf T}$, $R$ là phép quay một góc $30$ độ, nên $\kappa = 8$. Từ điểm xuất phát xấu nhất, phương pháp đường dốc nhất đi zíc zắc và thu nhỏ chuẩn năng lượng theo hệ số $7/9$ mỗi bước, nên nó cần 28 bước để đạt $10^{-3}$, đường zíc zắc của @fig:itm-zigzag. CG đến điểm cực tiểu sau hai bước dọc theo hai hướng liên hợp.
:::

::: check chk:cgm-derivation
1. Vì sao $J_k$ xác định dương, và vì sao điều đó quan trọng với vectơ Galerkin?
2. Chứng minh rằng $p_k^{\mathsf T} r_k = \lVert r_k \rVert^{2}$ trong @alg:cgm-cg.
3. Trong mặt phẳng, vì sao CG kết thúc sau hai bước với mọi điểm xuất phát?
:::
