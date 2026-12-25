---
title: Dạng Newton và tỉ sai phân
source: content/C1-numerical-analysis/03-interpolation/03-itp-newton.md
source_hash: "398b77cd"
translator: agent
reviewed_by: ""
---

Một bảng số đo lớn lên từng giá trị một. Khi một giá trị $f_{n + 1}$ tại một nút mới $x_{n + 1}$ xuất hiện, đa thức nội suy $p_{n + 1}$ khác $p_n$ một đa thức triệt tiêu tại $x_0, \dots, x_n$, nên
$$ p_{n + 1}(x) = p_n(x) + c \, (x - x_0) \cdots (x - x_n) $$
với một số $c$. Dạng Newton xây dựng $p_n$ từ các hiệu chỉnh như vậy, và các số $c$ là các tỉ sai phân.

## Tỉ sai phân

::: definition def:itp-divided-difference (Tỉ sai phân)
Cho $x_0, \dots, x_k$ phân biệt và $f$ là một hàm xác định tại các điểm đó. **Tỉ sai phân** $f[x_0, \dots, x_k]$ là hệ số của $x^{k}$ trong đa thức $p \in \mathcal{P}_k$ nội suy $f$ tại $x_0, \dots, x_k$.
:::

::: lean def:itp-divided-difference
:::

Vậy $f[x_0] = f(x_0)$, và $f[x_0, x_1] = (f(x_1) - f(x_0))/(x_1 - x_0)$ là hệ số góc của dây cung. Đa thức nội suy không phụ thuộc vào thứ tự của các nút, nên $f[x_0, \dots, x_k]$ cũng vậy.

