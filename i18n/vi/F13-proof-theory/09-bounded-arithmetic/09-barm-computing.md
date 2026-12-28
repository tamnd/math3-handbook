---
title: "Tính toán"
source: content/F13-proof-theory/09-bounded-arithmetic/09-barm-computing.md
source_hash: "d6da3845"
translator: agent
reviewed_by: ""
---

“Số bước nhiều nhất là một đa thức” là một khẳng định mà ta kiểm thử được. Các chương trình trong mục này thực hiện các phép đệ quy bị chặn, đếm số bước, và đọc lớp của một công thức. Chúng nằm trong `examples/F13/bounded`.

## Đệ quy với một bộ đếm

::: algorithm alg:barm-recursion (Đệ quy bị chặn với một bộ đếm) {lean="none: chương trình trong examples/F13/bounded kiểm tra thuật toán này bằng các phép kiểm thử"}
Đầu vào: các hàm $g$, $h$, $k$, các số $\vec{x}$ và $z$, và một giới hạn. Đầu ra: giá trị $f(\vec{x}, z)$ của @def:barm-bounded-recursion, và số bước.

1. Đặt $v = g(\vec{x})$.
2. Với $j = 1, \dots, |z|$, gọi $z_j$ là số do $j$ chữ số đầu của $z$ tạo thành. Tính $h(\vec{x}, z_j, v)$ và $k(\vec{x}, z_j)$. Số nhỏ hơn trong hai số ấy là $v$ mới.
3. Cho ra giá trị $v$. Nếu bộ đếm vượt quá giới hạn, hãy dừng và báo lỗi.

Một *bước* là một chữ số được đọc hay được viết bởi một hàm cơ sở, hoặc bởi việc chọn số nhỏ hơn trong dòng 2. Mỗi lần được gọi, một hàm cơ sở trả thêm hai bước, một bước cho việc đọc và một bước cho việc viết. Mỗi lần chọn trong dòng 2 trả thêm một bước.
:::

Đây là vòng lặp trong nửa thứ nhất của chứng minh của @thm:barm-cobham. Trong chương trình, một hàm `Fn` có một phương thức `At`. Phương thức này tính một giá trị và trả số bước cho một đồng hồ đo `m`.

```go file=examples/F13/bounded/recursion.go region=rec
// Rec is the function f with f(x, 0) = g(x) and, for z > 0,
// f(x, z) = min(h(x, z, f(x, z/2)), k(x, z)).
func Rec(g, h, k Fn) Fn {
    n := g.Args
    must(h.Args == n+2 && k.Args == n+1, "wrong number of arguments")
    return Fn{n + 1, func(m *Meter, x []N) N {
        x, z := x[:n:n], x[n]
        v := g.At(m, x...)
        for j := z.BitLen() - 1; j >= 0; j-- {
            zj := new(big.Int).Rsh(z, uint(j)) // z without its last j digits
            next := h.At(m, append(x, zj, v)...)
            bound := k.At(m, append(x, zj)...)
            m.pay(zj.BitLen() + next.BitLen() + bound.BitLen())
            m.Rounds++
            if next.Cmp(bound) > 0 {
                next = bound
                m.Cuts++
            }
            v = next
        }
        return v
    }}
}
```

Dùng `Comp` làm phép hợp, ta có thể gõ vào @ex:barm-addition đúng như nó được viết. Kết quả đúng, nhưng hãy nhìn cái giá. Với $5 + 3$, chương trình cần 48441 bước, và với $4999 + 4999$, nó cần 113127300 bước. Định nghĩa ấy tính lại các phép dịch cho mỗi chữ số, và làm việc với một số $w$ có khoảng $n^2$ chữ số. Với mọi tổng mà ta đã thử, số bước nhỏ hơn $10 (n + 2)^6$, trong đó $n \le 13$ là số chữ số. Ta đã thử mọi $x, y < 32$, còn với các số lớn hơn thì chỉ thử $4999 + 4999$, và thử $x + x$ và $(x + 1) + 1$ với $x = 63, 127, \dots, 4095$. Cận này là một đa thức, như định lý đã nói. Nhưng một định nghĩa trong $\mathcal{C}$ chỉ ra rằng một hàm thuộc $\mathsf{FP}$, chứ không chỉ ra nên tính hàm ấy như thế nào.

## Hai hàm nhân chứng

Với các chương trình từ các chứng minh, ta lấy những viên gạch lớn hơn. Tổng, tích và thương của các số có $a$ và $b$ chữ số bây giờ trả $a + b$ và $a \cdot b$ bước, như với các phương pháp học ở trường, và mỗi phép tính trả thêm một bước. Để đặt các số cạnh nhau, hay để đọc lại chúng, ta trả số chữ số của chúng và thêm một bước. Đây là hàm của @ex:barm-root-program.

