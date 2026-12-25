---
title: "Ước và bậc"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/03-cdiv-degree.md
source_hash: "17b1faaa"
translator: agent
reviewed_by: ""
---

## Ước

Ta viết mọi không điểm và cực điểm của một hàm trong một tổng hình thức.

::: definition def:cdiv-divisor (Ước, bậc, ước của một hàm)
Một **ước trên đường cong** $C$ là một tổng hình thức hữu hạn $D = \sum_p n_p \, p$ các điểm của $C$ với các số nguyên $n_p$. *Bậc* của $D$ là $\deg D = \sum_p n_p$. Ước $D$ là *hữu hiệu* nếu mọi $n_p \ge 0$. Ta viết $D \ge E$ nếu $D - E$ hữu hiệu. *Ước của một hàm* $f \in k(C)$, $f \ne 0$, là
$$ \operatorname{div} f = \sum_{p \in C} (\operatorname{ord}_p f) \, p . $$ {#eq:cdiv-div}
Một ước có dạng này gọi là *ước chính*.
:::

::: lean def:cdiv-divisor
:::

Tổng trong @eq:cdiv-div hữu hạn theo @lem:cdiv-finite. Các ước lập thành một nhóm abel tự do với các điểm là một cơ sở, và bậc là một đồng cấu vào $\mathbb{Z}$. Ta viết $n_p(D)$ cho hệ số của $p$ trong $D$. Với các điểm của $\mathbb{P}^1$ được cho bởi các số, ta dùng dấu ngoặc vuông: $2[0] - [\infty]$ là một ước trên đường thẳng, không phải là một số. Theo @eq:cdiv-order-rules
$$ \operatorname{div}(fg) = \operatorname{div} f + \operatorname{div} g , \qquad \operatorname{div}(1/f) = -\operatorname{div} f . $$ {#eq:cdiv-div-product}
Nếu $\operatorname{div} f \ge 0$ thì $f$ chính quy ở mọi nơi, nên $f$ là hằng (@cor:mrat-constant). Do đó hai hàm có cùng ước thì sai khác một nhân tử hằng.

::: example ex:cdiv-cubic-divisors (Các ước trên đường bậc ba)
Trên $y^2 = x^3 - x$ với $\operatorname{char} k \ne 2$, @ex:cdiv-cubic-orders cho
$$ \operatorname{div} x = 2 \, (0, 0) - 2 \, O , \qquad \operatorname{div} y = (0, 0) + (1, 0) + (-1, 0) - 3 \, O . $$ {#eq:cdiv-cubic-divisors}
Không có không điểm nào khác, vì $x = 0$ chỉ tại $(0, 0)$ và $y = 0$ chỉ tại ba điểm.
:::

## Bậc của một cấu xạ

Cho $\varphi : C \to C'$ là một cấu xạ khác hằng giữa các đường cong. Nó là toàn ánh, và $\varphi^*$ làm cho $k(C)$ thành một mở rộng của $k(C')$ (@cor:cdiv-fields). Cả hai trường đều hữu hạn sinh với bậc siêu việt $1$ trên $k$, nên mở rộng này hữu hạn.

::: definition def:cdiv-morphism-degree (Bậc và chỉ số phân nhánh) {lean="none: Mathlib has no morphisms of smooth projective curves with pullbacks of functions, so their degree and ramification indices have no statement there"}
**Bậc của cấu xạ giữa các đường cong** $\varphi : C \to C'$ khác hằng là $\deg \varphi = [k(C) : \varphi^*k(C')]$. *Chỉ số phân nhánh* của $\varphi$ tại $p \in C$ là $e_p = \operatorname{ord}_p(\varphi^*u)$, trong đó $u$ là một phần tử đơn trị hóa tại $\varphi(p)$. Nếu $e_p > 1$ thì $\varphi$ *phân nhánh* tại $p$, và $\varphi(p)$ là một *điểm rẽ nhánh*.
:::

