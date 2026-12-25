---
title: Định lý phần tử nguyên thủy
source: content/A5-galois-theory/04-separability-normality/06-sepn-primitive.md
source_hash: "cccff2b7"
translator: agent
reviewed_by: ""
---

Chương 1 đã chỉ ra rằng $\mathbb{Q}(\sqrt 2, \sqrt 3) = \mathbb{Q}(\sqrt 2 + \sqrt 3)$ (@prop:fext-sqrt2-sqrt3). Một trường sinh bởi hai phần tử hóa ra được sinh bởi một phần tử. Mục này chỉ ra rằng điều đó luôn xảy ra với các mở rộng hữu hạn tách được. Mở rộng đơn là loại dễ làm việc nhất, vì $K(\gamma) \cong K[x]/(m_\gamma)$ (@thm:fext-simple-structure).

Cho $L/K$ là một mở rộng. Một phần tử $\gamma \in L$ với $L = K(\gamma)$ là một **phần tử nguyên thủy** của $L/K$.

## Định lý

::: theorem thm:sepn-primitive-element (Định lý phần tử nguyên thủy)
Mọi mở rộng hữu hạn tách được $L/K$ đều có một phần tử nguyên thủy. Chính xác hơn, cho $L = K(\alpha, \beta)$ hữu hạn với $\beta$ tách được trên $K$, và cho $K$ vô hạn. Khi đó $L = K(\alpha + c\beta)$ với mọi $c \in K$ trừ hữu hạn giá trị.
:::

::: lean thm:sepn-primitive-element
:::

Đây là **định lý phần tử nguyên thủy**. Trong phần thứ hai, chỉ $\beta$ cần tách được; $\alpha$ có thể là một phần tử đại số bất kỳ.

::: proof
Cho $K$ hữu hạn. Khi đó $L$ hữu hạn, và nhóm $L^\times$ các phần tử khác không của nó là cyclic theo A3, @prop:fab-field-cyclic. Một phần tử sinh $\gamma$ của $L^\times$ cho $L = K(\gamma)$, vì mọi phần tử khác không của $L$ là một lũy thừa của $\gamma$.

Cho $K$ vô hạn và $L = K(\alpha, \beta)$ với $\beta$ tách được. Cho $f = m_\alpha$ và $g = m_\beta$ trên $K$, và cho $M$ là một mở rộng của $L$ mà trên đó $f$ và $g$ phân rã. Cho $\alpha = \alpha_1, \dots, \alpha_r$ là các nghiệm của $f$ trong $M$, và $\beta = \beta_1, \dots, \beta_s$ là các nghiệm của $g$. Chúng phân biệt, vì $g$ tách được. Với $j \neq 1$ và mỗi $i$, phương trình $\alpha_i + c\beta_j = \alpha + c\beta$ có nhiều nhất một nghiệm $c$, cụ thể là
$$ c = \frac{\alpha_i - \alpha}{\beta - \beta_j} . $$
Vậy có nhiều nhất $r(s - 1)$ phần tử $c \in K$ là xấu. Vì $K$ vô hạn, ta có thể chọn $c \in K$ tránh được tất cả chúng.

Đặt $\gamma = \alpha + c\beta$ và $E = K(\gamma)$, nên $E \subseteq L$. Đa thức $h(x) = f(\gamma - cx)$ có hệ số trong $E$. Nó có nghiệm $\beta$, vì $h(\beta) = f(\alpha) = 0$. Với $j \neq 1$, theo cách chọn $c$, $\gamma - c\beta_j$ không trùng với $\alpha_i$ nào, nên $h(\beta_j) \neq 0$. Do đó $\beta$ là nghiệm chung duy nhất của $h$ và $g$ trong $M$. Vì $g$ có các nghiệm phân biệt, $\gcd(h, g) = x - \beta$ trong $M[x]$.

