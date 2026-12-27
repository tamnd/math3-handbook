---
title: Một phạm trù làm giàu trên chính nó
source: content/F14-monoidal-categories/07-enriched-categories/05-enrc-self.md
source_hash: "4669dab6"
translator: agent
reviewed_by: ""
---

Các ánh xạ tuyến tính từ $V$ đến $W$ tạo thành một không gian vectơ, nên $\mathsf{Vect}_K$ là một phạm trù làm giàu trên $\mathsf{Vect}_K$. Phạm trù các tập hợp được làm giàu trên các tập hợp. Trên $[0, \infty]$, số $(v - u)^+$ là một khoảng cách từ $u$ đến $v$. Ba cơ sở này có điểm chung gì? Mỗi cơ sở đều đóng.

## Cơ sở dưới dạng một phạm trù làm giàu

Cho $\mathcal{V}$ là một phạm trù monoidal đóng (@def:mcc-closed). Một cấu xạ $f \colon X \to [Y, Z]$ có một chuyển vị $X \otimes Y \to Z$ theo @eq:mcc-closed. Ta viết
$$ f^\flat = \operatorname{ev} \circ (f \otimes 1_Y) \colon X \otimes Y \to Z . $$ {#eq:enrc-flat}
Khi đó $f \mapsto f^\flat$ là một song ánh $\mathcal{V}(X, [Y, Z]) \cong \mathcal{V}(X \otimes Y, Z)$, và $(f \circ u)^\flat = f^\flat \circ (u \otimes 1_Y)$.

::: theorem thm:enrc-self (Một phạm trù đóng được làm giàu trên chính nó)
Cho $\mathcal{V}$ là một phạm trù monoidal đóng. Các vật của $\mathcal{V}$ với các vật hom $\mathcal{V}(Y, Z) = [Y, Z]$ tạo thành một $\mathcal{V}$-phạm trù. Phép hợp thành $M \colon [Z, W] \otimes [Y, Z] \to [Y, W]$ và các đơn vị $j_Y \colon I \to [Y, Y]$ của nó được cho bởi
$$ M^\flat = \operatorname{ev} \circ (1 \otimes \operatorname{ev}) \colon [Z, W] \otimes [Y, Z] \otimes Y \to [Z, W] \otimes Z \to W , \qquad j_Y^\flat = \lambda_Y . $$
Phạm trù nền của nó đẳng cấu với $\mathcal{V}$, qua $f \mapsto f^\flat$ với $f \colon I \to [Y, Z]$.
:::

::: proof
Cho $f \colon X \to [Z, W]$ và $g \colon X' \to [Y, Z]$. Theo @eq:enrc-flat cho $M \circ (f \otimes g)$ và luật hoán đổi, ta có
$$ (f \cdot g)^\flat = \operatorname{ev} \circ (1 \otimes \operatorname{ev}) \circ (f \otimes g \otimes 1_Y) = \operatorname{ev} \circ \bigl( f \otimes g^\flat \bigr) = f^\flat \circ (1_X \otimes g^\flat) . $$ {#eq:enrc-flat-dot}
Dùng đẳng thức này hai lần cho $h \colon X'' \to [U, Y]$. Khi đó $((f \cdot g) \cdot h)^\flat$ và $(f \cdot (g \cdot h))^\flat$ đều là $f^\flat \circ (1_X \otimes g^\flat) \circ (1_X \otimes 1_{X'} \otimes h^\flat)$. Vì $\flat$ là một song ánh, dấu chấm có tính kết hợp. Khi bỏ các vật đơn vị, ta có $j_Y^\flat = 1_Y$, nên $(j_Z \cdot g)^\flat = g^\flat$ và $(f \cdot j_Z)^\flat = f^\flat$. Đây là các luật @eq:enrc-dot-laws. Với $X = X' = I$, @eq:enrc-flat-dot nói rằng $(f \cdot g)^\flat = f^\flat \circ g^\flat$, nên $\flat$ là một hàm tử từ phạm trù nền đến $\mathcal{V}$, và nó là song ánh trên các vật và trên các cấu xạ.
:::

Chứng minh này không cần phép bện nào. Với $\mathcal{V} = [0, \infty]$, định lý nói rằng $d(u, v) = (v - u)^+$ là một mêtric Lawvere.

Bây giờ ta có thể nói về các $\mathcal{V}$-hàm tử $F \colon \mathcal{A} \to \mathcal{V}$. Với $f \colon X \to \mathcal{A}(a, b)$ và $x \colon Y \to F(a)$, đặt
$$ f \cdot x = F(f)^\flat \circ (1_X \otimes x) \colon X \otimes Y \to F(b) , \quad \text{nên} \quad (f \cdot g) \cdot x = f \cdot (g \cdot x) , \quad j_a \cdot x = x . $$ {#eq:enrc-action}
Hai luật này là $F(f \cdot g) = F(f) \cdot F(g)$ và $F(j_a) = j_{F(a)}$, theo @eq:enrc-flat-dot. Vậy một $\mathcal{V}$-hàm tử đến $\mathcal{V}$ là một họ các cấu xạ $\mathcal{A}(a, b) \otimes F(a) \to F(b)$ thỏa các luật này. Với phạm trù $\mathsf{B}A$ của một đại số, nó là một $A$-môđun trái. Với một không gian mêtric Lawvere, nó là một hàm $g$ thỏa $g(y) \le g(x) + d(x, y)$. Phép hợp thành của $\mathcal{A}$ là một họ như thế, với $F(b) = \mathcal{A}(a, b)$. Vậy $\mathcal{A}(a, -)$ là một $\mathcal{V}$-hàm tử $\mathcal{A} \to \mathcal{V}$, và $f \cdot x$ là dấu chấm của @eq:enrc-dot.

## Tensor và đối tensor

*Từ đây đến hết chương, $\mathcal{V}$ là một phạm trù monoidal đối xứng đóng.* Một tập $S$ và một không gian vectơ $V$ cho không gian $V^S$ gồm mọi hàm $S \to V$. Một ánh xạ tuyến tính $W \to V^S$ là một ánh xạ $S \to \operatorname{Hom}(W, V)$. Đây là một đối tensor.

::: definition def:enrc-tensored (Tensor và đối tensor)
Cho $\mathcal{B}$ là một $\mathcal{V}$-phạm trù, $b$ là một vật của $\mathcal{B}$ và $X$ là một vật của $\mathcal{V}$.

Một *đối tensor* của $b$ với $X$ là một vật $X \pitchfork b$ cùng với một cấu xạ $\varepsilon \colon X \to \mathcal{B}(X \pitchfork b, b)$ sao cho với mỗi vật $c$, chuyển vị của $(\varepsilon \cdot 1) \circ \sigma$ là một đẳng cấu
$$ \mathcal{B}(c, X \pitchfork b) \cong [X, \mathcal{B}(c, b)] . $$ {#eq:enrc-cotensor}
Một *tensor* của $b$ với $X$ là một vật $X \odot b$ cùng với một cấu xạ $\eta \colon X \to \mathcal{B}(b, X \odot b)$ sao cho với mỗi $c$, chuyển vị của $1 \cdot \eta$ là một đẳng cấu $\mathcal{B}(X \odot b, c) \cong [X, \mathcal{B}(b, c)]$.

Một $\mathcal{V}$-phạm trù là một **phạm trù có tensor** nếu mọi tensor tồn tại, và là một **phạm trù có đối tensor** nếu mọi đối tensor tồn tại.
:::

Nói theo các cấu xạ, một cấu xạ $Y \to \mathcal{B}(c, X \pitchfork b)$ cũng chính là một cấu xạ $Y \otimes X \to \mathcal{B}(c, b)$.

::: example ex:enrc-cotensors (Các đối tensor)
1. *Tập hợp và không gian.* Với $\mathcal{V} = \mathsf{Set}$ và $\mathcal{B} = \mathsf{Vect}_K$, ta có $S \pitchfork V = V^S$ và $S \odot V = \bigoplus_{s \in S} V$. Với $\mathsf{Vect}_K$ trên chính nó, ta có $U \pitchfork V = [U, V]$ và $U \odot V = U \otimes V$.
2. *Cơ sở.* Tương tự, ta có $X \pitchfork Y = [X, Y]$ và $X \odot Y = X \otimes Y$ trong mỗi $\mathcal{V}$, với $\varepsilon^\flat = \operatorname{ev} \circ \sigma$ và $\eta^\flat = 1$. Với tensor, các cấu xạ từ $U$ đến cả hai vế là các cấu xạ $U \otimes X \otimes Y \to c$. Với đối tensor, chúng là các cấu xạ $U \otimes c \otimes X \to Y$ và $U \otimes X \otimes c \to Y$, và phép đối xứng ghép chúng với nhau.
3. *Đường thẳng một chiều.* Trên $\mathbb{R}$ với $d(x, y) = (y - x)^+$, cho $0 \le r < \infty$. Khi đó $r \pitchfork b = b - r$, vì $((b - x)^+ - r)^+ = (b - r - x)^+$ là khoảng cách từ $x$ đến $b - r$. Tương tự, $r \odot b = b + r$. Với $r = \infty$, một đối tensor sẽ có khoảng cách $0$ từ mỗi $x$, và không có số thực nào như thế.
:::

## Vật các phép biến đổi

Các phép biến đổi tự nhiên giữa hai hàm tử tuyến tính tạo thành một không gian vectơ. Nói chung, ta muốn có một vật của $\mathcal{V}$ cho chúng. Một cấu xạ từ $X$ đến vật đó nên là gì?

::: definition def:enrc-family (Phép biến đổi có hình dạng $X$)
Cho $F, G \colon \mathcal{A} \to \mathcal{B}$ là các $\mathcal{V}$-hàm tử và $X$ là một vật của $\mathcal{V}$. Một *phép biến đổi có hình dạng* $X$ từ $F$ đến $G$ là một họ $\theta_a \colon X \to \mathcal{B}(F(a), G(a))$ thỏa
$$ \theta_b \cdot F_{a, b} = (G_{a, b} \cdot \theta_a) \circ \sigma_{X, \mathcal{A}(a, b)} \colon X \otimes \mathcal{A}(a, b) \to \mathcal{B}(F(a), G(b)) . $$ {#eq:enrc-family}
:::

Với $X = I$, đây là một phép biến đổi $\mathcal{V}$-tự nhiên, vì $\sigma_{I, Y} = 1_Y$.

::: proposition prop:enrc-functor-category (Phạm trù hàm tử làm giàu)
Cho $\mathcal{V}$ là một phạm trù monoidal đối xứng đóng có mọi giới hạn nhỏ, $\mathcal{A}$ là một $\mathcal{V}$-phạm trù nhỏ và $\mathcal{B}$ là một $\mathcal{V}$-phạm trù.

1. Với các $\mathcal{V}$-hàm tử $F, G \colon \mathcal{A} \to \mathcal{B}$, có một vật $[\mathcal{A}, \mathcal{B}](F, G)$ của $\mathcal{V}$ và một phép biến đổi $\omega$ có hình dạng này từ $F$ đến $G$, sao cho mỗi phép biến đổi có hình dạng $X$ là $(\omega_a \circ u)_a$ với đúng một $u \colon X \to [\mathcal{A}, \mathcal{B}](F, G)$. Vật đó là một bộ cân bằng
$$ [\mathcal{A}, \mathcal{B}](F, G) \to \prod_a \mathcal{B}(F(a), G(a)) \rightrightarrows \prod_{a, b} \, [\mathcal{A}(a, b), \mathcal{B}(F(a), G(b))] . $$ {#eq:enrc-equalizer}
2. Các $\mathcal{V}$-hàm tử $\mathcal{A} \to \mathcal{B}$ với các vật hom này tạo thành một $\mathcal{V}$-phạm trù $[\mathcal{A}, \mathcal{B}]$. Phạm trù nền của nó là phạm trù các $\mathcal{V}$-hàm tử và các phép biến đổi $\mathcal{V}$-tự nhiên.
:::

::: proof
Ta chọn hai mũi tên có các thành phần tại $(a, b)$ là các chuyển vị của $1 \cdot F_{a, b}$ và $(G_{a, b} \cdot 1) \circ \sigma$, sau các phép chiếu đến $\mathcal{B}(F(b), G(b))$ và $\mathcal{B}(F(a), G(a))$. Một cấu xạ $\theta$ từ $X$ đến tích thứ nhất là một họ $\theta_a$. Các chuyển vị của hai hợp thành của nó là hai vế của @eq:enrc-family. Vậy các cấu xạ đi vào bộ cân bằng là các phép biến đổi có hình dạng $X$, và đây là phần 1.

Với phần 2, cho $\theta$ có hình dạng $X$ từ $F$ đến $G$, và $\kappa$ có hình dạng $Y$ từ $G$ đến $H$. Ta viết $A$ thay cho $\mathcal{A}(a, b)$. Khi đó
$$ \begin{aligned} (\kappa_b \cdot \theta_b) \cdot F_{a, b} &= (\kappa_b \cdot G_{a, b} \cdot \theta_a) \circ (1_Y \otimes \sigma_{X, A}) \\ &= (H_{a, b} \cdot \kappa_a \cdot \theta_a) \circ (\sigma_{Y, A} \otimes 1_X) \circ (1_Y \otimes \sigma_{X, A}) = (H_{a, b} \cdot (\kappa_a \cdot \theta_a)) \circ \sigma_{Y \otimes X, A} , \end{aligned} $$
trong đó bước cuối là lục giác thứ hai. Vậy $\kappa_a \cdot \theta_a$ là một phép biến đổi có hình dạng $Y \otimes X$. Với hai họ phổ dụng, theo phần 1, điều này cho đúng một cấu xạ $M \colon [\mathcal{A}, \mathcal{B}](G, H) \otimes [\mathcal{A}, \mathcal{B}](F, G) \to [\mathcal{A}, \mathcal{B}](F, H)$ thỏa $\omega_a \circ M = \omega_a \cdot \omega_a$. Họ $j_{F(a)}$ cho đơn vị. Các tiên đề đúng sau khi hợp thành với mỗi $\omega_a$, vì chúng đúng trong $\mathcal{B}$, và do đó chúng đúng theo tính duy nhất trong phần 1. Với $X = I$, phần 1 cho khẳng định cuối cùng.
:::

Các tích chạy trên các vật và các cặp vật, nên ta cần $\mathcal{A}$ nhỏ. Chương 8 viết vật này dưới dạng một mút $\int_a \mathcal{B}(F(a), G(a))$. Với các không gian mêtric Lawvere, bộ cân bằng không đặt ra điều kiện nào, và khoảng cách của hai ánh xạ không giãn $h, k \colon X \to Y$ là
$$ [X, Y](h, k) = \sup_{x \in X} d(h(x), k(x)) . $$ {#eq:enrc-sup}
Với các hàm thực bị chặn, đây là khoảng cách đều của N3 (@thm:ms-uniform-distance).

::: check chk:enrc-self
1. Tìm không gian $[X, Y]$ khi $X = \{\ast\}$ và $Y$ là một không gian mêtric Lawvere bất kỳ.
2. Tìm đối tensor và tensor của một giá trị chân lý $u$ với một giá trị chân lý $v$.
:::
