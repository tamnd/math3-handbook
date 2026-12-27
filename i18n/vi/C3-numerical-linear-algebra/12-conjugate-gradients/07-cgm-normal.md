---
title: CG cho bình phương tối thiểu
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/07-cgm-normal.md
source_hash: "54590e8b"
translator: agent
reviewed_by: ""
---

Cho $A$ là một ma trận thực cỡ $m \times n$ có hạng cột đầy đủ, và $x_{\mathrm{LS}}$ là nghiệm của $\min_x \lVert b - A x \rVert$. Hệ phương trình chuẩn $A^{\mathsf T} A x = A^{\mathsf T} b$ có ma trận đối xứng xác định dương, nên CG áp dụng được cho nó. Với $A$ lớn và thưa, ta không bao giờ lập $A^{\mathsf T} A$; ta nhân với $A$ và với $A^{\mathsf T}$.

## CGNR và CGNE

::: definition def:cgm-cgnr (CGNR) {lean="none: một định nghĩa thuật toán bằng một thay đổi trong mã giả của alg:cgm-cg"}
**CGNR**, còn gọi là **CGLS**, là @alg:cgm-cg áp dụng cho $A^{\mathsf T} A x = A^{\mathsf T} b$ từ $x_0 = 0$, với mỗi tích $A^{\mathsf T} A p$ được tính như $A^{\mathsf T} (A p)$ và phần dư $r_k = b - A x_k$ được cập nhật thay cho $A^{\mathsf T} r_k$.
:::

