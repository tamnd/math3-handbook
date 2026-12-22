---
title: "Tìm giới hạn bằng máy"
source: content/G13-schemes/06-separated-and-proper/09-vlc-computing.md
source_hash: "7c873862"
translator: agent
reviewed_by: ""
---

## Một điểm trên một trường các chuỗi

Áp dụng cho $\mathbb{P}^n$, tiêu chuẩn cho ta một quy tắc mà một chương trình có thể làm theo. Cho $k((t))$ là trường các chuỗi Laurent hình thức, tức là trường các thương của $k[[t]]$. Một điểm của $\mathbb{P}^n(k((t)))$ được cho bởi $n + 1$ chuỗi. Theo @ex:vlc-projective-space, giới hạn của nó tại $t = 0$ cần một phép chia, rồi ta đặt $t = 0$. Với chương trình, các thành phần là các đa thức Laurent, nên chúng có hữu hạn hạng tử.

::: algorithm alg:vlc-limit (Giới hạn của một điểm tại t = 0)
*Đầu vào:* các đa thức Laurent $f_0, \dots, f_n$ trên $k$, không phải tất cả đều bằng $0$. *Đầu ra:* giới hạn của $(f_0 : \dots : f_n)$ trong $\mathbb{P}^n(k)$ tại $t = 0$.

1. Cho $m$ là số mũ nhỏ nhất có hệ số khác không trong một $f_i$ nào đó.
2. Đưa ra vectơ gồm các hệ số của $t^m$ trong $f_0, \dots, f_n$.
:::

*Vì sao thuật toán đúng.* Vectơ $t^{-m}(f_0, \dots, f_n)$ cho cùng một điểm trên $k((t))$. Các thành phần của nó nằm trong $k[[t]]$, và ít nhất một thành phần có hạng tử tự do khác không. Vậy nó là unimodular, và nó cho phép nâng trên $k[[t]]$. Giới hạn là giá trị của nó tại $t = 0$.

```go file=examples/G13/limits/limits.go region=limit
// Limit returns the limit at t = 0 of the point (f[0] : ... : f[n]). Not all f[i] are 0.
func Limit(f []Laurent) []*big.Rat {
    m := math.MaxInt
    for _, g := range f {
        for e, c := range g {
            if c.Sign() != 0 {
                m = min(m, e)
            }
        }
    }
    p := make([]*big.Rat, len(f))
    for i, g := range f {
        p[i] = new(big.Rat)
        if c, ok := g[m]; ok {
            p[i].Set(c)
        }
    }
    return p
}
```

::: example ex:vlc-limit (Một đường cong trong mặt phẳng)
Điểm $(t : t^2 : t^3)$ có $m = 1$ và có giới hạn $(1 : 0 : 0)$. Ta có thể thấy điều này bằng tay, vì $(t : t^2 : t^3) = (1 : t : t^2)$. Tại $t = \infty$ ta viết $s = 1/t$. Điểm ấy cũng là $(s^{-1} : s^{-2} : s^{-3})$ với số mũ nhỏ nhất $-3$, và giới hạn là $(0 : 0 : 1)$.
:::

Nếu một thành phần của đầu vào là một chuỗi với vô hạn hạng tử, chương trình chỉ cần hạng tử khác không đầu tiên của nó. Nhưng từ hữu hạn hệ số bằng không, nó không thể biết rằng một chuỗi là $0$. Vậy một chương trình cho mọi chuỗi cần có một cận cho cấp như một phần của đầu vào.

## Một điểm hữu tỉ modulo mọi số nguyên tố

Với một điểm của $\mathbb{P}^n(\mathbb{Q})$ và một số nguyên tố $p$, định giá là $v_p$, và $p$ thay cho $t$.

::: algorithm alg:vlc-reduce (Phép rút gọn của một điểm hữu tỉ)
*Đầu vào:* các số hữu tỉ $a_0, \dots, a_n$, không phải tất cả đều bằng $0$, và một số nguyên tố $p$. *Đầu ra:* phép rút gọn của $(a_0 : \dots : a_n)$ trong $\mathbb{P}^n(\mathbb{F}_p)$.

1. Cho $m$ là số nhỏ nhất trong các số $v_p(a_i)$ với $a_i \ne 0$.
2. Nếu $a_i \ne 0$ và $v_p(a_i) = m$, viết $a_i = p^m u/v$ với các số nguyên $u$ và $v$ nguyên tố cùng nhau với $p$. Thành phần thứ $i$ của kết quả là $uv^{-1}$ trong $\mathbb{F}_p$.
3. Mọi thành phần khác là $0$.
:::