Số $e_p$ không phụ thuộc vào $u$, vì $\varphi^*$ đưa các phần tử khả nghịch của $\mathcal{O}_{C',\varphi(p)}$ thành các phần tử khả nghịch của $\mathcal{O}_{C,p}$. Ta có $e_p \ge 1$, và
$$ \operatorname{ord}_p(\varphi^*f) = e_p \cdot \operatorname{ord}_{\varphi(p)} f \qquad \text{với } f \in k(C') . $$ {#eq:cdiv-order-pullback}

Hãy xem đa thức $t^3 - 3t$ như một cấu xạ $\mathbb{P}^1 \to \mathbb{P}^1$ trong @fig:cdiv-fibres. Nói chung một thớ có ba điểm. Các thớ trên $2$ và trên $\infty$ có ít điểm hơn, nhưng các chỉ số phân nhánh vẫn có tổng là $3$.

::: figure fig:cdiv-fibres {fig=g7-cdiv-fibres width=0.85}
Bốn thớ của $\varphi(t) = t^3 - 3t$, với $\operatorname{char} k \ne 2, 3$. Các số lớn là các chỉ số phân nhánh, và các số nhỏ là các giá trị của $t$. Chẳng hạn $t^3 - 3t - 2 = (t + 1)^2(t - 2)$. Mọi thớ đều có tổng $3$.
:::

::: theorem thm:cdiv-degree (Các điểm trong các thớ) {lean="none: Mathlib has the fundamental identity for Dedekind domains, but not for morphisms of smooth projective curves with the points of a fibre"}
Cho $\varphi : C \to C'$ là một cấu xạ khác hằng giữa các đường cong xạ ảnh trơn. Với mọi $q \in C'$
$$ \sum_{p \in \varphi^{-1}(q)} e_p = \deg \varphi . $$ {#eq:cdiv-fibre-sum}
:::

::: proof
Đặt $n = \deg\varphi$, và đồng nhất $k(C')$ với ảnh của nó trong $k(C)$. Mỗi thớ là một tập đóng và không phải là toàn bộ $C$, nên nó hữu hạn. Theo @prop:vdim-finite-fibres, cấu xạ $\varphi$ hữu hạn. Vậy $q$ có một lân cận mở afin $V$ sao cho $\varphi^{-1}(V)$ là afin và $B = k[\varphi^{-1}(V)]$ là một môđun hữu hạn sinh trên $A = k[V]$.

*Địa phương hóa.* Cho $S \subseteq A$ là tập các hàm với $s(q) \ne 0$. Khi đó $S^{-1}A = \mathcal{O}_{C',q}$ là một vành định giá rời rạc với phần tử đơn trị hóa $u$. Vành $B_q = S^{-1}B$ là một môđun hữu hạn sinh trên nó, và không xoắn, vì nó nằm trong trường $k(C)$. Vậy nó tự do (A4, @cor:snf-torsion-free). Gọi $r$ là hạng của nó. Nếu nghịch đảo $u$ thì ta được một miền nguyên có số chiều $r$ trên trường $k(C')$. Miền nguyên này là một trường, và trường các thương của nó là $k(C)$. Vậy nó là $k(C)$, và $r = n$. Vì $\mathcal{O}_{C',q}/(u) = k$,
$$ \dim_k B_q/uB_q = n . $$ {#eq:cdiv-fibre-dimension}

*Các iđêan tối đại.* Các iđêan tối đại của $B$ ứng với các điểm $p$ của $\varphi^{-1}(V)$. Iđêan của $p$ gặp $\varphi^*(S)$ khi và chỉ khi $\varphi(p) \ne q$. Vậy các iđêan tối đại của $B_q$ ứng với các điểm $p_1, \dots, p_s$ của thớ $\varphi^{-1}(q)$, và địa phương hóa tại iđêan $\mathfrak{m}_i$ của $p_i$ là $\mathcal{O}_{C,p_i}$. Đó là các vành định giá rời rạc. Vậy $B_q$ là một miền Dedekind (A7, @prop:dede-local), và
$$ uB_q = \mathfrak{m}_1^{e_1} \cdots \mathfrak{m}_s^{e_s} \quad \text{với } e_i = \operatorname{ord}_{p_i}(u) = e_{p_i} $$ {#eq:cdiv-fibre-ideal}
(A7, @thm:dede-factorization). Theo định lý phần dư Trung Hoa (A4, @thm:rcrt-crt), $B_q/uB_q$ là tích của các vành $B_q/\mathfrak{m}_i^{e_i}$. Mỗi vành đó là $\mathcal{O}_{C,p_i}/(t_i^{e_i})$ với một phần tử đơn trị hóa $t_i$ tại $p_i$. Nó có cơ sở $1, t_i, \dots, t_i^{e_i - 1}$ trên $k$. Vậy $\dim_k B_q/uB_q = e_1 + \dots + e_s$, và @eq:cdiv-fibre-dimension cho điều cần chứng minh.
:::

Trong định lý này $k(C)$ không nhất thiết tách được trên $k(C')$.

::: example ex:cdiv-frobenius (Ánh xạ Frobenius)
Cho $\operatorname{char} k = p > 0$, và cho $\varphi : \mathbb{P}^1 \to \mathbb{P}^1$ là $t \mapsto t^p$. Khi đó $\varphi^*k(t) = k(t^p)$, và $\deg\varphi = p$. Một phần tử của $k$ có đúng một căn bậc $p$, nên $\varphi$ là song ánh. Vì $t^p - a^p = (t - a)^p$, mỗi chỉ số phân nhánh là $p$. Vậy mỗi thớ là một điểm được tính $p$ lần. Ánh xạ $\varphi$ là một cấu xạ song ánh nhưng không phải là đẳng cấu.
:::

::: corollary cor:cdiv-degree-zero (Số không điểm bằng số cực điểm) {lean="none: Mathlib has no morphism to P^1 from a function on a curve, so the count of zeros and poles by [k(C) : k(f)] has no statement there"}
Cho $f \in k(C)$ khác hằng. Số không điểm của $f$ và số cực điểm của $f$, đếm theo cấp của chúng, đều bằng $[k(C) : k(f)]$. Với mọi hàm khác không $f \in k(C)$ ta có $\deg \operatorname{div} f = 0$.
:::

::: proof
Xét $f$ như một cấu xạ $C \to \mathbb{P}^1$ (@prop:cdiv-extend). Nó có bậc $[k(C) : k(f)]$. Tọa độ $t$ của đường thẳng là một phần tử đơn trị hóa tại $0$, và kéo lùi của nó là $f$. Vậy tại một không điểm $p$ của $f$ ta có $e_p = \operatorname{ord}_p f$. Tại một cực điểm ta có $e_p = \operatorname{ord}_p(1/f) = -\operatorname{ord}_p f$. Ta áp dụng @thm:cdiv-degree cho các thớ của $0$ và $\infty$.
:::

::: corollary cor:cdiv-one-pole (Một cực điểm đơn) {lean="none: Mathlib has no morphism to P^1 from a function on a curve and no degree of morphisms of curves, so this corollary has no statement there"}
Nếu một hàm $f \in k(C)$ nào đó có đúng một cực điểm và cực điểm này có cấp $1$ thì $f : C \to \mathbb{P}^1$ là một đẳng cấu.
:::

::: proof
Bậc của $f$ là $1$ theo @cor:cdiv-degree-zero. Vậy $k(C) = k(f)$, và $f$ là một đẳng cấu theo @cor:cdiv-fields.
:::

Điều này trả lời câu hỏi mở đầu tại mọi điểm của đường bậc ba. Với $\operatorname{char} k \ne 2$ đường cong $y^2 = x^3 - x$ không hữu tỉ (@prop:mrat-cubic-not-rational). Vậy không có hàm nào trên nó có một cực điểm đơn và không có cực điểm nào khác.

## Ước của các đường thẳng và của các dạng

Cho $C \subseteq \mathbb{P}^n$, và cho $G$ là một dạng bậc $e$ không triệt tiêu trên toàn bộ $C$. Tại $p \in C$ ta chọn một dạng tuyến tính $L$ với $L(p) \ne 0$ và đặt $\operatorname{ord}_p G = \operatorname{ord}_p(G/L^e)$. Số này không phụ thuộc vào $L$. Với một đường cong phẳng trơn, cấp của một hàm và cấp của một dạng đều là các cấp của Chương 6 (@def:pcrv-order). *Ước của một dạng* là $\operatorname{div} G = \sum_p (\operatorname{ord}_p G) \, p$. Nó hữu hiệu. Nếu $G$ và $G'$ có cùng bậc thì
$$ \operatorname{div} G - \operatorname{div} G' = \operatorname{div}(G/G') . $$ {#eq:cdiv-form-quotient}
Vậy bậc của $\operatorname{div} G$ chỉ phụ thuộc vào $e$. Ta viết $H$ cho ước của một dạng tuyến tính và gọi nó là một *thiết diện siêu phẳng*, hay một thiết diện đường thẳng nếu $n = 2$. Khi đó $\deg \operatorname{div} G = e \cdot \deg H$. Với một đường cong phẳng trơn $C = V(F)$ bậc $d$, cấp của $G$ tại $p$ là số giao $i_p(F, G)$ (@prop:bzt-order). Định lý Bézout (@thm:bzt-bezout) cho $\deg \operatorname{div} G = de$. Đặc biệt, một thiết diện đường thẳng của một đường cong phẳng trơn có bậc $d$. Trong @fig:cdiv-divisor-line điều này cho các ước của hai hàm.

::: figure fig:cdiv-divisor-line {fig=g7-cdiv-divisor-line width=0.95}
Ba đường thẳng trên đường bậc ba $y^2 = x^3 - x$. Đường thẳng $L$ cắt nó tại $p$, $q$ và $r$. Đường thẳng $T$ là tiếp tuyến tại $p$, và nó cắt lại đường cong tại $s$. Đường thẳng đứng $M$ đi qua $r$, $r'$ và điểm $O$ ở vô cực. Vậy $\operatorname{div}(L/M) = p + q - r' - O$ và $\operatorname{div}(T/L) = p + s - q - r$.
:::

Trên đường bậc ba này đường thẳng ở vô cực cho $3O$. Vậy phương trình afin $\lambda(x, y) = 0$ của một đường thẳng đi qua $p$, $q$ và $r$ cho một hàm với
$$ \operatorname{div} \lambda = p + q + r - 3 \, O . $$ {#eq:cdiv-three-points}

## Các lớp ước

::: definition def:cdiv-class-group (Tương đương tuyến tính, nhóm lớp)
Hai ước $D$ và $E$ trên $C$ được gọi là *tương đương tuyến tính*, viết $D \sim E$, nếu $D - E$ là ước chính. **Nhóm lớp ước của đường cong** $C$ là nhóm $\operatorname{Cl}(C)$ gồm mọi ước modulo các ước chính. Các lớp bậc $0$ lập thành nhóm con $\operatorname{Cl}^0(C)$.
:::

::: lean def:cdiv-class-group
:::

Theo @cor:cdiv-degree-zero các ước tương đương có cùng bậc. Vậy bậc là một đồng cấu toàn ánh $\operatorname{Cl}(C) \to \mathbb{Z}$ với hạt nhân $\operatorname{Cl}^0(C)$. Theo @eq:cdiv-form-quotient mọi thiết diện siêu phẳng của $C \subseteq \mathbb{P}^n$ cùng nằm trong một lớp, và $\operatorname{div} G \sim eH$ với mọi dạng bậc $e$.

::: proposition prop:cdiv-line-classes (Các lớp trên đường thẳng) {lean="none: Mathlib has no isomorphisms of smooth projective curves with P^1 and no degree map on the class group of P^1 as a curve"}
Với một đường cong xạ ảnh trơn $C$ ta có $\operatorname{Cl}^0(C) = 0$ khi và chỉ khi $C \cong \mathbb{P}^1$. Vậy $\deg : \operatorname{Cl}(\mathbb{P}^1) \to \mathbb{Z}$ là một đẳng cấu.
:::

::: proof
Theo Mục 8.1 mọi ước bậc $0$ trên $\mathbb{P}^1$ đều là ước chính. Ngược lại, cho $\operatorname{Cl}^0(C) = 0$, và cho $p \ne q$ là các điểm của $C$. Khi đó $q - p = \operatorname{div} f$ với một hàm $f$ nào đó. Hàm này có đúng một cực điểm, với cấp $1$, và ta áp dụng @cor:cdiv-one-pole.
:::

Trên một đường bậc ba trơn các phần tử của $\operatorname{Cl}^0(C)$ tương ứng với các điểm (@exr:cdiv-cubic-classes).

Một cấu xạ khác hằng $\varphi : C \to C'$ cũng chuyển các ước. Với một điểm $q \in C'$ đặt $\varphi^*q = \sum_{p \in \varphi^{-1}(q)} e_p \, p$, và mở rộng điều này cho mọi ước theo tính tuyến tính. Theo @thm:cdiv-degree và @eq:cdiv-order-pullback
$$ \deg \varphi^*D = \deg\varphi \cdot \deg D , \qquad \varphi^*\operatorname{div} f = \operatorname{div} \varphi^*f . $$ {#eq:cdiv-pullback}
Vậy $\varphi^*$ là một đồng cấu $\operatorname{Cl}(C') \to \operatorname{Cl}(C)$.

## Tính một ước

Cho $C$ là mô hình trơn của $y^2 = h(x)$ trên $k = \overline{\mathbb{F}}_p$, trong đó $p$ lẻ, $h$ có các hệ số trong $\mathbb{F}_p$, bậc lẻ $e$, và chỉ có nghiệm đơn. Một hàm không có cực điểm trong phần afin có dạng $f = A(x) + B(x)y$. *Chuẩn* của nó là đa thức
$$ N = (A + By)(A - By) = A^2 - B^2h . $$ {#eq:cdiv-norm}
Ánh xạ $(x, y) \mapsto (x, -y)$ đổi $f$ thành $A - By$. Vậy với mỗi $a \in k$, cấp của $N$ tại $x = a$ là tổng các cấp của $f$ tại các điểm có $x = a$. Ở đây các đa thức $A$ và $B$ có các hệ số trong $\mathbb{F}_p$. Thuật toán tìm các cấp tại các điểm có tọa độ trong $\mathbb{F}_p$, và nó cộng các cấp tại mọi điểm khác.

::: algorithm alg:cdiv-divisor (Ước của một hàm trên $y^2 = h(x)$)
Đầu vào: đa thức $h$, và một hàm khác không $f = A(x) + B(x)y$ có các hệ số trong $\mathbb{F}_p$. Đầu ra: cấp của $f$ tại $O$ và tại mỗi điểm có tọa độ trong $\mathbb{F}_p$, và tổng các cấp của nó tại các điểm khác.

1. Đặt $\operatorname{ord}_O f = -\max(2\deg A, \ 2\deg B + e)$, bỏ đi số hạng của một đa thức bằng không.
2. Với một điểm $(a, 0)$, cho $m$ và $n$ là các cấp của $A$ và $B$ tại $a$. Cấp của $f$ là $\min(2m, 2n + 1)$.
3. Với một điểm $(a, b)$ có $b \ne 0$, tách ra lũy thừa chung lớn nhất: $A = (x - a)^rA_1$ và $B = (x - a)^rB_1$. Nếu $A_1(a) + B_1(a)b \ne 0$ thì cấp là $r$. Nếu không thì cấp là $r$ cộng với cấp của $A_1^2 - B_1^2h$ tại $a$.
4. Tổng các cấp còn lại là $\deg N$ trừ đi các cấp của $N$ tại những $a \in \mathbb{F}_p$ mà $h(a)$ là bình phương trong $\mathbb{F}_p$.
:::

```go file=examples/G7/divisors/divisors.go region=divisor
// Div returns the divisor of f, not 0.
func (c Curve) Div(f Func) Divisor {
    d := Divisor{Orders: map[Point]int{}, AtO: 2 - 2*len(f.A)} // the degree of A is len(f.A)-1
    if len(f.B) > 0 {
        d.AtO = min(d.AtO, 3-2*len(f.B)-len(c.H))
    }
    norm := c.Norm(f)
    for x := 0; x < c.P; x++ {
        var n int
        n, norm = c.split(norm, x)
        if points := c.Over(x); len(points) == 0 {
            d.Rest += n
        } else {
            for _, q := range points {
                if o := c.Order(f, q); o != 0 {
                    d.Orders[q] = o
                }
            }
        }
    }
    d.Rest += len(norm) - 1 // zeros over x outside F_p
    return d
}
```

Bước 1 là @eq:cdiv-hyperelliptic-orders: hai cấp của cực điểm khác nhau, một chẵn và một lẻ. Trong bước 2 hàm $y$ là một phần tử đơn trị hóa, và $x - a$ có cấp $2$. Vậy hai số hạng lại có các cấp khác nhau về tính chẵn lẻ. Trong bước 3 hàm $x - a$ là một phần tử đơn trị hóa. Nếu $f_1 = A_1 + B_1y$ bằng $0$ tại $(a, b)$ thì $A_1 - B_1y$ khác $0$ tại đó. Nếu không thì $A_1(a) = 0$ và $2bB_1(a) = 0$, và $A_1$ và $B_1$ sẽ có một nghiệm chung. Vậy $f_1$ có cùng cấp với chuẩn của nó. Các phép kiểm thử xác nhận rằng mọi ước có bậc $0$, rằng tích cho tổng, và rằng các đường thẳng cho @eq:cdiv-three-points.

Với hàm $y - x$ trên đường cong $y^2 = x^3 - x$ lấy trên $\mathbb{F}_7$, chương trình tìm được cấp $1$ tại $(0, 0)$, cấp $-3$ tại $O$, và tổng $2$ tại các điểm khác. Tính bằng tay: $N = x^2 - (x^3 - x) = -x(x^2 - x - 1)$, và $x^2 - x - 1$ không có nghiệm trong $\mathbb{F}_7$, vì biệt thức $5$ của nó không phải là bình phương. Hai nghiệm của nó trong $\overline{\mathbb{F}}_7$ cho hai điểm còn lại trên đường thẳng $y = x$.

::: check chk:cdiv-degree
1. Hàm $x^2$ trên $y^2 = x^3 - x$ cho một cấu xạ vào $\mathbb{P}^1$. Bậc của nó là bao nhiêu, và các chỉ số phân nhánh nằm trên $0$ là bao nhiêu?
2. Cho $p = (a, b)$ và $q = (a, -b)$ là các điểm trên $y^2 = x^3 - x$. Chứng minh rằng $p + q \sim 2O$.
3. Một đường cong $C$ với $\operatorname{Cl}^0(C) \ne 0$ có thể có một hàm mà cực điểm duy nhất là một điểm với cấp $2$ không?
:::
