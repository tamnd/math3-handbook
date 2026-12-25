---
title: Các phương pháp Krylov
source: content/A2-advanced-linear-algebra/14-numerical-linear-algebra/04-nla-krylov.md
source_hash: "48023cb7"
translator: agent
reviewed_by: ""
---

Các ma trận của khoa học và kỹ thuật thường lớn và thưa: $n$ cỡ $10^6$, và mỗi hàng có vài phần tử khác không. Khi đó $Av$ tốn vài lần $n$ phép toán, trong khi một phép phân tích đặc sẽ tốn $n^3$ và lấp đầy ma trận. Các phương pháp Krylov chỉ dùng $A$ qua các tích $Av$, và chúng tìm đáp số trong bao tuyến tính của các vectơ mà những tích này tạo ra.

::: definition def:nla-krylov-subspace (Không gian con Krylov)
Cho $A$ là một ma trận cỡ $n \times n$ và $b \neq 0$. **Không gian con Krylov** cấp $k$ là
$$ \mathcal{K}_k(A, b) = \operatorname{span} \{ b, Ab, A^2 b, \dots, A^{k - 1} b \} . $$
:::

::: lean def:nla-krylov-subspace
:::

Các vectơ $A^j b$ quay dần về phía vectơ riêng trội, như trong phương pháp lũy thừa, nên chúng là một cơ sở kém. Thay vào đó, phương pháp Arnoldi [@arnoldi1951] dựng một cơ sở trực chuẩn bằng Gram-Schmidt: $q_1 = b / \lVert b \rVert_2$, và với $j = 1, 2, \dots$ nó đặt $w = A q_j$, $h_{ij} = q_i^{\mathsf T} w$ với $i \le j$, $w \leftarrow w - \sum_{i \le j} h_{ij} q_i$, $h_{j + 1, j} = \lVert w \rVert_2$ và $q_{j + 1} = w / h_{j + 1, j}$.