*Vì sao thuật toán đúng.* Vectơ $p^{-m}(a_0, \dots, a_n)$ là unimodular trên $\mathbb{Z}_{(p)}$, nên nó cho phép nâng. Các thành phần có $v_p(a_i) > m$ là $0$ modulo $p$.

```go file=examples/G13/limits/limits.go region=reduce
// Reduce returns the reduction modulo the prime p of the point (a[0] : ... : a[n]). Not all a[i] are 0.
func Reduce(a []*big.Rat, p *big.Int) []*big.Int {
    m := math.MaxInt
    for _, x := range a {
        if x.Sign() != 0 {
            m = min(m, Order(x, p))
        }
    }
    r := make([]*big.Int, len(a))
    for i, x := range a {
        r[i] = new(big.Int)
        if x.Sign() != 0 && Order(x, p) == m {
            u, v := unit(x.Num(), p), unit(x.Denom(), p)
            r[i].Mul(u, v.ModInverse(v, p)).Mod(r[i], p)
        }
    }
    return r
}
```

::: example ex:vlc-reduce (Một điểm, hai phương pháp)
Cho $P = (2/3 : 4/5)$. *Bằng các định giá.* Các giá trị của hai thành phần tại $2$ là $1$ và $2$. Vậy $m = 1$, và $P$ trở thành $(1 : 0)$ modulo $2$. Tại $3$ các giá trị là $-1$ và $0$, và phép rút gọn là $(1 : 0)$. Tại $5$ chúng là $0$ và $-1$, và phép rút gọn là $(0 : 1)$. Tại $7$ cả hai là $0$. Ta có $3^{-1} = 5$ và $5^{-1} = 3$ trong $\mathbb{F}_7$, nên các thành phần là $10 = 3$ và $12 = 5$.

*Bằng một mẫu số chung.* Nhân với $15$ rồi chia cho $2$. Ta được $P = (5 : 6)$, và ta rút gọn vectơ này modulo từng số nguyên tố:

| $p$ | $2$ | $3$ | $5$ | $7$ | $11$ | $13$ |
|---|---|---|---|---|---|---|
| $(5 : 6)$ | $(1 : 0)$ | $(2 : 0)$ | $(0 : 1)$ | $(5 : 6)$ | $(5 : 6)$ | $(5 : 6)$ |
| $u = b/a$ | $0$ | $0$ | $\infty$ | $4$ | $10$ | $9$ |

Modulo $7$, phương pháp thứ nhất có $5/3 = 5 \cdot 5 = 4$, cùng một giá trị. Đây là các điểm được đánh dấu của @fig:vlc-reduction.
:::

Phương pháp thứ hai xử lý mọi số nguyên tố cùng một lúc, vì $\mathbb{Z}$ là một miền iđêan chính. Trong một miền Dedekind có các iđêan không chính, có thể không có vectơ chung nào là unimodular tại mọi iđêan nguyên tố. Phương pháp thứ nhất vẫn dùng được, từng iđêan nguyên tố một, và @prop:vlc-dedekind nói rằng các kết quả khớp với nhau.

Các phép kiểm tra của gói so sánh hai phương pháp trên các điểm ngẫu nhiên. Chúng cũng kiểm tra rằng giới hạn không phụ thuộc vào các tọa độ. Cho $M(t)$ là một ma trận trên $k[t]$ có giá trị $M(0)$ khả nghịch, và cho $f$ là một vectơ gồm các đa thức Laurent. Khi đó giới hạn của $M(t)f$ là $M(0)$ nhân với giới hạn của $f$, vì $M(t)$ là một tự đẳng cấu của $\mathbb{P}^n$ trên $k[[t]]$.

::: check chk:vlc-computing
1. Tìm các giới hạn của $(t + t^2 : 3t : t^{4})$ tại $t = 0$ và tại $t = \infty$.
2. Rút gọn $(1/2 : 1/3 : 1/4)$ modulo $2$ và modulo $3$ bằng cả hai phương pháp.
3. Đưa ra một ma trận $M(t)$ trên $k[t]$ với $\det M \ne 0$ và một điểm $f$ sao cho giới hạn của $M(t)f$ không phải là $M(0)$ nhân với giới hạn của $f$.
4. Cho $A = \mathbb{Z}[\sqrt{-5}]$. Chứng tỏ rằng không có vectơ nào trong $A^2$ cho điểm $(2 : 1 + \sqrt{-5})$ là unimodular.
:::
