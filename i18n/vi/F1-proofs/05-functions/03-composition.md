---
title: Hàm hợp
source: content/F1-proofs/05-functions/03-composition.md
source_hash: "6129b664"
translator: agent
reviewed_by: ""
---

Để tính $(2x + 1)^2$ tại $x = 3$, trước hết bạn tính $2 \cdot 3 + 1 = 7$, rồi bình phương: $7^2 = 49$. Bạn áp dụng một hàm, rồi áp dụng hàm thứ hai cho kết quả. Mục này đặt tên cho phép toán đó và chứng minh luật đầu tiên của nó.

## Hợp của hai hàm

::: definition def:composition (Hàm hợp)
Cho $f \colon A \to B$ và $g \colon B \to C$. **Hàm hợp** của $g$ và $f$ là hàm
$$ g \circ f \colon A \to C, \qquad (g \circ f)(a) = g(f(a)) . $$
Ta đọc $g \circ f$ là “$g$ sau $f$”.
:::

::: lean def:composition
:::

Quy tắc $a \mapsto g(f(a))$ là một hàm từ $A$ tới $C$: mỗi $a$ cho một $f(a) \in B$, và phần tử này cho một $g(f(a)) \in C$. Tập đích của $f$ phải là tập xác định của $g$, hoặc ít nhất là một tập con của nó, để $g$ nhận được mọi giá trị của $f$. Thứ tự các chữ cái có thể làm bạn ngạc nhiên lúc đầu. Trong $g \circ f$, hàm $f$ tác động trước, vì nó đứng cạnh đối số trong $g(f(a))$.

@fig:composition-chain vẽ một hàm hợp bằng sơ đồ mũi tên. Ở phần (a), bạn đi theo một mũi tên của $f$ rồi một mũi tên của $g$. Ở phần (b), hàm hợp có một mũi tên ứng với mỗi đường đi hai bước như vậy.

::: figure fig:composition-chain {fig=f1-composition-chain width=0.95}
(a) Một hàm $f$ từ $A = \{1, 2, 3\}$ tới $B = \{p, q, r, s\}$ và một hàm $g$ từ $B$ tới $C = \{x, y\}$. (b) Hàm hợp $g \circ f$ từ $A$ tới $C$. Chẳng hạn, $1 \mapsto p \mapsto y$, nên $(g \circ f)(1) = y$.
:::

::: example ex:fun-compose-formulas (Thứ tự là quan trọng)
Cho $f, g \colon \mathbb{R} \to \mathbb{R}$ với $f(x) = 2x + 1$ và $g(x) = x^2$. Khi đó
$$ (g \circ f)(x) = g(2x + 1) = (2x + 1)^2, \qquad (f \circ g)(x) = f(x^2) = 2x^2 + 1 . $$
Tại $x = 1$, hàm thứ nhất cho $9$ còn hàm thứ hai cho $3$. Vậy $g \circ f \neq f \circ g$: phép hợp hàm không có tính giao hoán.
:::

Đôi khi chỉ một trong hai hàm hợp có nghĩa. Với $f \colon \mathbb{N} \to \mathbb{R}$, $f(n) = \sqrt{n}$, và $g \colon \mathbb{R} \to \mathbb{R}$, $g(x) = x - 5$, hàm hợp $g \circ f$ là một hàm từ $\mathbb{N}$ tới $\mathbb{R}$. Hàm hợp $f \circ g$ không xác định, vì $g(1) = -4$ không nằm trong tập xác định $\mathbb{N}$ của $f$.

## Phép hợp hàm có tính kết hợp

Với ba hàm, có hai cách lấy hợp. Cả hai cách cho cùng một hàm.

::: proposition prop:fun-comp-assoc (Tính kết hợp của phép hợp hàm)
Cho $f \colon A \to B$, $g \colon B \to C$ và $h \colon C \to D$. Khi đó
$$ h \circ (g \circ f) = (h \circ g) \circ f . $$
:::

::: proof
Cả hai vế đều là hàm từ $A$ tới $D$. Theo @prop:fun-equal-functions, chỉ cần so sánh các giá trị của chúng. Với mỗi $a \in A$,
$$ (h \circ (g \circ f))(a) = h((g \circ f)(a)) = h(g(f(a))) $$
và
$$ ((h \circ g) \circ f)(a) = (h \circ g)(f(a)) = h(g(f(a))) . $$
Các giá trị bằng nhau, nên hai hàm bằng nhau.
:::

::: lean prop:fun-comp-assoc
:::

Vì vậy ta có thể viết $h \circ g \circ f$ mà không cần dấu ngoặc: áp dụng $f$, rồi $g$, rồi $h$. Điều tương tự đúng với các chuỗi dài hơn.

## Hàm đồng nhất

Trên mỗi tập có một hàm không làm gì cả.

::: definition def:fun-identity (Hàm đồng nhất)
**Hàm đồng nhất** của một tập $A$ là hàm $\operatorname{id}_A \colon A \to A$ với $\operatorname{id}_A(a) = a$ với mỗi $a \in A$.
:::

::: lean def:fun-identity
:::

Hợp với một hàm đồng nhất không làm thay đổi gì. Với $f \colon A \to B$,
$$ f \circ \operatorname{id}_A = f \qquad\text{và}\qquad \operatorname{id}_B \circ f = f , $$
vì cả hai vế đều cho $f(a)$ tại mỗi $a \in A$. Các hàm đồng nhất đóng vai trò của số 1 trong phép nhân. Ở @sec:inverse-functions, chúng giúp ta nói rõ thế nào là đảo ngược tác động của một hàm.

## Hàm hợp và nghịch ảnh

Nghịch ảnh qua một hàm hợp được lấy từ hai nghịch ảnh, theo thứ tự ngược lại: với $T \subseteq C$,
$$ (g \circ f)^{-1}(T) = f^{-1}(g^{-1}(T)) . $$
Để kiểm tra, lấy $a \in A$. Khi đó $a$ nằm trong vế trái khi $g(f(a)) \in T$, tức là khi $f(a) \in g^{-1}(T)$, tức là khi $a$ nằm trong vế phải. Thứ tự bị đảo lại vì ta đi lùi: trước hết lùi theo $g$, rồi lùi theo $f$.

::: example ex:fun-composite-machine (Tách một công thức thành các bước)
Hàm $F(x) = \sqrt{x^2 + 1}$ trên $\mathbb{R}$ là một hàm hợp. Đặt $f(x) = x^2$, $g(y) = y + 1$ và $h(z) = \sqrt{z}$ trên $[0, \infty)$. Khi đó $F = h \circ g \circ f$, trong đó $f$ đi từ $\mathbb{R}$ tới $[0, \infty)$ và $g$ đi từ $[0, \infty)$ tới $[0, \infty)$. Quy tắc đạo hàm của hàm hợp trong giải tích tính đạo hàm của một hàm hợp như vậy từ đạo hàm của các bước.
:::

::: check chk:fun-composition
1. Với các hàm của @fig:composition-chain, tìm $(g \circ f)(2)$ và $(g \circ f)(3)$. Có phần tử nào của $A$ được $g \circ f$ biến thành $y$ không?
2. Cho $f(x) = x + 3$ và $g(x) = 2x$ trên $\mathbb{R}$. Tìm $g \circ f$, $f \circ g$ và $f \circ f$.
3. Tìm hai hàm $f$ và $g$ từ $\mathbb{R}$ tới $\mathbb{R}$, không hàm nào là hàm đồng nhất, với $g \circ f = f \circ g$.
:::
