---
title: "Định lý Turán"
source: content/D3-graph-theory/08-turan/02-tur-turan.md
source_hash: "3d0d17a5"
translator: agent
reviewed_by: ""
---

Đồ thị cực trị của Mantel có hai phần. Để tránh $K_{r+1}$, ta lấy $r$ phần.

## Đồ thị Turán

::: definition def:tur-complete-multipartite (Đồ thị đa phần đầy đủ)
Một đồ thị là một **đồ thị đa phần đầy đủ** nếu tập đỉnh của nó có một phân hoạch thành các tập độc lập, gọi là các phần, sao cho hai đỉnh bất kỳ ở hai phần khác nhau đều kề nhau. Với $r$ phần, nó là một [đồ thị $r$-phần đầy đủ]{.idx}, và với các kích thước phần $n_1, \dots, n_r$ ta viết nó là $K_{n_1, \dots, n_r}$.
:::

::: lean def:tur-complete-multipartite
:::

::: definition def:tur-turan-graph (Đồ thị Turán)
Cho $n \ge 0$ và $r \ge 1$. **Đồ thị Turán** $T_r(n)$ là đồ thị $r$-phần đầy đủ trên $n$ đỉnh mà các kích thước phần chênh nhau nhiều nhất 1. Số cạnh của nó là $t_r(n)$.
:::

::: lean def:tur-turan-graph
:::

Viết $n = qr + s$ với $0 \le s < r$. Khi đó $T_r(n)$ có $s$ phần kích thước $q + 1$ và $r - s$ phần kích thước $q$. Nếu $n < r$, một số phần là rỗng và $T_r(n) = K_n$. @fig:tur-turan-graph cho ba đồ thị Turán trên mười đỉnh. Đồ thị $T_2(n)$ là đồ thị Mantel $K_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$.

::: figure fig:tur-turan-graph {fig=d3-tur-turan-graph width=1.0}
Các đồ thị Turán trên mười đỉnh với hai, ba và bốn phần. Nhiều phần hơn cho nhiều cạnh hơn: $t_2(10) = 25$, $t_3(10) = 33$ và $t_4(10) = 37$.
:::

::: proposition prop:tur-edge-count (Đồ thị Turán)
1. $T_r(n)$ không có $K_{r+1}$.
2. $t_r(n) = \binom{n}{2} - s \binom{q+1}{2} - (r - s) \binom{q}{2}$, và $t_r(n) \le \left(1 - \frac{1}{r}\right) \frac{n^2}{2}$, với đẳng thức khi $r$ chia hết $n$.
3. Trong các đồ thị $r$-phần đầy đủ trên $n$ đỉnh, cho phép có phần rỗng, $T_r(n)$ có nhiều cạnh nhất, và mọi đồ thị khác đều có ít cạnh hơn.
:::

::: proof
1. Một clique có nhiều nhất một đỉnh trong mỗi phần, vì mỗi phần là độc lập. Vậy nó có nhiều nhất $r$ đỉnh.

2. Các cạnh là các cặp đỉnh không nằm trong cùng một phần, điều này cho công thức. Với các kích thước phần $n_1, \dots, n_r$, số cạnh là $\frac{1}{2}\big(n^2 - \sum_i n_i^2\big)$. Theo Cauchy-Schwarz, $\sum_i n_i^2 \ge n^2/r$, với đẳng thức khi mọi $n_i = n/r$.

3. Cho hai phần có kích thước $a \ge b + 2$. Chuyển một đỉnh từ phần kích thước $a$ sang phần kích thước $b$. Đỉnh đó mất $b$ láng giềng và được thêm $a - 1$, nên số cạnh tăng thêm $a - 1 - b \ge 1$. Vậy một đồ thị $r$-phần đầy đủ có nhiều cạnh nhất có các kích thước phần chênh nhau nhiều nhất 1. Các kích thước này được xác định bởi $n$ và $r$, nên đồ thị đó là $T_r(n)$.
:::

::: lean prop:tur-edge-count
:::

## Định lý Turán

