---
title: "Tính toán"
source: content/T5-local-fields/11-hilbert-symbol/09-lqfm-computing.md
source_hash: "b7eea727"
translator: agent
reviewed_by: ""
---

Các công thức và sự phân loại trở thành những chương trình ngắn. Chương trình thứ nhất tìm ký hiệu.

::: algorithm alg:lqfm-hilbert (Ký hiệu Hilbert)
Đầu vào: các số nguyên khác không $a$ và $b$, và một chỗ $v$ của $\mathbb{Q}$. Đầu ra: $(a, b)_v$.

1. Nếu $v = \infty$, trả về $-1$ nếu $a < 0$ và $b < 0$, và trả về $1$ nếu không.
2. Cho $v = p$. Chia cho $p$ nhiều lần nhất có thể, và viết $a = p^\alpha u$ và $b = p^\beta w$.
3. Nếu $p = 2$, tìm $u$ và $w$ modulo $8$, và trả về dấu trong @eq:lqfm-two.
4. Nếu $p$ lẻ, bắt đầu với $s = (-1)^{\alpha\beta(p - 1)/2}$. Nếu $\beta$ lẻ, nhân $s$ với $\left(\frac up\right)$. Nếu $\alpha$ lẻ, nhân $s$ với $\left(\frac wp\right)$. Trả về $s$.
:::

Ký hiệu $\left(\frac up\right)$ là lớp của $u^{(p - 1)/2}$ modulo $p$, và phép bình phương liên tiếp cần khoảng $\log_2 p$ bước. Với các phân số, ta dùng $\left( \frac mn, b \right) = (mn, b)$. Ta không cần phân tích các số $a$ và $b$ thành nhân tử. Nhưng để tìm mọi chỗ xấu của một phương trình trên $\mathbb{Q}$, ta cần các số nguyên tố chia hết các hệ số.

```go file=examples/T5/hilbert/hilbert.go region=symbol
// Symbol returns the Hilbert symbol (a, b) at the place p.
func Symbol(a, b, p int64) int {
    if p == Inf {
        if a < 0 && b < 0 {
            return -1
        }
        return 1
    }
    v, u := split(a, p)
    w, t := split(b, p)
    if p == 2 {
        e := func(u int64) int { return int(u&3) / 2 }       // 0 for 1, 5 and 1 for 3, 7
        o := func(u int64) int { return (int(u&7) + 1) / 4 } // even for 1, 7 and odd for 3, 5
        return sign(e(u)*e(t) + v*o(t) + w*o(u))
    }
    s := sign(v * w * int((p-1)/2))
    if w%2 == 1 {
        s *= legendre(u, p)
    }
    if v%2 == 1 {
        s *= legendre(t, p)
    }
    return s
}
```

Chương trình thứ hai quyết định xem một dạng có nghiệm hay không. Nó chỉ cần hạng, $d$ và $\varepsilon$.

::: algorithm alg:lqfm-isotropic (Dạng có nghiệm hay không?)
Đầu vào: các số nguyên khác không $a_1, \dots, a_n$ và một số nguyên tố $p$. Đầu ra: “có” nếu $Q = \langle a_1, \dots, a_n \rangle$ có một nghiệm không tầm thường trên $\mathbb{Q}_p$, và “không” trong trường hợp ngược lại.

1. Nếu $n = 1$, trả về “không”. Nếu $n \geq 5$, trả về “có”.
2. Bắt đầu với $d = 1$ và $\varepsilon = 1$. Với $i = 1, \dots, n$, thay $\varepsilon$ bằng $\varepsilon \cdot (d, a_i)_p$, rồi thay $d$ bằng lớp của $d\,a_i$.
3. Nếu $n = 2$, trả về “có” khi và chỉ khi $d = -1$ trong $\mathbb{Q}_p^\times/\mathbb{Q}_p^{\times 2}$.
4. Nếu $n = 3$, trả về “có” khi và chỉ khi $\varepsilon = (-1, -d)_p$.
5. Nếu $n = 4$, trả về “có” khi và chỉ khi $d \neq 1$ hoặc $\varepsilon = (-1, -1)_p$.
:::

