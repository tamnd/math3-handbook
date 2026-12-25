---
title: "Ước và các lớp ước"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/02-divl-divisors.md
source_hash: "c023b26e"
translator: agent
reviewed_by: ""
---

Trong chương này, nếu không nói gì khác, $X$ là một mặt Riemann compact, và theo định nghĩa nó liên thông.

## Ước và bậc

::: definition def:divl-divisor (Ước)
Một **ước trên mặt Riemann** compact $X$ là một hàm $D \colon X \to \mathbb{Z}$ bằng $0$ ở ngoài một tập hữu hạn. Ta viết nó dưới dạng một tổng hình thức
$$ D = \sum_{p \in X} n_p \, p , \qquad n_p = D(p) . $$
Các ước được cộng theo từng điểm, và chúng lập thành một nhóm abel $\operatorname{Div}(X)$. Ước $D$ là một **ước hữu hiệu**, viết là $D \geq 0$, nếu mọi $n_p \geq 0$. Ta viết $D \geq E$ nếu $D - E \geq 0$.
:::

::: lean def:divl-divisor
:::

Vậy một ước là một tổ hợp hữu hạn các điểm với hệ số nguyên, và bản thân một điểm $p$ là một ước, với $n_p = 1$. Nhóm $\operatorname{Div}(X)$ là nhóm abel tự do trên tập $X$. Khác với các nhóm của @def:fab-free-abelian, cơ sở của nó vô hạn, nhưng mỗi phần tử chỉ dùng hữu hạn phần tử cơ sở.

::: definition def:divl-degree (Bậc của một ước)
Số $\deg D = \sum_p n_p$ là **bậc của ước** $D = \sum_p n_p \, p$.
:::

::: lean def:divl-degree
:::

Bậc là một đồng cấu $\operatorname{Div}(X) \to \mathbb{Z}$. Một ước hữu hiệu bậc $d$ là một danh sách gồm $d$ điểm, có thể lặp lại và không kể thứ tự.