Cả $h$ và $g$ đều nằm trong $E[x]$, và theo phần 2 của @thm:sepn-multiple-root, ước chung lớn nhất của chúng trong $E[x]$ cũng là ước chung lớn nhất trong $M[x]$. Vậy $x - \beta \in E[x]$, và $\beta \in E$. Khi đó $\alpha = \gamma - c\beta \in E$, và $L = K(\alpha, \beta) \subseteq E$. Vậy $L = K(\gamma)$.

Cuối cùng, cho $L/K$ hữu hạn và tách được với $K$ vô hạn. Viết $L = K(\alpha_1, \dots, \alpha_n)$ với mọi $\alpha_i$ tách được. Dùng phần thứ hai $n - 1$ lần, $K(\alpha_1, \alpha_2) = K(\gamma_2)$, rồi $K(\gamma_2, \alpha_3) = K(\gamma_3)$, và cứ thế cho tới $L = K(\gamma_n)$.
:::

Chứng minh này mang tính kiến thiết. Các giá trị xấu của $c$ là những giá trị mà tại đó hai trong các số $\alpha_i + c\beta_j$ trùng nhau. @fig:sepn-primitive vẽ các số này với $\sqrt 2$ và $\sqrt 3$ như các đường thẳng theo $c$.

::: figure fig:sepn-primitive {fig=a5-sepn-primitive width=0.95}
Bốn giá trị $\pm\sqrt 2 \pm c\sqrt 3$ như các đường thẳng theo $c$, vẽ với chiều cao thu nhỏ. Các đường có cùng dấu của $\sqrt 3$ thì song song. Chúng cắt nhau tại $c = 0$ và tại $c = \pm\sqrt{2/3} \approx \pm 0.816$. Tại $c = 1$, bốn giá trị phân biệt, nên $\sqrt 2 + \sqrt 3$ có bốn phần tử liên hợp và có bậc 4.
:::

::: example ex:sepn-sqrt23-primitive (Một phần tử nguyên thủy của Q(√2, √3))
Cho $\alpha = \sqrt 2$ và $\beta = \sqrt 3$. Các giá trị xấu là nghiệm của $\alpha_i + c\beta_j = \sqrt 2 + c\sqrt 3$ với $\beta_j = -\sqrt 3$. Chúng là $c = 0$, ứng với $\alpha_i = \sqrt 2$, và $c = -\sqrt 2/\sqrt 3$, ứng với $\alpha_i = -\sqrt 2$. Giá trị thứ hai là số vô tỉ. Vậy mọi $c \in \mathbb{Q}$ khác không đều dùng được, và $\gamma = \sqrt 2 + \sqrt 3$ là một phần tử nguyên thủy. Đa thức tối tiểu của nó là $x^4 - 10x^2 + 1$ (@ex:fext-minpoly-sqrt23).

Chứng minh cũng cho ta biết cách lấy lại $\sqrt 2$ và $\sqrt 3$ từ $\gamma$. Ở đây $\gamma^3 = 11\sqrt 2 + 9\sqrt 3$, nên
$$ \sqrt 2 = \tfrac12(\gamma^3 - 9\gamma) , \qquad \sqrt 3 = \tfrac12(11\gamma - \gamma^3) . $$
:::

Một phần tử nguyên thủy nhìn thấy mọi trường trung gian. Nếu $K \subseteq E \subseteq K(\gamma)$, thì đa thức tối tiểu $m_{\gamma, E}$ chia hết $m_{\gamma, K}$, và @exr:sepn-artin chỉ ra rằng $E$ được sinh trên $K$ bởi các hệ số của nó. @fig:sepn-primitive-lattice gắn nhãn dàn các trường trung gian của $\mathbb{Q}(\sqrt 2, \sqrt 3)$ theo cách này. Vì $m_{\gamma, K}$ chỉ có hữu hạn ước monic, một mở rộng đơn chỉ có hữu hạn trường trung gian.