Bước 2 đúng, vì $\prod_{i < j}(a_i, a_j)$ là tích của các ký hiệu $(a_1 \cdots a_{j - 1}, a_j)$. Ngoài ký hiệu đầu tiên $(1, a_1) = 1$, nó cần $n - 1$ ký hiệu chứ không phải $\frac{n(n - 1)}2$. Trong chương trình, `Class` trả về một số nhỏ trong lớp bình phương, nên hai lớp bằng nhau khi và chỉ khi hai số đó bằng nhau.

```go file=examples/T5/hilbert/hilbert.go region=isotropic
// Invariants returns the class of the discriminant and the Hasse invariant.
func Invariants(a []int64, p int64) (d int64, eps int) {
    d, eps = 1, 1
    for _, c := range a {
        eps *= Symbol(d, c, p)
        d = Class(d*Class(c, p), p)
    }
    return d, eps
}

// Isotropic says if the form has a zero over Q_p, for a prime p.
func Isotropic(a []int64, p int64) bool {
    d, eps := Invariants(a, p)
    switch len(a) {
    case 0, 1:
        return false
    case 2:
        return d == Class(-1, p)
    case 3:
        return eps == Symbol(-1, -d, p)
    case 4:
        return d != 1 || eps == Symbol(-1, -1, p)
    }
    return true
}
```

Cũng chính hai số này quyết định xem hai dạng có tương đương hay không, theo @thm:lqfm-classification.

## Tìm một nghiệm

Một nghiệm trong $\mathbb{Q}_p$ có vô hạn chữ số, nên ta hỏi các chữ số đầu tiên. Khi nào thì một nghiệm của một đồng dư là đủ tốt?

::: proposition prop:lqfm-lifting (Từ một đồng dư đến một nghiệm) {lean="none: chứng minh cần bổ đề Hensel cho nhiều ẩn, mà Mathlib không có"}
Cho $a_1, \dots, a_n \in \mathbb{Z}_p$ có định giá $0$ hoặc $1$, cho $Q = \langle a_1, \dots, a_n \rangle$, và đặt $m = 3$ nếu $p$ lẻ và $m = 5$ nếu $p = 2$. Cho $x \in \mathbb{Z}_p^n$ với $Q(x) \equiv 0 \pmod{p^m}$, và giả sử $x_j$ khả nghịch. Khi đó có một $\xi \in \mathbb{Z}_p$ với $\xi \equiv x_j \pmod{p^{m - 2}}$ sao cho $Q$ bằng $0$ nếu ta thay $x_j$ bằng $\xi$.

Vậy $Q$ đẳng hướng trên $\mathbb{Q}_p$ khi và chỉ khi đồng dư $Q(x) \equiv 0 \pmod{p^m}$ có một nghiệm với một tọa độ khả nghịch.
:::

::: proof
Đặt $f(t) = a_jt^2 + \sum_{i \neq j}a_ix_i^2$. Khi đó $f'(x_j) = 2a_jx_j$ có định giá $s$ với $s \leq 1$ khi $p$ lẻ, và $s \leq 2$ khi $p = 2$. Trong cả hai trường hợp, ta có $2s < m$, nên $\lvert f(x_j) \rvert < \lvert f'(x_j) \rvert^2$. Theo @prop:lhen-newton, có một nghiệm $\xi$ với $v_p(\xi - x_j) = v_p(f(x_j)) - s \geq m - 2$.

Nếu $Q$ có một nghiệm không tầm thường trong $\mathbb{Q}_p^n$ thì ta nhân nó với một lũy thừa của $p$ sao cho mọi tọa độ thuộc $\mathbb{Z}_p$ và có một tọa độ khả nghịch. Đây là một nghiệm của đồng dư.
:::

