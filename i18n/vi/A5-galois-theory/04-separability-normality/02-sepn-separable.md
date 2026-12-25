---
title: Đa thức tách được
source: content/A5-galois-theory/04-separability-normality/02-sepn-separable.md
source_hash: "88b1561c"
translator: agent
reviewed_by: ""
---

Một đa thức có các nghiệm phân biệt thì có số nghiệm bằng bậc của nó, và đó là những đa thức mà với chúng các phép đếm của Chương 2 cho kết quả chính xác. Chúng được đặt một cái tên.

## Đa thức và phần tử tách được

::: definition def:sepn-separable (Tách được)
Cho $K$ là một trường.

1. Một đa thức $f \in K[x]$ bậc ít nhất 1 là một **đa thức tách được** khi nó không có nghiệm bội nào trong một trường phân rã. Trong trường hợp ngược lại, $f$ là một **đa thức không tách được**.
2. Cho $L/K$ là một mở rộng. Một phần tử $\alpha \in L$ đại số trên $K$ là một **phần tử tách được** trên $K$ khi đa thức tối tiểu $m_\alpha$ của nó trên $K$ tách được.
3. Một mở rộng đại số $L/K$ là một **mở rộng tách được** khi mọi phần tử của $L$ đều tách được trên $K$.
:::

::: lean def:sepn-separable
:::