::: figure fig:sepn-primitive-lattice {fig=a5-sepn-primitive-lattice width=0.95}
Các trường trung gian của $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, mỗi trường được gắn nhãn bằng đa thức tối tiểu của $\gamma = \sqrt 2 + \sqrt 3$ trên nó. Mỗi đa thức chia hết $x^4 - 10x^2 + 1$ trên $L$, và các hệ số của nó sinh ra trường: $\sqrt 2$ với $x^2 - 2\sqrt 2x - 1$, $\sqrt 3$ với $x^2 - 2\sqrt 3x + 1$, và $\sqrt 6$ với $x^2 - (5 + 2\sqrt 6)$.
:::

::: example ex:sepn-cbrt2-omega-primitive (Một phần tử nguyên thủy của Q(∛2, ω))
Cho $\theta = \sqrt[3]{2}$ và $L = \mathbb{Q}(\theta, \omega)$, có bậc 6. Thử $\gamma = \theta + \omega$, với $c = 1$. Sáu tự đẳng cấu của $L$ (@prop:splf-cbrt2-s3) biến $\gamma$ thành $\omega^a\theta + \omega^b$ với $a \in \{0, 1, 2\}$ và $b \in \{1, 2\}$. Sáu giá trị này phân biệt. Nếu $\omega^a\theta + \omega^b = \omega^{a'}\theta + \omega^{b'}$ với $a \neq a'$, thì $\theta \in \mathbb{Q}(\omega)$, điều không thể xảy ra vì $3 \nmid 2$. Vậy $a = a'$, và khi đó $b = b'$. Mỗi giá trị là một nghiệm của $m_\gamma$ (@prop:splf-roots-permuted), nên $m_\gamma$ có bậc 6, và $L = \mathbb{Q}(\gamma)$.

Để tìm $m_\gamma$, để ý rằng $(\gamma - \omega)^3 = 2$. Nhân $(x - \omega)^3 - 2$ với liên hợp $(x - \omega^2)^3 - 2$ của nó. Với $(x - \omega)(x - \omega^2) = x^2 + x + 1$ và $(x - \omega)^3 + (x - \omega^2)^3 = 2x^3 + 3x^2 - 3x - 2$, ta được
$$ m_\gamma = (x^2 + x + 1)^3 - 2(2x^3 + 3x^2 - 3x - 2) + 4 = x^6 + 3x^5 + 6x^4 + 3x^3 + 9x + 9 . $$
:::

## Tìm c

Trên $\mathbb{Q}$, chứng minh cho ta một phép tìm kiếm: thử $c = 1, 2, 3, \dots$ và dừng khi $\alpha + c\beta$ có bậc $[L : \mathbb{Q}]$. Gói này tính đa thức tối tiểu bằng `numfield` từ Chương 1, qua phụ thuộc tuyến tính đầu tiên giữa các lũy thừa của $\gamma$.

::: algorithm alg:sepn-primitive-search (Tìm một phần tử nguyên thủy)
1. với $c = 1, 2, \dots$:
2. | $\gamma \gets \alpha + c\beta$ trong $\mathbb{Q}[x, y]/(f(x), g(y))$
3. | $m \gets$ đa thức tối tiểu của $\gamma$
4. | nếu $\deg m = \deg f \cdot \deg g$: trả về $c$ và $m$
:::

```go file=examples/A5/separable/separable.go region=primitive
m, n, err := SumMinPoly(f, g, c)
if err != nil {
    return 0, nil, err
}
if m.Degree() == n { // [Q(gamma) : Q] = [Q(alpha, beta) : Q]
    return c, m, nil
}
```

Thuật toán giả sử rằng $[L : \mathbb{Q}] = \deg f \cdot \deg g$, điều này đúng khi các bậc nguyên tố cùng nhau và trong các ví dụ ở đây. Với $\sqrt 2$ và $\sqrt 3$, và với $\sqrt[3]{2}$ và $\omega$, nó dừng tại $c = 1$ với các đa thức ở trên. Lý thuyết nói rằng nhiều nhất $r(s - 1)$ giá trị của $c$ thất bại, nên phép tìm kiếm kết thúc sau nhiều nhất $r(s - 1) + 1$ lần thử.