Ta có thể đưa mỗi dạng về kiểu này: ta tách các bình phương của $p$ ra khỏi các hệ số. Mệnh đề cho một cách kiểm tra thứ hai để biết có nghiệm hay không, không cần đến ký hiệu. Với cách này, ta đã kiểm tra các chương trình cho mọi dạng có hạng không quá $4$ trên $\mathbb{Q}_2$, $\mathbb{Q}_3$ và $\mathbb{Q}_5$. Với $p = 2$, việc tìm kiếm rất ngắn, vì một bình phương modulo $32$ là một trong các số $0, 1, 4, 9, 16, 17, 25$. Với $p$ lẻ, ta tìm modulo $p$ trong hai dạng khả nghịch của @cor:lqfm-two-parts. Sau đó, một căn bậc hai với độ chính xác mong muốn hoàn thành công việc.

::: example ex:lqfm-find-zero (Một nghiệm trên $\mathbb{Q}_2$)
Cho $Q = x^2 + 3y^2 + 5z^2$ trên $\mathbb{Q}_2$. Biệt thức là $15$, và lớp của nó là $7 = -1$. Bất biến Hasse là $\varepsilon = (1, 3)(1, 5)(3, 5) = 1$. Điều kiện để có nghiệm là $\varepsilon = (-1, -d) = (-1, 1) = 1$, nên có một nghiệm.

Ta thử các số nhỏ. Với $y = 1$ và $z = 2$, ta cần $x^2 = -3 - 20 = -23$. Vì $-23 \equiv 1 \pmod 8$ nên đây là một bình phương, và $(\sqrt{-23}, 1, 2)$ là một nghiệm. Ta tính căn này bằng phương pháp Newton. Ta bắt đầu với $x_0 = 3$, trong đó $x_0^2 + 23 = 32$. Bước lặp là $x_{i + 1} = x_i - \frac{x_i^2 + 23}{2x_i}$:

| Bước | $i = 0$ | $i = 1$ | $i = 2$ | $i = 3$ |
| --- | --- | --- | --- | --- |
| giá trị của $v_2(x_i^2 + 23)$ | $5$ | $8$ | $14$ | $26$ |
| đúng modulo | $2^4$ | $2^7$ | $2^{13}$ | $2^{25}$ |

Chẳng hạn, $x_1 = 3 - \frac{32}6 = -\frac73 \equiv 83 \pmod{2^7}$, và $83^2 + 23 = 6912 = 2^8 \cdot 27$. Modulo $2^{13}$, căn này là $5075$.
:::

Hàm `Root` trong `examples/T5/hilbert` tìm một căn bậc hai với độ chính xác cho trước. Với $p$ lẻ, nó dùng phương pháp Newton, và với $p = 2$, nó tìm lần lượt từng chữ số. Hàm `Zero` ghép các phần lại và trả về một nghiệm với độ chính xác $p^n$. Với $\langle 1, 1, 1, 1, 1 \rangle$ trên $\mathbb{Q}_2$, nó cần một căn bậc hai, như trong @ex:lqfm-sums-of-squares.

::: pitfall pit:lqfm-rational-zero (Một nghiệm trong $\mathbb{Q}_p$ không phải là một nghiệm hữu tỉ)
Nghiệm $(\sqrt{-23}, 1, 2)$ của $x^2 + 3y^2 + 5z^2$ có các xấp xỉ là số nguyên: $5075^2 + 3 + 20$ chia hết cho $2^{14}$. Nhưng dạng này không có nghiệm hữu tỉ nào, vì nó dương tại mọi vectơ khác không của $\mathbb{R}^3$. Dù ta tính bao nhiêu chữ số, các chữ số đó cũng không thể chứng minh rằng có một nghiệm hữu tỉ.
:::

::: check chk:lqfm-computing
1. Trong @alg:lqfm-hilbert, cần bao nhiêu ký hiệu Legendre cho $(2 \cdot 3^4 \cdot 7, 3^2 \cdot 5)$ tại $p = 3$, tại $p = 5$ và tại $p = 7$? Tìm ba giá trị đó.
2. Tìm một nghiệm của $x^2 + y^2 + 3z^2$ trên $\mathbb{Q}_7$ với độ chính xác $7^2$.
3. Dùng dạng $\langle 2, 6 \rangle$ để chứng tỏ rằng @prop:lqfm-lifting sai với $p = 2$ nếu ta thay $m = 5$ bằng $m = 3$.
:::