```go file=examples/F13/bounded/witness.go region=root
// rootStep is the step g(x, (a, b)) of the text. Here a is the root of x/2
// and b is the root of x/4.
var rootStep = Fn{2, func(m *Meter, in []N) N {
    x, n := in[0], in[0].BitLen()
    v := m.unpack(n-1, 2, in[1])
    a, b := v[0], v[1]
    even := m.add(b, b)
    odd := m.add(even, big.NewInt(1))
    if m.less(x, m.mul(odd, odd)) {
        return m.pack(n, even, a)
    }
    return m.pack(n, odd, a)
}}

// Roots gives the roots of x and of x/2, side by side with |x| digits each.
var Roots = Rec(Zero(0), rootStep, Comp(Smash, Proj(0, 1), three))
```

Chứng minh mã hóa một cặp căn bằng $\langle a, b \rangle$. Để tách mã này ra, ta cần một căn bậc hai, và dùng một căn bậc hai ở đây thì thật kỳ lạ. Vì vậy chương trình viết $a$ và $b$ cạnh nhau, mỗi số với $|x|$ chữ số. Khi đó $x \mathbin{\#} 3$ là một cận.

Bước cho ước chung lớn nhất giữ sáu số của @eq:barm-gcd-invariant theo cùng cách ấy.

```go file=examples/F13/bounded/witness.go region=euclid
// euclid has the numbers r, s, p, q, p1, q1 with a = p*r + q*s and
// b = p1*r + q1*s, and does one division.
var euclid = Fn{4, func(m *Meter, in []N) N {
    e := width(m, in[0], in[1])
    v := m.unpack(e, 6, in[3])
    r, s, p, q, p1, q1 := v[0], v[1], v[2], v[3], v[4], v[5]
    if s.Sign() == 0 {
        return in[3]
    }
    k, rest := m.quoRem(r, s)
    return m.pack(e, s, rest, m.add(m.mul(p, k), q), p, m.add(m.mul(p1, k), q1), p1)
}}
```

Các phép kiểm thử so sánh các kết quả với phép tính trực tiếp, đối với căn của mỗi $x < 5000$, và đối với mọi cặp $b \le a < 200$ cùng với bốn giá trị của $b$ cho mỗi $a$ với $200 \le a < 5000$. Phép cắt giá trị không bao giờ tác động. Số vòng là độ dài của số mà ta đệ quy theo nó.

| Hàm | Đầu vào | Số vòng | Số bước |
| --- | --- | --- | --- |
| căn | 99999 | 17 | 3772 |
| căn | 100 chữ số | 100 | 179871 |
| căn | 200 chữ số | 200 | 1044746 |
| căn | 400 chữ số | 400 | 6829492 |
| ước | 252, 198 | 16 | 5463 |

Ba đầu vào dài là các số $2^n - 1$. Nếu độ dài tăng gấp đôi, số bước cho các số này tăng theo một thừa số nằm giữa 5 và 7. Với một đa thức bậc 3, thừa số này tiến gần đến 8. Với mọi đầu vào mà ta đã kiểm thử, số bước nhiều nhất là $(n + 3)^3$ cho căn và $(n + 5)^3$ cho ước, trong đó $n$ là số chữ số của đầu vào. Các phép kiểm thử chỉ cho thấy điều này với các đầu vào ấy. Với mọi đầu vào, ta có các chứng minh của @sec:barm-witnessing và của @thm:barm-cobham.

## Lớp của một công thức bị chặn

Chương trình cuối cùng tương ứng với @alg:frag-classify. Với một công thức, nó tìm các số $s$ và $p$ sao cho công thức ấy tương đương với một công thức thuộc $\Sigma^b_s$ và với một công thức thuộc $\Pi^b_p$. Một công thức không có lượng từ có $s = p = 0$. Phép phủ định đổi chỗ hai số, còn $\wedge$ và $\vee$ lấy các số lớn hơn. Một lượng từ $\exists y \le t$ cho $s' = \max(1, s)$ và $p' = s' + 1$, và $\forall y \le t$ cho kết quả tương tự với hai vai trò đổi chỗ. Đó là @lem:barm-closure. Một lượng từ với cận $|t|$ không tốn gì khi đứng trước một công thức không có lượng từ, theo phần 3 của @cor:barm-tools.

Với @eq:barm-composite, câu trả lời là $\Sigma^b_1$, và với công thức $C(u)$ của @eq:barm-jump khi $i = 1$, câu trả lời là $\Pi^b_2$. Như trong Chương 8, câu trả lời là một cận trên. Một công thức không có lượng từ nói được rằng một số là hợp số, vì có một phép thử nhanh cho các số nguyên tố. Chương trình không thấy điều này.

::: check chk:barm-computing

1. Hàm `Roots` cần bao nhiêu vòng cho một số có 1000 chữ số nhị phân? Một phép tìm kiếm từ 0 trở đi cần bao nhiêu phép thử cho số lớn nhất như vậy?
2. Chương trình cho các số $s$ và $p$ nào đối với $\exists y \le t \; A \wedge \forall y \le t \; B$ với $A$ và $B$ không có lượng từ?
3. Phép đệ quy của @ex:barm-unbounded chỉ có $|z|$ vòng. Nó trở nên chậm trong dòng nào của @alg:barm-recursion, nếu $k$ lớn đến mức không bao giờ tác động?
:::