::: definition def:divl-principal (Ước chính)
Với một hàm phân hình khác không $f$ trên $X$, ước của $f$ là
$$ \operatorname{div} f = \sum_{p \in X} (\operatorname{ord}_p f) \, p . $$ {#eq:divl-div}
Một ước có dạng này là một **ước chính**.
:::

::: lean def:divl-principal
:::

Tổng này hữu hạn, vì theo @prop:rsurf-identity các không điểm và cực điểm của $f$ không có điểm giới hạn, và $X$ compact. Từ $\operatorname{ord}_p(fg) = \operatorname{ord}_p f + \operatorname{ord}_p g$ ta được
$$ \operatorname{div}(fg) = \operatorname{div} f + \operatorname{div} g , \qquad \operatorname{div}(1/f) = - \operatorname{div} f . $$ {#eq:divl-div-product}
Vậy các ước chính lập thành một nhóm con của $\operatorname{Div}(X)$.

::: theorem thm:divl-principal-degree (Ước chính có bậc 0) {lean="none: chứng minh dùng bậc của một ánh xạ chỉnh hình giữa các mặt compact, mà Mathlib không có"}
Cho $f$ và $g$ là các hàm phân hình khác không trên mặt Riemann compact $X$.

1. Ta có $\deg(\operatorname{div} f) = 0$.
2. Đẳng thức $\operatorname{div} f = 0$ đúng khi và chỉ khi $f$ là hằng số.
3. Đẳng thức $\operatorname{div} f = \operatorname{div} g$ đúng khi và chỉ khi $f = c g$ với một hằng số $c \neq 0$.
:::

::: proof
1. Nếu $f$ là hằng số thì $\operatorname{div} f = 0$. Nếu không, $f$ là một ánh xạ chỉnh hình khác hằng vào $\mathbb{P}^1$. Bội của $f$ tại một không điểm là cấp của không điểm đó, và tại một cực điểm là cấp của cực điểm đó. Vậy $\deg(\operatorname{div} f)$ là số điểm nằm trên $0$ trừ số điểm nằm trên $\infty$, cả hai đều đếm cả bội. Hai số này bằng nhau theo @thm:brc-degree.
2. Nếu $\operatorname{div} f = 0$ thì $f$ không có cực điểm, nên nó chỉnh hình trên $X$ và là hằng số theo @thm:rsurf-compact-constant.
3. Theo @eq:divl-div-product, $\operatorname{div} f = \operatorname{div} g$ nghĩa là $\operatorname{div}(f/g) = 0$. Bây giờ ta dùng phần 2.
:::

## Tương đương tuyến tính

::: definition def:divl-linear-equivalence (Tương đương tuyến tính)
Hai ước $D$ và $E$ trên $X$ là **các ước tương đương tuyến tính**, viết là $D \sim E$, nếu $D - E$ là ước chính. Nhóm thương
$$ \operatorname{Cl}(X) = \operatorname{Div}(X) / \{ \operatorname{div} f \} $$ {#eq:divl-class-group}
gồm các lớp là **nhóm lớp ước** của $X$.
:::

::: lean def:divl-linear-equivalence
:::

Theo @thm:divl-principal-degree, các ước tương đương có cùng bậc. Vậy bậc là một đồng cấu $\operatorname{Cl}(X) \to \mathbb{Z}$, và nó là toàn ánh vì một điểm có bậc $1$. Hạt nhân của nó là nhóm $\operatorname{Cl}^0(X)$ gồm các lớp bậc $0$. Biết những ước nào là ước chính cũng là biết $\operatorname{Cl}^0(X)$. Nhóm $\operatorname{Cl}(X)$ còn được gọi là nhóm Picard của $X$, vì một lý do mà Mục 5.4 sẽ nêu.

::: definition def:divl-canonical (Ước chính tắc)
Ước của một vi phân phân hình khác không $\omega$ trên $X$ là $\operatorname{div} \omega = \sum_p (\operatorname{ord}_p \omega) \, p$. Một ước có dạng này là một **ước chính tắc**. Ta viết $K$ cho một ước chính tắc.
:::

::: lean def:divl-canonical
:::

Theo @thm:hodg-functions-exist, có một hàm phân hình khác hằng $f$ trên $X$, và khi đó $df$ là một vi phân phân hình khác không. Vậy ước chính tắc tồn tại. Nếu $\omega$ và $\eta$ là các vi phân phân hình khác không thì $\omega = \varphi \eta$ với một hàm phân hình $\varphi$, và $\operatorname{div} \omega = \operatorname{div} \varphi + \operatorname{div} \eta$ (@prop:sdf-quotient). Ngược lại, $\operatorname{div} \varphi + \operatorname{div} \eta$ là ước của $\varphi \eta$. Vậy các ước chính tắc lập thành đúng một lớp trong $\operatorname{Cl}(X)$. Bậc của lớp này là $2g - 2$ theo @thm:sdf-degree, trong đó $g$ là giống của $X$. Trên $\mathbb{P}^1$, vi phân $dz$ cho $K = - 2 \infty$ theo @eq:sdf-sphere-dz. Trên $\mathbb{C}/\Lambda$, vi phân $dz$ cho $K = 0$. Trên $y^2 = x^5 - 1$, ta có thể lấy $K = 2 \infty$ theo @eq:divl-dx.

## Các lớp trên mặt cầu

::: proposition prop:divl-sphere-classes (Các lớp ước trên mặt cầu) {lean="none: các ước trên mặt cầu Riemann cần mặt cầu như một đa tạp phức, mà Mathlib không có"}
Hai ước trên $\mathbb{P}^1$ tương đương tuyến tính khi và chỉ khi chúng có cùng bậc. Vậy bậc là một đẳng cấu $\operatorname{Cl}(\mathbb{P}^1) \to \mathbb{Z}$.
:::

::: proof
Các ước tương đương có cùng bậc. Ngược lại, giả sử $D - E = \sum_a n_a \, [a] + n_\infty \, \infty$ có bậc $0$, trong đó $a$ chạy trên hữu hạn điểm của $\mathbb{C}$. Hàm $f = \prod_a (z - a)^{n_a}$ có cấp $n_a$ tại mỗi điểm $a$ đó, và cấp $- \sum_a n_a = n_\infty$ tại $\infty$. Vậy $D - E = \operatorname{div} f$.
:::

Vậy mỗi ước bậc $d$ trên $\mathbb{P}^1$ tương đương với $d \, \infty$. Điều này là riêng của mặt cầu. Giả sử hai điểm khác nhau $p$ và $q$ của một mặt compact $X$ tương đương tuyến tính. Một hàm có ước $q - p$ có đúng một cực điểm, cấp $1$, nên $X$ song chỉnh hình với $\mathbb{P}^1$ theo @cor:brc-simple-pole. Trên mọi mặt compact khác, hai điểm khác nhau không bao giờ tương đương.

## Các lớp trên một xuyến

Trên $X = \mathbb{C}/\Lambda$, ta có thể cộng các điểm. Tổng của một ước $D = \sum_a n_a \, [a]$ là điểm $S(D) = \sum_a n_a a$ của $\mathbb{C}/\Lambda$.

::: proposition prop:divl-torus-classes (Các lớp ước trên một xuyến) {lean="none: chứng minh cần tổng các không điểm trừ các cực điểm của một hàm eliptic, mà Mathlib không có"}
Một ước $D$ trên $\mathbb{C}/\Lambda$ là ước chính khi và chỉ khi $\deg D = 0$ và $S(D) = 0$ trong $\mathbb{C}/\Lambda$. Ánh xạ
$$ \mathbb{C}/\Lambda \to \operatorname{Cl}^0(\mathbb{C}/\Lambda) , \qquad a \mapsto \text{lớp của } [a] - [0] , $$ {#eq:divl-torus-classes}
là một đẳng cấu nhóm.
:::

::: proof
*Các điều kiện là cần.* Cho $D = \operatorname{div} f$. Nếu $f$ là hằng số thì $D = 0$. Nếu không, $\deg D = 0$ theo @thm:divl-principal-degree. Ta nâng $f$ thành một hàm eliptic, và chọn đỉnh của hình bình hành sao cho không có không điểm hay cực điểm nào nằm trên biên của nó. Điều này làm được, vì các không điểm và cực điểm chỉ gặp một tập bị chặn tại hữu hạn điểm. Khi đó @thm:ell-abel nói rằng $S(D) = 0$.

*Ba điểm có tổng $0$.* Ta chứng minh rằng
$$ [a] + [b] + [c] \sim 3 [0] \qquad \text{nếu } a + b + c = 0 . $$ {#eq:divl-three-points}
Trước hết giả sử $a \neq 0$ và $b \neq 0$. Các hàm $f = \alpha + \beta \wp + \gamma \wp'$ với $\alpha, \beta, \gamma \in \mathbb{C}$ lập thành một không gian có số chiều $3$, vì $1$, $\wp$ và $\wp'$ có cấp $0$, $-2$ và $-3$ tại $[0]$. Các điều kiện $f(a) = 0$ và $f(b) = 0$, hoặc $f(a) = f'(a) = 0$ nếu $a = b$, là hai phương trình tuyến tính. Vậy có một nghiệm $f \neq 0$. Cực điểm duy nhất có thể có của nó là $[0]$, với cấp không quá $3$, nên $\operatorname{div} f + 3 [0] \geq 0$. Ước này có bậc $3$ và lớn hơn hoặc bằng $[a] + [b]$, nên nó bằng $[a] + [b] + [c']$ với một điểm $c'$. Theo bước đầu, $a + b + c' = 0$, nên $c' = c$.

Nếu một trong ba điểm là $0$, ta đặt tên các điểm sao cho $a = 0$ và $c = - b$. Với $b = 0$ thì không có gì phải chứng minh. Với $b \neq 0$, @eq:divl-wp cho $[b] + [- b] \sim 2 [0]$, và ta cộng $[0]$ vào cả hai vế.

*Ánh xạ là một đồng cấu.* Cho $a, b \in \mathbb{C}/\Lambda$ và $c = - a - b$. Khi đó @eq:divl-three-points áp dụng cho $a, b, c$ và cho $c, -c, 0$ cho ta
$$ [a] + [b] \sim 3 [0] - [c] \sim [a + b] + [0] . $$
Vậy $([a] - [0]) + ([b] - [0]) \sim [a + b] - [0]$.

*Các điều kiện là đủ.* Cho $D = \sum_a n_a \, [a]$ có bậc $0$. Khi đó $D = \sum_a n_a ([a] - [0])$, và theo bước vừa rồi $D \sim [S(D)] - [0]$. Nếu $S(D) = 0$ thì $D \sim 0$, nên $D$ là ước chính. Cùng công thức đó cho thấy ánh xạ @eq:divl-torus-classes là toàn ánh. Nó là đơn ánh, vì $[a] - [0]$ chỉ là ước chính khi $a = S([a] - [0]) = 0$.
:::

Vậy trên một xuyến, vật cản duy nhất ngoài bậc là một điểm của chính xuyến đó. @fig:divl-lattice-sum vẽ ba điểm có tổng $0$, các không điểm của một hàm $\alpha + \beta \wp + \gamma \wp'$. Với $g \geq 2$, nhóm $\operatorname{Cl}^0(X)$ lớn hơn $X$. Chương 7 chứng tỏ rằng nó là một xuyến có số chiều phức $g$.

::: figure fig:divl-lattice-sum {fig=g6-divl-lattice-sum width=0.62}
Một hình bình hành của $\Lambda$ có tâm tại $0$, và ba điểm $a$, $b$, $c$ với $a + b + c = 0$. Các mũi tên cộng $a$ với $b$, và $c$ là điểm đối xứng của $a + b$ qua gốc tọa độ. Ước $[a] + [b] + [c] - 3 [0]$ là ước chính.
:::

::: check chk:divl-divisors
1. Cho $D = 2 [1] - 3 [0] + \infty$ trên $\mathbb{P}^1$. Tìm $\deg D$ và một hàm $f$ với $\operatorname{div} f = D$.
2. Trên $\mathbb{C}/\Lambda$, với những $a$ nào thì $4 [a] - 4 [0]$ là ước chính? Có bao nhiêu điểm $a$ như vậy?
3. Trên $y^2 = x^5 - 1$, chứng minh rằng $2 Q_0 \sim 2 \infty$ nhưng $Q_0 \not\sim \infty$.
:::
