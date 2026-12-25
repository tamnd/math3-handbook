---
title: "Tính toán tới một độ chính xác cho trước"
source: content/T5-local-fields/02-completions/09-lcmp-computing.md
source_hash: "d3eca9cf"
translator: agent
reviewed_by: ""
---

## Một kiểu dữ liệu cho hai vành

Máy tính lưu $x \in \mathcal{O}_K$ bằng $N$ chữ số đầu của nó, tức là bằng một lớp modulo $\pi^N$. Theo @prop:lcmp-limit, tổng và tích của các lớp được xác định. Một chương trình là đủ cho cả $\mathbb{Z}_p$ và $\mathbb{F}_p[[t]]$. Nó tính các tổng $\sum_{i + j = n} x_iy_j$ và biến chúng thành các chữ số. Điều khác nhau duy nhất là số nhớ, như trong @fig:lcmp-opening.

```go file=examples/T5/completion/completion.go region=ring
// Ring is Z_p if Carry is true and F_p[[t]] if it is false.
type Ring struct {
    P     int
    Carry bool
}

// Elem holds the first digits of an element. Its length is the precision.
type Elem []int

// digits turns a list of sums, one for each power of the uniformizer, into digits.
func (r Ring) digits(sums []int) Elem {
    x, carry := make(Elem, len(sums)), 0
    for n, s := range sums {
        s += carry
        x[n] = ((s % r.P) + r.P) % r.P
        if r.Carry {
            carry = (s - x[n]) / r.P
        }
    }
    return x
}

// Mul returns the product to the smaller of the two precisions.
func (r Ring) Mul(x, y Elem) Elem {
    sums := make([]int, min(len(x), len(y)))
    for i := range sums {
        for j := range len(sums) - i {
            sums[i+j] += x[i] * y[j]
        }
    }
    return r.digits(sums)
}
```

Với $\mathbb{F}_q[[t]]$, $q = p^d$, chỉ các phép tính trên từng chữ số thay đổi: các chữ số là phần tử của $\mathbb{F}_q$ thay vì các số modulo $p$.

Còn nghịch đảo thì sao? Theo @eq:lcmp-inverse-distance, các phần tử khả nghịch có $\lvert x - y \rvert \leq \lvert \pi \rvert^N$ thỏa mãn $\lvert x^{-1} - y^{-1} \rvert = \lvert x - y \rvert \leq \lvert \pi \rvert^N$. Vậy $N$ chữ số đầu của một phần tử khả nghịch xác định $N$ chữ số đầu của nghịch đảo của nó, và không mất chữ số nào.

## Tính nghịch đảo bằng cách nhân đôi số chữ số

Ta có thể tìm từng chữ số của $u^{-1}$, như trong @sec:lcmp-opening. Cách nhanh hơn là nhân đôi số chữ số ở mỗi bước.

::: algorithm alg:lcmp-inverse (Nghịch đảo của một phần tử khả nghịch)
1. cho $N$ chữ số đầu của một phần tử khả nghịch $u \in \mathcal{O}_K$
2. tìm $w \in S$ với $uw \equiv 1 \pmod \pi$, và đặt $n = 1$
3. chừng nào còn $n < N$: thay $n$ bằng $\min(2n, N)$, rồi thay $w$ bằng $w(2 - uw)$ modulo $\pi^n$
4. in ra $w$, tức là $N$ chữ số đầu của $u^{-1}$
:::

::: proposition prop:lcmp-inverse (Số chữ số tăng gấp đôi)
Nếu $uw \equiv 1 \pmod{\pi^n}$ thì $w' = w(2 - uw)$ thỏa mãn $uw' \equiv 1 \pmod{\pi^{2n}}$. Vậy thuật toán đúng, và bước 3 được lặp lại $\lceil \log_2 N \rceil$ lần.
:::

::: proof
Đặt $uw = 1 + h$ với $\lvert h \rvert \leq \lvert \pi \rvert^n$. Khi đó $uw' = (1 + h)(1 - h) = 1 - h^2$, và $\lvert h^2 \rvert \leq \lvert \pi \rvert^{2n}$. Phép rút gọn modulo $\pi^n$ ở bước 3 chỉ làm $uw$ thay đổi một bội của $\pi^n$. Sau $r$ vòng, $n = \min(2^r, N)$.
:::

