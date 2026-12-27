---
title: Phạm trù làm giàu
source: content/F14-monoidal-categories/07-enriched-categories/02-enrc-categories.md
source_hash: "dc400bd7"
translator: agent
reviewed_by: ""
---

Với các $K$-không gian vectơ, bản thân $\operatorname{Hom}(V, W)$ là một không gian vectơ, và phép hợp thành là song tuyến tính. Vậy phép hợp thành là một ánh xạ tuyến tính $\operatorname{Hom}(V, W) \otimes \operatorname{Hom}(U, V) \to \operatorname{Hom}(U, W)$, tức là một cấu xạ của $\mathsf{Vect}_K$, với $\otimes$ thay cho $\times$. Ta cần gì để nói điều này trong một phạm trù monoidal bất kỳ?

## Phạm trù

::: definition def:enrc-category (Phạm trù làm giàu)
Cho $(\mathcal{V}, \otimes, I)$ là một phạm trù monoidal. Một **phạm trù làm giàu** trên $\mathcal{V}$, hay $\mathcal{V}$-phạm trù, $\mathcal{A}$ gồm một họ các vật, một vật $\mathcal{A}(a, b)$ của $\mathcal{V}$ cho mỗi cặp vật, và các cấu xạ của $\mathcal{V}$
$$ M_{a, b, c} \colon \mathcal{A}(b, c) \otimes \mathcal{A}(a, b) \to \mathcal{A}(a, c) , \qquad j_a \colon I \to \mathcal{A}(a, a) $$
sao cho với mọi vật $a$, $b$, $c$, $d$
$$ M \circ (M \otimes 1) = M \circ (1 \otimes M) \circ \alpha , \qquad M \circ (j_b \otimes 1) = \lambda , \qquad M \circ (1 \otimes j_a) = \rho . $$ {#eq:enrc-axioms}
Luật thứ nhất được vẽ trong @fig:enrc-composition. Phạm trù này là nhỏ nếu các vật của nó tạo thành một tập.
:::

::: figure fig:enrc-composition {fig=f14-enrc-composition width=0.95}
Luật kết hợp của một phạm trù làm giàu, với $cd$ thay cho $\mathcal{A}(c, d)$ và tương tự cho các vật hom khác. Hai đường đi từ ba vật hom đến $\mathcal{A}(a, d)$ cho cùng một kết quả. Với $\mathcal{V} = [0, \infty]$, mọi mũi tên đều là dấu $\ge$, và không có gì phải kiểm tra.
:::

$\mathcal{A}(a, b)$ không có các phần tử, nhưng có các cấu xạ đi vào nó. Với $f \colon X \to \mathcal{A}(b, c)$ và $g \colon Y \to \mathcal{A}(a, b)$ trong $\mathcal{V}$, ta viết
$$ f \cdot g = M \circ (f \otimes g) \colon X \otimes Y \to \mathcal{A}(a, c) . $$ {#eq:enrc-dot}
Theo định lý nhất quán (@thm:mcc-coherence), từ đây trở đi ta bỏ $\alpha$, $\lambda$ và $\rho$ trong các đẳng thức, nên $I \otimes X$ và $X$ được coi là cùng một vật. Khi đó @eq:enrc-axioms nói rằng
$$ (f \cdot g) \cdot h = f \cdot (g \cdot h) , \qquad j_b \cdot g = g = g \cdot j_a . $$ {#eq:enrc-dot-laws}
Đây là các luật của một phạm trù. Từ @eq:enrc-dot-laws ta thu lại @eq:enrc-axioms khi lấy các cấu xạ đồng nhất làm $f$, $g$ và $h$. Hơn nữa, ta có $(f \cdot g) \circ (u \otimes v) = (f \circ u) \cdot (g \circ v)$, vì $\otimes$ là một hàm tử.

::: example ex:enrc-bases (Năm cơ sở)
1. $\mathcal{V} = \mathsf{Set}$ với $\times$: một $\mathcal{V}$-phạm trù là một phạm trù (@def:cat-category) có một tập các cấu xạ giữa hai vật bất kỳ.
2. $\mathcal{V} = \mathsf{Ab}$ với $\otimes$: một phạm trù tiền cộng tính (@def:abc-preadditive).
3. $\mathcal{V} = \mathsf{Vect}_K$: một phạm trù $K$-tuyến tính, như trong @def:mnct-linear nhưng không có tích.
4. $\mathcal{V}$ là thứ tự $0 \le 1$ của các giá trị chân lý, với $\otimes$ là từ "và", và $I = 1$. Ta viết $a \le b$ nếu $\mathcal{A}(a, b) = 1$. Đơn vị nói rằng $a \le a$. Phép hợp thành nói rằng từ $b \le c$ và $a \le b$ suy ra $a \le c$. Vậy một $\mathcal{V}$-phạm trù nhỏ là một tiền thứ tự (@def:cat-preorder).
5. $\mathcal{A}$ có một vật $\ast$. Khi đó $A = \mathcal{A}(\ast, \ast)$ với $M \colon A \otimes A \to A$ và $j \colon I \to A$ là một vật vị nhóm (@def:mcc-monoid-object), và @eq:enrc-axioms là các tiên đề của nó. Với $\mathcal{V} = \mathsf{Vect}_K$, đây là một đại số $A$, được xem là phạm trù $K$-tuyến tính $\mathsf{B}A$ có một vật.
:::

## Hàm tử và phép biến đổi

::: definition def:enrc-functor (Hàm tử làm giàu)
Cho $\mathcal{A}$ và $\mathcal{B}$ là các $\mathcal{V}$-phạm trù. Một **hàm tử làm giàu**, hay $\mathcal{V}$-hàm tử, $F \colon \mathcal{A} \to \mathcal{B}$ gồm một vật $F(a)$ của $\mathcal{B}$ cho mỗi vật $a$ của $\mathcal{A}$, và các cấu xạ $F_{a, b} \colon \mathcal{A}(a, b) \to \mathcal{B}(F(a), F(b))$ của $\mathcal{V}$ thỏa $F_{a, c} \circ M = M \circ (F_{b, c} \otimes F_{a, b})$ và $F_{a, a} \circ j_a = j_{F(a)}$.
:::

Với $f \colon X \to \mathcal{A}(a, b)$, ta viết $F(f) = F_{a, b} \circ f$. Hai đẳng thức trên nói rằng $F(f \cdot g) = F(f) \cdot F(g)$ và $F(j_a) = j_{F(a)}$.

Một phép biến đổi tự nhiên có một cấu xạ $\theta_a \colon F(a) \to G(a)$ cho mỗi vật. Bây giờ một cấu xạ của $\mathcal{B}$ là một cấu xạ $I \to \mathcal{B}(F(a), G(a))$.

::: definition def:enrc-transformation (Phép biến đổi tự nhiên làm giàu)
Cho $F, G \colon \mathcal{A} \to \mathcal{B}$ là các $\mathcal{V}$-hàm tử. Một **phép biến đổi tự nhiên làm giàu**, hay phép biến đổi $\mathcal{V}$-tự nhiên, $\theta \colon F \Rightarrow G$ là một họ các cấu xạ $\theta_a \colon I \to \mathcal{B}(F(a), G(a))$ thỏa
$$ \theta_b \cdot F_{a, b} = G_{a, b} \cdot \theta_a \colon \mathcal{A}(a, b) \to \mathcal{B}(F(a), G(b)) $$ {#eq:enrc-natural}
với mọi vật $a$ và $b$.
:::

Với $\mathcal{V} = \mathsf{Set}$, đây là hình vuông $\theta_b \circ F(f) = G(f) \circ \theta_a$ cho mỗi $f$. Không định nghĩa nào trong ba định nghĩa cần một phép bện, vì không có hai vật hom nào đổi chỗ.

::: proposition prop:enrc-two-category (2-phạm trù các phạm trù làm giàu)
Cho $\mathcal{V}$ là một phạm trù monoidal nhỏ địa phương. Với $\mathcal{A}$ nhỏ, các $\mathcal{V}$-hàm tử $\mathcal{A} \to \mathcal{B}$ và các phép biến đổi $\mathcal{V}$-tự nhiên tạo thành một phạm trù, với $(\kappa \circ \theta)_a = \kappa_a \cdot \theta_a$ và các cấu xạ đồng nhất $j_{F(a)}$. Các $\mathcal{V}$-hàm tử hợp thành được với nhau. Với $\theta \colon F \Rightarrow G$ từ $\mathcal{A}$ đến $\mathcal{B}$ và $\theta' \colon F' \Rightarrow G'$ từ $\mathcal{B}$ đến $\mathcal{C}$, hợp thành ngang $(\theta' * \theta)_a = \theta'_{G(a)} \cdot F'(\theta_a)$ là $\mathcal{V}$-tự nhiên từ $F' \circ F$ đến $G' \circ G$, và $(\kappa' \circ \theta') * (\kappa \circ \theta) = (\kappa' * \kappa) \circ (\theta' * \theta)$. Vậy các $\mathcal{V}$-phạm trù nhỏ, các $\mathcal{V}$-hàm tử và các phép biến đổi $\mathcal{V}$-tự nhiên tạo thành một 2-phạm trù, như trong @sec:fnt-functor-categories.
:::

::: proof
Ta dùng @eq:enrc-dot-laws và @eq:enrc-natural. Với $\theta \colon F \Rightarrow G$ và $\kappa \colon G \Rightarrow H$, ta có
$$ (\kappa_b \cdot \theta_b) \cdot F_{a, b} = \kappa_b \cdot (G_{a, b} \cdot \theta_a) = (\kappa_b \cdot G_{a, b}) \cdot \theta_a = H_{a, b} \cdot (\kappa_a \cdot \theta_a) , $$
nên $\kappa \circ \theta$ là $\mathcal{V}$-tự nhiên. Phép hợp thành này có tính kết hợp và có các đơn vị $j_{F(a)}$. Hợp thành của $F$ và $F'$ tại $f$ là $F'(F(f))$, và nó bảo toàn dấu chấm và $j$.

Ta hợp thành @eq:enrc-natural của $\theta'$ với $f = \theta_a$ và được một dạng thứ hai của hợp thành ngang,
$$ \theta'_{G(a)} \cdot F'(\theta_a) = G'(\theta_a) \cdot \theta'_{F(a)} . $$ {#eq:enrc-horizontal}
Họ $\theta'_{G(a)}$ là $\mathcal{V}$-tự nhiên theo @eq:enrc-natural của $\theta'$ hợp thành với $G_{a, b}$, còn họ $F'(\theta_a)$ cũng vậy, khi ta áp dụng $F'$ vào @eq:enrc-natural. Vậy $\theta' * \theta$ là hợp thành của hai phép biến đổi $\mathcal{V}$-tự nhiên. Vế trái của quy tắc cuối cùng tại $a$ là $\kappa'_{H(a)} \cdot \theta'_{H(a)} \cdot F'(\kappa_a) \cdot F'(\theta_a)$. Theo @eq:enrc-horizontal, hai nhân tử ở giữa là $G'(\kappa_a) \cdot \theta'_{G(a)}$, và điều này cho vế phải. Hợp thành của các phép đồng nhất là một phép đồng nhất, vì $F'(j_{F(a)}) = j_{F'F(a)}$, và các phép đồng nhất của các hàm tử đồng nhất không làm thay đổi gì. Cả hai cách hợp thành ngang ba phép biến đổi đều cho $\theta''_{G'G(a)} \cdot F''(\theta'_{G(a)}) \cdot F''F'(\theta_a)$.
:::

## Phạm trù đối và tích

Phạm trù đối có $\mathcal{A}^{\mathrm{op}}(a, b) = \mathcal{A}(b, a)$. Để hợp thành, $\mathcal{A}(c, b) \otimes \mathcal{A}(b, a)$ phải đi tới $\mathcal{A}(c, a)$, và ở đây các nhân tử đứng sai thứ tự. Vì thế ta cần một phép bện $\sigma$ (@def:mcc-braided). Khi bỏ các vật đơn vị, ta có $\sigma_{X, I} = 1_X$: với $B = C = I$, lục giác thứ nhất @eq:mcc-hexagon nói rằng $\sigma_{X, I} = \sigma_{X, I} \circ \sigma_{X, I}$, và $\sigma_{X, I}$ khả nghịch. Lục giác thứ hai cho $\sigma_{I, X} = 1_X$.

::: proposition prop:enrc-opposite (Phạm trù đối và tích tensor)
Cho $\mathcal{V}$ là một phạm trù monoidal bện, và cho $\mathcal{A}$ và $\mathcal{B}$ là các $\mathcal{V}$-phạm trù.

1. Các vật của $\mathcal{A}$ với $\mathcal{A}^{\mathrm{op}}(a, b) = \mathcal{A}(b, a)$, vẫn các $j_a$ cũ và phép hợp thành $M \circ \sigma_{\mathcal{A}(c, b), \mathcal{A}(b, a)}$ tạo thành một $\mathcal{V}$-phạm trù $\mathcal{A}^{\mathrm{op}}$.
2. Các cặp $(a, a')$ với các vật hom $\mathcal{A}(a, b) \otimes \mathcal{B}(a', b')$, các đơn vị $j_a \otimes j_{a'}$ và phép hợp thành $(M \otimes M) \circ (1 \otimes \sigma \otimes 1)$ tạo thành một $\mathcal{V}$-phạm trù $\mathcal{A} \otimes \mathcal{B}$.
3. Nếu $\mathcal{V}$ đối xứng, thì $(\mathcal{A}^{\mathrm{op}})^{\mathrm{op}} = \mathcal{A}$, và $(a, a') \mapsto (a', a)$ với $\sigma$ trên các vật hom là một đẳng cấu $\mathcal{A} \otimes \mathcal{B} \cong \mathcal{B} \otimes \mathcal{A}$ của các $\mathcal{V}$-phạm trù.
:::

::: proof
*Phần 1.* Với $f \colon X \to \mathcal{A}^{\mathrm{op}}(c, d)$, $g \colon Y \to \mathcal{A}^{\mathrm{op}}(b, c)$ và $h \colon Z \to \mathcal{A}^{\mathrm{op}}(a, b)$, dấu chấm của $\mathcal{A}^{\mathrm{op}}$ là $f \star g = (g \cdot f) \circ \sigma_{X, Y}$, vì $\sigma$ là tự nhiên. Ta bỏ các chỉ số dưới của các cấu xạ đồng nhất và được
$$ (f \star g) \star h = (h \cdot g \cdot f) \circ (1 \otimes \sigma_{X, Y}) \circ \sigma_{X \otimes Y, Z} , \qquad f \star (g \star h) = (h \cdot g \cdot f) \circ (\sigma_{Y, Z} \otimes 1) \circ \sigma_{X, Y \otimes Z} . $$
Lục giác thứ hai, lục giác thứ nhất cho $X$, $Z$, $Y$ và tính tự nhiên của $\sigma$ đối với $\sigma_{Y, Z}$ cho
$$ (1 \otimes \sigma_{X, Y}) \circ (\sigma_{X, Z} \otimes 1) \circ (1 \otimes \sigma_{Y, Z}) = \sigma_{X, Z \otimes Y} \circ (1 \otimes \sigma_{Y, Z}) = (\sigma_{Y, Z} \otimes 1) \circ \sigma_{X, Y \otimes Z} . $$
Biểu thức thứ nhất là $(1 \otimes \sigma_{X, Y}) \circ \sigma_{X \otimes Y, Z}$, nên hai hợp thành bằng nhau. Các luật đơn vị đúng vì $\sigma_{X, I}$ và $\sigma_{I, X}$ là các cấu xạ đồng nhất.

*Phần 2.* Lấy ba vật hom $A_i$ của $\mathcal{A}$ và ba vật hom $B_i$ của $\mathcal{B}$. Cả hai hợp thành của ba nhân tử đều đi từ $A_3 B_3 A_2 B_2 A_1 B_1$ đến $A_3 A_2 A_1 B_3 B_2 B_1$, rồi hợp thành trong $\mathcal{A}$ và trong $\mathcal{B}$. Theo các lục giác và tính tự nhiên, một hợp thành chuyển $A_2$ qua $B_3$, rồi $A_1$ qua $B_2$, rồi $A_1$ qua $B_3$. Hợp thành kia bắt đầu bằng cách chuyển $A_1$ qua $B_2$ rồi $A_2$ qua $B_3$. Hai bước chuyển này tác động lên các nhân tử khác nhau, nên thứ tự của chúng không quan trọng. Các luật đơn vị đúng như trong phần 1.

*Phần 3.* Phép hợp thành của $(\mathcal{A}^{\mathrm{op}})^{\mathrm{op}}$ là $M \circ \sigma \circ \sigma = M$. Với $\sigma \colon \mathcal{A} \otimes \mathcal{B} \to \mathcal{B} \otimes \mathcal{A}$, cả hai vế của điều kiện về một hợp thành đều là $M \otimes M$ sau một cấu xạ $A_2 B_2 A_1 B_1 \to B_2 B_1 A_2 A_1$ được tạo từ $\sigma$. Theo các lục giác, mỗi cấu xạ này đổi chỗ $A_2$ với $B_2$, $A_1$ với $B_1$ và $A_2$ với $B_1$, mỗi cặp một lần. Một trong hai cấu xạ bắt đầu bằng hai bước chuyển thêm, $B_2$ qua $A_1$ rồi quay lại, và hai bước này triệt tiêu nhau nhờ tính đối xứng.
:::

Nếu phép bện không phải là một phép đối xứng, thì phép bện nghịch đảo cho một phạm trù đối thứ hai. Nói chung bạn chỉ trở về $\mathcal{A}$ nếu lấy lần lượt cả hai phạm trù đối, cái này sau cái kia.

::: check chk:enrc-categories
1. Cho $A$ và $B$ là các đại số trên $K$. Một $\mathsf{Vect}_K$-hàm tử $\mathsf{B}A \to \mathsf{B}B$ là gì, và một phép biến đổi giữa hai hàm tử như thế là gì?
2. Các phạm trù $(\mathsf{B}A)^{\mathrm{op}}$ và $\mathsf{B}A \otimes \mathsf{B}B$ ứng với các đại số nào?
:::