::: proposition prop:nla-arnoldi (Hệ thức Arnoldi) {lean="none: thư viện này chỉ có khẳng định cuối về các giá trị riêng, chưa có chính hệ thức Arnoldi"}
Nếu phương pháp Arnoldi chạy $k$ bước với $h_{j + 1, j} \neq 0$ khi $j < k$, thì $q_1, \dots, q_k$ là một cơ sở trực chuẩn của $\mathcal{K}_k(A, b)$. Với $Q_k = [q_1 \cdots q_k]$ và ma trận Hessenberg trên $H_k = (h_{ij})$ cỡ $k \times k$,
$$ A Q_k = Q_k H_k + h_{k + 1, k} \, q_{k + 1} e_k^{\mathsf T} , \qquad H_k = Q_k^{\mathsf T} A Q_k . $$ {#eq:nla-arnoldi}
Nếu $h_{k + 1, k} = 0$ thì $\mathcal{K}_k(A, b)$ bất biến dưới $A$, và mọi trị riêng của $H_k$ là một trị riêng của $A$.
:::

::: proof
Các vectơ trực chuẩn theo cách dựng của Gram-Schmidt. Nếu $q_j \in \mathcal{K}_j$ thì $A q_j \in \mathcal{K}_{j + 1}$, nên bằng quy nạp $q_{j + 1} \in \mathcal{K}_{j + 1}$, và $k$ vectơ trực chuẩn trong $\mathcal{K}_k$ sinh ra nó. Cột $j$ của @eq:nla-arnoldi là dòng $h_{j + 1, j} q_{j + 1} = A q_j - \sum_{i \le j} h_{ij} q_i$ của phương pháp. Nhân bên trái @eq:nla-arnoldi với $Q_k^{\mathsf T}$ và dùng $Q_k^{\mathsf T} q_{k + 1} = 0$ để được $H_k = Q_k^{\mathsf T} A Q_k$. Nếu $h_{k + 1, k} = 0$ thì $A Q_k = Q_k H_k$, nên $\mathcal{K}_k$ bất biến, và $H_k y = \theta y$ cho $A (Q_k y) = \theta Q_k y$.
:::

Các trị riêng của $H_k$ là các giá trị Ritz. Chúng xấp xỉ các trị riêng của $A$, trước hết là những trị riêng ở hai đầu của phổ.

## Phương pháp Lanczos

Nếu $A$ đối xứng thì $H_k = Q_k^{\mathsf T} A Q_k$ vừa đối xứng vừa Hessenberg, nên nó là ma trận ba đường chéo. Viết $\alpha_j = h_{jj}$ và $\beta_j = h_{j + 1, j}$. Khi đó tổng trong phương pháp Arnoldi chỉ có hai số hạng, và
$$ \beta_j q_{j + 1} = A q_j - \alpha_j q_j - \beta_{j - 1} q_{j - 1} . $$ {#eq:nla-lanczos}
Hệ thức truy hồi ba số hạng này là phương pháp của C. Lanczos [@lanczos1950] (@exr:nla-lanczos-from-arnoldi). Mỗi bước cần một tích $Aq_j$ và hai vectơ trước đó. Trong số học dấu phẩy động, các $q_j$ mất dần tính trực giao khi các giá trị Ritz hội tụ, và các bản sao của những giá trị đã hội tụ xuất hiện. Đoạn mã dưới đây trực giao hóa lại mỗi vectơ mới với mọi vectơ trước đó khi `reorth` được bật, việc này tốn hơn nhưng giữ cho cơ sở trực chuẩn.

```go file=examples/A2/lanczos/lanczos.go region=lanczos
for j := 0; j < k; j++ {
    w := make([]float64, n)
    for i := range a {
        w[i] = dot(a[i], q)
    }
    size := math.Sqrt(dot(w, w))
    al := dot(w, q)
    for i := range w {
        w[i] -= al*q[i] + b*prev[i]
    }
    if reorth {
        for _, u := range basis {
            d := dot(w, u)
            for i := range w {
                w[i] -= d * u[i]
            }
        }
    }
    alpha = append(alpha, al)
    b = math.Sqrt(dot(w, w))
    if j == k-1 || b <= 1e-12*size { // beta is 0 up to rounding
        break
    }
    beta = append(beta, b)
    prev = q
    q = make([]float64, n)
    for i := range q {
        q[i] = w[i] / b
    }
    basis = append(basis, q)
}
```

Ma trận ba đường chéo $T_k$ là một khối góc trên bên trái của $T_{k + 1}$, nên theo @cor:man-interlacing các trị riêng của chúng xen kẽ. Giá trị Ritz lớn nhất tăng theo $k$ về phía $\lambda_{\max}$ và giá trị nhỏ nhất giảm về phía $\lambda_{\min}$ (@exr:nla-ritz-bounds). @fig:nla-ritz-values cho thấy các giá trị ở hai đầu ổn định trước.

::: figure fig:nla-ritz-values {fig=a2-nla-ritz-values width=0.95}
Các giá trị Ritz của $k$ bước Lanczos, với $k = 1, \dots, 20$, cho một ma trận đường chéo cấp 102 có 100 trị riêng trải đều trên $[0, 2]$ và hai trị riêng nữa tại $2.5$ và $3$ (các vạch ở bên phải). Các giá trị tại $3$ và $2.5$ khớp với các trị riêng tới mười chữ số khi $k = 20$, trong khi các giá trị bên trong $[0, 2]$ vẫn còn dịch chuyển.
:::

## Gradient liên hợp

Cho $A$ là ma trận đối xứng xác định dương và $x = A^{-1} b$. Chuẩn A $\lVert v \rVert_A = (v^{\mathsf T} A v)^{1/2}$ là một chuẩn, vì $A$ xác định dương. **Phương pháp gradient liên hợp** của M. Hestenes và E. Stiefel [@hestenes1952] xuất phát từ $x_0 = 0$, $r_0 = p_0 = b$, và với $k = 0, 1, \dots$, khi $r_k \neq 0$, tính
$$ \alpha_k = \frac{r_k^{\mathsf T} r_k}{p_k^{\mathsf T} A p_k} , \quad x_{k + 1} = x_k + \alpha_k p_k , \quad r_{k + 1} = r_k - \alpha_k A p_k , \quad \beta_k = \frac{r_{k + 1}^{\mathsf T} r_{k + 1}}{r_k^{\mathsf T} r_k} , \quad p_{k + 1} = r_{k + 1} + \beta_k p_k . $$ {#eq:nla-cg}
Trong Go, vòng lặp cần một phép nhân với $A$ và hai tích vô hướng cho mỗi bước:

```go file=examples/A2/cg/cg.go region=cg
for k := 1; k <= maxSteps && math.Sqrt(rr) > stop; k++ {
    for i := range a {
        ap[i] = dot(a[i], p)
    }
    alpha := rr / dot(p, ap) // the step that minimizes the A-norm of the error along p
    for i := range x {
        x[i] += alpha * p[i]
        r[i] -= alpha * ap[i]
    }
    rrNew := dot(r, r)
    beta := rrNew / rr // makes the next direction A-orthogonal to p
    for i := range p {
        p[i] = r[i] + beta*p[i]
    }
    rr = rrNew
    res = append(res, math.Sqrt(rr))
    if visit != nil {
        visit(k, x)
    }
}
```

::: theorem thm:nla-cg-optimal (Gradient liên hợp cực tiểu hóa sai số) {lean="none: chứng minh cần tính trực giao của các phần dư của phương pháp gradient liên hợp bằng quy nạp trên các bước, và nó dài"}
Nếu $r_0, \dots, r_{k - 1} \neq 0$ thì $x_k$ là vectơ duy nhất của $\mathcal{K}_k(A, b)$ cực tiểu hóa $\lVert x - y \rVert_A$ trên $y \in \mathcal{K}_k(A, b)$. Các phần dư $r_0, \dots, r_k$ trực giao với nhau, nên $r_k = 0$ với một $k \le n$ nào đó và khi đó $x_k = x$.
:::

::: proof
Ta chứng minh bằng quy nạp theo $k$: (a) $\mathcal{K}_k = \operatorname{span}\{p_0, \dots, p_{k - 1}\} = \operatorname{span}\{r_0, \dots, r_{k - 1}\}$ và $x_k \in \mathcal{K}_k$; (b) $r_k^{\mathsf T} r_j = 0$ với $j < k$; (c) $p_k^{\mathsf T} A p_j = 0$ với $j < k$. Phần (a) suy ra từ @eq:nla-cg, vì $r_k = r_{k - 1} - \alpha_{k - 1} A p_{k - 1}$ và $p_k = r_k + \beta_{k - 1} p_{k - 1}$. Ngoài ra $p_k^{\mathsf T} r_k = r_k^{\mathsf T} r_k > 0$ theo (b), nên $p_k \neq 0$ và $\alpha_k$ tồn tại.

Với (b), $r_k^{\mathsf T} r_j = r_{k - 1}^{\mathsf T} r_j - \alpha_{k - 1} p_{k - 1}^{\mathsf T} A r_j$. Nếu $j < k - 1$ thì cả hai số hạng đều bằng 0: số hạng thứ nhất theo giả thiết quy nạp, số hạng thứ hai theo (c), vì $r_j$ nằm trong bao tuyến tính của $p_j$ và $p_{j - 1}$. Nếu $j = k - 1$ thì $p_{k - 1}^{\mathsf T} A r_{k - 1} = p_{k - 1}^{\mathsf T} A p_{k - 1}$ theo (c), và cách chọn $\alpha_{k - 1}$ làm hiệu bằng 0. Với (c), $p_k^{\mathsf T} A p_j = r_k^{\mathsf T} A p_j + \beta_{k - 1} p_{k - 1}^{\mathsf T} A p_j$. Nếu $j < k - 1$ thì $A p_j = (r_j - r_{j + 1}) / \alpha_j$ trực giao với $r_k$ theo (b), và số hạng thứ hai bằng 0 theo giả thiết quy nạp. Nếu $j = k - 1$ thì số hạng thứ nhất là $-r_k^{\mathsf T} r_k / \alpha_{k - 1}$ và số hạng thứ hai là $+r_k^{\mathsf T} r_k / \alpha_{k - 1}$.

Bây giờ đặt $e_k = x - x_k$. Khi đó $A e_k = b - A x_k = r_k$, vectơ này trực giao với $\mathcal{K}_k$ theo (a) và (b). Với $y \in \mathcal{K}_k$, số hạng chéo trong $\lVert x - y \rVert_A^2 = \lVert e_k + (x_k - y) \rVert_A^2$ là $2 (x_k - y)^{\mathsf T} r_k = 0$. Vậy $\lVert x - y \rVert_A^2 = \lVert e_k \rVert_A^2 + \lVert x_k - y \rVert_A^2$, đại lượng này nhỏ nhất khi và chỉ khi $y = x_k$. Có nhiều nhất $n$ vectơ khác không của $\mathbb{R}^n$ trực giao với nhau, nên một $r_k$ nào đó với $k \le n$ bằng 0.
:::

Định lý này biến tốc độ của phương pháp thành một câu hỏi về đa thức. Một vectơ $y \in \mathcal{K}_k$ có dạng $q(A) b$ với một đa thức $q$ bậc nhỏ hơn $k$, và khi đó $x - y = p(A) x$ với $p(t) = 1 - t q(t)$. Khai triển $x$ theo các vectơ riêng trực chuẩn của $A$ để được $\lVert p(A) x \rVert_A \le \max_i \lvert p(\lambda_i) \rvert \, \lVert x \rVert_A$. Các đa thức Chebyshev làm cho giá trị lớn nhất này nhỏ trên $[\lambda_{\min}, \lambda_{\max}]$ (@exr:nla-cg-chebyshev), và với $\kappa = \lambda_{\max} / \lambda_{\min}$ điều này cho
$$ \lVert x - x_k \rVert_A \le \min_{p(0) = 1, \ \deg p \le k} \ \max_i \lvert p(\lambda_i) \rvert \, \lVert x \rVert_A \le 2 \left( \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} \right)^{k} \lVert x \rVert_A . $$ {#eq:nla-cg-bound}

Vậy cứ khoảng $\sqrt{\kappa}$ bước thì được thêm một chữ số, so với khoảng $\kappa$ bước của phương pháp giảm nhanh nhất. Một ma trận chỉ có $m$ trị riêng phân biệt cần nhiều nhất $m$ bước, vì có một $p$ bậc $m$ triệt tiêu tại tất cả các trị riêng đó. @fig:nla-cg-convergence so sánh cận này với sai số thực tế. Trong thực tế người ta giải $M^{-1} A x = M^{-1} b$ với một ma trận tiền điều kiện $M$ làm cho $\kappa$ nhỏ, một chủ đề của C3.

::: figure fig:nla-cg-convergence {fig=a2-nla-cg-convergence width=0.95}
Sai số tương đối theo chuẩn A của phương pháp gradient liên hợp theo bước $k$, với các ma trận đường chéo cấp 300 có các trị riêng trải đều trên $[1, \kappa]$, với $\kappa = 10$ và $\kappa = 1000$. Các đường nét đứt là cận @eq:nla-cg-bound. Với $\kappa = 1000$, sai số giảm nhanh hơn cận ở các bước sau, vì cận chỉ dùng hai đầu của phổ.
:::

::: check chk:nla-krylov
1. Tìm $\mathcal{K}_3(A, e_1)$ với ma trận dịch $A$ cỡ $4 \times 4$ có $A e_j = e_{j + 1}$ và $A e_4 = 0$.
2. Vì sao ma trận Hessenberg của phương pháp Arnoldi là ma trận ba đường chéo khi $A$ đối xứng?
3. Theo @eq:nla-cg-bound, khoảng bao nhiêu bước gradient liên hợp thì được thêm 10 chữ số khi $\kappa = 10^4$?
:::
