---
title: "Kiểm tra các lược đồ con bằng nhau bằng máy"
source: content/G13-schemes/07-proj/09-prj-computing.md
source_hash: "1d106d3e"
translator: agent
reviewed_by: ""
---

## Các tọa độ nguyên thủy

Một điểm hữu tỉ có nhiều vectơ, và một chương trình nên chọn một vectơ. Khi đó hai điểm bằng nhau đúng khi các vectơ của chúng bằng nhau.

::: algorithm alg:prj-clear (Các tọa độ nguyên thủy)
*Đầu vào:* các số hữu tỉ $a_0, \dots, a_n$, không phải tất cả đều bằng $0$. *Đầu ra:* vectơ nguyên thủy của $(a_0 : \dots : a_n)$ có thành phần khác không đầu tiên dương.

1. Gọi $d$ là bội chung nhỏ nhất của các mẫu số, và đặt $z_i = da_i$.
2. Gọi $g$ là ước chung lớn nhất của các $z_i$, với dấu của $z_i$ khác không đầu tiên.
3. Đưa ra $(z_0/g, \dots, z_n/g)$.
:::

*Vì sao thuật toán đúng.* Các $z_i/g$ là các số nguyên không có ước chung khác đơn vị, và chúng cho cùng một điểm. Hai vectơ nguyên thủy của một điểm sai khác nhau một nhân tử $r \in \mathbb{Q}^\times$. Với mỗi số nguyên tố $p$, cả hai vectơ có một thành phần nguyên tố cùng nhau với $p$, nên $v_p(r) = 0$. Do đó $r = \pm 1$, và quy tắc về dấu chỉ để lại một vectơ.

```go file=examples/G13/proj/proj.go region=clear
// Clear returns the primitive integer vector of the point (a[0] : ... : a[n]) over Q whose first nonzero entry is
// positive. Not all a[i] are 0.
func Clear(a []*big.Rat) []*big.Int {
    d := big.NewInt(1)
    for _, x := range a {
        g := new(big.Int).GCD(nil, nil, d, x.Denom())
        d.Mul(d, new(big.Int).Quo(x.Denom(), g)) // the least common multiple
    }
    z, g := make([]*big.Int, len(a)), new(big.Int)
    for i, x := range a {
        z[i] = new(big.Int).Mul(x.Num(), new(big.Int).Quo(d, x.Denom()))
        if g.Sign() == 0 {
            g.Set(z[i]) // the first nonzero entry gives the sign
        } else if s := g.Sign(); z[i].Sign() != 0 {
            g.GCD(nil, nil, new(big.Int).Abs(g), new(big.Int).Abs(z[i]))
            g.Mul(g, big.NewInt(int64(s)))
        }
    }
    for i := range z {
        z[i].Quo(z[i], g)
    }
    return z
}
```

Với $(2/3 : 5/7)$ chương trình cho $(14 : 15)$, và với $(-3/5 : 9/10)$ nó cho $(2 : -3)$.

## Phép bão hòa bằng các thương

