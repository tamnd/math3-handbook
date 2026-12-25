---
title: "Công thức Freudenthal"
source: content/A9-lie-algebras/12-weyl-character-formula/05-wchf-freudenthal.md
source_hash: "33b7a65c"
translator: agent
reviewed_by: ""
---

Phần tử Casimir tác động lên $L(\lambda)$ như một số. Ta tính vết của nó trên một không gian trọng theo hai cách. Điều này cho một quy tắc tìm mỗi bội từ các bội của các trọng cao hơn.

## Giá trị của phần tử Casimir

Cho $c$ là phần tử Casimir của dạng Killing $\kappa$ của $\mathfrak{g}$. Ta chọn cơ sở phù hợp với các nghiệm. Theo @prop:rtsp-orthogonality, $\kappa$ ghép cặp $L_\alpha$ với $L_{-\alpha}$, và $H$ trực giao với mọi không gian nghiệm. Với $\alpha \in \Phi^+$ chọn $x_\alpha \in L_\alpha$ và $y_\alpha \in L_{-\alpha}$ với $\kappa(x_\alpha, y_\alpha) = 1$. Khi đó $[x_\alpha, y_\alpha] = t_\alpha$ theo @lem:rtsp-root-facts, trong đó $t_\alpha \in H$ thỏa mãn $\mu(t_\alpha) = (\mu, \alpha)$ với mọi $\mu \in H^*$. Chọn các cơ sở đối ngẫu $h_1, \dots, h_\ell$ và $h'_1, \dots, h'_\ell$ của $H$. Khi đó
$$ c = \sum_{i=1}^{\ell} h_ih'_i + \sum_{\alpha \in \Phi^+} (x_\alpha y_\alpha + y_\alpha x_\alpha) . $$ {#eq:wchf-casimir}