::: proposition prop:itp-divided-symmetric (Tính đối xứng và hệ thức truy hồi)
Tỉ sai phân $f[x_0, \dots, x_k]$ là một hàm đối xứng của $x_0, \dots, x_k$, và với $k \ge 1$
$$ f[x_0, \dots, x_k] = \frac{f[x_1, \dots, x_k] - f[x_0, \dots, x_{k - 1}]}{x_k - x_0} . $$ {#eq:itp-divided-rec}
:::

::: proof
Tính đối xứng đã được nêu ở trên. Cho $q_0$ nội suy $f$ tại $x_0, \dots, x_{k - 1}$ và $q_1$ nội suy $f$ tại $x_1, \dots, x_k$, cả hai thuộc $\mathcal{P}_{k - 1}$. Đa thức
$$ q(x) = \frac{(x - x_0) q_1(x) - (x - x_k) q_0(x)}{x_k - x_0} $$
thuộc $\mathcal{P}_k$. Nó nhận giá trị $f(x_0)$ tại $x_0$ và $f(x_k)$ tại $x_k$, và tại $x_i$ với $0 < i < k$ nó cho $\bigl( (x_i - x_0) - (x_i - x_k) \bigr) f(x_i)/(x_k - x_0) = f(x_i)$. Vậy $q$ là đa thức nội suy tại $x_0, \dots, x_k$, và hệ số của $x^k$ trong nó là vế phải của @eq:itp-divided-rec.
:::

::: lean prop:itp-divided-symmetric
:::

## Dạng Newton

::: proposition prop:itp-newton (Dạng Newton) {lean="none: Mathlib có nội suy Lagrange, nhưng không có tỉ sai phân"}
Đa thức $p_n \in \mathcal{P}_n$ nội suy $f$ tại các nút phân biệt $x_0, \dots, x_n$ là
$$ p_n(x) = \sum_{k = 0}^{n} f[x_0, \dots, x_k] \prod_{i = 0}^{k - 1} (x - x_i) . $$ {#eq:itp-newton}
Biểu thức này là **dạng Newton** của $p_n$.
:::

::: proof
Với $k \ge 1$, hiệu $p_k - p_{k - 1}$ thuộc $\mathcal{P}_k$ và triệt tiêu tại $x_0, \dots, x_{k - 1}$. Vậy nó bằng $c_k \prod_{i < k} (x - x_i)$, và so sánh các hệ số của $x^{k}$ cho $c_k = f[x_0, \dots, x_k]$. Cộng các hiệu này vào $p_0 = f(x_0)$.
:::

Hệ thức truy hồi @eq:itp-divided-rec điền một bảng tam giác theo từng cột, như trong @fig:itp-divided-table. Cạnh trên của bảng cho các hệ số của @eq:itp-newton.

::: example ex:itp-table (Một bảng tỉ sai phân)
Với các nút $0, 1, 3, 4$ và các giá trị $1, 3, 1, 5$, các tỉ sai phân cấp một là $2, -1, 4$. Khi đó $f[0, 1, 3] = (-1 - 2)/3 = -1$, $f[1, 3, 4] = (4 + 1)/3 = 5/3$ và $f[0, 1, 3, 4] = (5/3 + 1)/4 = 2/3$. Vậy
$$ p(x) = 1 + 2x - x(x - 1) + \tfrac{2}{3} x(x - 1)(x - 3) , $$
và quả thật $p(4) = 1 + 8 - 12 + 8 = 5$.
:::

::: figure fig:itp-divided-table {fig=c1-itp-divided-table width=0.9}
Bảng tỉ sai phân của @ex:itp-table. Mỗi phần tử được tạo từ hai phần tử ở bên trái nó, theo @eq:itp-divided-rec. Cạnh trên $1, 2, -1, \frac{2}{3}$ (màu nhấn) chứa các hệ số của dạng Newton.
:::

Chương trình chỉ giữ một cột và ghi đè lên nó. Nó ghi đè $c_i$ từ dưới lên, để $c_{i - 1}$ vẫn giữ giá trị cũ khi $c_i$ cần đến; bảng tốn $n(n + 1)/2$ phép chia. Sau đó dạng Newton được tính bằng phép nhân lồng nhau, giống như lược đồ Horner (@def:flp-horner) tính dạng đơn thức, với $n$ phép nhân.

```go file=examples/C1/interp/interp.go region=divided
c := append([]float64(nil), f...)
n := len(x) - 1
for k := 1; k <= n; k++ { // column k of the table
    for i := n; i >= k; i-- {
        c[i] = (c[i] - c[i-1]) / (x[i] - x[i-k]) // f[x_(i-k), ..., x_i]
    }
}
return c
```

```go file=examples/C1/interp/interp.go region=newton-eval
n := len(c) - 1
p := c[n]
for k := n - 1; k >= 0; k-- {
    p = p*(t-x[k]) + c[k]
}
return p
```

Phép kiểm thử của gói kiểm tra rằng giá trị này khớp với công thức trọng tâm đến khoảng $10^{-13}$ trên 13 điểm Chebyshev. Một nút mới thêm một hàng mới vào bảng, với chi phí $O(n)$ phép toán.

## Tỉ sai phân và đạo hàm

::: theorem thm:itp-divided-mean (Tỉ sai phân và đạo hàm) {lean="none: Mathlib không có tỉ sai phân, và chứng minh cần định lý Rolle n lần"}
Cho $f \in C^{n}[a, b]$ và cho $x_0, \dots, x_n$ là các điểm phân biệt của $[a, b]$. Khi đó có một $\xi$ nằm giữa nút nhỏ nhất và nút lớn nhất với
$$ f[x_0, \dots, x_n] = \frac{f^{(n)}(\xi)}{n!} . $$
:::

::: proof
Hàm $g = f - p_n$ triệt tiêu tại $n + 1$ nút. Theo định lý Rolle (@thm:rolle), $g'$ triệt tiêu tại $n$ điểm, mỗi điểm nằm hẳn giữa hai nút kề nhau. Áp dụng định lý Rolle thêm $n - 1$ lần nữa cho một $\xi$ với $g^{(n)}(\xi) = 0$. Vì $p_n^{(n)}$ là hằng số $n! \, f[x_0, \dots, x_n]$, khẳng định được chứng minh.
:::

Với $n = 1$, đây là định lý giá trị trung bình. Một phản ví dụ cho thấy $\xi$ phụ thuộc vào các nút: với $f(x) = x^3$ và các nút $0, 1, 2$, ta có $f[0, 1] = 1$, $f[1, 2] = 7$ và $f[0, 1, 2] = 3$. Số này bằng $f''(\xi)/2 = 3\xi$ với $\xi = 1$, nhưng không bằng $f''(0)/2 = 0$.

## Các nút trùng nhau

Cho $f \in C^{n}$. Theo @thm:itp-divided-mean, khi các nút $x_0, \dots, x_k$ cùng tiến đến một điểm $z$, $f[x_0, \dots, x_k]$ tiến đến $f^{(k)}(z)/k!$. Vậy ta định nghĩa tỉ sai phân với các nút lặp lại bằng tính liên tục:
$$ f[\underbrace{z, \dots, z}_{k + 1}] = \frac{f^{(k)}(z)}{k!} , $$ {#eq:itp-confluent}
và dùng @eq:itp-divided-rec mỗi khi nút đầu và nút cuối của một phần tử khác nhau. Đặc biệt, $f[z, z] = f'(z)$. @sec:itp-hermite dùng các tỉ sai phân với nút trùng nhau này.

::: pitfall pit:itp-newton-order
Các hệ số của dạng Newton gắn với một thứ tự của các nút. Hãy tính @eq:itp-newton với các nút theo thứ tự của bảng. Với nhiều nút, thứ tự còn làm thay đổi các sai số làm tròn. Các nút cách đều theo thứ tự tăng dần cho các hệ số lớn; công thức trọng tâm tránh được vấn đề này.
:::

::: check chk:itp-newton
1. Tính $f[1, 2, 4]$ với $f(x) = 1/x$.
2. Viết dạng Newton với các nút $0, 1, 2$ và các giá trị $1, 2, 5$.
3. Với $f \in \mathcal{P}_{n - 1}$, $f[x_0, \dots, x_n]$ bằng bao nhiêu?
:::
