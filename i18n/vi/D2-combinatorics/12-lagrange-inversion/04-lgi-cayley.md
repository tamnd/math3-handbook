---
title: Lại công thức Cayley
source: content/D2-combinatorics/12-lagrange-inversion/04-lgi-cayley.md
source_hash: "1acc5078"
translator: agent
reviewed_by: ""
---

D1 đã chứng minh rằng có $n^{n-2}$ cây trên $[n]$ bằng một song ánh, mã Prüfer. Chương 8 đã tìm ra phương trình $T = x \, e^T$ cho các cây có gốc từ phép dựng tập hợp, nhưng lấy số lượng của chúng từ D1. Mục này đếm các cây, các rừng với các gốc cho trước và các cây với bậc cho trước từ công thức của Lagrange và bổ đề vòng, không dùng song ánh nào đến $[n]^{n-2}$.

## Cây có gốc được gán nhãn và rừng

Một **cây có gốc được gán nhãn** trên $[n]$ là một cây có tập đỉnh $[n]$ với một đỉnh được đánh dấu làm gốc. Theo @thm:lbl-tree-equation, hàm sinh mũ $T(x) = \sum_n t_n x^n/n!$ của chúng thỏa mãn $T = x \, e^T$, nên $\phi(w) = e^w$. Chứng minh của phương trình trong Chương 8 chỉ dùng phép dựng tập hợp.

::: theorem thm:lgi-rooted-labelled (Cây có gốc được gán nhãn) {lean="none: rests on Lagrange inversion"}
Với $n \ge 1$, có $n^{n-1}$ cây có gốc được gán nhãn trên $[n]$.
:::

::: proof
Theo @thm:lgi-lagrange-inversion với $\phi(w) = e^w$,
$$ \frac{t_n}{n!} = [x^n] \, T = \frac{1}{n} [w^{n-1}] \, e^{nw} = \frac{1}{n} \cdot \frac{n^{n-1}}{(n - 1)!} = \frac{n^{n-1}}{n!} . $$
:::

::: theorem thm:lgi-cayley (Công thức Cayley) {lean="none: Mathlib has no Cayley formula; rests on the rooted count"}
Với $n \ge 1$, có $n^{n-2}$ cây trên $[n]$.
:::

::: proof
Mỗi cây trên $[n]$ có $n$ cách chọn gốc, và mỗi cách chọn cho một cây có gốc khác nhau. Vậy số cây là $n^{n-1}/n = n^{n-2}$.
:::

Một rừng có gốc trên $[n]$ là một tập các cây có gốc được gán nhãn mà các tập đỉnh của chúng chia $[n]$ thành các phần. Các gốc của rừng là các gốc của các cây của nó.

::: theorem thm:lgi-forests (Rừng với các gốc cho trước) {lean="none: rests on Lagrange inversion"}
Cho $1 \le k \le n$. Số rừng có gốc trên $[n]$ gồm $k$ cây là $\binom{n}{k} \, k \, n^{n-k-1}$. Số rừng có gốc trên $[n]$ có các gốc là $1, 2, \dots, k$ là $k \, n^{n-k-1}$.
:::

::: proof
Một rừng gồm $k$ cây là một tập gồm $k$ cây có gốc, nên các rừng có chuỗi $T^k/k!$, theo phép dựng tập hợp của Chương 8 với đúng $k$ phần tử. Theo @thm:lgi-lagrange-powers,
$$ n! \, [x^n] \frac{T^k}{k!} = \frac{n!}{k!} \cdot \frac{k}{n} [w^{n-k}] \, e^{nw} = \frac{n!}{k!} \cdot \frac{k}{n} \cdot \frac{n^{n-k}}{(n - k)!} = \binom{n}{k} \, k \, n^{n-k-1} . $$
Một hoán vị của $[n]$ biến một tập $k$ gốc thành một tập khác thì biến các rừng có tập gốc thứ nhất thành các rừng có tập gốc thứ hai. Vậy mỗi tập trong $\binom{n}{k}$ tập gốc có cùng số rừng, là $k \, n^{n-k-1}$.
:::

Với $k = 1$, các rừng có gốc 1 là các cây trên $[n]$, và định lý lại cho công thức Cayley một lần nữa. Với $k = n$, nó cho một rừng duy nhất gồm $n$ đỉnh đơn lẻ. @fig:lgi-forests cho thấy trường hợp $n = 4$ và $k = 2$. Tổng theo $k$ của số đếm thứ nhất là $(n + 1)^{n-1}$, số rừng có gốc của Chương 8.

::: figure fig:lgi-forests {fig=d2-lgi-forests width=1.0}
$2 \cdot 4^{1} = 8$ rừng có gốc trên $\{1, 2, 3, 4\}$ với các gốc 1 và 2, được vẽ bằng hình vuông. Trong bốn rừng ở hàng thứ nhất, 3 và 4 đều là con của các gốc. Ở hàng thứ hai, một trong hai đỉnh treo dưới đỉnh kia. Mỗi rừng cho mỗi đỉnh không phải gốc một đỉnh cha, và $3 \cdot 3 - 1 = 8$ cách chọn cha không tạo ra chu trình.
:::