Cho $k$ là một trường và cho $I$ là một iđêan thuần nhất của $k[x_0, \dots, x_n]$, được cho bởi hữu hạn dạng. Theo @thm:prj-saturation, hai iđêan như vậy xác định cùng một lược đồ con đóng của $\mathbb{P}^n_k$ đúng khi các phép bão hòa của chúng bằng nhau. Theo @eq:prj-saturation-charts, phép bão hòa là một giao,
$$ I^{\mathrm{sat}} = \bigcap_{i = 0}^n (I : x_i^\infty) , \qquad (I : x_i^\infty) = \{ F : x_i^NF \in I \text{ với một } N \} . $$ {#eq:prj-quotients}
Cả hai bước, phép lấy thương và phép lấy giao, đều là các phép khử một biến mới $t$ (@thm:grob-elimination).

::: algorithm alg:prj-saturate (Phép bão hòa và các lược đồ con bằng nhau)
*Đầu vào:* các dạng sinh ra $I$. *Đầu ra:* cơ sở Gröbner rút gọn của $I^{\mathrm{sat}}$ đối với thứ tự từ điển.

1. Với $i = 0, \dots, n$, khử $t$ khỏi iđêan $(I, 1 - tx_i)$. Điều này cho $Q_i = (I : x_i^\infty)$.
2. Đặt $J = Q_0$. Với $i = 1, \dots, n$, khử $t$ khỏi $tJ + (1 - t)Q_i$, và gọi $J$ là kết quả.
3. Đưa ra cơ sở Gröbner rút gọn của $J$.

Để kiểm tra xem $I$ và $I'$ có xác định cùng một lược đồ con đóng của $\mathbb{P}^n_k$ không, hãy so sánh hai đầu ra.
:::

*Vì sao thuật toán đúng.* Cho $F \in k[x_0, \dots, x_n]$ nằm trong $(I, 1 - tx_i)$. Đặt $t = 1/x_i$ trong một biểu thức của $F$ và khử các mẫu. Điều này cho $x_i^NF \in I$. Ngược lại, nếu $x_i^NF \in I$ thì
$$ F = t^N \cdot x_i^NF + (1 - t^Nx_i^N)F , $$ {#eq:prj-quotient-trick}
và $1 - tx_i$ chia hết $1 - t^Nx_i^N$. Vậy bước 1 đúng. Bước 2 tính giao $J \cap Q_i$ theo @prop:grob-intersection. Một iđêan chỉ có một cơ sở Gröbner rút gọn đối với một thứ tự cố định (@thm:grob-reduced), nên phép so sánh quyết định sự bằng nhau.

Chương trình làm việc trên $\mathbb{Q}$ và dùng gói về các cơ sở Gröbner của A7.

```go file=examples/G13/proj/proj.go region=saturate
// Quotient returns the reduced lex Gröbner basis of the ideal of all F such that x_i^N F is in the ideal of the
// polynomials fs in n variables for some N.
func Quotient(n int, fs []groebner.Poly, i int) []groebner.Poly {
    one := groebner.Poly{{C: big.NewRat(1, 1), E: make([]int, n)}}
    x := groebner.Poly{{C: big.NewRat(1, 1), E: make([]int, n)}}
    x[0].E[i] = 1
    gs := []groebner.Poly{append(times(-1, 1, x), times(1, 0, one)...)} // 1 - t x_i
    for _, f := range fs {
        gs = append(gs, times(1, 0, f))
    }
    return eliminate(gs)
}

// Intersect returns the reduced lex Gröbner basis of the intersection of the ideals of fs and gs.
func Intersect(fs, gs []groebner.Poly) []groebner.Poly {
    var hs []groebner.Poly
    for _, f := range fs {
        hs = append(hs, times(1, 1, f)) // t f
    }
    for _, g := range gs {
        hs = append(hs, append(times(-1, 1, g), times(1, 0, g)...)) // (1 - t) g
    }
    return eliminate(hs)
}

// Saturate returns the reduced lex Gröbner basis of the saturation of the ideal of the forms fs in n variables.
func Saturate(n int, fs []groebner.Poly) []groebner.Poly {
    sat := Quotient(n, fs, 0)
    for i := 1; i < n; i++ {
        sat = Intersect(sat, Quotient(n, fs, i))
    }
    return sat
}

// SameSubscheme reports whether the forms fs and gs in n variables define the same closed subscheme of P^(n-1) over Q.
func SameSubscheme(n int, fs, gs []groebner.Poly) bool {
    return slices.EqualFunc(Saturate(n, fs), Saturate(n, gs), equal)
}
```

::: example ex:prj-saturate (Ba iđêan)
Trong $k[x, y, z]$ cho $I_1 = (x)$, $I_2 = (x^2, xy, xz)$ và $I_3 = (x^2, xy)$. Tính bằng tay: $I_2 = S_+I_1$, nên $I_2$ có phép bão hòa là $(x)$. Iđêan $I_3$ là bão hòa. Chương trình cho cùng các câu trả lời ấy. Vậy $I_1$ và $I_2$ xác định đường thẳng $x = 0$, và $I_3$ xác định một lược đồ con khác, là đường thẳng ấy với một hàm lũy linh tại điểm $(0 : 0 : 1)$. Các số chiều của các thương cho thấy cùng một điều:

| bậc | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|---|
| $k[x, y, z]/I_1$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| $k[x, y, z]/I_2$ | $1$ | $3$ | $3$ | $4$ | $5$ | $6$ |
| $k[x, y, z]/I_3$ | $1$ | $3$ | $4$ | $5$ | $6$ | $7$ |

Hai hàng đầu trùng nhau từ bậc $2$ trở đi, như phần 3 của @thm:prj-saturation nói. Các đa thức Hilbert là $d + 1$, $d + 1$ và $d + 2$.
:::

Hai mặt bậc hai trong $\mathbb{P}^3$ cho thấy các phương trình có thể xác định nhiều hơn điều bạn muốn. Với iđêan $(xz - y^2, xw - yz)$, chương trình thêm vào dạng $y^2w - yz^2 = y(yw - z^2)$. Vậy trên các không điểm chung của hai mặt bậc hai, $y = 0$ hoặc $yw = z^2$. Trường hợp thứ hai là đường bậc ba xoắn, và trường hợp thứ nhất còn cho cả đường thẳng $x = y = 0$.

Các đa thức Hilbert bằng nhau không đủ để các lược đồ con bằng nhau: các iđêan $(x)$ và $(y)$ có cùng một đa thức. Nếu $I \subseteq I'$ thì điều này là đủ. Khi đó các thương có cùng số chiều ở mọi bậc đủ lớn, nên $I$ và $I'$ trùng nhau ở đó, và @thm:prj-saturation áp dụng được.

::: check chk:prj-computing
1. Thực hiện @alg:prj-clear với $(0 : -6/5 : 4)$.
2. Tính $(I : x^\infty)$ và $(I : y^\infty)$ với $I = (x^2, xy)$ trong $k[x, y]$, rồi tính phép bão hòa.
3. Thuật toán @alg:prj-saturate cho gì với $(x^3, y^5)$ trong $k[x, y]$, và vì sao?
4. Với những iđêan nào trong các iđêan $I = (x, y)$, $(x^2, y)$ và $(x)$ của $k[x, y, z]$ thì phép bão hòa thay đổi khi bạn thay $I$ bằng $S_+I$?
:::