::: theorem thm:tur-turan (Định lý Turán)
Cho $r \ge 1$. Một đồ thị trên $n$ đỉnh không có $K_{r+1}$ có nhiều nhất $t_r(n)$ cạnh. Vậy $\operatorname{ex}(n, K_{r+1}) = t_r(n) \le \left(1 - \frac{1}{r}\right) \frac{n^2}{2}$.
:::

::: lean thm:tur-turan
:::

Với $r = 2$, đây là định lý Mantel, vì $t_2(n) = \lfloor n^2/4 \rfloor$.

::: proof
Quy nạp theo $n$. Nếu $n \le r$ thì $t_r(n) = \binom{n}{2}$ và không có gì phải chứng minh. Cho $n > r$, và cho $G$ không có $K_{r+1}$ và có số cạnh lớn nhất trong các đồ thị như vậy trên $n$ đỉnh. Khi đó $G$ chứa một $K_r$. Thật vậy, $G$ không đầy đủ. Nếu ta thêm một cạnh còn thiếu, ta được một $K_{r+1}$, và nó phải chứa cạnh mới. Các $r - 1$ đỉnh còn lại của nó cùng một đầu mút của cạnh mới tạo thành một $K_r$ trong $G$.

Cho $A$ là tập đỉnh của một $K_r$ trong $G$. Một đỉnh nằm ngoài $A$ có nhiều nhất $r - 1$ láng giềng trong $A$, nếu không nó sẽ tạo với $A$ một $K_{r+1}$. Đồ thị $G - A$ có $n - r$ đỉnh và không có $K_{r+1}$. Vậy
$$ e(G) \le \binom{r}{2} + (n - r)(r - 1) + t_r(n - r) . $$
Bây giờ bỏ một đỉnh khỏi mỗi phần của $T_r(n)$. Các đỉnh bị bỏ tạo thành một $K_r$, mỗi đỉnh khác kề với $r - 1$ đỉnh trong số đó, và phần còn lại là $T_r(n - r)$. Vậy vế phải bằng $t_r(n)$.
:::

Chứng minh cho thấy một đồ thị cực trị chứa một $K_r$ mà các đỉnh được nối với phần còn lại như trong $T_r(n)$. Cẩn thận hơn, nó cho thấy $T_r(n)$ là đồ thị cực trị duy nhất (@exr:tur-turan-unique). Cách chứng minh thứ hai cho ngay tính duy nhất.

## Phép đối xứng hóa Zykov

::: definition def:tur-symmetrization (Phép đối xứng hóa Zykov)
Cho $u$ và $v$ là hai đỉnh không kề nhau của một đồ thị $G$. **Phép đối xứng hóa Zykov** $u$ theo $v$ bỏ mọi cạnh tại $u$, và nối $u$ với mọi láng giềng của $v$. Khi đó $u$ và $v$ có cùng các láng giềng.
:::

::: lean def:tur-symmetrization
:::

@fig:tur-symmetrization cho một bước. Hai điều làm cho nó hữu ích. Thứ nhất, bước này thay đổi số cạnh một lượng $\deg v - \deg u$, vì $u$ không phải là láng giềng của $v$. Thứ hai, nó không tạo ra clique mới. Một clique của đồ thị mới chứa $u$ thì không chứa $v$, vì $u$ và $v$ không kề nhau. Đặt $v$ vào chỗ của $u$, ta được một clique của $G$ có cùng kích thước.

::: figure fig:tur-symmetrization {fig=d3-tur-symmetrization width=0.75}
Một bước của phép đối xứng hóa Zykov. (a) Các đỉnh $u$ và $v$ không kề nhau, và $\deg u = 1 < 3 = \deg v$. (b) Đỉnh $u$ bỏ cạnh tới $d$ và trở thành một bản sao của $v$. Đồ thị vẫn không có tam giác, và nó có thêm hai cạnh.
:::

::: theorem thm:tur-turan-unique (Đồ thị cực trị là duy nhất)
Cho $r \ge 1$. Mọi đồ thị trên $n$ đỉnh không có $K_{r+1}$ và có $t_r(n)$ cạnh đều đẳng cấu với $T_r(n)$.
:::

