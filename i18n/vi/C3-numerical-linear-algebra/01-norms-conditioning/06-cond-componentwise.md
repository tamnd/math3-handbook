---
title: Tính điều kiện theo thành phần
source: content/C3-numerical-linear-algebra/01-norms-conditioning/06-cond-componentwise.md
source_hash: "ac8cab2d"
translator: agent
reviewed_by: ""
---

Nhân phương trình thứ nhất của một hệ $Ax = b$ với $10^{10}$. Nghiệm không đổi, và không phương pháp hợp lý nào xử lý hệ mới tệ hơn hệ cũ. Tuy vậy $\kappa_\infty$ có thể tăng một hệ số gần $10^{10}$, như @fig:cond-scaling cho thấy. Số điều kiện theo chuẩn đo các thay đổi của $A$ bằng một số $\lVert \Delta A \rVert$, và một thay đổi nhỏ so với hàng thứ nhất lớn có thể lớn so với các hàng khác. Phép làm tròn không tạo ra những thay đổi như vậy. Nó thay đổi mỗi phần tử một lượng tương đối nhỏ: $a_{ij}$ được lưu là $a_{ij}(1 + \delta_{ij})$ với $|\delta_{ij}| \le u$. Mục này đo tính điều kiện của $Ax = b$ với các thay đổi kiểu này.

## Bất đẳng thức giữa các ma trận

Với một ma trận $M$, ta viết $|M|$ cho ma trận các mô đun $|m_{ij}|$, như với vectơ, và $M \le N$ khi $m_{ij} \le n_{ij}$ với mọi $i$ và $j$. Khi đó $|M + N| \le |M| + |N|$ và $|MN| \le |M| \, |N|$, theo bất đẳng thức tam giác cho từng phần tử. Nếu $M \ge 0$ và $|x| \le |y|$ thì $M|x| \le M|y|$. Chuẩn $\infty$ là tuyệt đối và đơn điệu (@prop:cond-absolute-monotone), nên $|x| \le |y|$ cho $\lVert x \rVert_\infty \le \lVert y \rVert_\infty$, và $\lVert\, |M| \,\rVert_\infty = \lVert M \rVert_\infty$. Hơn nữa, với $M \ge 0$, $\lVert M \rVert_\infty = \lVert Me \rVert_\infty$, trong đó $e = (1, \dots, 1)$, vì $Me$ là vectơ các tổng hàng.

## Số điều kiện Skeel