Tổng thứ nhất tác động lên một vectơ có trọng $\mu$ như $\sum_i \mu(h_i)\mu(h'_i)$. Số này là $(\mu, \mu)$. Thật vậy, $\mu(h) = \kappa(t_\mu, h)$, và $t_\mu = \sum_i \kappa(t_\mu, h'_i)h_i$, nên $\kappa(t_\mu, t_\mu) = \sum_i \kappa(t_\mu, h'_i)\kappa(h_i, t_\mu)$.

::: proposition prop:wchf-casimir-value (Giá trị trên một môđun trọng cao nhất) {lean="none: Mathlib has no Casimir element of a semisimple Lie algebra"}
Cho $\lambda \in H^*$. Phần tử Casimir $c$ của dạng Killing tác động lên mọi môđun trọng cao nhất có trọng cao nhất $\lambda$ như số
$$ \chi_\lambda(c) = (\lambda, \lambda + 2\rho) = (\lambda + \rho, \lambda + \rho) - (\rho, \rho) . $$
:::

::: proof
Theo @prop:wchf-center-scalar chỉ cần xét một vectơ trọng cao nhất $v$. Ta có $x_\alpha v = 0$, nên
$$ (x_\alpha y_\alpha + y_\alpha x_\alpha)v = [x_\alpha, y_\alpha]v = \lambda(t_\alpha)v = (\lambda, \alpha)v . $$
Tổng trên $\alpha \in \Phi^+$ là $(\lambda, 2\rho)v$. Cùng với phần từ $H$ ta được $(\lambda, \lambda) + (\lambda, 2\rho)$. Dạng thứ hai của số này suy ra từ tính song tuyến tính.
:::

Với một bội khác $t\kappa$ của dạng Killing, cả phần tử Casimir lẫn dạng trên $H^*$ đều được nhân với $t^{-1}$. Vậy công thức vẫn đúng khi cả hai thuộc về cùng một dạng.

::: example ex:wchf-casimir-two-forms (Hai dạng)
Với $\mathfrak{sl}_2$ dạng $\operatorname{tr}(xy)$ cho $(\alpha, \alpha) = 2$. Với $\lambda = \lambda(h)\rho$ và $\rho = \tfrac12\alpha$ giá trị là $\tfrac12\lambda(h)(\lambda(h) + 2)$, như trong @eq:wchf-sl2-scalar. Dạng Killing cho một phần tư của số này.

Với $\mathfrak{sl}_3$ dạng $\operatorname{tr}(xy)$ cho $(\alpha, \alpha) = 2$ với mọi nghiệm. Khi đó $(a\omega_1 + b\omega_2, a\omega_1 + b\omega_2) = \tfrac23(a^2 + ab + b^2)$, và giá trị trên $L(a, b)$ là
$$ \tfrac23(a^2 + ab + b^2) + 2(a + b) . $$ {#eq:wchf-casimir-sl3}
Trên $L(1, 0)$, $L(1, 1)$ và $L(2, 0)$ giá trị này là $\tfrac83$, $6$ và $\tfrac{20}{3}$. Đó là các số của @ex:ssla-casimir-sl3 và @ex:ssla-casimir-tensor. Phần tử Casimir của dạng Killing có một phần sáu của các giá trị này.
:::

## Chuẩn giảm

::: lemma lem:wchf-norm (Trọng cao nhất ở xa điểm $-\rho$ nhất) {lean="none: needs the theorem of the highest weight and the Weyl group action on weights; Mathlib has neither"}
Cho $\lambda \in \Lambda^+$, và cho $\mu \neq \lambda$ là một trọng của $L(\lambda)$. Khi đó $\lvert\mu + \rho\rvert < \lvert\lambda + \rho\rvert$.
:::

::: proof
Cho $\mu'$ là trọng trội trong quỹ đạo của $\mu$. Nó là một trọng của $L(\lambda)$, nên @eq:hwm-norm cho $(\mu, \mu) = (\mu', \mu') \leq (\lambda, \lambda)$. Ngoài ra $\lambda - \mu = \sum k_i\alpha_i$ với các số nguyên $k_i \geq 0$ không đồng thời bằng $0$. Theo @prop:wchf-rho, $(\rho, \alpha_i) = \tfrac12(\alpha_i, \alpha_i) > 0$. Vậy $(\lambda, \rho) - (\mu, \rho) > 0$. Bây giờ $\lvert\mu + \rho\rvert^2 = (\mu, \mu) + 2(\mu, \rho) + (\rho, \rho)$, và từ đó suy ra khẳng định.
:::

## Công thức

::: theorem thm:wchf-freudenthal (Công thức Freudenthal) {lean="none: needs the Casimir element and the theorem of the highest weight, which Mathlib does not have"}
Cho $\lambda \in \Lambda^+$ và $\mu \in \Lambda$, và viết $m(\mu) = \dim L(\lambda)_\mu$. Khi đó
$$ \bigl(\lvert\lambda + \rho\rvert^2 - \lvert\mu + \rho\rvert^2\bigr)\, m(\mu) = 2\sum_{\alpha \in \Phi^+}\sum_{k \geq 1} (\mu + k\alpha, \alpha)\, m(\mu + k\alpha) . $$ {#eq:wchf-freudenthal}
:::

Đây là **công thức Freudenthal**. Tổng là hữu hạn, vì $L(\lambda)$ có hữu hạn trọng. Nếu $\mu$ là một trọng và $\mu \neq \lambda$, thì thừa số ở vế trái là dương theo @lem:wchf-norm. Vậy công thức xác định $m(\mu)$ từ các bội của các trọng $\mu + k\alpha$, tất cả đều cao hơn $\mu$. Công thức không thay đổi khi dạng được nhân với một số dương.

::: proof
Kế hoạch là tính vết của $c$ trên $V_\mu$, trong đó $V = L(\lambda)$. Với mỗi nghiệm dương vết của $x_\alpha y_\alpha$ trên $V_\mu$ là một tổng dọc theo đường $\mu, \mu + \alpha, \mu + 2\alpha, \dots$

*Một nghiệm.* Cho $\alpha \in \Phi^+$. Toán tử $y_\alpha$ đưa $V_\nu$ vào $V_{\nu - \alpha}$, và $x_\alpha$ đưa trở lại. Cho $g_\alpha(\nu)$ là vết của $x_\alpha y_\alpha$ trên $V_\nu$, với $g_\alpha(\nu) = 0$ nếu $V_\nu = 0$. Với các ánh xạ tuyến tính $A : X \to Y$ và $B : Y \to X$ giữa các không gian hữu hạn chiều, $\operatorname{tr}(BA) = \operatorname{tr}(AB)$. Với $X = V_\nu$, $Y = V_{\nu + \alpha}$, $A = x_\alpha$ và $B = y_\alpha$ ta thấy rằng vết của $y_\alpha x_\alpha$ trên $V_\nu$ là $g_\alpha(\nu + \alpha)$. Hiệu $x_\alpha y_\alpha - y_\alpha x_\alpha = t_\alpha$ tác động lên $V_\nu$ như số $(\nu, \alpha)$. Vậy
$$ g_\alpha(\nu) - g_\alpha(\nu + \alpha) = (\nu, \alpha)\, m(\nu) . $$ {#eq:wchf-trace-step}
Cộng các phương trình này với $\nu = \mu, \mu + \alpha, \mu + 2\alpha, \dots$ Từ một chỗ nào đó trở đi mọi số hạng là $0$, nên
$$ g_\alpha(\mu) = \sum_{k \geq 0} (\mu + k\alpha, \alpha)\, m(\mu + k\alpha) . $$ {#eq:wchf-trace-sum}

*Mọi nghiệm.* Theo @prop:wchf-casimir-value vết của $c$ trên $V_\mu$ là $(\lambda, \lambda + 2\rho)\,m(\mu)$. Theo @eq:wchf-casimir nó cũng là
$$ (\mu, \mu)\, m(\mu) + \sum_{\alpha \in \Phi^+} \bigl(g_\alpha(\mu) + g_\alpha(\mu + \alpha)\bigr) . $$
Theo @eq:wchf-trace-step và @eq:wchf-trace-sum biểu thức trong ngoặc là $(\mu, \alpha)m(\mu) + 2\sum_{k \geq 1} (\mu + k\alpha, \alpha)m(\mu + k\alpha)$. Tổng của các số $(\mu, \alpha)$ là $(\mu, 2\rho)$. Vậy
$$ \bigl((\lambda, \lambda + 2\rho) - (\mu, \mu + 2\rho)\bigr)m(\mu) = 2\sum_{\alpha \in \Phi^+}\sum_{k \geq 1} (\mu + k\alpha, \alpha)\, m(\mu + k\alpha) . $$
Thừa số ở vế trái là $\lvert\lambda + \rho\rvert^2 - \lvert\mu + \rho\rvert^2$.
:::

Chứng minh không giả thiết rằng $\mu$ là một trọng hay $\mu \neq 0$. Với $\mu = 0$ tổng ở vế phải là $2\sum_\alpha\sum_{k \geq 1} k(\alpha, \alpha)m(k\alpha)$.

::: example ex:wchf-freudenthal-22 (Môđun $L(2, 2)$ của $\mathfrak{sl}_3$)
Ta lấy $(\alpha, \alpha) = 2$. Khi đó $\lvert(a, b)\rvert^2 = \tfrac23(a^2 + ab + b^2)$, và $(\nu, \alpha_1)$, $(\nu, \alpha_2)$ là các tọa độ của $\nu$. Đặt $\theta = \alpha_1 + \alpha_2 = (1, 1)$. Ở đây $\lambda + \rho = (3, 3)$ có bình phương chuẩn $18$, và $m(2, 2) = 1$. Chỉ cần xét các trọng trội, vì $W$ giữ nguyên các bội.

- $\mu = (3, 0) = \lambda - \alpha_2$. Thừa số là $18 - 14 = 4$. Trọng cao hơn duy nhất trên ba đường là $\mu + \alpha_2 = (2, 2)$, với $((2, 2), \alpha_2) = 2$. Vậy $4m = 2 \cdot 2$ và $m(3, 0) = 1$. Theo tính đối xứng $m(0, 3) = 1$.
- $\mu = (1, 1)$. Thừa số là $18 - 8 = 10$. Các trọng cao hơn là $\mu + \alpha_1 = (3, 0)$, $\mu + \alpha_2 = (0, 3)$ và $\mu + \theta = (2, 2)$. Vậy $10m = 2(3 + 3 + 4) = 20$ và $m(1, 1) = 2$.
- $\mu = 0$. Thừa số là $18 - 2 = 16$. Với mỗi nghiệm trong ba nghiệm dương, $\alpha$ thuộc quỹ đạo của $(1, 1)$ và $2\alpha$ thuộc quỹ đạo của $(2, 2)$. Vậy $16m = 2 \cdot 3 \cdot (2 \cdot 2 + 4 \cdot 1) = 48$ và $m(0) = 3$.

@fig:wchf-freudenthal-steps cho thấy các bước. Cùng phương pháp đó cho @fig:wchf-64.
:::

::: figure fig:wchf-freudenthal-steps {fig=a9-wchf-freudenthal-steps width=0.98}
Các bội của $L(2, 2)$ theo thứ tự tính toán. Ô thứ nhất có quỹ đạo của $(2, 2)$. Ô thứ hai thêm các quỹ đạo của $(3, 0)$ và $(0, 3)$, ô thứ ba thêm quỹ đạo của $(1, 1)$, và ô cuối thêm $0$. Các trọng mới được đánh dấu bằng một vòng tròn đậm. Các đường cho thấy những trọng đi vào tổng của một trọng trội mới.
:::

::: figure fig:wchf-64 {fig=a9-wchf-64 width=0.72}
$37$ trọng của môđun $L(3, 3)$ của $\mathfrak{sl}_3$ cùng các bội $1, 2, 3, 4$ của chúng. Bốn lớp vỏ có $18$, $12$, $6$ và $1$ trọng. Vậy số chiều là $18 \cdot 1 + 12 \cdot 2 + 6 \cdot 3 + 1 \cdot 4 = 64$.
:::

## Thuật toán

::: algorithm alg:wchf-freudenthal (Các bội từ trên xuống)
Đầu vào: các số nguyên $\langle\alpha_i, \alpha_j\rangle$ và một trọng trội $\lambda$. Đầu ra: $m(\mu)$ với mọi trọng trội $\mu \leq \lambda$.

1. Liệt kê các trọng trội $\mu \leq \lambda$ bằng @alg:hwm-dominant, sao cho tổng các hệ số của $\lambda - \mu$ không giảm. Đặt $m(\lambda) = 1$.
2. Với mỗi $\mu \neq \lambda$ của danh sách, theo thứ tự, và mỗi $\alpha \in \Phi^+$, đi qua $\nu = \mu + \alpha, \mu + 2\alpha, \dots$ chừng nào $\nu$ còn là một trọng. Tìm $m(\nu)$ là $m(\nu')$ với trọng trội $\nu'$ trong quỹ đạo của $\nu$. Cộng $2(\nu, \alpha)m(\nu)$ vào một tổng.
3. Chia tổng cho $(\lambda + \mu + 2\rho, \lambda - \mu)$ để được $m(\mu)$.
:::

Số chia là thừa số của @eq:wchf-freudenthal. Ta có thể dừng ở $\nu$ đầu tiên không phải là một trọng. Thật vậy, tổng của các không gian $V_{\mu + k\alpha}$ là một môđun của bản sao của $\mathfrak{sl}_2$ thuộc về $\alpha$, và các trọng của nó là $\langle\mu, \alpha\rangle + 2k$. Theo @prop:sltw-symmetric các bội tăng cho đến giữa rồi giảm, nên các trọng không có khoảng trống. Trọng trội $\nu'$ đứng trước $\mu$ trong danh sách: theo @prop:hwm-weight-set mọi trọng trong quỹ đạo của nó đều $\leq \nu'$, nên $\mu < \nu \leq \nu'$.

```go file=examples/A9/characters/characters.go region=freudenthal
m := map[string]int{fmt.Sprint(lambda): 1}
for _, x := range dominant[1:] { // from the top down
    sum := 0
    for k, alpha := range s.positive {
        nu := plus(x.mu, s.asWeight[k])
        for m[fmt.Sprint(top(c, nu))] > 0 { // nu is a weight
            sum += 2 * s.form(nu, alpha) * m[fmt.Sprint(top(c, nu))]
            nu = plus(nu, s.asWeight[k])
        }
    }
    factor := 0 // (lambda + mu + 2 rho, lambda - mu)
    for j, g := range x.gamma {
        factor += (lambda[j] + x.mu[j] + 2) * g * s.lengths[j]
    }
    m[fmt.Sprint(x.mu)] = sum / factor
}
return m
```

Với $E_8$, các trọng trội của $L(\omega_1)$ là $\omega_1$, $\omega_8$ và $0$. Các quỹ đạo có $2160$, $240$ và $1$ phần tử, và chương trình tìm được các bội $1$, $7$ và $35$. Vậy $\dim L(\omega_1) = 2160 + 7 \cdot 240 + 35 = 3875$.

::: check chk:wchf-freudenthal
1. Phần tử Casimir của dạng Killing có giá trị $1$ trên môđun phụ hợp của một đại số đơn. Phương trình nào cho nghiệm cao nhất $\theta$ suy ra từ đó?
2. Dùng @eq:wchf-freudenthal với $\mathfrak{sl}_2$ để chứng tỏ rằng mọi trọng của $V(m)$ có bội $1$.
3. Trong bước 2 của @alg:wchf-freudenthal, các $\nu$ nào xuất hiện với $\mathfrak{sl}_3$, $\lambda = (1, 1)$ và $\mu = 0$?
:::