## Cây với bậc cho trước

Bậc của một đỉnh trong một cây đếm mọi đỉnh kề của nó. Một cây trên $[n]$ có $n - 1$ cạnh, nên các bậc $d_1, \dots, d_n$ có tổng $2n - 2$, và mỗi $d_i \ge 1$ với $n \ge 2$.

::: theorem thm:lgi-labelled-degrees (Cây với bậc cho trước) {lean="none: needs Prüfer codes, long"}
Cho $n \ge 2$, và cho $d_1, \dots, d_n \ge 1$ là các số nguyên có tổng $2n - 2$. Số các cây trên $[n]$ trong đó đỉnh $i$ có bậc $d_i$ với mỗi $i$ là
$$ \frac{(n - 2)!}{(d_1 - 1)! \, (d_2 - 1)! \cdots (d_n - 1)!} = \binom{n - 2}{d_1 - 1, \dots, d_n - 1} . $$ {#eq:lgi-labelled-degrees}
:::

::: proof
Lấy $n$ làm gốc, và đặt $k = d_n$ và $c_i = d_i - 1$ với $i < n$. Trong cây có gốc, đỉnh $i < n$ có $c_i$ con và $n$ có $k$ con. Bỏ $n$ đi. Phần còn lại là một rừng có gốc trên $[n - 1]$ gồm $k$ cây, trong đó mỗi $i$ có $c_i$ con. Ngược lại, một rừng như vậy cùng một đỉnh mới $n$ nối với $k$ gốc của nó cho một cây với các bậc $d_i$. Vậy ta đếm các rừng này.

Đặt một thứ tự trên các con của mỗi đỉnh và trên $k$ cây. Mỗi rừng cho $k! \, c_1! \cdots c_{n-1}!$ dãy gồm $k$ cây phẳng có các nút mang nhãn $1, \dots, n - 1$. Một rừng phẳng được gán nhãn như vậy được xác định bởi danh sách $\sigma$ các nhãn của nó theo thứ tự trước, vì khi đó từ $c_{\sigma_1} \cdots c_{\sigma_{n-1}}$ cho hình dạng, theo @prop:lgi-lukasiewicz. Một danh sách $\sigma$ là thứ tự trước của một rừng khi và chỉ khi từ này là một từ của rừng.

Các chữ $c_i - 1$ có tổng $(n - 1 - k) - (n - 1) = -k$. Vậy theo @prop:lgi-lukasiewicz, với mỗi danh sách trong $(n - 1)!$ danh sách $\sigma$, có đúng $k$ trong $n - 1$ phép quay của nó là thứ tự trước của rừng. Các phép quay của một danh sách là các danh sách khác nhau, nên phép đếm cặp trong chứng minh của @thm:lgi-plane-trees-degrees cho $k \, (n - 1)!/(n - 1) = k \, (n - 2)!$ thứ tự trước. Chia cho $k! \, c_1! \cdots c_{n-1}!$ và dùng $(k - 1)! = (d_n - 1)!$.
:::

Công thức là hệ số đa thức của D1, nên số cây với bậc cho trước bằng số từ có $d_i - 1$ chữ $i$. Một từ như vậy là mã Prüfer của cây, như @exr:tree-degree-sequence của D1 cho thấy. Lấy tổng trên mọi bậc, định lý đa thức cho
$$ \sum_{T} x_1^{\deg 1} \cdots x_n^{\deg n} = x_1 x_2 \cdots x_n \, (x_1 + \dots + x_n)^{n-2} , $$
trong đó $T$ chạy qua các cây trên $[n]$, và $x_i = 1$ lại cho $n^{n-2}$. Hàm Go `LabelledDegrees` tính @eq:lgi-labelled-degrees. Phép kiểm thử của nó giải mã mọi $n^{n-2}$ mã Prüfer với $n \le 7$ bằng `examples/D1/pruefer`, đếm các cây của mỗi dãy bậc, và so sánh các số đếm với công thức.

```go file=examples/D2/lagrange/lagrange.go region=degrees
a := new(big.Int).MulRange(1, int64(n-2)) // (n-2)!
for _, x := range d {
    a.Quo(a, new(big.Int).MulRange(1, int64(x-1)))
}
```

::: check chk:lgi-cayley
1. Có bao nhiêu cây có gốc được gán nhãn trên $[5]$, và bao nhiêu cây?
2. Có bao nhiêu rừng có gốc trên $[5]$ có các gốc 1 và 2? Có bao nhiêu rừng có đúng hai cây?
3. Có bao nhiêu cây trên $[6]$ có các bậc $3, 3, 1, 1, 1, 1$?
:::
