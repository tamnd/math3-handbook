---
title: Chuẩn ma trận
source: content/C3-numerical-linear-algebra/01-norms-conditioning/03-cond-matrix-norms.md
source_hash: "dda19191"
translator: agent
reviewed_by: ""
---

A2 đã định nghĩa [[operator-norm|chuẩn toán tử]] của một ma trận vuông (@def:man-operator-norm) và tìm các chuẩn 1, 2 và $\infty$ (@prop:man-norm-formulas). Cùng định nghĩa đó dùng được cho một ma trận $m \times n$ là $A$ với các chuẩn trên $F^n$ và $F^m$:
$$ \lVert A \rVert = \max_{x \ne 0} \frac{\lVert Ax \rVert}{\lVert x \rVert} . $$ {#eq:cond-operator-norm}
Với chuẩn $p$ ở cả hai phía, ta viết $\lVert A \rVert_p$. Các công thức của A2 đúng cho ma trận chữ nhật với cùng các chứng minh: $\lVert A \rVert_1$ là tổng cột lớn nhất của $|A|$, $\lVert A \rVert_\infty$ là tổng hàng lớn nhất, và $\lVert A \rVert_2 = \sigma_1(A)$. Ở đây $|A|$ là ma trận các môđun $|a_{ij}|$. Vì các tổng cột của $A$ là các tổng hàng của $A^*$, nên $\lVert A \rVert_1 = \lVert A^* \rVert_\infty$.

Các ma trận hạng một có một chuẩn toán tử đơn giản.

::: lemma lem:cond-rank-one (Chuẩn của một ma trận hạng một)
Cho $a \in F^m$ và $b \in F^n$, với các chuẩn trên $F^n$ và $F^m$ và chuẩn đối ngẫu $\lVert \cdot \rVert_D$ của chuẩn trên $F^n$. Khi đó $\lVert a b^* \rVert = \lVert a \rVert \, \lVert b \rVert_D$.
:::

::: proof
Với mỗi $x$, $ab^* x = (b^* x) a$, nên $\lVert ab^* x \rVert = |b^* x| \, \lVert a \rVert$. Giá trị lớn nhất của $|b^* x|$ trên $\lVert x \rVert = 1$ là $\lVert b \rVert_D$ theo @def:cond-dual-norm.
:::

::: lean lem:cond-rank-one
:::

Với chuẩn $\infty$, $\lVert ab^* \rVert_\infty = \lVert a \rVert_\infty \lVert b \rVert_1$, cũng là tổng hàng lớn nhất của $|ab^*|$, đúng như phải thế.

## Chuẩn tương thích

Một số chuẩn hữu ích trên ma trận không phải là chuẩn toán tử. Điều ta cần ở một chuẩn trên ma trận là quy tắc cho tích.

::: definition def:cond-consistent-norm (Chuẩn tương thích)
Một họ các chuẩn, mỗi chuẩn trên các ma trận $m \times n$ với mỗi $m$ và $n$, là **tương thích** nếu $\lVert AB \rVert \le \lVert A \rVert \, \lVert B \rVert$ mỗi khi tích $AB$ được xác định.
:::

::: lean def:cond-consistent-norm
:::

Các chuẩn toán tử của các chuẩn $p$ là tương thích, vì $\lVert ABx \rVert_p \le \lVert A \rVert_p \, \lVert B \rVert_p \, \lVert x \rVert_p$. Một vectơ là một ma trận $n \times 1$, nên một chuẩn tương thích cũng thỏa $\lVert Ax \rVert \le \lVert A \rVert \, \lVert x \rVert$, trong đó chuẩn vectơ là cùng họ đó trên các ma trận $n \times 1$. Chuẩn Frobenius $\lVert A \rVert_F = (\sum_{i,j} |a_{ij}|^2)^{1/2}$ là tương thích. Mỗi phần tử của $AB$ là một hàng của $A$ nhân một cột của $B$, nên theo bất đẳng thức Cauchy-Schwarz
$$ \lVert AB \rVert_F^2 = \sum_{i,j} \Big| \sum_k a_{ik} b_{kj} \Big|^2 \le \sum_{i,j} \Big( \sum_k |a_{ik}|^2 \Big) \Big( \sum_k |b_{kj}|^2 \Big) = \lVert A \rVert_F^2 \, \lVert B \rVert_F^2 . $$
Chuẩn Frobenius không phải là một chuẩn toán tử, vì $\lVert I_n \rVert_F = \sqrt n$ trong khi mọi chuẩn toán tử có $\lVert I \rVert = 1$.

Phản ví dụ: môđun lớn nhất $\lVert A \rVert_{\max} = \max_{i,j} |a_{ij}|$ là một chuẩn trên ma trận, nhưng nó không tương thích. Với ma trận $2 \times 2$ toàn số một $J$, $J^2 = 2J$, nên $\lVert J^2 \rVert_{\max} = 2 > 1 = \lVert J \rVert_{\max}^2$.

## So sánh các chuẩn

Mọi chuẩn trên một không gian hữu hạn chiều đều tương đương (@def:equivalent-norms), và với ma trận các hằng số là đơn giản. Theo @thm:norm-sigma, $\lVert A \rVert_2 = \sigma_1$ và $\lVert A \rVert_F^2 = \sigma_1^2 + \dots + \sigma_r^2$ với $r$ là hạng, nên
$$ \lVert A \rVert_2 \le \lVert A \rVert_F \le \sqrt r \, \lVert A \rVert_2 . $$ {#eq:cond-two-frobenius}
Chuẩn 2 cần các giá trị kỳ dị, còn các chuẩn 1 và $\infty$ chỉ tốn một lượt duyệt qua các phần tử. Kết quả tiếp theo chặn chuẩn đắt bằng các chuẩn rẻ.

::: proposition prop:cond-two-norm-bound (Các cận cho chuẩn 2) {lean="none: Mathlib chỉ có chuẩn toán tử vô cùng và chuẩn toán tử 2 của ma trận như những instance riêng rẽ, không có chuẩn 1 và không có phép so sánh giữa chúng"}
Với một ma trận $m \times n$ là $A$,
$$ \lVert A \rVert_2^2 \le \lVert A \rVert_1 \, \lVert A \rVert_\infty , \qquad \frac{1}{\sqrt n} \lVert A \rVert_\infty \le \lVert A \rVert_2 \le \sqrt m \, \lVert A \rVert_\infty . $$ {#eq:cond-two-norm-bound}
:::

::: proof
Ma trận $A^* A$ là Hermite và nửa xác định dương, và trị riêng lớn nhất của nó là $\sigma_1^2 = \lVert A \rVert_2^2$. Bán kính phổ không quá mọi chuẩn toán tử (@prop:man-rho-norm). Vậy
$$ \lVert A \rVert_2^2 = \rho(A^* A) \le \lVert A^* A \rVert_\infty \le \lVert A^* \rVert_\infty \, \lVert A \rVert_\infty = \lVert A \rVert_1 \, \lVert A \rVert_\infty . $$
Với các cận còn lại, ta dùng $\lVert y \rVert_\infty \le \lVert y \rVert_2 \le \sqrt k \, \lVert y \rVert_\infty$ với $y \in F^k$, từ @eq:man-norm-compare. Khi đó
$$ \lVert Ax \rVert_2 \le \sqrt m \, \lVert Ax \rVert_\infty \le \sqrt m \, \lVert A \rVert_\infty \lVert x \rVert_\infty \le \sqrt m \, \lVert A \rVert_\infty \lVert x \rVert_2 , $$
và
$$ \lVert Ax \rVert_\infty \le \lVert Ax \rVert_2 \le \lVert A \rVert_2 \, \lVert x \rVert_2 \le \sqrt n \, \lVert A \rVert_2 \, \lVert x \rVert_\infty . $$
:::

Ví dụ: với $A$ có các hàng $(1, 2)$ và $(3, 4)$, $\lVert A \rVert_1 = 6$ và $\lVert A \rVert_\infty = 7$, nên $\lVert A \rVert_2 \le \sqrt{42} \approx 6.48$. Giá trị đúng là căn bậc hai của trị riêng lớn nhất của $A^{\mathsf T} A$, ma trận có các hàng $(10, 14)$ và $(14, 20)$: $\lVert A \rVert_2 = ((30 + \sqrt{884})/2)^{1/2} \approx 5.4650$.

@fig:cond-ellipse cho thấy hai trong các chuẩn dưới dạng hình vẽ. Chuẩn 2 là bán trục dài nhất của ảnh của đường tròn đơn vị (@prop:ellipse). Chuẩn $\infty$ là nửa cạnh của hình vuông nhỏ nhất quanh $0$ chứa ảnh của hình vuông đơn vị.

::: figure fig:cond-ellipse {fig=c3-cond-ellipse width=0.95}
Ma trận $A$ có các hàng $(1, 0.5)$ và $(0.25, 1)$. (a) $A$ biến đường tròn đơn vị thành một elip, và đường tròn bán kính $\lVert A \rVert_2 = \sigma_1 \approx 1.3828$ chạm elip tại hai đầu của trục dài. (b) $A$ biến hình vuông đơn vị của chuẩn $\infty$ thành một hình bình hành. Đỉnh $A(1, 1) = (1.5, 1.25)$ của nó nằm trên hình vuông có nửa cạnh $\lVert A \rVert_\infty = 1.5$.
:::

Để tính $\lVert A \rVert_2$ mà không cần toàn bộ phân tích giá trị kỳ dị, hãy áp dụng phương pháp lũy thừa cho $A^* A$. Trị riêng lớn nhất của nó là $\sigma_1^2$, với vectơ riêng $v_1$, vectơ kỳ dị phải thứ nhất. Nếu điểm xuất phát không trực giao với $v_1$ và $\sigma_1 > \sigma_2$, sai số giảm với hệ số $(\sigma_2 / \sigma_1)^2$ ở mỗi bước.

::: algorithm alg:cond-norm-two (Chuẩn 2 bằng phương pháp lũy thừa)
1. $v \leftarrow (1, \dots, 1)/\sqrt n$, $s \leftarrow 0$
2. lặp lại
3. | $w \leftarrow A^{\mathsf T} (A v)$
4. | $s_{\text{old}} \leftarrow s$, $s \leftarrow \lVert w \rVert_2^{1/2}$, $v \leftarrow w / \lVert w \rVert_2$
5. cho đến khi $|s - s_{\text{old}}| \le \text{tol} \cdot s$
6. trả về $\lVert A v \rVert_2$
:::

Giá trị trả về $\lVert Av \rVert_2$ với $\lVert v \rVert_2 = 1$ không bao giờ lớn hơn $\sigma_1$, nên phương pháp cho một cận dưới. Hàm `TwoNorm` của gói `norms` chạy nó trên các ma trận thực. Với ma trận của ví dụ trên, nó trả về $5.4649857$ sau ít hơn 20 bước, và phép thử `TestTwoNorm` kiểm tra các ma trận ngẫu nhiên với các giá trị kỳ dị của một phương pháp Jacobi.

```go file=examples/C3/norms/norms.go region=norm-two
n := A.Cols
v = make([]float64, n)
for i := range v {
    v[i] = 1 / math.Sqrt(float64(n)) // a fixed start; a random one avoids a start orthogonal to v₁
}
for steps = 1; steps <= maxit; steps++ {
    w := A.MulTVec(A.MulVec(v)) // w = AᵀA v
    nw := mat.Norm2(w)
    if nw == 0 {
        return 0, v, steps
    }
    for i := range v {
        v[i] = w[i] / nw
    }
    s := math.Sqrt(nw) // ‖AᵀAv‖ ≤ σ₁², with equality at v = v₁
    if math.Abs(s-sigma) <= tol*s {
        return mat.Norm2(A.MulVec(v)), v, steps
    }
    sigma = s
}
```

## Chuẩn bất biến unita

Chuẩn 2 và chuẩn Frobenius không thay đổi khi $A$ được nhân với một ma trận unita.

::: definition def:cond-unitarily-invariant (Chuẩn bất biến unita)
Một chuẩn trên các ma trận $m \times n$ là **bất biến unita** nếu $\lVert UAV \rVert = \lVert A \rVert$ với mọi $A$ và mọi ma trận unita $U$ cấp $m$ và $V$ cấp $n$.
:::

::: lean def:cond-unitarily-invariant
:::

Nếu $A = U \Sigma V^*$ là phân tích giá trị kỳ dị (@thm:svd), thì $\lVert A \rVert = \lVert \Sigma \rVert$ với một chuẩn bất biến unita. Vậy một chuẩn như vậy là một hàm của các giá trị kỳ dị và không phụ thuộc vào gì khác. Phản ví dụ: chuẩn $\infty$ không bất biến unita. Phép quay $Q$ một góc $\pi/4$ có $\lVert Q \rVert_\infty = \sqrt 2$, trong khi $\lVert I \rVert_\infty = 1$.

::: definition def:cond-schatten (Chuẩn Schatten và chuẩn Ky Fan)
Cho $A$ có các giá trị kỳ dị $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_\nu \ge 0$, với $\nu = \min(m, n)$. Với $1 \le p \le \infty$, **chuẩn Schatten $p$** của $A$ là chuẩn $p$ của vectơ các giá trị kỳ dị của nó,
$$ \lVert A \rVert_{S_p} = \Big( \sum_{i=1}^\nu \sigma_i^p \Big)^{1/p} , \qquad \lVert A \rVert_{S_\infty} = \sigma_1 . $$ {#eq:cond-schatten}
Với $1 \le k \le \nu$, **chuẩn Ky Fan $k$** là tổng của $k$ giá trị kỳ dị lớn nhất, $\lVert A \rVert_{(k)} = \sigma_1 + \dots + \sigma_k$.
:::

::: lean def:cond-schatten
:::

Chuẩn Schatten $\infty$ và chuẩn Ky Fan 1 là chuẩn 2. Chuẩn Schatten 2 là chuẩn Frobenius, theo @thm:norm-sigma. Chuẩn Schatten 1 và chuẩn Ky Fan $\nu$ là một: tổng của mọi giá trị kỳ dị, gọi là chuẩn hạt nhân hay chuẩn vết. Ví dụ: với $A = \operatorname{diag}(3, 2, 1)$, các chuẩn Schatten là $6$, $\sqrt{14} \approx 3.742$ và $3$ với $p = 1, 2, \infty$, và các chuẩn Ky Fan là $3$, $5$ và $6$. @fig:cond-schatten cho thấy chuẩn Schatten của ma trận này với mọi $p$.

::: figure fig:cond-schatten {fig=c3-cond-schatten width=0.8}
Chuẩn Schatten của ma trận có các giá trị kỳ dị $3$, $2$ và $1$, theo $1/p$. Nó tăng từ chuẩn phổ $3$ tại $1/p = 0$ qua chuẩn Frobenius $\sqrt{14}$ tại $1/p = \frac12$ tới chuẩn hạt nhân $6$ tại $1/p = 1$. Các đường nét đứt đánh dấu các chuẩn Ky Fan $3$, $5$ và $6$.
:::

Không hiển nhiên là các hàm này thỏa bất đẳng thức tam giác. Chứng minh dùng một bất đẳng thức của von Neumann, mà ta phát biểu không chứng minh (@exr:cond-trace-inequality). Với các ma trận $m \times n$ là $A$ và $B$ có các giá trị kỳ dị $\sigma_i(A)$ và $\sigma_i(B)$,
$$ |\operatorname{tr}(B^* A)| \le \sum_{i=1}^\nu \sigma_i(A) \, \sigma_i(B) . $$ {#eq:cond-trace-inequality}
Cho $A = U \Sigma V^*$ và $1/p + 1/p' = 1$. Theo @eq:cond-trace-inequality và @thm:cond-holder, $|\operatorname{tr}(B^* A)| \le \lVert A \rVert_{S_p} \lVert B \rVert_{S_{p'}}$. Với $B = U \operatorname{diag}(y) V^*$, trong đó $y$ cho đẳng thức trong bất đẳng thức Hölder với vectơ $(\sigma_1, \dots, \sigma_\nu)$, ta được $\operatorname{tr}(B^* A) = \sum_i y_i \sigma_i$, và cận đạt được. Vậy
$$ \lVert A \rVert_{S_p} = \max \{ |\operatorname{tr}(B^* A)| : \lVert B \rVert_{S_{p'}} = 1 \} . $$
Đây là giá trị lớn nhất của môđun của các hàm tuyến tính của $A$, nên nó thỏa bất đẳng thức tam giác, như trong @eq:cond-p-norm-max. Tương tự, chuẩn Ky Fan $k$ là giá trị lớn nhất của $|\operatorname{tr}(B^* A)|$ trên các ma trận $B$ có hạng không quá $k$ với $\lVert B \rVert_2 \le 1$ [@fan1951]. Cả hai họ đều bất biến unita, vì $UAV$ có cùng các giá trị kỳ dị với $A$. Phép thử `TestTwoNorm` kiểm tra rằng chuẩn Schatten 2 tính từ các giá trị kỳ dị khớp với chuẩn Frobenius.

::: check chk:cond-matrix-norms
1. Tìm $\lVert A \rVert_1$, $\lVert A \rVert_\infty$ và $\lVert A \rVert_F$ với $A$ có các hàng $(2, -1)$ và $(0, 3)$, và kiểm tra $\lVert A \rVert_2^2 \le \lVert A \rVert_1 \lVert A \rVert_\infty$.
2. Tìm $\lVert ab^{\mathsf T} \rVert_1$ với $a = (1, 2)$ và $b = (3, -1)$.
3. Một ma trận có các giá trị kỳ dị $4$ và $3$. Tìm các chuẩn Schatten 1, 2 và $\infty$ của nó.
:::