Theo @eq:cgm-pythagoras, $x_k$ cực tiểu hóa $\lVert x - x_{\mathrm{LS}} \rVert_{A^{\mathsf T} A} = \lVert A (x - x_{\mathrm{LS}}) \rVert$ trên $\mathcal{K}_k(A^{\mathsf T} A, A^{\mathsf T} b)$. Vì $b - A x_{\mathrm{LS}}$ trực giao với miền giá trị của $A$,
$$ \lVert b - A x \rVert^{2} = \lVert b - A x_{\mathrm{LS}} \rVert^{2} + \lVert A (x - x_{\mathrm{LS}}) \rVert^{2} , $$ {#eq:cgm-ls-pythagoras}
nên CGNR cực tiểu hóa chuẩn phần dư trên không gian đó. CGNE áp dụng CG cho $A A^{\mathsf T} y = b$ với $x = A^{\mathsf T} y$, cho một hệ tương thích với $A$ có hạng hàng đầy đủ; thay vào đó nó cực tiểu hóa sai số $\lVert x - x^{*} \rVert$.

::: algorithm alg:cgm-cgls (CGLS)
1. $x_0 \leftarrow 0$, $r_0 \leftarrow b$, $s_0 \leftarrow A^{\mathsf T} b$, $p_0 \leftarrow s_0$
2. với $k = 0, 1, 2, \dots$
3. | $q \leftarrow A p_k$, $\ \alpha_k \leftarrow \lVert s_k \rVert^{2} / \lVert q \rVert^{2}$
4. | $x_{k + 1} \leftarrow x_k + \alpha_k p_k$, $\ r_{k + 1} \leftarrow r_k - \alpha_k q$, $\ s_{k + 1} \leftarrow A^{\mathsf T} r_{k + 1}$
5. | $\beta_k \leftarrow \lVert s_{k + 1} \rVert^{2} / \lVert s_k \rVert^{2}$, $\ p_{k + 1} \leftarrow s_{k + 1} + \beta_k p_k$
:::

Cái giá phải trả là số điều kiện.

::: proposition prop:cgm-cgnr-rate (Tốc độ của CGNR) {lean="none: kết quả suy ra từ cận Chebyshev cho CG, cor:cgm-kappa-bound, áp dụng cho A^T A, cũng chưa được phát biểu"}
Đặt $\kappa = \kappa(A) = \sigma_{\max}(A)/\sigma_{\min}(A)$. Khi đó CGNR thỏa
$$ \lVert A (x_k - x_{\mathrm{LS}}) \rVert \le 2 \Bigl( \frac{\kappa - 1}{\kappa + 1} \Bigr)^{k} \lVert A x_{\mathrm{LS}} \rVert . $$
:::

::: proof
Các trị riêng của $A^{\mathsf T} A$ là bình phương các giá trị kỳ dị của $A$, nên $\kappa(A^{\mathsf T} A) = \kappa^{2}$ và $\sqrt{\kappa(A^{\mathsf T} A)} = \kappa$. Áp dụng @cor:cgm-kappa-bound với $e_0 = x_{\mathrm{LS}}$.
:::

Vậy CGNR có tốc độ của CG ứng với $\kappa(A)^{2}$, và nó cần khoảng $\kappa(A)$ bước ở chỗ CG trên một ma trận đối xứng xác định dương có cùng $\kappa$ chỉ cần $\sqrt{\kappa}$.

## LSQR

C. C. Paige và M. A. Saunders đã xây dựng một phương pháp có cùng các bước lặp từ phép đưa về dạng hai đường chéo Golub-Kahan, ở dạng Lanczos của nó [@paige1982]. Chương 5 đã đưa $A$ về dạng hai đường chéo bằng các phép phản xạ (@thm:svdc-golub-kahan). Ở đây ma trận hai đường chéo được dựng từng cột một từ các tích với $A$ và $A^{\mathsf T}$. Paige và Saunders viết $\alpha_j$ và $\beta_j$ cho các phần tử của nó; trong chương này các chữ đó thuộc về CG, nên ta viết $\mu_j$ và $\nu_j$.

Đặt $\nu_1 u_1 = b$ và $\mu_1 v_1 = A^{\mathsf T} u_1$, và với $j \ge 1$
$$ \nu_{j + 1} u_{j + 1} = A v_j - \mu_j u_j , \qquad \mu_{j + 1} v_{j + 1} = A^{\mathsf T} u_{j + 1} - \nu_{j + 1} v_j , $$ {#eq:cgm-gkl}
với mỗi $\mu_j, \nu_j > 0$ được chọn để vectơ là vectơ đơn vị. Trong số học chính xác, các $u_j$ trực chuẩn, các $v_j$ trực chuẩn, và
$$ A V_k = U_{k + 1} B_k , $$ {#eq:cgm-gkl-relation}
trong đó $B_k$ là ma trận hai đường chéo dưới cỡ $(k + 1) \times k$ với đường chéo $\mu_1, \dots, \mu_k$ và các phần tử $\nu_2, \dots, \nu_{k + 1}$ ở ngay dưới nó (@exr:cgm-lsqr-cgls).

::: definition def:cgm-lsqr (LSQR) {lean="none: một định nghĩa thuật toán bằng phép song chéo hóa Golub-Kahan và các phép quay Givens, và Mathlib không có cả hai"}
**LSQR** lấy $x_k = V_k y_k$, trong đó $y_k$ cực tiểu hóa $\lVert \nu_1 e_1 - B_k y \rVert$. Nó giải bài toán nhỏ này bằng các phép quay Givens, được cập nhật ở mỗi bước, như GMRES làm trong Chương 11.
:::

Theo @eq:cgm-gkl-relation và $b = \nu_1 U_{k + 1} e_1$, ta có $\lVert b - A V_k y \rVert = \lVert \nu_1 e_1 - B_k y \rVert$. Vậy LSQR cực tiểu hóa phần dư trên bao tuyến tính của $V_k$.

::: theorem thm:cgm-lsqr-cgls (LSQR và CGLS trùng nhau) {lean="none: phát biểu so sánh LSQR và CGLS, def:cgm-lsqr và def:cgm-cgnr, là các thuật toán bằng mã giả và không được mô hình hóa trong Lean"}
Cho $A$ có hạng cột đầy đủ, và giả sử không quá trình nào dừng trước bước $k$. Trong số học chính xác, các bước lặp thứ $k$ của LSQR và của CGLS bằng nhau: cả hai đều là điểm cực tiểu duy nhất của $\lVert b - A x \rVert$ trên $\mathcal{K}_k(A^{\mathsf T} A, A^{\mathsf T} b)$.
:::

::: proof
Với CGLS, đây là @eq:cgm-ls-pythagoras. Với LSQR, $v_1$ là một bội của $A^{\mathsf T} b$, và @eq:cgm-gkl cho $A^{\mathsf T} A v_j = \mu_{j + 1} \nu_{j + 1} v_{j + 1} + (\mu_j^{2} + \nu_{j + 1}^{2}) v_j + \mu_j \nu_j v_{j - 1}$, một hệ thức truy hồi ba số hạng. Vậy các $v_j$ là các vectơ Lanczos của $A^{\mathsf T} A$ từ $A^{\mathsf T} b$, và $V_k$ sinh ra $\mathcal{K}_k(A^{\mathsf T} A, A^{\mathsf T} b)$. LSQR cực tiểu hóa $\lVert b - A x \rVert$ trên cùng không gian đó. Điểm cực tiểu là duy nhất, vì $x \mapsto A x$ là đơn ánh và bình phương chuẩn phần dư là một hàm lồi ngặt của $A x$.
:::

Các phép quay chỉ cần vài số ở mỗi bước.

::: algorithm alg:cgm-lsqr (LSQR)
1. $\nu_1 u_1 \leftarrow b$, $\ \mu_1 v_1 \leftarrow A^{\mathsf T} u_1$, $\ x \leftarrow 0$, $\ w \leftarrow v_1$, $\ \bar\rho \leftarrow \mu_1$, $\ \bar\varphi \leftarrow \nu_1$
2. với $k = 1, 2, \dots$
3. | tìm $u_{k + 1}, \nu_{k + 1}, v_{k + 1}, \mu_{k + 1}$ theo @eq:cgm-gkl
4. | $\rho \leftarrow (\bar\rho^{2} + \nu_{k + 1}^{2})^{1/2}$, $\ c \leftarrow \bar\rho/\rho$, $\ s \leftarrow \nu_{k + 1}/\rho$
5. | $\varphi \leftarrow c \bar\varphi$, $\ \bar\varphi \leftarrow s \bar\varphi$, $\ \bar\rho \leftarrow -c \mu_{k + 1}$
6. | $x \leftarrow x + (\varphi/\rho) w$, $\ w \leftarrow v_{k + 1} - (s \mu_{k + 1}/\rho) w$
:::

```go file=examples/C3/cg/cg.go region=lsqr
for k := 0; k < maxIter; k++ {
    Av := A(v) // the next pair of Golub-Kahan vectors
    for i := range u {
        u[i] = Av[i] - alpha*u[i]
    }
    beta = norm(u)
    if beta > 0 {
        for i := range u {
            u[i] /= beta
        }
    }
    Atu := At(u)
    for i := range v {
        v[i] = Atu[i] - beta*v[i]
    }
    alpha = norm(v)
    if alpha > 0 {
        for i := range v {
            v[i] /= alpha
        }
    }
    rho := math.Hypot(rhoBar, beta) // the rotation that removes beta
    c, s := rhoBar/rho, beta/rho
    theta := s * alpha
    rhoBar = -c * alpha
    phi := c * phiBar
    phiBar = s * phiBar
    axpy(phi/rho, w, x)
    for i := range w {
        w[i] = v[i] - theta/rho*w[i]
    }
    xs = append(xs, append([]float64(nil), x...))
    if alpha == 0 || beta == 0 {
        break
    }
}
```

Trong dấu phẩy động, các phương pháp này khác nhau. @fig:cgm-lsqr giải một bài toán $100 \times 50$ với $\kappa(A) = 1000$ bằng LSQR, bằng CGLS, và bằng CG trên ma trận $A^{\mathsf T} A$ đã lập. Ba cách khớp nhau trong phạm vi 10 phần trăm cho đến bước 60. Sai số xuống dưới $10^{-6}$ ở gần bước 260 với LSQR, 300 với CGLS, và 310 khi lập $A^{\mathsf T} A$. Tại bước 400, sai số vào khoảng $10^{-13}$ với LSQR, và nằm giữa $10^{-12}$ và $10^{-10}$ với hai cách còn lại. Việc lập $A^{\mathsf T} A$ gây ra những sai số làm tròn mà bài toán theo $A$ không có, và LSQR, với các bước trực giao của nó, mất ít nhất.

::: figure fig:cgm-lsqr {fig=c3-cgm-lsqr width=0.85}
Sai số tương đối $\lVert x_k - x_{\mathrm{LS}} \rVert / \lVert x_{\mathrm{LS}} \rVert$ của LSQR, CGLS (đứt nét) và CG trên $A^{\mathsf T} A$ đã lập, với một ma trận $100 \times 50$ có các giá trị kỳ dị $10^{-3j/49}$. Các đường cong khớp nhau cho đến bước 60 và tách ra sau đó.
:::

::: check chk:cgm-normal
1. Vì sao CGNR cực tiểu hóa chuẩn phần dư chứ không chỉ $\lVert A (x - x_{\mathrm{LS}}) \rVert$?
2. @prop:cgm-steps cho bao nhiêu bước với CGNR khi $\kappa(A) = 10$ và $\varepsilon = 10^{-6}$?
3. Vì sao $B_k^{\mathsf T} B_k$ là ma trận ba đường chéo?
:::
