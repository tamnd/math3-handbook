---
title: "Rừng và hợp theo hạng"
source: content/D12-algorithms/05-union-find/02-dsu-rank.md
source_hash: "c1dc8bc8"
translator: agent
reviewed_by: ""
---

D1 giữ mỗi tập dưới dạng một cây có gốc (@alg:union-find). Mỗi phần tử $x$ lưu một nút cha $p(x)$, và gốc $r$ của một cây có $p(r) = r$. Gốc là phần tử đại diện. $\mathrm{MakeSet}(x)$ đặt $p(x) = x$. $\mathrm{Find}(x)$ đi theo các nút cha từ $x$ lên tới gốc. $\mathrm{Union}(x, y)$ tìm hai gốc và làm một gốc thành con của gốc kia. Việc thay đổi một con trỏ này là một phép nối. Các cây cùng nhau là một rừng, và một lần tìm tốn một bước cho mỗi nút trên đường đi của nó.

Một phép nối làm không cẩn thận có thể dựng nên một đường đi. Nối gốc của $\{1, \dots, k\}$ xuống dưới $k + 1$ với $k = 1, \dots, n - 1$, và cây là một đường đi gồm $n$ nút. Khi đó một lần tìm tại nút 1 tốn $n$ bước. D1 treo cây nhỏ hơn xuống dưới cây lớn hơn (@prop:tree-union-size). Mục này dùng một độ đo khác có cùng tác dụng, là hạng, vì hạng hành xử tốt hơn dưới phép nén đường đi trong @sec:dsu-log-star.

## Hợp theo hạng

::: definition def:dsu-rank (Hạng và hợp theo hạng)
Mỗi nút $x$ của một rừng các tập rời nhau có một số nguyên $\mathrm{rank}(x)$. $\mathrm{MakeSet}(x)$ đặt $\mathrm{rank}(x) = 0$. Một phép nối hai gốc $r$ và $s$ với **hợp theo hạng** làm gốc có hạng nhỏ hơn thành con của gốc kia. Nếu $\mathrm{rank}(r) = \mathrm{rank}(s)$, nó làm $s$ thành con của $r$ và cộng 1 vào $\mathrm{rank}(r)$.
:::

::: lean def:dsu-rank
:::

Khi không có nén đường đi, hạng của một nút là chiều cao của cây con của nó. Phép nén đường đi hạ chiều cao nhưng không thay đổi hạng, nên về sau hạng chỉ là một cận trên của chiều cao.

::: algorithm alg:dsu-union (Hợp theo hạng)
Đầu vào: hai phần tử $x$ và $y$ của một rừng các tập rời nhau.

1. đặt $r = \mathrm{Find}(x)$ và $s = \mathrm{Find}(y)$
2. nếu $r = s$: trả về
3. nếu $\mathrm{rank}(r) < \mathrm{rank}(s)$: đổi chỗ $r$ và $s$
4. đặt $p(s) = r$
5. nếu $\mathrm{rank}(r) = \mathrm{rank}(s)$: cộng 1 vào $\mathrm{rank}(r)$
:::

Đây là phép hợp trong Go. Rừng giữ các nút cha và các hạng trong hai mảng độ dài $n$:

```go file=examples/D12/unionfind/forest.go region=union
r, s := f.Find(x), f.Find(y)
if r == s {
    return false
}
if f.rank[r] < f.rank[s] { // the root of smaller rank goes below the other
    r, s = s, r
}
f.parent[s] = r
if f.rank[r] == f.rank[s] {
    f.rank[r]++
}
```

@fig:dsu-forest cho thấy hai phép nối. Một phép nối hai gốc có hạng khác nhau không thay đổi hạng nào, và một phép nối hai gốc có hạng bằng nhau làm gốc mới cao hơn một hạng.

::: figure fig:dsu-forest {fig=d12-dsu-forest width=0.9}
Một rừng trước và sau hai phép hợp theo hạng. Số trong mỗi nút là hạng của nó, các gốc được tô bóng, và hai liên kết mới có màu. Gốc có hạng 1 đi xuống dưới gốc có hạng 2, và không hạng nào thay đổi. Hai gốc có hạng 0 tạo thành một cây có gốc hạng 1.
:::

## Các tính chất của hạng

::: proposition prop:dsu-rank-properties (Các tính chất của hạng)
Làm một dãy thao tác bất kỳ trên $n$ phần tử với hợp theo hạng, có hoặc không có nén đường đi. Khi đó tại mỗi thời điểm:

1. $\mathrm{rank}(x) < \mathrm{rank}(p(x))$ với mỗi nút $x$ không phải là gốc;
2. hạng của một nút không thay đổi sau khi nút đó thôi là gốc, và $\mathrm{rank}(p(x))$ không bao giờ giảm;
3. một gốc có hạng $r$ có ít nhất $2^r$ nút trong cây của nó;
4. $\mathrm{rank}(x) \le \lfloor \log_2 n \rfloor$ với mỗi nút $x$.
:::

::: proof
Hạng chỉ thay đổi ở bước 5 của @alg:dsu-union, và bước đó cộng 1 vào hạng của một gốc. Một nút không phải là gốc thì không bao giờ trở lại làm gốc, nên hạng của nó giữ cố định. Điều này chứng minh nửa đầu của tính chất 2.

Với tính chất 1, dùng quy nạp theo các thao tác. Một phép nối làm $s$ thành con của $r$ với $\mathrm{rank}(s) \le \mathrm{rank}(r)$, và khi hai hạng bằng nhau, $\mathrm{rank}(r)$ tăng thêm 1. Vậy cặp mới thỏa tính chất 1. Hạng của các nút không phải gốc khác không thay đổi, và các nút cha chỉ tăng hạng. Phép nén đường đi trong @sec:dsu-log-star đổi $p(x)$ thành một tổ tiên của $p(x)$. Theo tính chất 1 dọc theo đường đi, tổ tiên đó có hạng lớn hơn $p(x)$. Điều này chứng minh tính chất 1 và nửa sau của tính chất 2.

Với tính chất 3, phép nén đường đi không thay đổi tập nào, nên cây của một gốc chứa tập của gốc đó. Một gốc mới có hạng 0 và 1 nút. Một phép nối các gốc có hạng $a > b$ giữ hạng $a$ và thêm nút. Một phép nối hai gốc có hạng $r - 1$ cho hạng $r$ và ít nhất $2^{r-1} + 2^{r-1} = 2^r$ nút. Tính chất 4 suy ra từ đó, vì một nút có hạng $r$ đã có ít nhất $2^r$ nút trong cây của nó khi nó là gốc, và $2^r \le n$.
:::

::: lean prop:dsu-rank-properties
:::

Tính chất 1 làm mỗi đường đi tìm leo qua các hạng tăng thực sự, và tính chất 4 chặn các hạng. Vậy một lần tìm không có nén thăm nhiều nhất $\lfloor \log_2 n \rfloor + 1$ nút, và $m$ thao tác tốn $O(m \log n)$. @exr:dsu-log-path dựng một rừng trong đó một lần tìm tốn $\log_2 n + 1$ bước, nên cận này là chặt khi không có nén.

Bổ đề tiếp theo đếm các nút của mỗi hạng. Nó là nền tảng của mọi cận với nén đường đi.

::: lemma lem:dsu-rank-count (Ít nút có hạng cao)
Tại mỗi thời điểm, có nhiều nhất $n / 2^r$ nút có hạng $r$.
:::

::: proof
So sánh rừng $F$ với rừng $F'$ mà cùng các thao tác đó dựng nên khi không có nén đường đi. Một phép nối chỉ phụ thuộc vào hai gốc và hạng của chúng. Phép nén đường đi không thay đổi gốc cũng như hạng, nên $F$ và $F'$ làm cùng các phép nối và có cùng các hạng.

Trong $F'$, một nút chỉ thay đổi cây con của nó khi nó là gốc, và khi đó cây con chỉ lớn lên. Khi một nút $x$ nhận hạng $r$, nó là một gốc có ít nhất $2^r$ nút, theo tính chất 3. Vậy tại mỗi thời điểm về sau, cây con của $x$ trong $F'$ có ít nhất $2^r$ nút.

Lấy hai nút khác nhau $x$ và $y$ có hạng $r$ tại một thời điểm. Không nút nào là tổ tiên của nút kia trong $F'$, vì hạng tăng thực sự dọc theo mỗi đường đi. Vậy các cây con của chúng trong $F'$ rời nhau. Có tất cả $n$ nút, nên có nhiều nhất $n / 2^r$ cây con rời nhau có ít nhất $2^r$ nút.
:::

::: lean lem:dsu-rank-count
:::

::: check chk:dsu-rank
1. Bắt đầu từ $\{1\}, \dots, \{8\}$ và làm $\mathrm{Union}(1, 2)$, $\mathrm{Union}(3, 4)$, $\mathrm{Union}(1, 3)$ và $\mathrm{Union}(5, 1)$ theo hạng, với gốc của đối số thứ nhất làm $r$ khi hạng bằng nhau. Hạng của các gốc là bao nhiêu?
2. Một gốc có hạng 3 có thể có đúng 9 nút không? Nó có thể có 7 nút không?
3. Với $n = 1000$, hạng lớn nhất là bao nhiêu, và có nhiều nhất bao nhiêu nút có hạng 5?
:::
