---
title: "Đếm điểm"
source: content/G7-algebraic-varieties/02-projective-varieties/08-pvar-computing.md
source_hash: "ed3fdf42"
translator: agent
reviewed_by: ""
---

## Các điểm trên một trường hữu hạn

Trên một trường hữu hạn ta có thể đếm các điểm của mọi đa tạp. Cho $\mathbb{F}_q$ là trường có $q$ phần tử. Nó không đóng đại số, nên các định lý cần các không điểm, như @thm:pvar-nullstellensatz, không đúng trên nó. Định nghĩa của không gian xạ ảnh và đại số tuyến tính thì vẫn đúng.

::: proposition prop:pvar-count-space (Các điểm của không gian xạ ảnh)
$\mathbb{P}^n(\mathbb{F}_q)$ có
$$ 1 + q + q^2 + \dots + q^n = \frac{q^{n + 1} - 1}{q - 1} $$ {#eq:pvar-count-space}
điểm. Nói riêng, một đường thẳng có $q + 1$ điểm và mặt phẳng có $q^2 + q + 1$ điểm.
:::

::: proof
Ta đếm hai lần. Thứ nhất, có $q^{n + 1} - 1$ vectơ khác không trong $\mathbb{F}_q^{n + 1}$. Mỗi điểm $[a]$ có $q - 1$ vectơ tọa độ $\lambda a$ với $\lambda \ne 0$. Điều này cho thương ở vế phải.

Thứ hai, như trong @eq:pvar-cells, không gian xạ ảnh là hợp rời của các không gian afin có các số chiều $n, n - 1, \dots, 0$. Các điểm của mảnh có số chiều $m$ là $[0 : \dots : 0 : 1 : a_1 : \dots : a_m]$ với $a_i$ trong $\mathbb{F}_q$, và có $q^m$ điểm như vậy. Điều này cho tổng ở vế trái.
:::

::: lean prop:pvar-count-space
:::

Với $q = 2$ mặt phẳng có $7$ điểm. Nó cũng có $7$ đường thẳng, vì một đường thẳng được cho bởi các hệ số $[a : b : c]$ của phương trình của nó, sai khác một thừa số. Mỗi đường thẳng có $3$ điểm, và ba đường thẳng đi qua mỗi điểm (@fig:pvar-fano).

::: figure fig:pvar-fano {fig=g7-pvar-fano width=0.5}
Bảy điểm và bảy đường thẳng của $\mathbb{P}^2(\mathbb{F}_2)$. Nhãn $110$ nghĩa là $[1 : 1 : 0]$. Ba vectơ trên mỗi đường thẳng có tổng $0$. Một trong các đường thẳng được vẽ như một đường tròn.
:::

Hình này được gọi là *mặt phẳng Fano*. Đường tròn là đường thẳng $x + y + z = 0$.

## Các điểm của một đường conic

Một đường conic trên $\mathbb{F}_q$ có bao nhiêu điểm? Đường conic $xz = y^2$ có $q + 1$ điểm, vì @prop:pvar-conic-line đúng trên mọi trường. @thm:pvar-quadrics không chuyển con số này sang các đường conic hạng $3$ khác trên $\mathbb{F}_q$, vì chứng minh của nó lấy các căn bậc hai.

::: proposition prop:pvar-count-conic (Các điểm của một đường conic hạng 3) {lean="none: Mathlib has the number of solutions of quadratic equations over finite fields only through Gauss sums, not the q + 1 points of a conic in P^2"}
Cho $q$ lẻ, và cho $Q(x, y, z)$ là một dạng bậc $2$ và hạng $3$ trên $\mathbb{F}_q$. Khi đó đường conic $Q = 0$ có đúng $q + 1$ điểm trong $\mathbb{P}^2(\mathbb{F}_q)$.
:::

::: proof
*Có một điểm.* Dạng chéo của một ma trận đối xứng tồn tại trên mọi trường có đặc số khác $2$ (A2, @thm:form-orthogonal-basis). Vậy cho $Q = ax^2 + by^2 + cz^2$ với $a, b, c \ne 0$. Ta tìm một không điểm với $z = 1$, tức là $ax^2 = -c - by^2$. Các bình phương trong $\mathbb{F}_q$ là $0$ và một nửa của $q - 1$ phần tử khác không, nên có $(q + 1)/2$ bình phương. Khi đó $ax^2$ nhận $(q + 1)/2$ giá trị, và $-c - by^2$ nhận $(q + 1)/2$ giá trị. Tổng cộng đó là $q + 1$ giá trị trong một tập có $q$ phần tử. Vậy hai vế có một giá trị chung.

*Các đường thẳng đi qua điểm này.* Đổi tọa độ sao cho điểm đó là $p = [1 : 0 : 0]$. Khi đó $Q$ không có số hạng $x^2$, và
$$ Q = x\,\ell(y, z) + g(y, z) $$ {#eq:pvar-through-point}
với một dạng tuyến tính $\ell$ và một dạng $g$ bậc $2$. Nếu $\ell = 0$ thì $Q$ không chứa $x$, và hạng của nó nhiều nhất là $2$. Vậy $\ell \ne 0$. Với mỗi $[b : c] \in \mathbb{P}^1(\mathbb{F}_q)$ lấy đường thẳng đi qua $p$ và $[0 : b : c]$. Đó là $q + 1$ đường thẳng đi qua $p$. Các điểm của đường thẳng khác $p$ là $[t : b : c]$ với $t \in \mathbb{F}_q$. Nếu $\ell(b, c) \ne 0$ thì có đúng một $t$ thỏa mãn $t\,\ell(b, c) + g(b, c) = 0$. Điều này xảy ra với $q$ trong số các đường thẳng.

Với đường thẳng cuối cùng $\ell(b, c) = 0$, và nó chứa một điểm thứ hai của đường conic chỉ khi $g(b, c) = 0$. Nhưng khi đó $\ell$ và $g$ có không điểm chung $[b : c]$, nên $\ell$ là ước của $g$. Do đó $Q = \ell \cdot (x + m)$ với một dạng tuyến tính $m$, và hạng nhiều nhất là $2$. Vậy đường thẳng cuối cùng không chứa điểm thứ hai nào, và đường conic có $1 + q$ điểm.
:::

Đường thẳng cuối cùng trong chứng minh là tiếp tuyến tại $p$. Các dạng có hạng thấp hơn có các số điểm khác.

- Hạng $1$: một đường thẳng kép, với $q + 1$ điểm.
- Hạng $2$, có một phân tích thành nhân tử trên $\mathbb{F}_q$: hai đường thẳng có một điểm chung, nên có $2(q + 1) - 1 = 2q + 1$ điểm.
- Hạng $2$, không có phân tích thành nhân tử nào trên $\mathbb{F}_q$: trong các tọa độ thích hợp $Q = a(y^2 - ez^2)$, trong đó $e$ không là một bình phương. Điểm duy nhất là $[1 : 0 : 0]$.

@exr:pvar-conics-f5 tìm xem mỗi trường hợp xảy ra bao nhiêu lần với $q = 5$.

## Hai chương trình

Chương trình thứ nhất tìm đường conic của @prop:pvar-five-points từ năm phương trình tuyến tính cho sáu hệ số của nó. Theo quy tắc Cramer, các định thức con cỡ $5$ của ma trận, với các dấu luân phiên, là một nghiệm. Chúng không cùng bằng $0$ khi và chỉ khi năm phương trình là độc lập.

::: algorithm alg:pvar-conic (Đường conic đi qua năm điểm)
Đầu vào: năm điểm của $\mathbb{P}^2$ với các tọa độ nguyên. Đầu ra: các hệ số của $x^2, xy, y^2, xz, yz, z^2$ trong dạng $Q$ triệt tiêu tại các điểm, hoặc câu trả lời rằng $Q$ không duy nhất.

1. Viết ma trận với hàng $(x^2, xy, y^2, xz, yz, z^2)$ cho mỗi điểm.
2. Với $j = 0, \dots, 5$ cho $q_j$ là $(-1)^j$ nhân với định thức bỏ đi cột $j$. Đếm các cột từ $0$.
3. Nếu mọi $q_j$ bằng $0$ thì dạng không duy nhất. Nếu không, chia cho ước chung lớn nhất.
:::

```go file=examples/G7/projective/projective.go region=conic
g := 0
for j := range q { // the minor without the column j, with its sign
    var rows [][]int
    for _, p := range pts {
        rows = append(rows, without(monomials(p), j))
    }
    q[j] = det(rows)
    if j%2 == 1 {
        q[j] = -q[j]
    }
    g = gcd(g, q[j])
}
if g == 0 {
    return q, false // the five conditions are dependent
}
for j := range q {
    q[j] /= g
}
```

Với các điểm của @ex:pvar-five-points chương trình trả về $3xy + yz - 4xz$, sai khác dấu. Theo @prop:pvar-five-points, với năm điểm khác nhau, dạng không duy nhất chỉ khi bốn trong số chúng nằm trên một đường thẳng.

Chương trình thứ hai đếm các điểm. Nó lấy mỗi điểm một lần, qua vectơ tọa độ có phần tử khác không đầu tiên là $1$, như trong cách đếm thứ hai của @prop:pvar-count-space.

::: algorithm alg:pvar-count (Các điểm trên $\mathbb{F}_p$)
Đầu vào: một số $n$, một số nguyên tố $p$, và một dạng $f$ theo $n + 1$ biến với các hệ số nguyên. Đầu ra: số không điểm của $f$ trong $\mathbb{P}^n(\mathbb{F}_p)$.

1. Với mỗi vị trí $i = 0, \dots, n$ lấy các vectơ $(0, \dots, 0, 1, *, \dots, *)$ với phần tử $1$ ở vị trí $i$.
2. Chạy qua $p^{n - i}$ cách chọn các phần tử sau vị trí $i$, và đếm các cách với $f \equiv 0 \pmod p$.
:::

Với $f = 0$ thuật toán đếm cả không gian. Hai dòng đầu của bảng khớp với hai mệnh đề.

| $p$ | $3$ | $5$ | $7$ | $11$ |
|---|---|---|---|---|
| số điểm của $\mathbb{P}^2(\mathbb{F}_p)$ | $13$ | $31$ | $57$ | $133$ |
| số điểm của $xz = y^2$ | $4$ | $6$ | $8$ | $12$ |
| số điểm của $3xy + yz - 4xz = 0$ | $7$ | $6$ | $8$ | $12$ |

Trong dòng cuối có một con số khác: với $p = 3$ đường conic có $7$ điểm chứ không phải $4$. Ở đây hạng là $2$: $3xy + yz - 4xz \equiv z(y - x) \pmod 3$ là một cặp đường thẳng, với $2 \cdot 3 + 1 = 7$ điểm.

::: check chk:pvar-computing
1. $\mathbb{P}^3(\mathbb{F}_2)$ có bao nhiêu điểm, và một mặt phẳng trong đó có bao nhiêu điểm?
2. Có bao nhiêu điểm của $xz = y^2$ trên $\mathbb{F}_7$ nằm trong mảnh $x \ne 0$?
3. Trên $\mathbb{F}_3$, $x^2 + y^2 = 0$ có bao nhiêu điểm trong mặt phẳng, và $x^2 - y^2 = 0$ có bao nhiêu điểm?
:::