::: proof
Cho $G$ không có $K_{r+1}$ và có nhiều cạnh nhất trong các đồ thị như vậy trên $n$ đỉnh. Theo @thm:tur-turan, mọi đồ thị trong phát biểu đều là một đồ thị như vậy. Ta chỉ ra rằng “bằng nhau hoặc không kề nhau” là một quan hệ tương đương trên các đỉnh của nó. Quan hệ này có tính phản xạ và đối xứng. Giả sử nó không bắc cầu. Khi đó có các đỉnh $x$, $y$, $z$ với $y$ không kề $x$ cũng không kề $z$, nhưng $x$ kề $z$.

Nếu $\deg y < \deg x$, phép đối xứng hóa $y$ theo $x$ cho một đồ thị không có $K_{r+1}$ và có nhiều cạnh hơn, điều không thể xảy ra. Tương tự, $\deg y \ge \deg z$. Bây giờ đối xứng hóa $x$ theo $y$, rồi $z$ theo $y$. Bước thứ nhất bỏ cạnh $xz$, nên bước thứ hai bỏ $\deg z - 1$ cạnh. Số cạnh thay đổi một lượng
$$ (\deg y - \deg x) + (\deg y - \deg z + 1) \ge 1 , $$
lại là một mâu thuẫn.

Vậy các lớp của quan hệ là các tập độc lập, và hai đỉnh bất kỳ ở hai lớp khác nhau đều kề nhau: $G$ là đồ thị đa phần đầy đủ. Nó không có $K_{r+1}$, nên nó có nhiều nhất $r$ phần. Theo @prop:tur-edge-count, nó là $T_r(n)$. Điều này chứng minh lại định lý Turán, và cho thấy mọi đồ thị không có $K_{r+1}$ và có $t_r(n)$ cạnh đều là $T_r(n)$.
:::

::: lean thm:tur-turan-unique
:::

Chứng minh này là một thuật toán, nếu ta chạy các bước trên một đồ thị bất kỳ không có $K_{r+1}$. Mỗi bước thêm ít nhất một cạnh, nên vòng lặp dừng sau nhiều nhất $\binom{n}{2}$ bước.

::: algorithm alg:tur-symmetrization (Phép đối xứng hóa Zykov)
Đầu vào: một đồ thị $G$ trên $n$ đỉnh không có $K_{r+1}$.

1. khi còn có $x, y, z$ với $x z \in E$ và $x y, y z \notin E$: nếu $\deg y < \deg x$, đối xứng hóa $y$ theo $x$; ngược lại nếu $\deg y < \deg z$, đối xứng hóa $y$ theo $z$; ngược lại đối xứng hóa $x$ theo $y$ và $z$ theo $y$
2. bây giờ $G$ là đồ thị đa phần đầy đủ với nhiều nhất $r$ phần; khi nó còn ít hơn $r$ phần và có một phần chứa hai đỉnh, chuyển một đỉnh sang một phần mới
3. khi còn hai phần có kích thước $a \ge b + 2$, chuyển một đỉnh từ phần lớn hơn sang phần nhỏ hơn
4. trả về $G$, chính là $T_r(n)$
:::

Trong `examples/D3/extremal`, hàm `Symmetrize` chạy thuật toán này. Vòng lặp chính của nó là bước 1:

```go file=examples/D3/extremal/extremal.go region=symmetrize
for {
    x, y, z := triple(adj) // y is adjacent to neither x nor z, and x is adjacent to z
    if y < 0 {
        break
    }
    switch {
    case deg[y] < deg[x]:
        clone(y, x)
    case deg[y] < deg[z]:
        clone(y, z)
    default:
        clone(x, y)
        clone(z, y)
    }
    steps = append(steps, m)
}
```

Phép kiểm thử bắt đầu từ các đồ thị ngẫu nhiên không có $K_{r+1}$ với $n \le 11$ và $r \le 4$. Nó kiểm tra rằng mỗi bước thêm một cạnh và kết quả là $T_r(n)$, nên nó kiểm tra định lý Turán trên mỗi đồ thị.

::: check chk:tur-turan
1. Tính $t_3(7)$ và $t_4(7)$ từ công thức.
2. Chứng minh rằng $t_r(n) - t_r(n-1) = n - \lceil n/r \rceil$.
3. Vì sao không thể dùng phép đối xứng hóa $u$ theo $v$ khi $u$ và $v$ kề nhau?
:::