Cho $Ax = b$ và $(A + \Delta A)(x + \Delta x) = b + \Delta b$ với
$$ |\Delta A| \le \varepsilon |A| , \qquad |\Delta b| \le \varepsilon |b| . $$ {#eq:cond-componentwise-change}
Như trong chứng minh của @thm:cond-perturbation, $\Delta x = A^{-1}(\Delta b - \Delta A \, x - \Delta A \, \Delta x)$. Bây giờ ta lấy mô đun theo từng phần tử thay cho chuẩn. Vì $|b| = |Ax| \le |A| \, |x|$,
$$ |\Delta x| \le \varepsilon |A^{-1}| \big( |A| \, |x| + |A| \, |x| + |A| \, |\Delta x| \big) = \varepsilon \big( 2 |A^{-1}| \, |A| \, |x| + |A^{-1}| \, |A| \, |\Delta x| \big) . $$
Lấy chuẩn $\infty$. Điều này gợi ý hai số điều kiện.

::: definition def:cond-skeel (Các số điều kiện theo thành phần)
Cho $A$ khả nghịch và $x \ne 0$. **Số điều kiện theo thành phần** của $Ax = b$ tại $x$ là
$$ \operatorname{cond}(A, x) = \frac{\lVert\, |A^{-1}| \, |A| \, |x| \,\rVert_\infty}{\lVert x \rVert_\infty} , $$ {#eq:cond-componentwise}
và **số điều kiện Skeel** của $A$ là
$$ \operatorname{cond}(A) = \lVert\, |A^{-1}| \, |A| \,\rVert_\infty . $$ {#eq:cond-skeel}
:::

::: lean def:cond-skeel
:::

Với các số này, bất đẳng thức trên cho $\lVert \Delta x \rVert_\infty \le \varepsilon ( 2 \operatorname{cond}(A, x) \lVert x \rVert_\infty + \operatorname{cond}(A) \lVert \Delta x \rVert_\infty )$, nên với $\varepsilon \operatorname{cond}(A) < 1$
$$ \frac{\lVert \Delta x \rVert_\infty}{\lVert x \rVert_\infty} \le \frac{2 \varepsilon \operatorname{cond}(A, x)}{1 - \varepsilon \operatorname{cond}(A)} . $$ {#eq:cond-componentwise-bound}
Đây là dạng tương tự của @eq:cond-perturbation cho các thay đổi @eq:cond-componentwise-change, và nó sắc tới hệ số 2 [@higham2002, Section 7.2].

Ba số này có thứ tự:
$$ \operatorname{cond}(A, x) \le \operatorname{cond}(A) \le \kappa_\infty(A) . $$ {#eq:cond-order}
Bất đẳng thức thứ nhất đúng vì $|A^{-1}| \, |A| \, |x| \le \lVert x \rVert_\infty |A^{-1}| \, |A| \, e$, với đẳng thức khi $x = e$. Vậy $\operatorname{cond}(A)$ là giá trị lớn nhất của $\operatorname{cond}(A, x)$. Bất đẳng thức thứ hai đúng vì $\lVert\, |A^{-1}| \, |A| \,\rVert_\infty \le \lVert\, |A^{-1}| \,\rVert_\infty \lVert\, |A| \,\rVert_\infty = \lVert A^{-1} \rVert_\infty \lVert A \rVert_\infty$.

Ví dụ: với $A$ có các hàng $(1, 2)$ và $(3, 4)$,
$$ |A^{-1}| \, |A| = \begin{bmatrix} 2 & 1 \\ 1.5 & 0.5 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} = \begin{bmatrix} 5 & 8 \\ 3 & 5 \end{bmatrix} , $$
nên $\operatorname{cond}(A) = 13$, trong khi $\kappa_\infty(A) = 21$. Phép thử `TestSkeelAndScaling` kiểm tra giá trị này.

Tính chất chính của $\operatorname{cond}(A)$ là một phép co giãn các hàng không làm thay đổi nó. Cho $D$ là một ma trận đường chéo khả nghịch. Khi đó $|(DA)^{-1}| = |A^{-1}| \, |D^{-1}|$ và $|DA| = |D| \, |A|$, vì một nhân tử đường chéo chỉ nhân các hàng hoặc các cột. Vì $|D^{-1}| \, |D| = I$,
$$ \operatorname{cond}(DA) = \lVert\, |A^{-1}| \, |D^{-1}| \, |D| \, |A| \,\rVert_\infty = \operatorname{cond}(A) . $$ {#eq:cond-row-scaling}
Các thay đổi @eq:cond-componentwise-change cũng không thấy phép co giãn: nếu $|\Delta A| \le \varepsilon |A|$ thì $|D \Delta A| \le \varepsilon |DA|$. Phép co giãn các cột là chuyện khác. Nó thay đổi các ẩn, và nó thay đổi $\operatorname{cond}(A)$.

## Phép co giãn hàng tốt nhất

Hàm $\kappa_\infty(DA)$ phụ thuộc vào $D$, và theo @eq:cond-order và @eq:cond-row-scaling nó không bao giờ nhỏ hơn $\operatorname{cond}(A)$. Bauer đã chứng minh rằng $D$ tốt nhất đạt giá trị này [@bauer1963].

::: theorem thm:cond-bauer-scaling (Định lý Bauer về co giãn hàng) {lean="none: cực tiểu trên mọi phép co giãn đường chéo cần chuẩn vô cùng của DA như cực đại của các tổng hàng, và Mathlib không có phép co giãn hàng"}
Cho $A$ khả nghịch. Với mọi ma trận đường chéo khả nghịch $D$, $\kappa_\infty(DA) \ge \operatorname{cond}(A)$. Đẳng thức xảy ra với $D = \operatorname{diag}(d_1, \dots, d_n)$ trong đó $d_i = 1/(|A| e)_i$, phép co giãn đưa mỗi hàng của $A$ về chuẩn 1 bằng 1. Vậy
$$ \operatorname{cond}(A) = \min_D \kappa_\infty(DA) . $$ {#eq:cond-bauer}
:::

::: proof
Theo @eq:cond-row-scaling và @eq:cond-order, $\operatorname{cond}(A) = \operatorname{cond}(DA) \le \kappa_\infty(DA)$. Bây giờ cho $d_i = 1/(|A|e)_i$, nghịch đảo của chuẩn 1 của hàng $i$ của $A$, số này khác không vì $A$ khả nghịch. Mỗi hàng của $DA$ có chuẩn 1 bằng 1, nên $\lVert DA \rVert_\infty = 1$. Ma trận $|A^{-1} D^{-1}| = |A^{-1}| \, |D^{-1}|$ không âm, và $|D^{-1}| e = |A| e$. Vậy
$$ \lVert A^{-1} D^{-1} \rVert_\infty = \lVert\, |A^{-1}| \, |D^{-1}| e \,\rVert_\infty = \lVert\, |A^{-1}| \, |A| e \,\rVert_\infty = \lVert\, |A^{-1}| \, |A| \,\rVert_\infty = \operatorname{cond}(A) . $$
Do đó $\kappa_\infty(DA) = 1 \cdot \operatorname{cond}(A)$.
:::

Phép co giãn này được gọi là **cân bằng hóa** hàng: các hàng được co giãn để chúng có cùng chuẩn. Trong thực hành, người ta co giãn các hàng và thường cả các cột, và làm tròn các hệ số co giãn tới lũy thừa của 2, để bản thân phép co giãn không gây sai số làm tròn. Thủ tục LAPACK `xGEEQUB` tính các hệ số co giãn kiểu này. Thuật toán dưới đây tính $\operatorname{cond}(A)$ và ma trận đã cân bằng hóa.

::: algorithm alg:cond-skeel (Số điều kiện Skeel và cân bằng hóa hàng)
1. tính $X = A^{-1}$ bằng LU với chọn trụ một phần
2. trả về $\operatorname{cond}(A) = \lVert\, |X| \, |A| \,\rVert_\infty$
3. với $i = 1, \dots, n$
4. | $d_i \leftarrow 1 / \lVert \text{hàng } i \text{ của } A \rVert_1$
5. | hàng $i$ của $DA$ $\leftarrow d_i \cdot$ hàng $i$ của $A$
6. trả về $d$ và $DA$
:::

Hàm `Skeel` của gói `norms` làm các dòng 1 và 2, và `Equilibrate` làm các dòng 3 đến 6.

```go file=examples/C3/norms/norms.go region=skeel
X, err := mat.Inverse(A)
if err != nil {
    return math.Inf(1), err
}
return mat.Mul(X.Abs(), A.Abs()).NormInf(), nil
```

```go file=examples/C3/norms/norms.go region=equilibrate
d := make([]float64, A.Rows)
DA := A.Copy()
for i := range d {
    d[i] = 1 / mat.Norm1Vec(A.Row(i))
    for j := range DA.Row(i) {
        DA.Row(i)[j] *= d[i]
    }
}
```

@fig:cond-scaling cho thấy ba số này với một họ các ma trận có tỉ lệ xấu. Phép thử `TestSkeelAndScaling` lấy một ma trận ngẫu nhiên cấp 5. Nó kiểm tra rằng $\operatorname{cond}$ không đổi dưới các phép co giãn hàng tới $10^8$. Nó cũng kiểm tra rằng $\kappa_\infty$ của ma trận đã cân bằng hóa bằng $\operatorname{cond}(A)$ tới mười chữ số, và rằng các phép co giãn đường chéo ngẫu nhiên không bao giờ cho một $\kappa_\infty$ nhỏ hơn.

::: figure fig:cond-scaling {fig=c3-cond-scaling width=0.8}
Các ma trận $D_k B$, trong đó $B$ có các hàng $(4, 1, 0, 1)$, $(1, 4, 1, 0)$, $(0, 1, 4, 1)$ và $(1, 0, 2, 5)$, và $D_k = \operatorname{diag}(10^k, 1, 1, 1)$ với $k = 0, \dots, 10$. Số điều kiện $\kappa_\infty(D_k B)$ (chấm) tăng từ $4$ tới khoảng $2.8 \cdot 10^{10}$. Số Skeel $\operatorname{cond}(D_k B)$ (đường liền) và $\kappa_\infty$ của ma trận đã cân bằng hóa (vòng tròn) giữ nguyên ở $101/29 \approx 3.48$ với mọi $k$.
:::

::: check chk:cond-componentwise
1. Tìm $\operatorname{cond}(A)$ với $A = \operatorname{diag}(1, 10^{-8})$, và so sánh nó với $\kappa_\infty(A)$.
2. Tìm $\operatorname{cond}(A, x)$ với $A$ có các hàng $(1, 2)$ và $(3, 4)$ tại $x = (1, 0)$.
3. Tìm phép co giãn hàng $D$ của @thm:cond-bauer-scaling với $A$ có các hàng $(1, 2)$ và $(3, 4)$, và kiểm tra rằng $\kappa_\infty(DA) = 13$.
:::
