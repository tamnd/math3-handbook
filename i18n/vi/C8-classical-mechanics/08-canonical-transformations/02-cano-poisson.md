---
title: "Móc Poisson"
source: content/C8-classical-mechanics/08-canonical-transformations/02-cano-poisson.md
source_hash: "47df2f11"
translator: agent
reviewed_by: ""
---

Cho $(N, \omega)$ là một đa tạp symplectic, chẳng hạn $T^*Q$. Mỗi hàm trơn $g$ trên $N$ có một trường $X_g$. Ta hỏi một hàm khác $f$ thay đổi thế nào dọc theo dòng của $X_g$.

## Định nghĩa và các quy tắc

::: definition def:cano-poisson-bracket (Móc Poisson) {lean="none: math3-lean có định nghĩa này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Với hai hàm trơn $f$ và $g$ trên $N$, **móc Poisson** của chúng là hàm trơn
$$ \{f, g\} = \omega(X_f, X_g) . $$ {#eq:cano-bracket}
:::

Vì $i_{X_f}\omega = df$, ta có $\omega(X_f, X_g) = df(X_g)$. Vậy
$$ \{f, g\} = df(X_g) = X_gf , $$ {#eq:cano-bracket-derivative}
tức là tốc độ biến thiên của $f$ dọc theo dòng của $g$. Trong các tọa độ chính tắc, @eq:dfm-hamilton-equations cho
$$ \{f, g\} = \sum_{i = 1}^n \Bigl( \frac{\partial f}{\partial q^i}\frac{\partial g}{\partial p_i} - \frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q^i} \Bigr) = (\nabla f)^{\mathsf T}J\,\nabla g . $$ {#eq:cano-bracket-coordinates}
Nói riêng, chính các tọa độ có các móc
$$ \{q^i, q^j\} = 0 , \qquad \{p_i, p_j\} = 0 , \qquad \{q^i, p_j\} = \delta^i_j . $$ {#eq:cano-canonical-brackets}
Một số sách, chẳng hạn [@landau1976, §42], dùng dấu ngược lại.

::: proposition prop:cano-bracket-rules (Các quy tắc cho móc) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Với các hàm trơn $f, g, h$ trên $N$:

1. móc là song tuyến tính trên $\mathbb{R}$, và $\{g, f\} = -\{f, g\}$;
2. $\{fg, h\} = f\{g, h\} + \{f, h\}g$, và $\{f, c\} = 0$ với một hằng số $c$;
3. nếu $F$ trơn trên một tập mở của $\mathbb{R}^k$ chứa các giá trị của $(f_1, \dots, f_k)$, thì
$$ \{F(f_1, \dots, f_k), h\} = \sum_{j = 1}^k \frac{\partial F}{\partial x_j}(f_1, \dots, f_k)\,\{f_j, h\} . $$ {#eq:cano-bracket-chain}
:::

Bạn chứng minh điều này trong @exr:cano-bracket-rules. Với quy tắc 2, ta có thể tính móc của các đa thức mà không cần đạo hàm. Chẳng hạn
$$ \{q^2, p^2\} = 2q\{q, p^2\} = 4qp . $$ {#eq:cano-square-bracket}

## Một chương trình tính móc

Với các hàm được cho bằng một chương trình, ta dùng sai phân trung tâm.

::: algorithm alg:cano-bracket (Móc Poisson tại một điểm)
1. đầu vào: các hàm $f$ và $g$ của $z = (q, p) \in \mathbb{R}^{2n}$, một điểm $z$, và một bước $d > 0$
2. với một hàm $f$ và một chỉ số $i$, đặt $\delta_if = \bigl( f(z + de_i) - f(z - de_i) \bigr)/(2d)$
3. đặt $s = 0$
4. với $i = 1, \dots, n$: cộng $\delta_if \cdot \delta_{n + i}g - \delta_{n + i}f \cdot \delta_ig$ vào $s$
5. trả về $s$
:::

```go file=examples/C8/symplectic/symplectic.go region=bracket
n := len(z) / 2
diff := func(f Function, i int) float64 {
    a := append([]float64(nil), z...)
    b := append([]float64(nil), z...)
    a[i] += d
    b[i] -= d
    return (f(a) - f(b)) / (2 * d)
}
sum := 0.0
for i := 0; i < n; i++ {
    sum += diff(f, i)*diff(g, n+i) - diff(f, n+i)*diff(g, i)
}
return sum
```

Với các hàm trơn, sai số là $O(d^2)$ trong số học chính xác, và phép làm tròn thêm một sai số cỡ $\varepsilon/d$ với epsilon máy $\varepsilon$. Nếu $f$ và $g$ là các đa thức có bậc không quá $2$, thì sai phân trung tâm là chính xác, và chỉ còn lại phần làm tròn.

## Móc của các trường

::: proposition prop:cano-bracket-fields (Móc của các trường Hamilton) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Với các hàm trơn $f$ và $g$ trên $N$,
$$ [X_f, X_g] = -X_{\{f, g\}} . $$ {#eq:cano-bracket-fields}
:::

::: proof
Cho $Y$ là một trường trơn. Theo @thm:dfm-hamiltonian-flow, $\mathcal{L}_{X_f}\omega = 0$. Vậy @prop:tlie-product-rule, phần 3, cho
$$ X_f\bigl( \omega(X_g, Y) \bigr) = \omega([X_f, X_g], Y) + \omega(X_g, [X_f, Y]) . $$
Ở đây $\omega(X_g, \cdot) = dg$. Vậy số hạng thứ nhất là $X_f(Yg)$ và số hạng cuối là $[X_f, Y]g = X_f(Yg) - Y(X_fg)$. Do đó $\omega([X_f, X_g], Y) = Y(X_fg)$. Theo @eq:cano-bracket-derivative, $X_fg = \{g, f\} = -\{f, g\}$. Vậy $i_{[X_f, X_g]}\omega = -d\{f, g\}$, và đây là điều cần chứng minh.
:::

Dấu trừ thuộc về hai quy ước của chúng ta, $i_{X_H}\omega = dH$ và $[X, Y]f = X(Yf) - Y(Xf)$. Ta thử nó với $f = \frac12q^2$ và $g = p$. Khi đó $X_f = -q\,\partial_p$ và $X_g = \partial_q$, nên $[X_f, X_g] = -[\partial_q, -q\,\partial_p] = \partial_p$. Ở phía kia, $\{f, g\} = q$ và $X_q = -\partial_p$.

Theo @prop:vff-bracket-gap, móc của hai trường là khe hở của bốn dòng. Xuất phát tại $z$, đi theo $X_f$ trong thời gian $s$, rồi theo $X_g$ trong thời gian $s$, rồi theo $X_f$ trong thời gian $-s$, và theo $X_g$ trong thời gian $-s$. Trong một bản đồ, điểm cuối là
$$ z + s^2[X_f, X_g](z) + O(s^3) = z - s^2X_{\{f, g\}}(z) + O(s^3) . $$ {#eq:cano-gap}

@fig:cano-commutator cho thấy điều này với con lắc, bằng một phép trôi và một cú đẩy. Với $f = \frac12p^2$ và $g = -\cos q$ ta được $\{f, g\} = -p\sin q$, và trường $-X_{\{f, g\}} = (\sin q, -p\cos q)$.

::: figure fig:cano-commutator {fig=c8-cano-commutator width=1.0}
Khe hở của bốn dòng với $f = \frac12p^2$ và $g = -\cos q$ từ điểm $(1, 0.8)$. (a) Các chặng với $s = 0.5$, theo thứ tự $X_f$, $X_g$, $X_{-f}$, $X_{-g}$. Chúng không khép lại. (b) Khe hở chia cho $s^2$ với năm giá trị của $s$. Nó dần tới vectơ $-X_{\{f, g\}}(1, 0.8) = (0.841, -0.432)$ (mũi tên).
:::

## Đồng nhất thức Jacobi

::: theorem thm:cano-jacobi-identity (Đồng nhất thức Jacobi) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Với các hàm trơn $f, g, h$ trên $N$,
$$ \{f, \{g, h\}\} + \{g, \{h, f\}\} + \{h, \{f, g\}\} = 0 . $$ {#eq:cano-jacobi}
:::

Bạn chứng minh điều này trong @exr:cano-jacobi. Đồng nhất thức này nói rằng $\{\cdot, h\}$ cũng là một phép suy dẫn của móc. Cùng với tính phản đối xứng, nó trở thành
$$ \{\{f, g\}, h\} = \{\{f, h\}, g\} + \{f, \{g, h\}\} . $$ {#eq:cano-jacobi-derivation}

Vậy các hàm trơn trên $N$ với móc Poisson lập thành một đại số Lie thực (@def:lgp-lie-algebra). Ánh xạ $f \mapsto X_f$ đảo ngược móc, theo @eq:cano-bracket-fields. Ánh xạ $f \mapsto -X_f$ giữ nguyên móc. Nếu $N$ liên thông, thì các hàm có $X_f = 0$ là các hằng số [@arnold1989, §40].

::: check chk:cano-poisson
1. Tính $\{q, H\}$ và $\{p, H\}$ với $H = \frac1{2m}p^2 + U(q)$. Bạn nhận ra điều gì?
2. Tính $\{qp, q^ap^b\}$ với các số nguyên $a, b \ge 0$.
3. Cho $f$ và $g$ là các hàm chỉ của $q$. Tìm $\{f, g\}$ và $\{f, p_ig\}$.
:::
