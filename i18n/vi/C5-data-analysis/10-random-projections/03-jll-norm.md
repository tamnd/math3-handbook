---
title: "Độ dài của một vectơ sau phép chiếu"
source: content/C5-data-analysis/10-random-projections/03-jll-norm.md
source_hash: "2385e8f8"
translator: agent
reviewed_by: ""
---

Cố định $x \ne 0$ trong $\mathbb{R}^d$ và một phép chiếu ngẫu nhiên Gauss $f$. Mục này tìm phân phối của $\lVert f(x) \rVert^2 / \lVert x \rVert^2$, phân phối này chỉ phụ thuộc vào $k$, và chặn các đuôi của nó.

## Phân phối khi bình phương

Gọi $g_1, \dots, g_k$ là các hàng của $G$. Phần tử $i$ của $Gx$ là $g_i^{\mathsf T} x = \sum_j x_j g_{ij}$, một hàm tuyến tính của các biến chuẩn tắc độc lập. Theo @thm:normal-affine, nó có phân phối chuẩn với trung bình 0 và phương sai $\sum_j x_j^2 = \lVert x \rVert^2$. Các hàng độc lập, nên $k$ phần tử độc lập. Do đó
$$ Q = \frac{\lVert Gx \rVert^2}{\lVert x \rVert^2} = \sum_{i=1}^k \Big( \frac{g_i^{\mathsf T} x}{\lVert x \rVert} \Big)^2 \sim \chi^2(k) , \qquad \frac{\lVert f(x) \rVert^2}{\lVert x \rVert^2} = \frac{Q}{k} . $$ {#eq:jll-chi}

Theo @prop:sdist-chi-squared-mgf, $Q$ có trung bình $k$ và phương sai $2k$, nên $Q/k$ có độ lệch chuẩn $\sqrt{2/k}$. 2000 tỉ số ở đó dùng chung một ma trận $G$, nên chúng không độc lập, nhưng mỗi tỉ số có phân phối của $Q/k$.

## Đuôi của trung bình khi bình phương

::: theorem thm:jll-chi-squared (Đuôi của trung bình khi bình phương) {lean="none: Mathlib has moment generating functions and Chernoff bounds, but not the chi-squared law or the moment generating function of the square of a normal variable"}
Cho $Q \sim \chi^2(k)$ và $0 < \varepsilon < 1$. Khi đó
$$ P\big( Q \ge (1 + \varepsilon) k \big) \le e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2} , \qquad P\big( Q \le (1 - \varepsilon) k \big) \le e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2} , $$
và do đó
$$ P\Big( \Big\lvert \frac{Q}{k} - 1 \Big\rvert \ge \varepsilon \Big) \le 2 e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2} . $$ {#eq:jll-chi-tail}
:::

::: proof
Theo @prop:sdist-chi-squared-mgf, $\operatorname{E} e^{tQ} = (1 - 2t)^{-k/2}$ với $t < \frac12$.

Với đuôi trên, cho $0 < \lambda < \frac12$. Cận Chernoff (@thm:chernoff-bound) cho
$$ P\big( Q \ge (1 + \varepsilon) k \big) \le e^{-\lambda (1 + \varepsilon) k} (1 - 2\lambda)^{-k/2} . $$
Lấy $\lambda = \varepsilon / (2(1 + \varepsilon))$, sao cho $1 - 2\lambda = 1/(1 + \varepsilon)$. Cận trở thành
$$ \big( e^{-\varepsilon} (1 + \varepsilon) \big)^{k/2} = \exp\Big( -\frac{k}{2} \big( \varepsilon - \ln(1 + \varepsilon) \big) \Big) . $$ {#eq:jll-chi-upper}
Đặt $h(\varepsilon) = \varepsilon - \varepsilon^2/2 + \varepsilon^3/3 - \ln(1 + \varepsilon)$. Khi đó $h(0) = 0$ và
$$ h'(\varepsilon) = 1 - \varepsilon + \varepsilon^2 - \frac{1}{1 + \varepsilon} = \frac{\varepsilon^3}{1 + \varepsilon} \ge 0 , $$
nên $h \ge 0$ với $\varepsilon \ge 0$. Nghĩa là $\varepsilon - \ln(1 + \varepsilon) \ge \varepsilon^2/2 - \varepsilon^3/3$, và điều này cho cận thứ nhất.

Với đuôi dưới, cho $\lambda > 0$. Biến cố $Q \le (1 - \varepsilon) k$ chính là biến cố $e^{-\lambda Q} \ge e^{-\lambda (1 - \varepsilon) k}$. Bất đẳng thức Markov (@thm:markov-inequality) và hàm sinh mômen tại $t = -\lambda$ cho
$$ P\big( Q \le (1 - \varepsilon) k \big) \le e^{\lambda (1 - \varepsilon) k} (1 + 2\lambda)^{-k/2} . $$
Lấy $\lambda = \varepsilon / (2(1 - \varepsilon))$, sao cho $1 + 2\lambda = 1/(1 - \varepsilon)$. Cận trở thành $\exp\big( \frac{k}{2} (\varepsilon + \ln(1 - \varepsilon)) \big)$. Đặt $h_2(\varepsilon) = -\varepsilon - \varepsilon^2/2 - \ln(1 - \varepsilon)$. Khi đó $h_2(0) = 0$ và $h_2'(\varepsilon) = -1 - \varepsilon + 1/(1 - \varepsilon) = \varepsilon^2/(1 - \varepsilon) \ge 0$ trên $[0, 1)$. Do đó $\varepsilon + \ln(1 - \varepsilon) \le -\varepsilon^2/2 \le -(\varepsilon^2/2 - \varepsilon^3/3)$, và điều này cho cận thứ hai. Cận hợp (@thm:union-bound) cộng hai cận lại.
:::

Số hạng bậc ba đến từ đuôi trên. Số mũ $\varepsilon - \ln(1 + \varepsilon)$ của @eq:jll-chi-upper là tốt nhất mà phương pháp này cho được (@exr:jll-chi-best), còn dạng $\varepsilon^2/2 - \varepsilon^3/3$ thì dễ giải theo $k$ hơn.

Cùng với @eq:jll-chi, định lý chặn xác suất thất bại cho một vectơ cố định:
$$ P\Big( \big\lvert \lVert f(x) \rVert^2 - \lVert x \rVert^2 \big\rvert \ge \varepsilon \lVert x \rVert^2 \Big) \le 2 e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2} . $$ {#eq:jll-one-vector}

## Cận so với đuôi chính xác

Với $k$ chẵn, đuôi của $\chi^2(k)$ là một tổng hữu hạn, $P(Q > x) = e^{-x/2} \sum_{j < k/2} (x/2)^j / j!$. Hàm `ChiTail` tính đuôi hai phía chính xác theo cách này, và @fig:jll-chi so sánh nó với cận.

::: figure fig:jll-chi {fig=c5-jll-chi width=1}
Xác suất chính xác $P(\lvert Q/k - 1 \rvert \ge \varepsilon)$ với $Q \sim \chi^2(k)$ và $k$ chẵn từ 2 đến 400 (nét liền), và cận @eq:jll-chi-tail (nét đứt), với $\varepsilon = 0.25$ và $\varepsilon = 0.5$, trên thang lôgarit. Mỗi cận nằm trên đuôi chính xác của nó.
:::

Bảng cho đuôi $P(\lvert Q/k - 1 \rvert \ge 0.5)$, chính xác và theo cận.

| $k$ | đuôi chính xác | cận @eq:jll-chi-tail |
| --- | --- | --- |
| 100 | $9.11 \cdot 10^{-4}$ | 0.0310 |
| 200 | $5.9 \cdot 10^{-6}$ | $4.8 \cdot 10^{-4}$ |

Cận quá lớn, chênh một thừa số tăng theo $k$, nhưng nó giảm với tốc độ gần với tốc độ chính xác.

## Ma trận dấu

Cho $R$ là một ma trận $k \times d$ gồm các dấu ngẫu nhiên độc lập. Với một hàng $r$ của $R$, $(r^{\mathsf T} x)^2 = \sum_j x_j^2 + \sum_{j \ne l} r_j r_l x_j x_l$, và các số hạng chéo có trung bình 0, nên $\operatorname{E} \lVert Rx \rVert^2 = k \lVert x \rVert^2$. D. Achlioptas đã chứng minh rằng hàm sinh mômen của $(r^{\mathsf T} x)^2$ không vượt quá hàm sinh mômen trong trường hợp Gauss, và điều này cho cùng một đuôi trên [@achlioptas2003]. Đuôi dưới cần một lập luận riêng (@exr:jll-achlioptas, phần 3 và 4).

::: proposition prop:jll-signs (Ma trận dấu) {lean="none: Mathlib has sub-Gaussian sums, but not the bound on the moments of the squared norm of R x for sign entries by those of a chi-squared variable"}
Cho $x_1, \dots, x_n \in \mathbb{R}^d$, $0 < \varepsilon < 1$ và $\beta > 0$, và cho
$$ k \ge \frac{(4 + 2\beta) \ln n}{\varepsilon^2/2 - \varepsilon^3/3} . $$
Cho $R$ là một ma trận $k \times d$ gồm các phần tử độc lập. Hoặc mỗi phần tử là một dấu ngẫu nhiên, hoặc mỗi phần tử bằng $\sqrt{3}$ nhân một biến nhận các giá trị $1$, $0$ và $-1$ với các xác suất $\frac16$, $\frac23$ và $\frac16$. Khi đó, với xác suất ít nhất $1 - n^{-\beta}$, ánh xạ $x \mapsto Rx/\sqrt{k}$ thỏa mãn @eq:jll-keep với mọi $i$ và $j$.
:::

Các phần tử thưa bằng 0 với xác suất $\frac23$, nên $Rx$ chỉ tốn một phần ba số phép cộng.

::: algorithm alg:jll-signs (Phép chiếu dấu)
1. rút một ma trận $R$ cỡ $k \times d$ gồm các dấu độc lập, mỗi phần tử một bit ngẫu nhiên
2. với $i = 1, \dots, n$: $z_i \leftarrow R x_i / \sqrt{k}$
3. trả về $z_1, \dots, z_n$
:::

Hàm `Signs` lấy 64 dấu từ mỗi số của bộ sinh, mỗi bit một dấu.

```go file=examples/C5/sketch/sketch.go region=jll-signs
// Signs returns a k by d matrix of independent signs +1 and -1, row by row. Each call to the generator gives 64
// signs, from the highest bit down, and a set bit gives +1.
func Signs(r *cluster.Rng, k, d int) [][]float64 {
    S := make([][]float64, k)
    var w uint64
    left := 0
    for i := range S {
        S[i] = make([]float64, d)
        for j := range S[i] {
            if left == 0 {
                w, left = r.Next(), 64
            }
            left--
            if w>>uint(left)&1 == 1 {
                S[i][j] = 1
            } else {
                S[i][j] = -1
            }
        }
    }
    return S
}
```

Trong @fig:jll-distortion, ma trận dấu làm tốt hơn ma trận Gauss một chút. Một lần rút của mỗi loại không cho thấy loại nào tốt hơn, và @exr:jll-bitmaps-draws lặp lại các lần rút.

::: check chk:jll-norm
1. Trung bình và phương sai của $\lVert f(x) \rVert^2$ với một phép chiếu ngẫu nhiên Gauss có $k$ hàng là bao nhiêu?
2. Vì sao cận @eq:jll-chi-tail không nói được gì với $k = 10$ và $\varepsilon = 0.5$?
3. Cho $R$ là một ma trận dấu có $k$ hàng và $x = (1, 1, 0, \dots, 0)$. $(r^{\mathsf T} x)^2$ có thể nhận những giá trị nào với một hàng $r$, và $\operatorname{E} \lVert Rx \rVert^2 / k$ bằng bao nhiêu?
:::