Theo @thm:sepn-multiple-root, $f$ tách được đúng khi $\gcd(f, f') = 1$, và điều này không phụ thuộc vào trường phân rã. Đa thức $x^2 - 2$ tách được trên $\mathbb{Q}$. Đa thức $(x - 1)^2$ thì không, trên bất kỳ trường nào. Một số sách cũ gọi một đa thức là tách được khi mỗi nhân tử bất khả quy của nó có các nghiệm phân biệt, nên $(x - 1)^2$ sẽ thỏa. Ta theo Mathlib, nơi `Polynomial.Separable f` nói rằng $f$ và $f'$ nguyên tố cùng nhau.

Với một đa thức bất khả quy, phép thử bằng ước chung lớn nhất trở thành một phép thử trên riêng $f'$.

::: theorem thm:sepn-char-zero (Đa thức bất khả quy và đạo hàm)
Cho $f \in K[x]$ bất khả quy.

1. $f$ tách được đúng khi $f' \neq 0$.
2. Nếu $K$ có đặc số 0, thì $f$ tách được. Vậy mọi mở rộng đại số của một trường đặc số 0 đều tách được.
:::

::: proof
1. Ước chung lớn nhất $d$ của $f$ và $f'$ chia hết $f$. Vì $f$ bất khả quy, $d$ bằng 1 hoặc bằng $f$ chia cho hệ số cao nhất của nó. Nếu $f' \neq 0$, thì $\deg f' < \deg f$, nên $f$ không chia hết $f'$, và $d = 1$. Nếu $f' = 0$, thì $d = \gcd(f, 0)$ có bậc bằng bậc của $f$, tức ít nhất 1. Theo @thm:sepn-multiple-root, $f$ tách được trong trường hợp thứ nhất và không tách được trong trường hợp thứ hai.

2. Cho $f = a_nx^n + \dots + a_0$ với $n \geq 1$ và $a_n \neq 0$. Hệ số của $x^{n-1}$ trong $f'$ là $na_n$, khác 0 trong đặc số 0. Vậy $f' \neq 0$, và phần 1 áp dụng được. Với một mở rộng đại số, mỗi đa thức tối tiểu là bất khả quy nên tách được.
:::

::: lean thm:sepn-char-zero
:::

Vậy trên $\mathbb{Q}$, $\mathbb{R}$ và $\mathbb{C}$, mọi đa thức bất khả quy đều có các nghiệm phân biệt, và mọi mở rộng đại số đều tách được. Giả thiết “bất khả quy” là quan trọng: $x^2$ không tách được trên $\mathbb{Q}$.

## Đặc số $p$

Trong đặc số $p$, phần 1 của @thm:sepn-char-zero vẫn đúng, nhưng $f' = 0$ có thể xảy ra. Mệnh đề tiếp theo nói chính xác khi nào.

::: proposition prop:sepn-inseparable-form (Dạng của một đa thức không tách được)
Cho $K$ có đặc số $p > 0$ và $f \in K[x]$.

1. $f' = 0$ đúng khi $f = g(x^p)$ với một $g \in K[x]$ nào đó, tức là khi chỉ có các lũy thừa $x^{kp}$ xuất hiện trong $f$.
2. Một đa thức $f$ bất khả quy và không tách được có dạng $g(x^p)$.
:::

::: proof
1. Hệ số của $x^{i-1}$ trong $f'$ là $ia_i$. Trong một trường đặc số $p$, $i \cdot 1 = 0$ đúng khi $p \mid i$. Vậy $ia_i = 0$ đúng khi $a_i = 0$ hoặc $p \mid i$. Mọi hệ số này đều bằng 0 đúng khi $a_i = 0$ với mọi $i$ nguyên tố cùng nhau với $p$.

2. Theo @thm:sepn-char-zero, một đa thức $f$ bất khả quy và không tách được có $f' = 0$, và phần 1 áp dụng được.
:::

::: lean prop:sepn-inseparable-form
:::

Trên chính $\mathbb{F}_p$, một đa thức $f$ như vậy không bao giờ bất khả quy, như mục tiếp theo chỉ ra. Ta cần một trường lớn hơn. Cho $K = \mathbb{F}_p(t)$ là trường các thương của $\mathbb{F}_p[t]$, tức các hàm phân thức theo một biến $t$ (A4, @thm:idom-fraction-field).

::: example ex:sepn-xp-t (Một đa thức bất khả quy không tách được)
Cho $K = \mathbb{F}_p(t)$ và $f = x^p - t \in K[x]$. Khi đó $f' = px^{p-1} = 0$.

Cho $\beta$ là một nghiệm của $f$ trong một trường phân rã $L$, nên $\beta^p = t$. Theo @prop:idom-frobenius-hom, phép nâng lên lũy thừa $p$ là một đồng cấu vành của $L[x]$, nên
$$ x^p - t = x^p - \beta^p = (x - \beta)^p . $$
Vậy $f$ có nghiệm duy nhất $\beta$, với bội $p$.

Đa thức $f$ bất khả quy. Một nhân tử monic của $f$ trong $K[x]$ cũng là một nhân tử monic của $(x - \beta)^p$ trong $L[x]$. Theo tính phân tích duy nhất trong $L[x]$, nó bằng $(x - \beta)^k$ với một $k$ nào đó. Giả sử $1 \leq k \leq p - 1$. Hệ số của $x^{k-1}$ trong $(x - \beta)^k$ là $-k\beta$, và nó nằm trong $K$. Vì $k \cdot 1 \neq 0$ trong $K$, ta được $\beta \in K$. Viết $\beta = a/b$ với $a, b \in \mathbb{F}_p[t]$ và $b \neq 0$. Khi đó $tb^p = a^p$. Bậc theo $t$ của hai vế cho $1 + p\deg b = p\deg a$, điều này sai theo modulo $p$. Vậy không có $k$ nào như vậy, và $f$ bất khả quy.
:::

@fig:sepn-inseparable đặt điều này bên cạnh đặc số 0. Trên $\mathbb{C}$, đa thức $x^5 - 2$ có năm nghiệm phân biệt nằm trên một đường tròn. Trên $\mathbb{F}_5(t)$, năm nghiệm của $x^5 - t$ dồn lại thành một.

::: figure fig:sepn-inseparable {fig=a5-sepn-inseparable width=0.9}
Trái: năm nghiệm của $x^5 - 2$ trong $\mathbb{C}$, phân biệt và trải đều trên một đường tròn, như với mọi đa thức bất khả quy trong đặc số 0. Phải: trên $K = \mathbb{F}_5(t)$, đa thức $x^5 - t$ bất khả quy và bằng $(x - \beta)^5$, với một nghiệm $\beta$ bội 5.
:::

Phần tử $\beta$ của ví dụ là đại số trên $K$ với bậc $p$, và nó không tách được. Vậy $K(\beta)/K$ là một mở rộng bậc $p$ không tách được. Điều này không thể xảy ra trên $\mathbb{Q}$, theo @thm:sepn-char-zero.

## Phân tích không có nhân tử bình phương

Ước chung lớn nhất với đạo hàm làm được nhiều hơn việc phát hiện nghiệm bội. Lặp lại nhiều lần, nó phân loại các nhân tử của $f$ theo bội của chúng. Trên $\mathbb{Q}$, viết
$$ f = c\,a_1a_2^2a_3^3\cdots a_k^k , $$
trong đó các $a_i$ là monic, có các nghiệm phân biệt, và đôi một không có nghiệm chung. Đây là phân tích không có nhân tử bình phương của $f$. Mỗi $a_i$ là tích các nhân tử bất khả quy bội $i$ của $f$, nhưng ta tìm nó mà không cần phân tích thành nhân tử.

Theo phần 4 của @thm:sepn-multiple-root, $g = \gcd(f, f') = a_2a_3^2\cdots a_k^{k-1}$. Vậy $b = f/g$ chứa mỗi nghiệm của $f$ đúng một lần. Thuật toán Yun sau đó tách lần lượt $a_1$, $a_2$, ... ra từng cái một.

::: algorithm alg:sepn-squarefree (Phân tích không có nhân tử bình phương)
1. $g \gets \gcd(f, f')$, $b \gets f/g$, $c \gets f'/g$, $d \gets c - b'$
2. trong khi $\deg b > 0$:
3. | $a \gets \gcd(b, d)$ và thêm $a$ vào danh sách
4. | $b \gets b/a$, $c \gets d/a$, $d \gets c - b'$
5. trả về danh sách $a_1, a_2, \dots$
:::

```go file=examples/A5/separable/separable.go region=yun
g := poly.GCD(f, Derivative(f)) // the multiple part of f
b, _ := poly.DivMod(f, g)       // each root once
c, _ := poly.DivMod(Derivative(f), g)
d := poly.Sub(c, Derivative(b))
for b.Degree() > 0 {
    a := poly.GCD(b, d) // the roots of multiplicity len(out) + 1
    out = append(out, a)
    b, _ = poly.DivMod(b, a)
    c, _ = poly.DivMod(d, a)
    d = poly.Sub(c, Derivative(b))
}
```

```go file=examples/A5/separable/separable.go region=yunfp
c := fpoly.GCD(f, DerivativeFp(f))
w, _ := f.DivMod(c) // the factors of multiplicity prime to p, once each
for i := 1; w.Deg() > 0; i++ {
    y := fpoly.GCD(w, c)
    if z, _ := w.DivMod(y); z.Deg() > 0 {
        out[i] = z // the factors of multiplicity exactly i
    }
    w = y
    c, _ = c.DivMod(y)
}
if c.Deg() > 0 { // now c' = 0, so c = h(x^p) = h(x)^p
    for k, g := range SquareFreeFp(PthRoot(c)) {
        out[k*p] = g
    }
}
```

Chẳng hạn, trên $\mathbb{F}_5$, đa thức $x^5 - 2$ có đạo hàm bằng 0. Vòng lặp không tìm được gì, căn bậc $p$ là $x - 2$, và kết quả là $x^5 - 2 = (x - 2)^5$.

::: check chk:sepn-separable
1. $x^4 + 1$ có tách được trên $\mathbb{Q}$ không? $x^4 + x^2 + 1$ có bất khả quy trên $\mathbb{Q}$ không, và nó có tách được không?
2. Trên $\mathbb{F}_3(t)$, đa thức nào trong $x^3 - t$, $x^6 - t$ và $x^3 - x - t$ có đạo hàm bằng 0?
3. Vì sao lập luận của @ex:sepn-xp-t không đúng với $x^p - t^p$?
:::
