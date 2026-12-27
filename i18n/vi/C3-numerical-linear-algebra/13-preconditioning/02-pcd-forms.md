---
title: Ba cách tiền điều kiện
source: content/C3-numerical-linear-algebra/13-preconditioning/02-pcd-forms.md
source_hash: "4501093e"
translator: agent
reviewed_by: ""
---

C1 đã định nghĩa bộ tiền điều kiện cho một ma trận đối xứng xác định dương $A$ và chứng minh rằng PCG là CG trên $\hat{A} = C^{-1} A C^{-\mathsf T}$ với mọi phân tích $M = C C^{\mathsf T}$ (@prop:itm-pcg, nhắc lại). Ta không chứng minh lại điều đó. Ta thêm những gì Chương 12 làm cho thấy rõ: không gian mà PCG tìm kiếm, tích trong mà trong đó các phần dư của nó trực giao, và ma trận Lanczos ẩn trong các hệ số của nó. Sau đó ta bỏ lại tính đối xứng và hỏi GMRES cực tiểu hóa gì khi $M$ nằm ở bên trái, bên phải hoặc cả hai bên.

## PCG như CG trong một tích trong khác

::: proposition prop:pcd-pcg (PCG cực tiểu hóa gì) {lean="none: phát biểu nói về các bước lặp của hệ thức truy hồi PCG, và phép lặp CG không được mô hình hóa trong Lean"}
Cho $A$ và $M$ đối xứng xác định dương, và cho $x_k$, $r_k$, $\alpha_k$ và $\beta_k$ đến từ hệ thức truy hồi PCG @eq:itm-pcg với $x_0 = 0$.

1. $x_k$ cực tiểu hóa $\lVert x^{*} - x \rVert_A$ trên $x \in \mathcal{K}_k(M^{-1} A, M^{-1} b)$.
2. $r_i^{\mathsf T} M^{-1} r_j = 0$ với $i \ne j$.
3. Các số $\alpha_0, \dots, \alpha_{k - 1}$ và $\beta_0, \dots, \beta_{k - 2}$ cho ma trận Lanczos $J_k$ của $\hat{A}$ qua các công thức của @thm:cgm-lanczos-cg, và các trị riêng của $J_k$ nằm trong $[\lambda_{\min}(M^{-1} A), \lambda_{\max}(M^{-1} A)]$.
:::

::: proof
Viết $M = C C^{\mathsf T}$, $\hat{x}_k = C^{\mathsf T} x_k$ và $\hat{r}_k = C^{-1} r_k$. Theo @prop:itm-pcg, các $\hat{x}_k$ là các bước lặp CG cho $\hat{A} y = \hat{b}$ với $\hat{b} = C^{-1} b$, và $\alpha_k$, $\beta_k$ là các hệ số của chúng.

