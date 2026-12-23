---
title: Công thức trọng tâm
source: content/C1-numerical-analysis/03-interpolation/02-itp-barycentric.md
source_hash: "c6fc8d0d"
translator: agent
reviewed_by: ""
---

Dạng Lagrange @eq:itp-lagrange-form cần $n$ tích của $n$ thừa số cho mỗi điểm $x$, tức là $O(n^2)$ phép toán, và các số hạng của nó lớn và mang cả hai dấu. Một thay đổi nhỏ của cùng công thức đó chỉ cần $O(n)$ phép toán cho mỗi điểm, cho phép thêm một nút với chi phí thấp, và ổn định trong số học dấu phẩy động. Nó dựa trên một đa thức.

## Đa thức nút và các trọng số

::: definition def:itp-node-polynomial (Đa thức nút và các trọng số trọng tâm)
**Đa thức nút** của các nút $x_0, \dots, x_n$ là
$$ \ell(x) = (x - x_0)(x - x_1) \cdots (x - x_n) . $$
Các trọng số trọng tâm là các số
$$ w_j = \frac{1}{\prod_{k \ne j} (x_j - x_k)} = \frac{1}{\ell'(x_j)} \qquad (j = 0, \dots, n) . $$ {#eq:itp-weights}
:::

::: lean def:itp-node-polynomial
:::

Đa thức nút có bậc $n + 1$ và triệt tiêu đúng tại các nút. Hai dạng của $w_j$ bằng nhau vì $\ell'(x_j)$ là tích các thừa số của $\ell$ khác $x - x_j$, lấy tại $x_j$. Vì $\ell(x)/(x - x_j) = \prod_{k \ne j} (x - x_k)$, cơ sở Lagrange là
$$ \ell_j(x) = \ell(x) \frac{w_j}{x - x_j} \qquad (x \ne x_j) . $$ {#eq:itp-lj-from-ell}

::: example ex:itp-weights (Các trọng số của ba nút)
Với các nút $0, 1, 3$: $w_0 = 1/((0 - 1)(0 - 3)) = 1/3$, $w_1 = 1/((1 - 0)(1 - 3)) = -1/2$ và $w_2 = 1/((3 - 0)(3 - 1)) = 1/6$.
:::

## Hai dạng trọng tâm

::: proposition prop:itp-barycentric (Công thức trọng tâm)
Cho $p \in \mathcal{P}_n$ nội suy $f_0, \dots, f_n$ tại các nút $x_0, \dots, x_n$. Với $x$ không phải là nút,
$$ p(x) = \ell(x) \sum_{j = 0}^{n} \frac{w_j}{x - x_j} f_j \qquad \text{và} \qquad p(x) = \frac{\displaystyle \sum_{j = 0}^{n} \frac{w_j}{x - x_j} f_j}{\displaystyle \sum_{j = 0}^{n} \frac{w_j}{x - x_j}} . $$ {#eq:itp-bary}
:::

::: proof
Dạng thứ nhất là @eq:itp-lagrange-form cùng với @eq:itp-lj-from-ell. Áp dụng nó cho hằng số $1$, là đa thức nội suy của chính nó: $1 = \ell(x) \sum_j w_j/(x - x_j)$. Chia dạng thứ nhất cho đẳng thức này thì $\ell(x)$ bị giản ước.
:::

::: lean prop:itp-barycentric
:::

Dạng thứ nhất là công thức Lagrange cải biên, và dạng thứ hai là **công thức trọng tâm**, gọi như vậy vì $p(x)$ là một trung bình có trọng số của các $f_j$ với các trọng số có tổng bằng 1. Trong dạng thứ hai, các trọng số xuất hiện trong một thương, nên một thừa số chung của mọi $w_j$ bị giản ước. Các trọng số tốn $O(n^2)$ phép toán một lần, và sau đó mỗi giá trị của $p$ tốn khoảng $5n$ phép toán. Một nút mới $x_{n + 1}$ tốn $O(n)$: chia mỗi $w_j$ cho $x_j - x_{n + 1}$ và tính $w_{n + 1}$.

```go file=examples/C1/interp/interp.go region=weights
w := make([]float64, len(x))
for j := range x {
    p := 1.0
    for k := range x {
        if k != j {
            p *= x[j] - x[k]
        }
    }
    w[j] = 1 / p
}
return w
```

```go file=examples/C1/interp/interp.go region=barycentric
num, den := 0.0, 0.0
for j := range x {
    d := t - x[j]
    if d == 0 {
        return f[j] // t is a node
    }
    num += w[j] / d * f[j]
    den += w[j] / d
}
return num / den
```

Phép kiểm tra `d == 0` trả về dữ liệu tại một nút. Gần một nút, công thức không cần xử lý gì thêm: số hạng lớn $w_j f_j/(x - x_j)$ ở tử và $w_j/(x - x_j)$ ở mẫu mang cùng một sai số làm tròn, và sai số này bị giản ước trong thương.

::: example ex:itp-bary-eval (Công thức trọng tâm bằng tay)
Lấy các nút $0, 1, 3$ của @ex:itp-weights, các giá trị $1, 3, 1$ và $x = 2$. Các thương $w_j/(x - x_j)$ là $\frac{1}{6}$, $-\frac{1}{2}$ và $-\frac{1}{6}$, có tổng $-\frac{1}{2}$. Tử số là $\frac{1}{6} - \frac{3}{2} - \frac{1}{6} = -\frac{3}{2}$, nên $p(2) = 3$. Quả thật $p(x) = 1 + 3x - x^2$.
:::

Một phản ví dụ: với các trọng số không tỉ lệ với các trọng số của @eq:itp-weights, dạng thứ hai của @eq:itp-bary vẫn nhận các giá trị $f_j$ tại các nút, nhưng nó là một hàm hữu tỉ chứ không phải một đa thức. Với các nút $0, 1, 3$, các trọng số $1, -1, 1$ và dữ liệu $f = 1$, nó cho $1$; với dữ liệu $f_j = x_j$, nó cho $2x^2/(x^2 - 2x + 3)$, không phải $x$. Berrut và Trefethen [@berrut2004] mô tả các hàm nội suy hữu tỉ như vậy.

## Các nút cách đều

::: proposition prop:itp-weights-equispaced (Trọng số cho các nút cách đều)
Với các nút $x_j = a + jh$, $j = 0, \dots, n$,
$$ w_j = \frac{(-1)^{n - j}}{h^{n} \, n!} \binom{n}{j} . $$
:::

::: proof
$\prod_{k \ne j} (x_j - x_k) = h^{n} \prod_{k < j} (j - k) \prod_{k > j} (j - k) = h^{n} \, j! \, (-1)^{n - j} (n - j)!$.
:::

::: lean prop:itp-weights-equispaced
:::

Thừa số chung $1/(h^n n!)$ bị giản ước trong dạng thứ hai, nên các trọng số $(-1)^j \binom{n}{j}$ dùng được. Độ lớn của chúng trải từ $1$ đến khoảng $2^n/\sqrt{n}$. @sec:itp-runge chỉ ra rằng tỉ số độ lớn này là lý do các nút cách đều cho kết quả sai.

## Tính ổn định

N. Higham chứng minh rằng cả hai dạng đều ổn định trong số học dấu phẩy động [@higham2004]. Dạng thứ nhất ổn định ngược: giá trị tính được là đa thức nội suy chính xác của dữ liệu $f_j (1 + \delta_j)$ với $\lvert \delta_j \rvert$ không quá một bội nhỏ của $n u$. Dạng thứ hai ổn định thuận: sai số của nó không vượt quá cỡ $n u \Lambda_n \max_j \lvert f_j \rvert$, trong đó $\Lambda_n$ là hằng số Lebesgue của @sec:itp-runge. Trên các điểm Chebyshev, $\Lambda_n$ nhỏ, nên dạng thứ hai chính xác với mọi bậc được dùng trong thực hành.

::: pitfall pit:itp-weight-overflow
Với $n$ lớn, các trọng số của @eq:itp-weights có thể bị tràn trên hoặc tràn dưới: với 1000 nút trong $[0, 1]$, mỗi tích có 999 thừa số nhỏ hơn 1. Hãy đổi thang khoảng về độ dài khoảng 4, hoặc dùng các dạng đóng của @prop:itp-weights-equispaced và @sec:itp-runge, nơi chỉ tỉ số giữa các trọng số là quan trọng.
:::

::: check chk:itp-barycentric
1. Tìm $\ell$ và các trọng số của các nút $-1, 1$, và viết dạng thứ hai của @eq:itp-bary. Đó có phải là đường thẳng qua hai điểm không?
2. Một giá trị của dạng thứ hai tốn bao nhiêu phép toán, và thêm một nút tốn bao nhiêu?
3. Vì sao dạng thứ hai có thể dùng các trọng số $(-1)^j \binom{n}{j}$ thay cho các trọng số của @prop:itp-weights-equispaced?
:::