## Khi không có tính tách được

Định lý không còn đúng với các mở rộng không tách được. Ví dụ nhỏ nhất cần hai biến.

::: proposition prop:sepn-no-primitive (Một mở rộng không có phần tử nguyên thủy) {lean="none: phát biểu nói về trường hàm hữu tỉ hai biến trên F_p, và phép tính bậc trong Lean dài nên được để lại cho một lượt sau"}
Cho $L = \mathbb{F}_p(s, t)$ là trường các hàm phân thức hai biến trên $\mathbb{F}_p$, và $K = \mathbb{F}_p(s^p, t^p)$. Khi đó $[L : K] = p^2$, và $L \neq K(\gamma)$ với mọi $\gamma \in L$.
:::

::: proof
Mọi $\gamma \in L$ đều có $\gamma^p \in K$. Thật vậy, $\gamma = a/b$ với $a, b \in \mathbb{F}_p[s, t]$, và $\gamma^p = a^p/b^p$. Ánh xạ lũy thừa bậc $p$ là một đồng cấu vành (@prop:idom-frobenius-hom) và cố định $\mathbb{F}_p$. Vậy $a^p$ và $b^p$ là các đa thức theo $s^p$ và $t^p$. Do đó $\gamma$ là một nghiệm của $x^p - \gamma^p \in K[x]$, và $[K(\gamma) : K] \leq p$.

Tiếp theo, $[L : K] = p^2$. Trường $L = K(s, t)$ được sinh tuyến tính trên $K$ bởi $p^2$ đơn thức $s^it^j$ với $0 \leq i, j < p$, vì $s^p, t^p \in K$. Chúng độc lập tuyến tính. Giả sử $\sum c_{ij}s^it^j = 0$ với $c_{ij} \in K$ không đồng thời bằng 0. Nhân với một mẫu số chung, ta có thể giả sử mọi $c_{ij} \in \mathbb{F}_p[s^p, t^p]$. Mọi đơn thức $s^at^b$ trong $c_{ij}s^it^j$ có $a \equiv i$ và $b \equiv j$ theo modulo $p$. Vậy các số hạng ứng với các cặp $(i, j)$ khác nhau không thể triệt tiêu lẫn nhau, và mọi $c_{ij}s^it^j$ đều bằng 0, mâu thuẫn.

Vậy mọi $K(\gamma)$ có bậc không quá $p < p^2 = [L : K]$, và không có $\gamma$ nào là phần tử nguyên thủy.
:::

Ở đây $s$ là một nghiệm của $x^p - s^p = (x - s)^p$, nên $L/K$ không tách được, và định lý không áp dụng được. Steinitz đã chỉ ra rằng một mở rộng hữu hạn có phần tử nguyên thủy đúng khi nó chỉ có hữu hạn trường trung gian (@exr:sepn-steinitz). Mở rộng trong mệnh đề có vô hạn trường trung gian, đó là các trường $K(s + ct)$ với $c \in K$ (@exr:sepn-infinitely-many). Mathlib phát biểu định lý dưới tên `Field.exists_primitive_element`.

::: check chk:sepn-primitive
1. Với $\alpha = \sqrt 2$ và $\beta = \sqrt 5$, những $c \in \mathbb{Q}$ nào không cho một phần tử nguyên thủy $\alpha + c\beta$?
2. Chứng minh rằng $\sqrt 2 \in \mathbb{Q}(\sqrt 2 + \sqrt 3)$ bằng cách tính $\gamma^3$ với $\gamma = \sqrt 2 + \sqrt 3$.
3. Trong @prop:sepn-no-primitive với $p = 2$, đa thức tối tiểu của $s + t$ trên $K$ là gì?
:::
