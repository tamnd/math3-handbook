---
title: Tính toán với dạng chuẩn
source: content/F3-set-theory/05-ordinal-arithmetic/06-oar-computing.md
source_hash: "183bf4b8"
translator: agent
reviewed_by: ""
---

Một dạng chuẩn là một đối tượng hữu hạn khi cây của nó hữu hạn. Khi đó một chương trình có thể so sánh hai số thứ tự, cộng chúng và nhân chúng, chỉ làm việc trên các cây. Mục này cho các quy tắc và các thuật toán, rồi tìm số thứ tự $\varepsilon_0$ nơi các cây thôi hữu hạn.

## So sánh

::: proposition prop:oar-normal-compare (So sánh các dạng chuẩn)
Cho $\alpha = \omega^{\beta_1} \cdot c_1 + \dots + \omega^{\beta_k} \cdot c_k$ và $\alpha' = \omega^{\beta'_1} \cdot c'_1 + \dots + \omega^{\beta'_m} \cdot c'_m$ ở dạng chuẩn Cantor. Khi đó $\alpha < \alpha'$ khi và chỉ khi một trong các điều sau đúng:

1. các số hạng của $\alpha$ là $k$ số hạng đầu tiên của $\alpha'$, và $k < m$;
2. tại chỉ số đầu tiên $i$ nơi các số hạng khác nhau, $\beta_i < \beta'_i$, hoặc $\beta_i = \beta'_i$ và $c_i < c'_i$.
:::

::: proof
Gọi $\delta$ là tổng các số hạng mà hai dạng có chung ở phần đầu, sao cho $\alpha = \delta + \rho$ và $\alpha' = \delta + \rho'$. Theo phần 3 của @prop:oar-add-laws, $\alpha < \alpha'$ khi và chỉ khi $\rho < \rho'$. Trong trường hợp 1, $\rho = 0 < \rho'$. Trong trường hợp 2, gọi $\omega^\beta \cdot c$ và $\omega^{\beta'} \cdot c'$ là các số hạng dẫn đầu của $\rho$ và $\rho'$. Nếu $\beta < \beta'$, thì @lem:oar-normal-bound cho $\rho < \omega^{\beta + 1} \le \omega^{\beta'} \le \rho'$. Nếu $\beta = \beta'$ và $c < c'$, nó cho $\rho < \omega^\beta \cdot (c + 1) \le \omega^\beta \cdot c' \le \rho'$. Hai trường hợp và các ảnh đối xứng của chúng phủ mọi cặp $\alpha \ne \alpha'$, nên chiều ngược lại cũng đúng.
:::

Vậy các dạng chuẩn được so sánh như các từ trong từ điển, với các số mũ được so sánh theo cùng quy tắc, ở một tầng thấp hơn trong cây.

::: algorithm alg:oar-compare (So sánh hai dạng chuẩn)
1. với $i = 1, 2, \dots$ chừng nào cả $\alpha$ và $\alpha'$ còn có số hạng thứ $i$
2. | so sánh $\beta_i$ với $\beta'_i$ bằng thuật toán này; nếu chúng khác nhau, trả về kết quả
3. | nếu $c_i \ne c'_i$: trả về $\alpha < \alpha'$ khi $c_i < c'_i$, và $\alpha > \alpha'$ trong trường hợp ngược lại
4. nếu $\alpha'$ có nhiều số hạng hơn: trả về $\alpha < \alpha'$
5. nếu $\alpha$ có nhiều số hạng hơn: trả về $\alpha > \alpha'$
6. trả về $\alpha = \alpha'$
:::

Gói `examples/F3/cnf` lưu một số thứ tự dưới dạng danh sách các số hạng của nó, và mỗi số hạng dưới dạng một số mũ, lại là một danh sách như thế, cùng một hệ số. Danh sách rỗng là $0$. Hàm `Compare` là @alg:oar-compare:

```go file=examples/F3/cnf/cnf.go region=compare
for i := 0; i < len(a) && i < len(b); i++ {
    if c := Compare(a[i].Exp, b[i].Exp); c != 0 {
        return c // the larger leading exponent wins
    }
    if a[i].Coef != b[i].Coef {
        if a[i].Coef < b[i].Coef {
            return -1
        }
        return +1
    }
}
switch {
case len(a) < len(b):
    return -1 // a is an initial part of b
case len(a) > len(b):
    return +1
}
return 0
```

Phép đệ quy dừng vì mỗi lần gọi đi xuống một tầng trong các cây, và các cây là hữu hạn.

## Tổng và tích

Tổng của hai dạng chuẩn dùng thêm một sự kiện: một số thứ tự nhỏ ở bên trái một lũy thừa của $\omega$ biến mất.

::: lemma lem:oar-absorb (Sự hấp thụ)
Nếu $\xi < \omega^\gamma$, thì $\xi + \omega^\gamma = \omega^\gamma$.
:::

::: proof
Theo phần 6 của @prop:oar-add-laws, $\xi + \omega^\gamma \ge \omega^\gamma$; ta chứng minh $\le$ bằng quy nạp trên $\gamma$. Với $\gamma = 0$, $\xi < 1$ cho $\xi = 0$. Cho $\gamma = \delta + 1$. Khi đó $\omega^\gamma = \omega^\delta \cdot \omega = \sup_n \omega^\delta \cdot n$, nên $\xi < \omega^\delta \cdot n$ với một $n$ nào đó. Theo phần 7 của @prop:oar-add-laws,

$$
\xi + \omega^\gamma = \sup_m (\xi + \omega^\delta \cdot m) \le \sup_m \omega^\delta \cdot (n + m) = \omega^\gamma .
$$

Cho $\gamma$ là một giới hạn. Khi đó $\xi < \omega^\delta$ với một $\delta < \gamma$ nào đó, và giả thiết quy nạp cho $\xi + \omega^\eta = \omega^\eta$ với $\delta \le \eta < \gamma$. Lấy cận trên nhỏ nhất trên các $\eta$ này cho $\xi + \omega^\gamma = \omega^\gamma$.
:::

::: lean lem:oar-absorb
:::

::: lemma lem:oar-normal-arith (Tổng và tích của các dạng chuẩn)
Cho $\alpha = \omega^{\beta_1} \cdot c_1 + \rho$ ở dạng chuẩn Cantor, với $\rho < \omega^{\beta_1}$ là phần còn lại của các số hạng.

