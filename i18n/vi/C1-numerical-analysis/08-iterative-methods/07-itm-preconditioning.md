---
title: Tiền điều kiện
source: content/C1-numerical-analysis/08-iterative-methods/07-itm-preconditioning.md
source_hash: "94ea929d"
translator: agent
reviewed_by: ""
---

Phương pháp gradient liên hợp cần khoảng $\sqrt{\kappa}$ bước, và bài toán mẫu có $\kappa \approx 0.4/h^{2}$. Nếu $M \approx A$ và áp dụng $M^{-1}$ với chi phí thấp, thì $M^{-1} A x = M^{-1} b$ có cùng nghiệm và có ma trận gần với ma trận đơn vị. Lựa chọn $M = A$ cần một bước, nhưng bước đó là một lần giải với $A$; lựa chọn $M = I$ không thay đổi gì. Các bộ tiền điều kiện tốt nằm ở giữa, và trong các tính toán lớn, chúng quan trọng hơn việc chọn phương pháp Krylov.

## Phương pháp gradient liên hợp có tiền điều kiện

::: definition def:itm-preconditioner (Bộ tiền điều kiện)
Cho $A$ đối xứng xác định dương. Một **bộ tiền điều kiện** cho $A$ là một ma trận đối xứng xác định dương $M$ sao cho các hệ $Mz = r$ giải được với chi phí thấp và các trị riêng của $M^{-1} A$ tụ thành cụm, hoặc có tỉ số nhỏ $\kappa(M^{-1} A) = \lambda_{\max}(M^{-1} A) / \lambda_{\min}(M^{-1} A)$.
:::

::: lean def:itm-preconditioner
:::

Ví dụ: với một ma trận có các phần tử đường chéo trải qua nhiều bậc độ lớn, đường chéo $M = D$ là một bộ tiền điều kiện tốt. Đó là [bộ tiền điều kiện Jacobi]{.idx}. Phản ví dụ: tam giác dưới $M = D - L$ của Gauss-Seidel nghịch đảo được với chi phí thấp và gần với $A$, nhưng nó không đối xứng, nên nó không phải là một bộ tiền điều kiện theo nghĩa của định nghĩa. Phiên bản đối xứng, một vòng quét xuôi tiếp theo bởi một vòng quét ngược (SSOR), cho một $M$ đối xứng xác định dương với $0 < \omega < 2$.

Ma trận $M^{-1} A$ không đối xứng, nên ta không thể áp dụng trực tiếp phương pháp gradient liên hợp cho nó. Phân tích $M = C C^{\mathsf T}$, chẳng hạn bằng phân tích Cholesky, và dùng ma trận đối xứng $\hat{A} = C^{-1} A C^{-\mathsf T}$ thay vào đó. Nó đồng dạng với $M^{-1} A = C^{-\mathsf T} \bigl( C^{-1} A C^{-\mathsf T} \bigr) C^{\mathsf T}$, nên nó có cùng các trị riêng. Hệ $\hat{A} y = C^{-1} b$ có nghiệm $y = C^{\mathsf T} x^{*}$. Điều hữu ích là không bao giờ cần đến $C$.

