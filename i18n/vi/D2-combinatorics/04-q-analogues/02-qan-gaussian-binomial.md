---
title: Hệ số nhị thức Gauss
source: content/D2-combinatorics/04-q-analogues/02-qan-gaussian-binomial.md
source_hash: "f51c1540"
translator: agent
reviewed_by: ""
---

Hệ số nhị thức $\binom{n}{k}$ bằng $n!/(k!\,(n - k)!)$. Thay mỗi giai thừa bằng một $q$-giai thừa và bạn được $q$-tương tự của nó. Mục này chứng minh rằng kết quả là một đa thức với hệ số nguyên không âm, bằng cách tìm ra các hệ số đó đếm cái gì.

## Định nghĩa

::: definition def:qan-gaussian-binomial (Hệ số nhị thức Gauss)
Với các số nguyên $0 \le k \le n$, **hệ số nhị thức Gauss** là
$$ \binom{n}{k}_q = \frac{[n]_q!}{[k]_q! \, [n - k]_q!} . $$ {#eq:qan-gaussian}
Với $k < 0$ hoặc $k > n$ ta đặt $\binom{n}{k}_q = 0$.
:::

::: lean def:qan-gaussian-binomial
:::

Các hệ số nhị thức Gauss còn được gọi là các hệ số $q$-nhị thức hay các đa thức Gauss. Theo định nghĩa, chúng là thương của các đa thức. Chẳng hạn,
$$ \binom{4}{2}_q = \frac{[4]_q \, [3]_q}{[2]_q \, [1]_q} = \frac{(1 + q)(1 + q^2)(1 + q + q^2)}{1 + q} = 1 + q + 2q^2 + q^3 + q^4 , $$
là đa thức của @fig:qan-opening. Ở đây $1 + q$ chia hết $[4]_q = (1 + q)(1 + q^2)$, và thương là một đa thức. Định lý đầu tiên của mục chứng minh rằng điều này luôn xảy ra. Hai trường hợp là hiển nhiên: $\binom{n}{0}_q = \binom{n}{n}_q = 1$, và $\binom{n}{1}_q = [n]_q!/[n - 1]_q! = [n]_q$.

## Nghịch thế của các từ

Gọi $W(n, k)$ là tập các từ $u = u_1 u_2 \cdots u_n$ có $k$ chữ 1 và $n - k$ chữ 0. Tập này có $\binom{n}{k}$ phần tử, mỗi phần tử ứng với một cách chọn vị trí của các số một. Một [nghịch thế]{.idx} của một từ $u$ là một cặp vị trí $i < j$ với $u_i > u_j$, như với hoán vị trong @def:pst-inversion. Trong một từ gồm số không và số một, một nghịch thế là một số 1 đứng trước một số 0. Ta viết $\operatorname{inv}(u)$ cho số nghịch thế. Từ $0^{n-k} 1^k$ không có nghịch thế nào, và $1^k 0^{n-k}$ có nhiều nhất, $k (n - k)$.

::: theorem thm:qan-inversions-of-words (Nghịch thế của các từ)
Với $0 \le k \le n$,
$$ \sum_{u \in W(n, k)} q^{\operatorname{inv}(u)} = \binom{n}{k}_q . $$ {#eq:qan-words}
:::

::: proof
Ta dựng một song ánh $\Phi$ từ $S_n$ đến các bộ ba $(u, w', w'')$ với $u \in W(n, k)$, $w' \in S_k$ và $w'' \in S_{n-k}$. Gọi các giá trị $n - k + 1, \dots, n$ là lớn và các giá trị $1, \dots, n - k$ là nhỏ. Với $w \in S_n$:

- $u_i = 1$ khi $w_i$ lớn và $u_i = 0$ khi $w_i$ nhỏ;
- $w'$ là dãy các giá trị lớn của $w$ theo thứ tự của chúng trong $w$, mỗi giá trị trừ đi $n - k$, là một hoán vị của $[k]$;
- $w''$ là dãy các giá trị nhỏ của $w$ theo thứ tự của chúng trong $w$, là một hoán vị của $[n - k]$.

Chẳng hạn, với $n = 5$ và $k = 2$, hoán vị $w = 41523$ cho $u = 10100$, $w' = 12$ và $w'' = 123$. Biết bộ ba, ta tìm lại được $w$. Đặt các phần tử của $w'$, cộng thêm $n - k$, theo thứ tự vào các vị trí của số một trong $u$, và các phần tử của $w''$ vào các vị trí của số không. Vậy $\Phi$ là một song ánh.

Bây giờ phân loại các nghịch thế $(i, j)$ của $w$ theo độ lớn của $w_i$ và $w_j$. Nếu cả hai đều lớn, cặp đó là một nghịch thế của $w'$, và mỗi nghịch thế của $w'$ xuất hiện đúng một lần theo cách này. Nếu cả hai đều nhỏ, cặp đó là một nghịch thế của $w''$. Nếu một lớn một nhỏ, cặp đó là nghịch thế đúng khi giá trị lớn đứng trước, tức là khi $u_i = 1$ và $u_j = 0$. Vậy
$$ \operatorname{inv}(w) = \operatorname{inv}(u) + \operatorname{inv}(w') + \operatorname{inv}(w'') . $$
Lấy tổng $q^{\operatorname{inv}(w)}$ trên $S_n$ qua song ánh $\Phi$. Tổng trên các bộ ba tách thành tích, và @eq:qan-factorial-inversions cho
$$ [n]_q! = \Bigl( \sum_{u \in W(n, k)} q^{\operatorname{inv}(u)} \Bigr) \, [k]_q! \, [n - k]_q! . $$
Chia cho $[k]_q! \, [n - k]_q!$, đa thức này khác đa thức không.
:::

::: lean thm:qan-inversions-of-words
:::

Định lý trả lời phần đầu của @exr:pst-maj-q-binomial. Phần thứ hai nói rằng chỉ số chính có cùng đa thức trên $W(n, k)$, nên các hệ số nhị thức Gauss cũng là Mahon trên các từ.

::: proposition prop:qan-polynomial (Các nhị thức Gauss là đa thức)
Với $0 \le k \le n$, $\binom{n}{k}_q$ là một đa thức theo $q$ có bậc $k (n - k)$. Các hệ số của nó là số nguyên không âm, hạng tử tự do và hệ số cao nhất của nó bằng 1, và hệ số của $q^i$ là số từ trong $W(n, k)$ có $i$ nghịch thế.
:::

::: proof
Theo @thm:qan-inversions-of-words hệ số của $q^i$ đếm các từ có $i$ nghịch thế. Từ duy nhất không có nghịch thế là $0^{n-k} 1^k$, và từ duy nhất có $k (n - k)$ nghịch thế, số lớn nhất có thể, là $1^k 0^{n-k}$.
:::

::: lean prop:qan-polynomial
:::

::: corollary cor:qan-q-to-one (Giá trị tại q = 1)
Tại $q = 1$, $[n]_1 = n$, $[n]_1! = n!$ và $\binom{n}{k}_1 = \binom{n}{k}$.
:::

::: proof
Hai đẳng thức đầu đúng theo từng số hạng. Với đẳng thức thứ ba, tổng các hệ số của $\binom{n}{k}_q$ bằng $|W(n, k)| = \binom{n}{k}$ theo @prop:qan-polynomial.
:::

::: lean cor:qan-q-to-one
:::

## Các quy tắc q-Pascal

Quy tắc Pascal $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ có hai $q$-tương tự. Chúng khác nhau ở lũy thừa của $q$, và trùng nhau tại $q = 1$.

::: theorem thm:qan-pascal (Các quy tắc q-Pascal)
Với $1 \le k \le n - 1$,
$$ \binom{n}{k}_q = \binom{n-1}{k-1}_q + q^k \binom{n-1}{k}_q , $$ {#eq:qan-pascal-1}
$$ \binom{n}{k}_q = q^{n-k} \binom{n-1}{k-1}_q + \binom{n-1}{k}_q . $$ {#eq:qan-pascal-2}
:::

::: proof
Phân loại các từ $u \in W(n, k)$ theo chữ cuối. Nếu $u_n = 1$, chữ cuối không nằm trong nghịch thế nào, và $u_1 \cdots u_{n-1}$ là một từ bất kỳ của $W(n - 1, k - 1)$ với cùng số nghịch thế. Nếu $u_n = 0$, chữ cuối tạo một nghịch thế với mỗi số một trong $k$ số một, và $u_1 \cdots u_{n-1}$ là một từ bất kỳ của $W(n - 1, k)$. Lấy tổng $q^{\operatorname{inv}(u)}$ trên hai loại và dùng @thm:qan-inversions-of-words: ta được @eq:qan-pascal-1. Thay vào đó, phân loại theo chữ đầu. Chữ đầu là 1 tạo một nghịch thế với mỗi số không trong $n - k$ số không, và chữ đầu là 0 không nằm trong nghịch thế nào. Ta được @eq:qan-pascal-2.
:::

::: lean thm:qan-pascal
:::

Cũng có một chứng minh bằng đại số. Rút thừa số chung $[n - 1]_q! / ([k]_q! \, [n - k]_q!)$ ra khỏi vế phải của @eq:qan-pascal-1. Phần còn lại là $[k]_q + q^k [n - k]_q$, bằng $[n]_q$ theo @eq:qan-q-add. Với @eq:qan-pascal-2 dùng $[n]_q = [n - k]_q + q^{n-k} [k]_q$. Mỗi quy tắc, cùng các giá trị biên $\binom{n}{0}_q = \binom{n}{n}_q = 1$, xác định mọi hệ số nhị thức Gauss bằng quy nạp theo $n$.

Quy tắc thứ nhất cho một tam giác giống tam giác Pascal, trong @fig:qan-q-pascal. Mỗi ô là tổng của ô phía trên bên trái và $q^k$ nhân với ô phía trên bên phải. Các ô được tô màu minh họa $\binom{5}{2}_q = \binom{4}{1}_q + q^2 \binom{4}{2}_q$: chuỗi $1122211$ là $1111$ cộng với $11211$ dời sang phải hai vị trí.

::: figure fig:qan-q-pascal {fig=d2-qan-q-pascal width=1.0}
Các hệ số nhị thức Gauss $\binom{n}{k}_q$ với $0 \le k \le n \le 6$. Mỗi ô liệt kê các hệ số của $q^0, q^1, q^2, \dots$ từ trái sang phải, nên $11211$ là $1 + q + 2q^2 + q^3 + q^4$. Các ô được tô màu là một trường hợp của @eq:qan-pascal-1.
:::

Chương trình `Gaussian` của `examples/D2/qbinom` dựng các hàng theo @eq:qan-pascal-1, với các đa thức của `examples/D2/poly`. Phép nhân với $q^j$ dời các hệ số lên $j$ vị trí.

```go file=examples/D2/qbinom/qbinom.go region=pascal
row := []poly.Poly{poly.New(1)} // row 0 of the q-Pascal triangle
for m := 1; m <= n; m++ {
    next := make([]poly.Poly, m+1)
    next[0], next[m] = poly.New(1), poly.New(1)
    for j := 1; j < m; j++ {
        // [m j] = [m-1 j-1] + q^j [m-1 j]
        shifted := poly.Mul(poly.Monomial(1, j), row[j])
        next[j] = poly.Add(row[j-1], shifted)
    }
    row = next
}
```

Các phép thử so sánh mỗi ô với thương @eq:qan-gaussian, tính bằng phép chia đa thức, và với các nghịch thế của mọi từ trong $W(n, k)$, với $n \le 12$.

## Tính đối xứng và tính đơn đỉnh

::: proposition prop:qan-symmetry (Tính đối xứng)
Với $0 \le k \le n$,
$$ \binom{n}{k}_q = \binom{n}{n - k}_q \qquad \text{và} \qquad q^{k(n-k)} \binom{n}{k}_{1/q} = \binom{n}{k}_q . $$ {#eq:qan-symmetry}
:::

::: proof
Đẳng thức thứ nhất đúng vì định nghĩa @eq:qan-gaussian đối xứng theo $k$ và $n - k$. Với đẳng thức thứ hai, viết $\binom{n}{k}_q = \sum_i a_i q^i$, trong đó $a_i$ là số từ trong $W(n, k)$ có $i$ nghịch thế. Phép đảo ngược thứ tự các chữ biến $W(n, k)$ thành chính nó. Một từ có $k(n - k)$ cặp gồm một số 1 và một số 0. Một cặp như vậy là nghịch thế của từ đảo ngược đúng khi cặp tương ứng không phải nghịch thế của $u$, nên $i$ nghịch thế trở thành $k(n - k) - i$. Do đó $a_i = a_{k(n-k)-i}$, chính là đẳng thức thứ hai.
:::

::: lean prop:qan-symmetry
:::

Đẳng thức thứ hai nói rằng các hệ số đọc xuôi và đọc ngược như nhau: đa thức là đối xứng. @fig:qan-coefficients cho thấy các hệ số của $\binom{8}{4}_q$. Chúng tăng đến giữa rồi giảm.

::: figure fig:qan-coefficients {fig=d2-qan-coefficients width=1.0}
Các hệ số của $\binom{8}{4}_q$, từ $q^0$ đến $q^{16}$. Tổng của chúng bằng $\binom{8}{4} = 70$, chúng đọc như nhau theo cả hai chiều, và không bao giờ giảm trước số hạng giữa 8.
:::

Một dãy $a_0, a_1, \dots, a_m$ là [đơn đỉnh]{.idx} khi nó tăng đến một giá trị lớn nhất rồi giảm: có một $j$ với $a_0 \le a_1 \le \dots \le a_j \ge a_{j+1} \ge \dots \ge a_m$. Các hàng hệ số nhị thức là đơn đỉnh, nhờ tỉ số $\binom{n}{k+1} / \binom{n}{k} = (n - k)/(k + 1)$. Không có tỉ số nào như vậy cho các hệ số của một nhị thức Gauss, và các chứng minh đã biết về tính đơn đỉnh của chúng đều dài.

::: theorem thm:qan-unimodal (Định lý Sylvester) {lean="none: Sylvester's theorem needs sl2 representations or O'Hara's proof, long"}
Với $0 \le k \le n$, các hệ số của $\binom{n}{k}_q$ tạo thành một dãy đơn đỉnh.
:::

Ta không chứng minh @thm:qan-unimodal. J. J. Sylvester chứng minh nó năm 1878 [@sylvester1878b] bằng các bất biến của dạng nhị phân. Các chứng minh sau này dùng biểu diễn của một đại số Lie, và K. O'Hara tìm ra một chứng minh bằng các ánh xạ tường minh giữa các phân hoạch năm 1990 [@ohara1990]. @exr:qan-unimodal phác thảo chứng minh bằng đại số tuyến tính. Các phép thử của `examples/D2/qbinom` kiểm tra định lý với $n \le 12$.

::: check chk:qan-gaussian-binomial
1. Tính $\binom{5}{2}_q$ từ @eq:qan-gaussian và từ @eq:qan-pascal-2.
2. Liệt kê các từ của $W(5, 2)$ có 3 nghịch thế.
3. Hệ số của $q$ trong $\binom{n}{k}_q$ bằng bao nhiêu, với $1 \le k \le n - 1$?
:::