Với khẳng định thứ nhất, @thm:cgm-lanczos-cg và @prop:cgm-conjugate-directions nói rằng $\hat{x}_k$ cực tiểu hóa $\lVert y^{*} - y \rVert_{\hat{A}}$ trên $y \in \mathcal{K}_k(\hat{A}, \hat{b})$. Đặt $y = C^{\mathsf T} x$. Khi đó $\lVert y^{*} - y \rVert_{\hat{A}} = \lVert x^{*} - x \rVert_A$, như trong chứng minh ở C1. Hơn nữa
$$ C^{-\mathsf T} \hat{A}^{j} \hat{b} = C^{-\mathsf T} ( C^{-1} A C^{-\mathsf T} )^{j} C^{-1} b = ( M^{-1} A )^{j} M^{-1} b , $$ {#eq:pcd-krylov-map}
nên $C^{-\mathsf T}$ ánh xạ $\mathcal{K}_k(\hat{A}, \hat{b})$ lên $\mathcal{K}_k(M^{-1} A, M^{-1} b)$.

Với khẳng định thứ hai, các phần dư của CG trực giao với nhau (@thm:cgm-lanczos-cg, phần 1, nói rằng chúng là bội của các vectơ Lanczos). Vậy $0 = \hat{r}_i^{\mathsf T} \hat{r}_j = r_i^{\mathsf T} C^{-\mathsf T} C^{-1} r_j = r_i^{\mathsf T} M^{-1} r_j$.

Với khẳng định thứ ba, các hệ số là các hệ số của CG trên $\hat{A}$, nên @thm:cgm-lanczos-cg áp dụng nguyên văn cho $\hat{A}$. $J_k = V_k^{\mathsf T} \hat{A} V_k$ với $V_k$ trực chuẩn, nên các trị riêng của nó nằm giữa các trị riêng cực biên của $\hat{A}$. Đó là các trị riêng của $M^{-1} A = C^{-\mathsf T} \hat{A} C^{\mathsf T}$.
:::

Phần thứ ba hữu ích trong thực hành. PCG không bao giờ lập $\hat{A}$, vậy mà sau một lần chạy, ma trận ba đường chéo $J_k$ không tốn gì, và các trị riêng cực biên của nó ước lượng $\kappa(M^{-1} A)$ từ bên trong. Gói Go làm việc này bằng một phép đếm Sturm, và nó cho các giá trị của @fig:pcd-kappa-h với sai số tương đối dưới $2 \times 10^{-3}$.

::: algorithm alg:pcd-pcg (Phương pháp gradient liên hợp có tiền điều kiện)
1. $x_0 \leftarrow 0$, $r_0 \leftarrow b$, $z_0 \leftarrow M^{-1} r_0$, $p_0 \leftarrow z_0$
2. với $k = 0, 1, 2, \dots$ cho đến khi $\lVert r_k \rVert \le \mathrm{tol} \, \lVert b \rVert$
3. | $q \leftarrow A p_k$, $\ \alpha_k \leftarrow r_k^{\mathsf T} z_k / p_k^{\mathsf T} q$
4. | $x_{k + 1} \leftarrow x_k + \alpha_k p_k$, $\ r_{k + 1} \leftarrow r_k - \alpha_k q$
5. | $z_{k + 1} \leftarrow M^{-1} r_{k + 1}$, $\ \beta_k \leftarrow r_{k + 1}^{\mathsf T} z_{k + 1} / r_k^{\mathsf T} z_k$
6. | $p_{k + 1} \leftarrow z_{k + 1} + \beta_k p_k$, và giữ lại $\alpha_k$ và $\beta_k$ cho $J_k$
:::

```go file=examples/C3/precond/precond.go region=pcg
n := len(b)
x = make([]float64, n)
r := append([]float64(nil), b...)
z := Minv(r)
p := append([]float64(nil), z...)
rz, nb := dot(r, z), norm(b)
res = []float64{1}
for k := 0; k < maxIter && res[k] > tol; k++ {
    q := A(p)
    a := rz / dot(p, q)
    for i := range x {
        x[i] += a * p[i]
        r[i] -= a * q[i]
    }
    res = append(res, norm(r)/nb)
    z = Minv(r) // the preconditioned residual
    rzNew := dot(r, z)
    bk := rzNew / rz
    for i := range p {
        p[i] = z[i] + bk*p[i]
    }
    rz = rzNew
    alpha, beta = append(alpha, a), append(beta, bk)
}
```

## Trái, phải và tách

Với một ma trận $A$ không đối xứng thì không có $\hat{A}$ nào cần giữ đối xứng, và $M$ có thể được đặt theo ba cách.

::: definition def:pcd-split (Tiền điều kiện trái, phải và tách)
Cho $A$ và $M = M_1 M_2$ khả nghịch. **Tiền điều kiện trái** áp dụng một phương pháp Krylov cho $M^{-1} A x = M^{-1} b$. **Tiền điều kiện phải** áp dụng nó cho $A M^{-1} u = b$ và trả về $x = M^{-1} u$. **Tiền điều kiện tách** áp dụng nó cho $M_1^{-1} A M_2^{-1} u = M_1^{-1} b$ và trả về $x = M_2^{-1} u$.
:::

::: lean def:pcd-split
:::

Trái và phải là các trường hợp $M_2 = I$ và $M_1 = I$ của dạng tách. PCG là dạng tách với $M_1 = C$ và $M_2 = C^{\mathsf T}$. Đó là dạng giữ một ma trận $A$ đối xứng vẫn đối xứng (@exr:pcd-split-symmetric). Cả ba ma trận $M^{-1} A$, $A M^{-1}$ và $M_1^{-1} A M_2^{-1}$ đều đồng dạng, nên chúng có chung các trị riêng. Tuy vậy GMRES trên chúng vẫn không phải cùng một phương pháp.

::: proposition prop:pcd-left-right-norms (GMRES cực tiểu hóa gì) {lean="none: phát biểu so sánh các bước lặp của GMRES trên ba hệ được đưa về x, một phép đổi biến trong các không gian Krylov chưa được làm ở đây"}
Chạy GMRES từ $u_0 = 0$ trên mỗi dạng của @def:pcd-split, và cho $x_k$ là bước lặp thứ $k$ được ánh xạ trở lại $x$. Trong cả ba dạng, $x_k$ nằm trong $\mathcal{K}_k(M^{-1} A, M^{-1} b)$. Tiền điều kiện trái cực tiểu hóa $\lVert M^{-1} (b - A x) \rVert_2$ trên không gian này. Tiền điều kiện phải cực tiểu hóa $\lVert b - A x \rVert_2$. Tiền điều kiện tách cực tiểu hóa $\lVert M_1^{-1} (b - A x) \rVert_2$.
:::

::: proof
GMRES trên $G u = c$ cực tiểu hóa $\lVert c - G u \rVert_2$ trên $u \in \mathcal{K}_k(G, c)$ (@def:itm-gmres). Lấy dạng tách, $G = M_1^{-1} A M_2^{-1}$ và $c = M_1^{-1} b$, với $x = M_2^{-1} u$. Khi đó
$$ c - G u = M_1^{-1} (b - A x) , \qquad M_2^{-1} G^{j} c = ( M^{-1} A )^{j} M^{-1} b , $$
đẳng thức thứ hai đúng vì $M_2^{-1} M_1^{-1} = M^{-1}$ và mỗi thừa số $M_2^{-1} M_1^{-1} A$ được nhóm lại. Vậy $M_2^{-1}$ ánh xạ $\mathcal{K}_k(G, c)$ lên $\mathcal{K}_k(M^{-1} A, M^{-1} b)$, và chuẩn được cực tiểu hóa là $\lVert M_1^{-1} (b - A x) \rVert_2$. Đặt $M_1 = M$ cho dạng trái và $M_1 = I$ cho dạng phải.
:::

Vậy ba dạng tìm kiếm trên cùng một không gian và chỉ khác nhau ở chuẩn. Tiền điều kiện phải là lựa chọn thông thường cho GMRES. Chuẩn phần dư của nó là chuẩn thật, nên phép thử dừng có đúng nghĩa của nó. Một lần chạy có tiền điều kiện trái có thể dừng với $\lVert M^{-1} r \rVert$ nhỏ trong khi $\lVert r \rVert$ lớn hơn tới $\lVert M \rVert$ lần. Hai chuẩn có thể khác nhau tới $\kappa(M)$ lần, một số lớn khi $M$ gần $A$, nên phép thử dừng với tiền điều kiện trái có thể gây hiểu lầm (@exr:pcd-left-right).

## GMRES linh hoạt

Tiền điều kiện phải còn có một công dụng khác. Trong GMRES với tiền điều kiện phải, quá trình Arnoldi chạy trên $A M^{-1}$, và bước lặp là $x_k = M^{-1} V_k y_k$. Saad nhận thấy rằng ta có thể lưu $z_j = M^{-1} v_j$ thay vào đó và để bộ tiền điều kiện thay đổi theo $j$ [@saad1993].

::: definition def:pcd-flexible-gmres (GMRES linh hoạt) {lean="none: một định nghĩa thuật toán bằng một thay đổi của quá trình Arnoldi, và Mathlib không có quá trình Arnoldi"}
Cho $M_1, M_2, \dots$ khả nghịch. **GMRES linh hoạt** tính $z_j = M_j^{-1} v_j$ và trực giao hóa $A z_j$ với $v_1, \dots, v_j$ như trong quá trình Arnoldi. Điều này cho $A Z_k = V_{k + 1} \tilde{H}_k$ với $Z_k = [z_1, \dots, z_k]$. Nó lấy $x_k = Z_k y_k$, trong đó $y_k$ cực tiểu hóa $\lVert \beta e_1 - \tilde{H}_k y \rVert_2$ và $\beta = \lVert b \rVert_2$.
:::

Vì $b - A Z_k y = V_{k + 1} (\beta e_1 - \tilde{H}_k y)$ với $V_{k + 1}$ trực chuẩn, $x_k$ cực tiểu hóa phần dư thật trên không gian sinh bởi $z_1, \dots, z_k$. Không gian sinh đó không còn là một không gian Krylov, và cái giá phải trả là việc lưu $Z_k$ bên cạnh $V_{k + 1}$.

::: algorithm alg:pcd-fgmres (GMRES linh hoạt)
1. $\gamma_1 \leftarrow \lVert b \rVert$, $v_1 \leftarrow b / \gamma_1$
2. với $j = 1, 2, \dots$
3. | $z_j \leftarrow M_j^{-1} v_j$, $\ w \leftarrow A z_j$
4. | trực giao hóa $w$ với $v_1, \dots, v_j$: cột $j$ của $\tilde{H}_k$ và $v_{j + 1}$
5. | áp dụng $G_1, \dots, G_{j - 1}$ cho cột $j$, rồi chọn $G_j$ như trong @alg:gmr-gmres
6. | nếu $\lvert \gamma_{j + 1} \rvert \le \mathrm{tol} \cdot \lVert b \rVert$, thoát khỏi vòng lặp
7. giải $R_k y = (g_1, \dots, g_k)^{\mathsf T}$, $\ x_k \leftarrow Z_k y$
:::

Điểm mấu chốt là $M_j^{-1}$ có thể là bất kỳ bộ giải trong nào. @fig:pcd-flexible dùng một ma trận đối lưu-khuếch tán: $h^2$ nhân với ma trận sai phân trung tâm của $-u_{xx} - u_{yy} + 40 (u_x + u_y)$ trên lưới $31 \times 31$. GMRES với bộ tiền điều kiện cố định ILU(0) của @sec:pcd-incomplete cần 15 bước. Với 5 bước GMRES có tiền điều kiện ILU(0) làm bộ giải trong, GMRES linh hoạt cần 5 bước ngoài. Với 5 bước GMRES thường ở bên trong, nó cần 19 bước, vẫn thấp hơn nhiều so với 68 bước của GMRES không có tiền điều kiện.

::: figure fig:pcd-flexible {fig=c3-pcd-flexible width=0.85}
GMRES với bộ tiền điều kiện cố định ILU(0) (15 bước để đạt $10^{-8}$), và GMRES linh hoạt có bộ tiền điều kiện là 5 bước trong của GMRES với ILU(0) (5 bước ngoài) hoặc không có tiền điều kiện (19 bước ngoài). Ma trận là ma trận đối lưu-khuếch tán của lưới $31 \times 31$ với $w = 40$.
:::

::: check chk:pcd-forms
1. Các phần dư của PCG trực giao trong tích trong nào?
2. Dạng tiền điều kiện nào làm cho GMRES cực tiểu hóa chuẩn của phần dư thật?
3. GMRES linh hoạt lưu gì mà GMRES với tiền điều kiện phải có thể tính lại?
:::