::: proposition prop:itm-pcg (Phương pháp gradient liên hợp có tiền điều kiện) {lean="none: chứng minh dài: quy nạp trên các bước để so sánh hai lần chạy của phương pháp"}
Cho $A$ và $M$ đối xứng xác định dương. Bắt đầu từ $x_0 = 0$, $r_0 = b$, $z_0 = M^{-1} r_0$, $p_0 = z_0$, và tính với $k = 0, 1, \dots$
$$ \begin{gathered} \alpha_k = \frac{r_k^{\mathsf T} z_k}{p_k^{\mathsf T} A p_k} , \quad x_{k + 1} = x_k + \alpha_k p_k , \quad r_{k + 1} = r_k - \alpha_k A p_k , \\[4pt] z_{k + 1} = M^{-1} r_{k + 1} , \quad \beta_k = \frac{r_{k + 1}^{\mathsf T} z_{k + 1}}{r_k^{\mathsf T} z_k} , \quad p_{k + 1} = z_{k + 1} + \beta_k p_k . \end{gathered} $$ {#eq:itm-pcg}
Với mọi phân tích $M = C C^{\mathsf T}$, các vectơ $C^{\mathsf T} x_k$ là các bước lặp của phương pháp gradient liên hợp cho $\hat{A} y = C^{-1} b$. Vậy, với $\hat{\kappa} = \kappa(M^{-1} A)$,
$$ \lVert x^{*} - x_k \rVert_A \le 2 \left( \frac{\sqrt{\hat{\kappa}} - 1}{\sqrt{\hat{\kappa}} + 1} \right)^{k} \lVert x^{*} \rVert_A . $$
:::

::: proof
Đặt $\hat{x}_k = C^{\mathsf T} x_k$, $\hat{r}_k = C^{-1} r_k$ và $\hat{p}_k = C^{\mathsf T} p_k$. Khi đó $z_k = M^{-1} r_k = C^{-\mathsf T} \hat{r}_k$, nên
$$ \hat{r}_k^{\mathsf T} \hat{r}_k = r_k^{\mathsf T} C^{-\mathsf T} C^{-1} r_k = r_k^{\mathsf T} z_k , \qquad \hat{p}_k^{\mathsf T} \hat{A} \hat{p}_k = p_k^{\mathsf T} C C^{-1} A C^{-\mathsf T} C^{\mathsf T} p_k = p_k^{\mathsf T} A p_k . $$
Vậy $\alpha_k$ và $\beta_k$ là các số của @eq:nla-cg với $\hat{A}$. Nhân các phép cập nhật của @eq:itm-pcg với $C^{\mathsf T}$ hoặc $C^{-1}$: $\hat{x}_{k + 1} = \hat{x}_k + \alpha_k \hat{p}_k$, $\hat{r}_{k + 1} = \hat{r}_k - \alpha_k \hat{A} \hat{p}_k$, và $\hat{p}_{k + 1} = C^{\mathsf T} z_{k + 1} + \beta_k \hat{p}_k = \hat{r}_{k + 1} + \beta_k \hat{p}_k$. Lúc bắt đầu, $\hat{x}_0 = 0$ và $\hat{p}_0 = C^{\mathsf T} C^{-\mathsf T} C^{-1} b = \hat{r}_0 = C^{-1} b$. Vậy các vectơ có dấu mũ tuân theo @eq:nla-cg cho $\hat{A} y = C^{-1} b$. Sai số là $y - \hat{x}_k = C^{\mathsf T}(x^{*} - x_k)$, và $\lVert C^{\mathsf T} v \rVert_{\hat{A}}^{2} = v^{\mathsf T} C \, C^{-1} A C^{-\mathsf T} C^{\mathsf T} v = \lVert v \rVert_A^{2}$. Bây giờ áp dụng @thm:itm-cg-chebyshev cho $\hat{A}$, có số điều kiện là $\hat{\kappa}$.
:::

Mã Go khác mã gradient liên hợp ở hai dòng: lần giải với $M$, và $r^{\mathsf T} z$ thay cho $r^{\mathsf T} r$. Bộ tiền điều kiện được truyền vào như một toán tử biến $r$ thành $z = M^{-1} r$:

```go file=examples/C1/iterative/iterative.go region=pcg
for k := 1; k <= maxSteps && res[k-1] > tol; k++ {
    A(p, ap)
    alpha := rz / dot(p, ap)
    for i := range x {
        x[i] += alpha * p[i]
        r[i] -= alpha * ap[i]
    }
    Minv(r, z) // the preconditioned residual z = M^{-1} r
    rzNew := dot(r, z)
    beta := rzNew / rz
    for i := range p {
        p[i] = z[i] + beta*p[i]
    }
    rz = rzNew
    res = append(res, norm(r)/nb)
}
```

Chi phí một bước là chi phí một bước gradient liên hợp cộng với một lần giải với $M$. Mọi điều khác trong chương vẫn áp dụng được: @cor:itm-cg-distinct và lập luận về cụm bây giờ nói về các trị riêng của $M^{-1} A$.

::: pitfall pit:itm-jacobi-constant
Bộ tiền điều kiện Jacobi không có tác dụng gì với bài toán mẫu. Đường chéo của nó là $(4/h^{2}) I$, một bội của ma trận đơn vị, và phương pháp gradient liên hợp cho cùng các bước lặp với $A$ và với $cA$. Mã Go xác nhận rằng cả hai cần 28 bước với $m = 16$. Phép co giãn đường chéo chỉ giúp được khi đường chéo thay đổi, chẳng hạn khi các hệ số của phương trình vi phân nhảy giữa các vật liệu.
:::

## Phân tích Cholesky không đầy đủ

Phân tích Cholesky cho đúng $A = L L^{\mathsf T}$, nhưng nhân tử lấp đầy băng (Chương 7). [Phân tích Cholesky không đầy đủ]{.idx} chỉ giữ các phần tử của $L$ trong một mẫu cố định và bỏ phần còn lại. Lựa chọn đơn giản nhất, gọi là IC(0), dùng mẫu của chính tam giác dưới của $A$: $L$ chỉ có phần tử khác không ở những chỗ $A$ có, và $L L^{\mathsf T}$ trùng với $A$ trên mẫu đó. Khi đó $M = L L^{\mathsf T}$ không tốn bộ nhớ hơn $A$, và một lần giải với $M$ là một phép thế xuôi và một phép thế ngược, mỗi phép khoảng $5n$ flop.

Với bài toán mẫu, sau khi nhân với $h^{2}$, nhân tử có đường chéo $d_k$ và các phần tử $-1/d_{k - 1}$ và $-1/d_{k - m}$ cho các điểm lân cận bên trái và bên dưới. Phần tử $(k, k)$ của $L L^{\mathsf T}$ phải bằng 4, điều này cho hệ thức truy hồi
$$ d_k^{2} = 4 - \frac{1}{d_{k - 1}^{2}} - \frac{1}{d_{k - m}^{2}} , $$
trong đó một số hạng bị bỏ đi khi điểm lân cận nằm trên biên. Các giá trị bắt đầu tại $d = 2$ và giảm dần về $\sqrt{2 + \sqrt{2}} \approx 1.848$, nghiệm dương của $d^{2} = 4 - 2/d^{2}$, nên mọi phần tử trụ đều dương. Meijerink và van der Vorst đã chứng minh vào năm 1977 rằng IC(0) tồn tại, với $d_k^{2}$ dương, cho mọi M-ma trận, một lớp chứa các toán tử Laplace rời rạc [@meijerink1977]. Với các ma trận đối xứng xác định dương tổng quát, một phần tử trụ có thể trở thành âm và phương pháp có thể đổ vỡ.

@fig:itm-preconditioning cho thấy số bước của phương pháp gradient liên hợp có và không có IC(0) trên bài toán mẫu. Các số bước là 17, 29, 52 và 100 so với 28, 59, 119 và 239 với $m = 16, 32, 64, 128$. Cả hai tăng như $h^{-1}$: IC(0) không thay đổi bậc của $\kappa(M^{-1} A)$, vẫn khoảng $h^{-2}$, nhưng nó giảm hằng số.

::: figure fig:itm-preconditioning {fig=c1-itm-preconditioning width=0.75}
Số bước gradient liên hợp để giảm phần dư $10^{8}$ lần trên bài toán mẫu theo $h$, trên các thang lôgarit, không có bộ tiền điều kiện (màu đen) và với IC(0) (màu nhấn). Cả hai đường có hệ số góc khoảng $-1$. Bộ tiền điều kiện giảm số bước từ 1.6 đến 2.4 lần.
:::

Một bước IC(0) tốn khoảng $26n$ flop so với $16n$, nên khối lượng tính toán giảm khoảng $1.5$ lần với $m = 128$. Các bộ tiền điều kiện tốt hơn giữ nhiều phần lấp đầy hơn hoặc thay đổi đường chéo, như phân tích Cholesky không đầy đủ có hiệu chỉnh, điều này làm cho $\hat{\kappa}$ có bậc $h^{-1}$ [@saad2003]. Các bộ tiền điều kiện [đa lưới]{.idx} làm cho nó không phụ thuộc vào $h$.

@fig:itm-work tổng hợp cả chương. Nó cho thấy khối lượng tính toán $W$, tính bằng flop, để giảm phần dư $10^{8}$ lần trên bài toán mẫu theo $n = m^{2}$. Jacobi, Gauss-Seidel và phân tích Cholesky băng tăng như $n^{2}$. SOR tối ưu, phương pháp gradient liên hợp và IC(0) tăng như $n^{3/2}$. Với $n = 16{,}384$, các phương pháp lặp nhanh rẻ hơn phân tích Cholesky khoảng bốn lần, và khoảng cách tăng theo $n$.

::: figure fig:itm-work {fig=c1-itm-work width=0.85}
Khối lượng tính toán $W$ tính bằng flop để giảm phần dư của bài toán mẫu $10^{8}$ lần, theo $n = m^{2}$ với $m = 16, 32, 64, 128$, trên các thang lôgarit. Số bước của SOR, phương pháp gradient liên hợp và IC(0) được đo; số bước của Jacobi và Gauss-Seidel được dự đoán từ bán kính phổ. Một bước tốn $6n$ (Jacobi, Gauss-Seidel), $8n$ (SOR), $16n$ (gradient liên hợp) hoặc $26n$ flop (IC(0)). Phân tích Cholesky băng tốn khoảng $n m^{2} + 4nm$ flop.
:::

## Các hệ không đối xứng

Phương pháp gradient liên hợp cần một ma trận đối xứng xác định dương, và chứng minh của @prop:itm-pcg cũng vậy. Các số hạng đối lưu trong một phương trình vi phân làm cho ma trận không đối xứng. Với các hệ như vậy, phương pháp được dùng nhiều nhất là GMRES.

::: definition def:itm-gmres (GMRES)
Cho $A$ khả nghịch. Phương pháp phần dư cực tiểu tổng quát, **GMRES**, lấy $x_k$ là vectơ của không gian con Krylov $\mathcal{K}_k(A, b)$ có phần dư $\lVert b - A x_k \rVert_2$ nhỏ nhất.
:::

::: lean def:itm-gmres
:::

GMRES dựng một cơ sở trực chuẩn của $\mathcal{K}_k(A, b)$ bằng quá trình Arnoldi của Tập A2 (@prop:nla-arnoldi), rồi giải một bài toán bình phương tối thiểu nhỏ [@saad1986]. Giống phương pháp gradient liên hợp, nó kết thúc sau nhiều nhất $n$ bước trong số học chính xác, và phần dư của nó là $\min \lVert p(A) b \rVert_2$ trên $p \in \mathcal{P}_k$. Khác với phương pháp gradient liên hợp, nó không có hệ thức truy hồi ngắn: bước $k$ cần cả $k$ vectơ cơ sở, nên khối lượng tính toán và bộ nhớ tăng theo $k$. Trong thực tế, người ta khởi động lại nó sau một số bước cố định, và phương pháp khởi động lại có thể bị chững lại.

Ví dụ: với một ma trận chuẩn tắc $A$, phần dư GMRES thỏa mãn $\lVert r_k \rVert_2 \le \min_{p \in \mathcal{P}_k} \max_i \lvert p(\lambda_i) \rvert \, \lVert b \rVert_2$. Phản ví dụ: với một ma trận xa ma trận chuẩn tắc, cận này nói chung không đúng, và các trị riêng không quyết định tốc độ của GMRES [@greenbaum1997].

::: check chk:itm-preconditioning
1. Vì sao $M = A$ làm cho phương pháp gradient liên hợp có tiền điều kiện kết thúc sau một bước, và vì sao nó vô dụng?
2. $\hat{\kappa}$ bằng bao nhiêu với bộ tiền điều kiện Jacobi áp dụng cho $\operatorname{diag}(1, 10, 100, 1000)$?
3. GMRES cần bao nhiêu bộ nhớ sau 50 bước với $n = 10^{6}$?
:::