::: lean prop:lcmp-inverse
:::

```go file=examples/T5/completion/completion.go region=inverse
// Inverse returns 1/u to the precision of u. Each round doubles the number of correct digits.
func (r Ring) Inverse(u Elem) (Elem, error) {
    if len(u) == 0 || u[0] == 0 {
        return nil, errors.New("not a unit")
    }
    w := Elem{invMod(u[0], r.P)}
    for len(w) < len(u) {
        n := min(2*len(w), len(u))
        w = append(w, make(Elem, n-len(w))...)
        uw := r.Mul(u[:n], w)
        w = r.Mul(w, r.Add(r.Int(2, n), r.Neg(uw)))
    }
    return w, nil
}
```

::: example ex:lcmp-inverse (Một nghịch đảo trong mỗi vành)
Lấy $u = 3$ trong $\mathbb{Z}_5$. Ta bắt đầu với $w = 2$, vì $3 \cdot 2 = 6 = 1 + 5$. Giá trị tiếp theo là $2(2 - 6) = -8 \equiv 17 \pmod{25}$, và $3 \cdot 17 = 51 = 1 + 2 \cdot 25$. Giá trị sau đó là $17(2 - 51) = -833 \equiv 417 \pmod{625}$, và $3 \cdot 417 = 1251 = 1 + 2 \cdot 625$. Các chữ số của 417 là $2, 3, 1, 3$, như trong @ex:lcmp-digit-sets.

Lấy $u = 1 + t + t^2$ trong $\mathbb{F}_2[[t]]$. Trong đặc số 2, mỗi bước là $w \mapsto -uw^2 = uw^2$. Ta lần lượt được $1$, rồi $1 + t$ modulo $t^2$, rồi $(1 + t + t^2)(1 + t^2) \equiv 1 + t + t^3$ modulo $t^4$. Đó là các chữ số $1, 1, 0, 1$ của @ex:lcmp-fibonacci.
:::

@fig:lcmp-inverse so sánh thuật toán này với phương pháp tìm một chữ số ở mỗi bước.

::: figure fig:lcmp-inverse {fig=t5-lcmp-inverse width=0.8}
Số chữ số đúng của $\frac13$ trong $\mathbb{Z}_5$ sau mỗi bước, theo thang lôgarit. Cả hai phương pháp bắt đầu với $w = 2$. Các điểm trên đường thẳng ứng với @alg:lcmp-inverse, và các điểm trên đường cong ở dưới ứng với phương pháp tìm một chữ số ở mỗi bước.
:::

Để có 1000 chữ số, cách nhân đôi cần 10 bước. Bước cuối có hai phép nhân các phần tử có 1000 chữ số, và tất cả các bước trước đó cộng lại tốn ít hơn bước cuối. Với $x = \pi^mu$, ta lưu $m$ và các chữ số của $u$. Khi đó $x^{-1} = \pi^{-m}u^{-1}$ có số chữ số đã biết bằng số chữ số đã biết của $x$.

::: pitfall pit:lcmp-cancel (Phép trừ làm mất chữ số)
Cho $x$ và $y$ là các phần tử khả nghịch được biết modulo $\pi^N$, với $m$ chữ số đầu giống nhau. Khi đó $x - y = \pi^mz$, và ta chỉ biết $z$ modulo $\pi^{N - m}$. Trong $\mathbb{Q}_5$, giả sử $x = 1 + 5^3$ và $y = 1$ được biết modulo $5^4$. Hiệu là $5^3z$, và ta biết một chữ số của $z$. Vậy $\frac{1}{x - y}$ có một chữ số đã biết, mặc dù $x$ và $y$ có bốn chữ số đã biết.
:::

::: check chk:lcmp-computing
1. Dùng thuật toán để tìm $\frac17$ trong $\mathbb{Z}_3$ modulo $3^4$.
2. Bước 3 cần bao nhiêu vòng cho 50 chữ số?
3. Thuật toán làm gì nếu $u$ không khả nghịch?
:::