1. Nếu $\beta < \beta_1$ và $c \ge 1$, thì $\omega^\beta \cdot c + \omega^{\beta_1} = \omega^{\beta_1}$. Vậy trong một tổng $\alpha + \alpha'$, mỗi số hạng của $\alpha$ có số mũ dưới số mũ dẫn đầu $\beta'$ của $\alpha'$ bị hấp thụ, và một số hạng có số mũ $\beta'$ gộp với số hạng dẫn đầu của $\alpha'$: $\omega^{\beta'} \cdot c + \omega^{\beta'} \cdot c' = \omega^{\beta'} \cdot (c + c')$.
2. Với một số tự nhiên $n \ge 1$, $\alpha \cdot n = \omega^{\beta_1} \cdot (c_1 n) + \rho$.
3. Với $\beta \ge 1$, $\alpha \cdot \omega^\beta = \omega^{\beta_1 + \beta}$.
:::

::: proof
1. Số hạng $\omega^\beta \cdot c$ nằm dưới $\omega^{\beta + 1} \le \omega^{\beta_1}$; áp dụng @lem:oar-absorb. Các số hạng của $\alpha$ dưới $\beta'$ cộng lại thành một số thứ tự dưới $\omega^{\beta'}$, theo @lem:oar-normal-bound, nên chúng bị hấp thụ bởi $\omega^{\beta'}$, và theo tính kết hợp, bởi số hạng dẫn đầu của $\alpha'$. Việc gộp là luật phân phối bên trái.
2. Bằng quy nạp trên $n$. Trường hợp $n = 1$ là rõ ràng. Khi đó $\alpha \cdot (n + 1) = \alpha \cdot n + \alpha = \omega^{\beta_1} \cdot (c_1 n) + \rho + \omega^{\beta_1} \cdot c_1 + \rho$, và $\rho + \omega^{\beta_1} \cdot c_1 = \omega^{\beta_1} \cdot c_1$ theo phần 1. Luật phân phối bên trái cho $\omega^{\beta_1} \cdot (c_1 n + c_1) + \rho$.
3. Theo phần 2 và @lem:oar-normal-bound, $\omega^{\beta_1} \cdot n \le \alpha \cdot n < \omega^{\beta_1 + 1}$ với mỗi $n \ge 1$. Lấy cận trên nhỏ nhất, $\alpha \cdot \omega = \omega^{\beta_1} \cdot \omega = \omega^{\beta_1 + 1}$. Với $\beta \ge 1$ viết $\beta = 1 + \beta'$ theo @thm:oar-division. Khi đó $\alpha \cdot \omega^\beta = \alpha \cdot \omega \cdot \omega^{\beta'} = \omega^{\beta_1 + 1} \cdot \omega^{\beta'} = \omega^{\beta_1 + \beta}$, theo phần 2 của @prop:oar-exp-laws.
:::

::: lean lem:oar-normal-arith
:::

Phần 1 cho tổng, và các phần 2 và 3 cùng luật phân phối bên trái cho tích:

$$
\alpha \cdot (\omega^{\beta'_1} \cdot c'_1 + \dots + \omega^{\beta'_m} \cdot c'_m) = \alpha \cdot \omega^{\beta'_1} \cdot c'_1 + \dots + \alpha \cdot \omega^{\beta'_m} \cdot c'_m ,
$$

trong đó mỗi $\alpha \cdot \omega^{\beta'_i} \cdot c'_i$ là $\omega^{\beta_1 + \beta'_i} \cdot c'_i$, trừ việc một số hạng cuối với $\beta'_m = 0$ cho $\alpha \cdot c'_m$.

::: algorithm alg:oar-add (Tổng của hai dạng chuẩn)
1. nếu $\alpha' = 0$: trả về $\alpha$
2. gọi $\omega^{\beta'} \cdot c'$ là số hạng dẫn đầu của $\alpha'$, và $s$ là một danh sách rỗng
3. với mỗi số hạng $\omega^\beta \cdot c$ của $\alpha$, theo thứ tự
4. | nếu $\beta > \beta'$: thêm $\omega^\beta \cdot c$ vào cuối $s$
5. | nếu $\beta = \beta'$: thêm $\omega^{\beta'} \cdot (c + c')$ và các số hạng khác của $\alpha'$ vào cuối $s$, và trả về $s$
6. | nếu $\beta < \beta'$: thêm các số hạng của $\alpha'$ vào cuối $s$, và trả về $s$
7. thêm các số hạng của $\alpha'$ vào cuối $s$, và trả về $s$
:::

::: algorithm alg:oar-mul (Tích của hai dạng chuẩn)
1. nếu $\alpha = 0$ hoặc $\alpha' = 0$: trả về $0$
2. gọi $\omega^{\beta_1} \cdot c_1$ là số hạng dẫn đầu của $\alpha$, và $\rho$ là phần còn lại của $\alpha$
3. đặt $p = 0$
4. với mỗi số hạng $\omega^\beta \cdot c$ của $\alpha'$, theo thứ tự
5. | nếu $\beta = 0$: đặt $p = p + (\omega^{\beta_1} \cdot (c_1 c) + \rho)$, bằng @alg:oar-add
6. | ngược lại: đặt $p = p + \omega^{\beta_1 + \beta} \cdot c$, bằng @alg:oar-add
7. trả về $p$
:::

Số mũ $\beta_1 + \beta$ ở dòng 6 là một tổng các dạng chuẩn, nên @alg:oar-mul gọi @alg:oar-add ở một tầng thấp hơn. Trong Go:

```go file=examples/F3/cnf/cnf.go region=add
if b.IsZero() {
    return a
}
e := b[0].Exp
var s Ord
for _, t := range a {
    switch c := Compare(t.Exp, e); {
    case c > 0:
        s = append(s, t) // a term above the head of b survives
    case c == 0:
        s = append(s, Term{Exp: e, Coef: t.Coef + b[0].Coef})
        return append(s, b[1:]...)
    default:
        return append(s, b...) // the rest of a is absorbed by b
    }
}
return append(s, b...)
```

```go file=examples/F3/cnf/cnf.go region=mul
if a.IsZero() || b.IsZero() {
    return nil
}
var p Ord
for _, t := range b { // a · (ω^β₁·c₁ + ⋯) = a·ω^β₁·c₁ + ⋯, by left distributivity
    if t.Exp.IsZero() {
        // a · c = ω^α₁·(a₁·c) + the rest of a, for a natural c > 0
        q := append(Ord{{Exp: a[0].Exp, Coef: a[0].Coef * t.Coef}}, a[1:]...)
        p = Add(p, q)
    } else {
        // a · ω^β = ω^(α₁ + β): the lower terms of a are absorbed
        p = Add(p, Ord{{Exp: Add(a[0].Exp, t.Exp), Coef: t.Coef}})
    }
}
return p
```

::: example ex:oar-computing (Một tích)
Cho $\alpha = \omega^2 + \omega$ và $\alpha' = \omega \cdot 2 + 3$. Số hạng dẫn đầu của $\alpha$ là $\omega^2$, và $\rho = \omega$. Số hạng $\omega \cdot 2$ của $\alpha'$ cho $\omega^{2 + 1} \cdot 2 = \omega^3 \cdot 2$. Số hạng $3$ cho $\omega^2 \cdot 3 + \omega$. Vậy $\alpha \cdot \alpha' = \omega^3 \cdot 2 + \omega^2 \cdot 3 + \omega$. Các phép kiểm thử của gói kiểm tra loại kết quả này với các luật: chúng sinh ngẫu nhiên các dạng chuẩn và kiểm tra tính kết hợp của cả hai phép toán và luật phân phối bên trái.
:::

## Số thứ tự $\varepsilon_0$

Các cây của dạng chuẩn hữu hạn chừng nào mỗi số mũ còn nhỏ hơn số thứ tự chứa nó. Số thứ tự đầu tiên mà điều này không đúng là một điểm bất động của $\beta \mapsto \omega^\beta$.

::: definition def:oar-epsilon-number (Số epsilon)
Một **số epsilon** là một số thứ tự $\varepsilon$ với $\omega^\varepsilon = \varepsilon$.
:::

::: lean def:oar-epsilon-number
:::

Ánh xạ $\beta \mapsto \omega^\beta$ là một hàm chuẩn tắc, theo các phần 4 và 7 của @prop:oar-exp-laws. Vậy @thm:tfr-fixed-point nói rằng nó có điểm bất động trên mỗi số thứ tự, và điểm bất động nhỏ nhất là cận trên nhỏ nhất của các lần lặp của ánh xạ. Tháp bắt đầu tại $\omega$:

$$
e_0 = \omega , \qquad e_{n + 1} = \omega^{e_n} , \qquad \varepsilon_0 = \sup \{e_n : n < \omega\} .
$$ {#eq:oar-epsilon-zero}

Vậy $\varepsilon_0$ là giới hạn của $\omega, \omega^\omega, \omega^{\omega^\omega}, \dots$, như @fig:oar-epsilon-tower cho thấy.

::: figure fig:oar-epsilon-tower {fig=f3-oar-epsilon-tower width=0.9}
Tháp $\omega$, $\omega^\omega$, $\omega^{\omega^\omega}$ và tiếp theo, vẽ thành các vạch trên đường thẳng số thứ tự dồn về phía $\varepsilon_0$. Mỗi vạch là $\omega$ lũy thừa vạch đứng trước nó. Số thứ tự đầu tiên sau tất cả chúng là $\varepsilon_0$, và $\omega^{\varepsilon_0} = \varepsilon_0$.
:::

::: proposition prop:oar-epsilon-zero (Số epsilon nhỏ nhất)
1. $\omega^{\varepsilon_0} = \varepsilon_0$, và mỗi số epsilon $\varepsilon$ có $\varepsilon_0 \le \varepsilon$.
2. Nếu $0 < \alpha < \varepsilon_0$, các số mũ trong dạng chuẩn Cantor của $\alpha$ nhỏ hơn $\alpha$.
3. Vậy mỗi số thứ tự dưới $\varepsilon_0$ là một cây hữu hạn các dạng chuẩn, như trong @fig:oar-cnf-tree. Ngược lại, mỗi cây hữu hạn trong đó các số mũ tại mỗi nút giảm ngặt là dạng chuẩn của một số thứ tự dưới $\varepsilon_0$.
:::

::: proof
1. Số thứ tự $\varepsilon_0$ là một giới hạn, và các $e_n$ đồng cuối trong nó, nên phần 7 của @prop:oar-exp-laws cho $\omega^{\varepsilon_0} = \sup_n \omega^{e_n} = \sup_n e_{n + 1} = \varepsilon_0$. Cho $\omega^\varepsilon = \varepsilon$. Không số tự nhiên $n$ nào có $\omega^n = n$, nên $\varepsilon \ge \omega = e_0$. Nếu $e_n \le \varepsilon$, thì $e_{n + 1} = \omega^{e_n} \le \omega^\varepsilon = \varepsilon$. Vậy mỗi $e_n \le \varepsilon$, và $\varepsilon_0 \le \varepsilon$.
2. Gọi $\beta_1$ là số mũ dẫn đầu. Khi đó $\omega^{\beta_1} \le \alpha$, và $\beta_1 \le \omega^{\beta_1}$ theo phần 6 của @prop:oar-exp-laws. Nếu $\beta_1 = \alpha$, thì $\omega^\alpha = \alpha$, một số epsilon dưới $\varepsilon_0$, điều mà phần 1 loại trừ. Vậy các số mũ nhiều nhất là $\beta_1 < \alpha$.
3. Theo phần 2, mỗi số mũ của $\alpha$ nhỏ hơn $\alpha$, mỗi số mũ của nó lại nhỏ hơn nữa, và cứ thế. Một dãy giảm các số thứ tự là hữu hạn (@prop:wo-basic-facts), nên mỗi nhánh của cây đều kết thúc, và cây là hữu hạn bằng quy nạp trên $\alpha$. Cho chiều ngược lại, dùng quy nạp trên chiều cao của cây. Cây rỗng là $0$. Nếu các số mũ của một cây nằm dưới $\varepsilon_0$, thì có hữu hạn số mũ, nên tất cả nằm dưới một $e_n$. Khi đó @lem:oar-normal-bound đặt cây dưới $\omega^{\beta_1 + 1} \le \omega^{e_n} = e_{n + 1}$.
:::

::: lean prop:oar-epsilon-zero
:::

Số epsilon tiếp theo $\varepsilon_1$ là giới hạn của $\varepsilon_0 + 1$, $\omega^{\varepsilon_0 + 1}$, $\omega^{\omega^{\varepsilon_0 + 1}}$, và cứ thế. Dạng chuẩn của $\varepsilon_0$ là $\omega^{\varepsilon_0}$, một cây không bao giờ kết thúc. Gói `examples/F3/cnf` chỉ biết các cây hữu hạn, nên nó dừng dưới $\varepsilon_0$.

::: check chk:oar-computing
1. So sánh $\omega^{\omega} \cdot 2 + 1$ với $\omega^{\omega + 1}$, và $\omega^3 \cdot 5 + \omega$ với $\omega^3 \cdot 5 + 7$.
2. Tính $(\omega^3 + \omega \cdot 2 + 1) + (\omega^2 \cdot 4 + 3)$ và $(\omega + 1) \cdot (\omega + 1) \cdot (\omega + 1)$.
3. $\omega^{\omega^{\omega^\omega}} + 1$ có nằm dưới $\varepsilon_0$ không? $\varepsilon_0 + 1$ có là một số epsilon không?
:::
