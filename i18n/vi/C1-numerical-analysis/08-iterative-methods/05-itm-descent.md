---
title: Cực tiểu hóa và phương pháp đường dốc nhất
source: content/C1-numerical-analysis/08-iterative-methods/05-itm-descent.md
source_hash: "ba676d93"
translator: agent
reviewed_by: ""
---

Một quả bóng trên một mặt cong lăn xuống dốc và dừng lại ở điểm thấp nhất. Với một ma trận đối xứng xác định dương, có một mặt mà điểm thấp nhất của nó là nghiệm của $Ax = b$. Ta có thể giải hệ bằng cách đi xuống dốc, chỉ với các phép nhân với $A$. Cách nhìn này dẫn đến phương pháp gradient liên hợp; dạng đơn giản nhất của nó là phương pháp đường dốc nhất.

## Hàm bậc hai

Cho $A$ đối xứng xác định dương, $x^{*} = A^{-1} b$, và
$$ f(x) = \frac{1}{2} x^{\mathsf T} A x - b^{\mathsf T} x . $$ {#eq:itm-quadratic}
[Chuẩn A]{.idx}, hay chuẩn năng lượng, là $\lVert v \rVert_A = (v^{\mathsf T} A v)^{1/2}$. Nó là một chuẩn vì $A$ xác định dương.

::: proposition prop:itm-quadratic (Hàm bậc hai của một hệ xác định dương)
Với mọi $y$,
$$ f(y) - f(x^{*}) = \frac{1}{2} \lVert y - x^{*} \rVert_A^{2} , \qquad \nabla f(y) = A y - b = -r(y) , $$
trong đó $r(y) = b - Ay$ là phần dư. Vậy $x^{*}$ là điểm cực tiểu duy nhất của $f$, và làm cho $f$ nhỏ hơn tức là làm cho chuẩn A của sai số nhỏ hơn.
:::

::: proof
Đặt $y = x^{*} + e$ và dùng $A x^{*} = b$ và $A^{\mathsf T} = A$:
$$ f(x^{*} + e) = \tfrac{1}{2} x^{*\mathsf T} A x^{*} + e^{\mathsf T} A x^{*} + \tfrac{1}{2} e^{\mathsf T} A e - b^{\mathsf T} x^{*} - b^{\mathsf T} e = f(x^{*}) + \tfrac{1}{2} e^{\mathsf T} A e . $$
Gradient của $\frac{1}{2} x^{\mathsf T} A x$ là $Ax$ với $A$ đối xứng, và gradient của $b^{\mathsf T} x$ là $b$.
:::

Các tập mức của $f$ là các ellipsoid quanh $x^{*}$, với các trục dọc theo các vectơ riêng của $A$. Trục ứng với giá trị riêng $\lambda$ có độ dài tỉ lệ với $\lambda^{-1/2}$. Vậy tỉ số giữa trục dài nhất và trục ngắn nhất là $\sqrt{\kappa}$, trong đó $\kappa = \lambda_n/\lambda_1$ là số điều kiện.

Giả sử ta ở tại $x$ với phần dư $r$ và đi theo một hướng $p$. Hàm $\alpha \mapsto f(x + \alpha p)$ là một parabol, $f(x) - \alpha p^{\mathsf T} r + \frac{1}{2} \alpha^{2} p^{\mathsf T} A p$. Điểm cực tiểu của nó, [phép tìm kiếm theo đường chính xác]{.idx}, nằm tại
$$ \alpha = \frac{p^{\mathsf T} r}{p^{\mathsf T} A p} , $$ {#eq:itm-line-search}
và phần dư mới $r - \alpha A p$ trực giao với $p$. Hướng này làm giảm $f$ đúng khi $p^{\mathsf T} r \ne 0$.

## Phương pháp đường dốc nhất

Hàm giảm nhanh nhất theo hướng ngược gradient, tức là theo phần dư. Đây là [[gradient-descent|phương pháp đường dốc nhất]] của giải tích nhiều biến, với một bước mà ta tính được chính xác.

::: definition def:itm-steepest-descent (Phương pháp đường dốc nhất cho một hệ tuyến tính)
Cho $A$ đối xứng xác định dương. Phương pháp [đường dốc nhất]{.idx} cho $Ax = b$ bắt đầu từ $x_0$ và tính, với $k = 0, 1, 2, \dots$,
$$ r_k = b - A x_k , \qquad \alpha_k = \frac{r_k^{\mathsf T} r_k}{r_k^{\mathsf T} A r_k} , \qquad x_{k + 1} = x_k + \alpha_k r_k . $$ {#eq:itm-steepest}
:::

Một phép nhân với $A$ mỗi bước là đủ, vì $r_{k + 1} = r_k - \alpha_k A r_k$ dùng lại tích đó:

```go file=examples/C1/iterative/iterative.go region=steepest
for k := 1; k <= maxSteps && res[k-1] > tol; k++ {
    A(r, ar)
    alpha := dot(r, r) / dot(r, ar) // the minimum of the quadratic along r
    for i := range x {
        x[i] += alpha * r[i]
        r[i] -= alpha * ar[i] // the new residual b - Ax
    }
    res = append(res, norm(r)/nb)
}
```

Ví dụ: với $A = \operatorname{diag}(1, 2)$, $b = (1, 2)$ và $x_0 = 0$, phần dư là $r_0 = (1, 2)$, nên $r_0^{\mathsf T} r_0 = 5$, $r_0^{\mathsf T} A r_0 = 9$, và $x_1 = \frac{5}{9}(1, 2)$. Đáp án là $(1, 1)$, nên sai số đã giảm từ $(1, 1)$ xuống $(\frac{4}{9}, -\frac{1}{9})$.

Phản ví dụ: phép lặp $x_{k + 1} = x_k + \tau r_k$ với $\tau$ cố định cũng đi theo phần dư, nhưng nó không phải là phương pháp đường dốc nhất. Nó là phép lặp Richardson, và nó phân kỳ khi $\tau > 2/\lambda_n$, trong khi phương pháp đường dốc nhất không bao giờ làm $f$ lớn hơn.

## Tốc độ

::: theorem thm:itm-descent-rate (Tốc độ của phương pháp đường dốc nhất)
Cho $A$ đối xứng xác định dương với số điều kiện $\kappa$, và $e_k = x^{*} - x_k$. Phương pháp đường dốc nhất thỏa mãn
$$ \lVert e_{k + 1} \rVert_A \le \frac{\kappa - 1}{\kappa + 1} \lVert e_k \rVert_A . $$
:::

::: proof
Ta có $r_k = A e_k$ và $e_{k + 1} = e_k - \alpha_k r_k$. Khai triển, với $r = r_k$:
$$ \lVert e_{k + 1} \rVert_A^{2} = e_k^{\mathsf T} A e_k - 2\alpha_k r^{\mathsf T} A e_k + \alpha_k^{2} r^{\mathsf T} A r = \lVert e_k \rVert_A^{2} - \frac{(r^{\mathsf T} r)^{2}}{r^{\mathsf T} A r} . $$
Vì $\lVert e_k \rVert_A^{2} = e_k^{\mathsf T} A e_k = r^{\mathsf T} A^{-1} r$, đẳng thức này là
$$ \lVert e_{k + 1} \rVert_A^{2} = \lVert e_k \rVert_A^{2} \left( 1 - \frac{(r^{\mathsf T} r)^{2}}{(r^{\mathsf T} A r)(r^{\mathsf T} A^{-1} r)} \right) . $$
Phân số không đổi khi $r$ được nhân với một số, nên cho $\lVert r \rVert_2 = 1$. Ta cần [bất đẳng thức Kantorovich]{.idx} [@kantorovich1948]
$$ (r^{\mathsf T} A r)(r^{\mathsf T} A^{-1} r) \le \frac{(\lambda_1 + \lambda_n)^{2}}{4 \lambda_1 \lambda_n} \qquad \text{với } \lVert r \rVert_2 = 1 . $$
Với mọi giá trị riêng $\lambda$ của $A$, $(\lambda - \lambda_1)(\lambda - \lambda_n) \le 0$, và chia cho $\lambda$ được $\lambda + \lambda_1 \lambda_n / \lambda \le \lambda_1 + \lambda_n$. Viết $r = \sum_i c_i q_i$ theo các vectơ riêng trực chuẩn, với $\sum_i c_i^{2} = 1$. Khi đó
$$ r^{\mathsf T} A r + \lambda_1 \lambda_n \, r^{\mathsf T} A^{-1} r = \sum_i c_i^{2} \Bigl( \lambda_i + \frac{\lambda_1 \lambda_n}{\lambda_i} \Bigr) \le \lambda_1 + \lambda_n . $$
Theo bất đẳng thức giữa trung bình cộng và trung bình nhân, vế trái ít nhất bằng $2 \bigl( \lambda_1 \lambda_n (r^{\mathsf T} A r)(r^{\mathsf T} A^{-1} r) \bigr)^{1/2}$. Bình phương rồi chia để được bất đẳng thức Kantorovich. Khi đó
$$ 1 - \frac{4 \lambda_1 \lambda_n}{(\lambda_1 + \lambda_n)^{2}} = \frac{(\lambda_n - \lambda_1)^{2}}{(\lambda_n + \lambda_1)^{2}} = \Bigl( \frac{\kappa - 1}{\kappa + 1} \Bigr)^{2} . $$
:::

Tốc độ này bằng tốc độ của phép lặp Richardson với bước cố định tốt nhất (@ex:itm-richardson). Phương pháp đường dốc nhất không cần $\lambda_1$ và $\lambda_n$, nhưng nó không nhanh hơn: khoảng cách $1 - \rho$ vẫn khoảng $2/\kappa$. Trên bài toán mẫu với $m = 16$, mã Go cần 1,044 bước đường dốc nhất, gần bằng số bước của Jacobi.

Vì sao chậm như vậy? Phép tìm kiếm theo đường chính xác làm cho phần dư mới trực giao với phần dư cũ, nên đường đi rẽ một góc vuông ở mỗi bước. Trong một thung lũng dài và hẹp, nó băng qua thung lũng hết lần này đến lần khác và tiến rất ít dọc theo thung lũng. @fig:itm-zigzag cho thấy điều này với $\kappa = 8$, từ một điểm xuất phát mà tại đó chặn của @thm:itm-descent-rate xảy ra dấu bằng ở mọi bước.

::: figure fig:itm-zigzag {fig=c1-itm-zigzag width=0.8}
Các tập mức của $f$ với một ma trận $2 \times 2$ có các giá trị riêng 1 và 8, được quay $30^\circ$. Phương pháp đường dốc nhất (màu đen) bắt đầu ở góc dưới bên trái và rẽ một góc vuông ở mỗi bước; chuẩn A của sai số giảm đúng $7/9$ lần mỗi bước. Phương pháp gradient liên hợp (màu nhấn) bắt đầu tại cùng điểm đó và đến tâm $x^{*}$ sau hai bước.
:::

::: pitfall pit:itm-descent-residual
Phương pháp đường dốc nhất làm cho $f$, và do đó chuẩn A của sai số, nhỏ hơn ở mỗi bước. Nó không nhất thiết làm cho phần dư nhỏ hơn. Với $A = \operatorname{diag}(1, 100)$ và $e_0 = (1, 0.001)$, bước đầu tiên nhân $\lVert e \rVert_A$ với 0.70 nhưng nhân $\lVert r \rVert_2$ với khoảng 4.9 (@exr:itm-cg-monotone).
:::

Cách chữa đường đi zíc zắc không phải là chọn một độ dài bước tốt hơn mà là chọn một hướng tốt hơn. Sau bước đầu tiên, hướng tiếp theo không được làm mất những gì đã đạt được theo các hướng trước. Đây là ý tưởng của các hướng liên hợp.

::: check chk:itm-descent
1. Tìm $f$, $x^{*}$ và $f(x^{*})$ với $A = \operatorname{diag}(2, 4)$ và $b = (2, 4)$.
2. Chứng minh rằng $r_{k + 1}^{\mathsf T} r_k = 0$ trong phương pháp đường dốc nhất.
3. Một ma trận có $\kappa = 10^{4}$. Khoảng bao nhiêu bước đường dốc nhất thì giảm sai số theo chuẩn A $10^{6}$ lần?
:::
