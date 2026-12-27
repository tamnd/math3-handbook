---
title: Phép bện
source: content/F14-monoidal-categories/05-braided-categories/02-brcr-braidings.md
source_hash: "84393be5"
translator: agent
reviewed_by: ""
---

Một phép bện là một đẳng cấu tự nhiên $\sigma_{A, B} \colon A \otimes B \to B \otimes A$ thỏa hai lục giác của @def:mcc-braided. Các lục giác để lại bao nhiêu tự do?

## Các lục giác dưới dạng hình

Theo quy ước của @sec:mlch-coherence, ta bỏ $\alpha$, $\lambda$ và $\rho$. Khi đó các lục giác là
$$ \sigma_{A, B \otimes C} = (1_B \otimes \sigma_{A, C}) \circ (\sigma_{A, B} \otimes 1_C) , \qquad \sigma_{A \otimes B, C} = (\sigma_{A, C} \otimes 1_B) \circ (1_A \otimes \sigma_{B, C}) . $$ {#eq:brcr-hexagons}
Lục giác thứ nhất nói rằng đi qua phía trên $B \otimes C$ cũng là đi qua phía trên $B$ rồi qua phía trên $C$. Trong một hình, ta vẽ $B \otimes C$ thành hai sợi cạnh nhau, và @fig:brcr-hexagon cho thấy đẳng thức này. Tính tự nhiên nói rằng một hộp trên một sợi trượt được qua một chỗ giao cắt, với sợi phía trước cũng như với sợi phía sau:
$$ \sigma_{A', B'} \circ (f \otimes g) = (g \otimes f) \circ \sigma_{A, B} \qquad (f \colon A \to A', \ g \colon B \to B') . $$ {#eq:brcr-natural}

::: figure fig:brcr-hexagon {fig=f14-brcr-hexagon width=0.9}
Lục giác thứ nhất dưới dạng một đẳng thức giữa hai hình. Bên trái: sợi $A$ đi qua phía trên vật $B \otimes C$ trong một bước. Bên phải: nó đi qua phía trên $B$ rồi qua phía trên $C$.
:::

Chẳng hạn, giả sử $u$, $v$, $w$ có bậc 1 và ta lấy quy tắc dấu. Vectơ $v \otimes w$ có bậc $1 + 1 = 0$, nên $u$ vượt qua nó mà không có dấu. Đi trong hai bước, ta được $(-1)(-1) = 1$. Hai vế khớp nhau.

## Ba quy tắc

Một phép bện làm gì với vật đơn vị?

::: proposition prop:brcr-unit (Vượt qua vật đơn vị)
Trong một phạm trù monoidal bện, ta có $\lambda_A \circ \sigma_{A, I} = \rho_A$ và $\rho_A \circ \sigma_{I, A} = \lambda_A$ với mỗi vật $A$.
:::

::: proof
Đặt $s = \lambda_A \circ \sigma_{A, I} \circ \rho_A^{-1} \colon A \to A$. Theo quy ước bỏ các vật đơn vị, $s$ là $\sigma_{A, I}$. Lấy lục giác thứ nhất cho $A$, $I$, $I$. Theo tính tự nhiên đối với $\lambda_I \colon I \otimes I \to I$, ánh xạ $\sigma_{A, I \otimes I}$ cũng là $s$. Ở vế phải, $\sigma_{A, I} \otimes 1_I$ là $s$ do tính tự nhiên của $\rho$, và $1_I \otimes \sigma_{A, I}$ là $s$ do tính tự nhiên của $\lambda$. Vậy $s = s \circ s$. Vì $s$ là một đẳng cấu, ta có $s = 1_A$. Áp dụng lục giác thứ hai cho $I$, $I$, $A$, ta được đẳng thức còn lại.
:::

Quy tắc tiếp theo trả lời câu hỏi về ba người trong mọi phạm trù bện.

::: theorem thm:brcr-yang-baxter (Phương trình Yang-Baxter)
Với mọi vật $A$, $B$, $C$ của một phạm trù monoidal bện, ta có
$$ (\sigma_{B, C} \otimes 1_A) \circ (1_B \otimes \sigma_{A, C}) \circ (\sigma_{A, B} \otimes 1_C) = (1_C \otimes \sigma_{A, B}) \circ (\sigma_{A, C} \otimes 1_B) \circ (1_A \otimes \sigma_{B, C}) $$ {#eq:brcr-yang-baxter}
trong đó hai vế là các cấu xạ $A \otimes B \otimes C \to C \otimes B \otimes A$.
:::

::: proof
Theo lục giác thứ nhất cho $A$, $B$, $C$, hai bước đầu ở vế trái là $\sigma_{A, B \otimes C}$. Vậy vế trái là
$$ (\sigma_{B, C} \otimes 1_A) \circ \sigma_{A, B \otimes C} = \sigma_{A, C \otimes B} \circ (1_A \otimes \sigma_{B, C}) , $$
theo tính tự nhiên @eq:brcr-natural với $f = 1_A$ và $g = \sigma_{B, C}$. Lục giác thứ nhất cho $A$, $C$, $B$ biến $\sigma_{A, C \otimes B}$ thành $(1_C \otimes \sigma_{A, B}) \circ (\sigma_{A, C} \otimes 1_B)$. Đó là vế phải.
:::

::: figure fig:brcr-yang-baxter {fig=f14-brcr-yang-baxter width=0.8}
Phương trình Yang-Baxter. Bên trái: $A$ đi qua phía trên $B$ trước, rồi qua phía trên $C$, và cuối cùng $B$ đi qua phía trên $C$. Bên phải: $B$ đi qua phía trên $C$ trước. Trong cả hai hình, $A$ nằm phía trước, $B$ ở giữa và $C$ phía sau. Chứng minh cho chỗ giao cắt của $B$ và $C$ trượt dọc theo phía sau sợi của $A$.
:::

Ta gọi @eq:brcr-yang-baxter là **phương trình Yang-Baxter**. Với một vật $V$ và $c = \sigma_{V, V}$, nó trở thành $c_1 c_2 c_1 = c_2 c_1 c_2$, trong đó $c_1 = c \otimes 1$ và $c_2 = 1 \otimes c$. Đây là một phương trình cho một ma trận, và ta có thể tìm các nghiệm của nó mà không cần đến một phạm trù (@exr:brcr-weighted-flip).

Quy tắc thứ ba nói về các vô hướng. Theo @prop:mnct-two-actions, một vô hướng ở bên trái $A$ và cũng vô hướng ấy ở bên phải có thể tác động khác nhau.

::: proposition prop:brcr-scalars (Vô hướng đi xuyên qua)
Cho $\mathcal{C}$ là một phạm trù monoidal bện, $s \in \operatorname{End}(I)$ và $f \colon A \to B$. Khi đó $s \cdot f = f \cdot s$.
:::

::: proof
Theo @eq:mnct-actions, $s \cdot f = f \circ (s \cdot 1_A)$ và $f \cdot s = f \circ (1_A \cdot s)$. Vậy ta chỉ cần xét $f = 1_A$. Khi bỏ các vật đơn vị, hai cấu xạ này là $s \otimes 1_A$ và $1_A \otimes s$. Tính tự nhiên cho $\sigma_{A, I} \circ (1_A \otimes s) = (s \otimes 1_A) \circ \sigma_{A, I}$, và $\sigma_{A, I}$ là một cấu xạ đồng nhất theo @prop:brcr-unit.
:::

Vậy phạm trù các $(\mathbb{C}, \mathbb{C})$-song môđun không có phép bện nào. Song môđun $\overline{\mathbb{C}}$ của @prop:mnct-two-actions loại trừ mọi phép bện.

## Hàm tử tương thích với phép bện

::: definition def:brcr-braided-functor (Hàm tử monoidal bện)
Cho $\mathcal{C}$ và $\mathcal{D}$ là các phạm trù monoidal bện. Một **hàm tử monoidal bện** là một hàm tử monoidal mạnh $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ sao cho với mọi vật $A$ và $B$, ta có
$$ F(\sigma_{A, B}) \circ \varphi_{A, B} = \varphi_{B, A} \circ \sigma_{F(A), F(B)} . $$ {#eq:brcr-braided-functor}
Nó là một *tương đương bện* nếu $F$ là một tương đương.
:::

Đây là thêm một đẳng thức mà không thêm dữ liệu mới. Đẳng thức này có thể sai: trên $\mathsf{Vect}_K(\mathbb{Z}/2)$, hàm tử đồng nhất với $\varphi = 1$ là monoidal, nhưng nếu đặc số của $K$ khác 2 thì nó không phải là hàm tử bện từ phép đổi chỗ tới quy tắc dấu.

## Mọi phép bện trên các không gian phân bậc

Cho $G$ là một nhóm, viết theo lối nhân. Trên $\mathsf{Vect}_K(G)$ với phép kết hợp thông thường, phép đổi chỗ là một cấu xạ chỉ khi $V_a \otimes W_b$ và $W_b \otimes V_a$ có cùng bậc, tức là chỉ khi $ab = ba$. Ta có thể đặt những thừa số nào trước phép đổi chỗ?

Một **song đặc trưng** của một nhóm abel $G$ với giá trị trong $K^\times$ là một ánh xạ $\chi \colon G \times G \to K^\times$ thỏa
$$ \chi(ab, c) = \chi(a, c) \, \chi(b, c) , \qquad \chi(a, bc) = \chi(a, b) \, \chi(a, c) . $$ {#eq:brcr-bicharacter}

::: proposition prop:brcr-bicharacters (Phép bện là song đặc trưng)
Cho $G$ là một nhóm và $K$ là một trường, và xét $\mathsf{Vect}_K(G)$ với phép kết hợp thông thường.

1. Nếu $\mathsf{Vect}_K(G)$ có một phép bện thì $G$ là nhóm abel.
2. Nếu $G$ là nhóm abel thì mỗi song đặc trưng $\chi$ cho một phép bện với
$$ \sigma(v \otimes w) = \chi(a, b) \, w \otimes v \qquad (v \in V_a, \ w \in W_b) , $$ {#eq:brcr-chi}
và mỗi phép bện đến từ đúng một song đặc trưng.
3. Phép bện của $\chi$ là một phép đối xứng khi và chỉ khi $\chi(a, b) \, \chi(b, a) = 1$ với mọi $a, b \in G$.
:::

::: proof
1. Một phép bện cho một đẳng cấu từ $K_a \otimes K_b \cong K_{ab}$ tới $K_b \otimes K_a \cong K_{ba}$. Đẳng cấu này khác không, mà mọi cấu xạ đều bảo toàn bậc, nên $ab = ba$.

2. Cho $\sigma$ là một phép bện. Các không gian $K_a \otimes K_b$ và $K_b \otimes K_a$ có số chiều 1. Vậy trên chúng ta có $\sigma(1 \otimes 1) = \chi(a, b) \, 1 \otimes 1$, với một số $\chi(a, b) \neq 0$. Với $v \in V_a$ và $w \in W_b$, các ánh xạ $K_a \to V$, $1 \mapsto v$, và $K_b \to W$, $1 \mapsto w$, là các cấu xạ. Theo tính tự nhiên đối với hai ánh xạ này, ta được @eq:brcr-chi. Các vectơ $v \otimes w$ như thế sinh ra $V \otimes W$. Vậy các số $\chi(a, b)$ xác định $\sigma$.

Ngược lại, giả sử $G$ là nhóm abel và lấy một ánh xạ bất kỳ $\chi \colon G \times G \to K^\times$. Khi đó @eq:brcr-chi xác định một đẳng cấu bảo toàn bậc. Nó tự nhiên, vì các cấu xạ bảo toàn bậc. Ta so sánh các lục giác @eq:brcr-hexagons trên $u \otimes v \otimes w$ với các bậc $a$, $b$, $c$. Trong lục giác thứ nhất, $\sigma_{A, B \otimes C}$ cho thừa số $\chi(a, bc)$, vì $v \otimes w$ có bậc $bc$. Hai bước cho $\chi(a, b) \, \chi(a, c)$. Trong lục giác thứ hai, các thừa số là $\chi(ab, c)$ và $\chi(b, c) \, \chi(a, c)$. Vậy hai lục giác đúng khi và chỉ khi $\chi$ là một song đặc trưng.

3. Hợp thành $\sigma \circ \sigma$ nhân $v \otimes w$ với $\chi(a, b) \, \chi(b, a)$.
:::

::: example ex:brcr-z3 (Ba phép bện cho nhóm có ba phần tử)
Cho $G = \mathbb{Z}/3$, viết theo lối cộng, và $K = \mathbb{C}$. Theo @eq:brcr-bicharacter, một song đặc trưng thỏa $\chi(a, b) = \chi(1, 1)^{ab}$, và $\chi(1, 1)^3 = \chi(1, 3) = \chi(1, 0) = 1$. Vậy $\chi(a, b) = \zeta^{k a b}$ với $\zeta = e^{2 \pi i / 3}$ và $k \in \{0, 1, 2\}$. Với $k = 0$, ta được phép đổi chỗ. Với $k = 1$ và $k = 2$, ta có $\chi(1, 1)^2 = \zeta^{2k} \neq 1$. Hai phép bện này không phải là phép đối xứng. Trên $\mathbb{R}$ chỉ có phép đổi chỗ, vì 1 là căn bậc ba duy nhất của đơn vị.
:::

Điều gì xảy ra khi có một đối chu trình trong phép kết hợp? Lấy $\omega(1, 1, 1) = -1$ trên $\mathbb{Z}/2$.

::: proposition prop:brcr-semion (Một phép bện cần một căn)
Cho $\omega$ là 3-đối chu trình chuẩn hóa của $\mathbb{Z}/2$ với $\omega(1, 1, 1) = -1$ trong @prop:mnct-z2. Phạm trù $\mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ có một phép bện khi và chỉ khi tồn tại $i \in K$ sao cho $i^2 = -1$. Mỗi $i$ như thế cho đúng một phép bện, với $\sigma(v \otimes w) = i \, w \otimes v$ khi $v$ và $w$ có bậc 1, và $\sigma(v \otimes w) = w \otimes v$ khi một trong hai có bậc 0.
:::

::: proof
Như trong chứng minh trước, một đẳng cấu tự nhiên $\sigma$ có dạng $\sigma(v \otimes w) = \theta(a, b) \, w \otimes v$ với bốn số $\theta(a, b) \in K^\times$. Bây giờ các phép kết hợp là một phần của các lục giác, nên ta dùng dạng đầy đủ trong @def:mcc-braided. Lục giác thứ nhất cho các bậc $a$, $b$, $c$ là
$$ \omega(b, c, a) \; \theta(a, b + c) \; \omega(a, b, c) = \theta(a, c) \; \omega(b, a, c) \; \theta(a, b) . $$
Cả ba giá trị của $\omega$ đều là $(-1)^{abc}$, nên đẳng thức này nói rằng
$$ (-1)^{abc} \, \theta(a, b + c) = \theta(a, b) \, \theta(a, c) . $$ {#eq:brcr-semion}
Tương tự, lục giác thứ hai nói rằng $(-1)^{abc} \, \theta(a + b, c) = \theta(a, c) \, \theta(b, c)$.

Cho $\sigma$ là một phép bện. Các phép đơn vị là các phép thông thường, nên @prop:brcr-unit cho $\theta(a, 0) = \theta(0, a) = 1$. Với $a = b = c = 1$, đẳng thức @eq:brcr-semion trở thành $-\theta(1, 0) = \theta(1, 1)^2$. Vậy $\theta(1, 1)^2 = -1$.

Ngược lại, đặt $\theta(1, 1) = i$ với $i^2 = -1$ và cho ba giá trị còn lại bằng 1. Với $a = b = c = 1$, cả hai đẳng thức nói rằng $-1 = i^2$. Nếu một trong các bậc là 0 thì dấu là 1. Nếu $a = 0$ thì mọi giá trị trong @eq:brcr-semion là 1. Nếu $b = 0$ hoặc $c = 0$ thì một thừa số ở vế phải là 1 và thừa số kia là vế trái. Đẳng thức thứ hai làm tương tự.
:::

Vậy trên $\mathbb{Q}$ hoặc $\mathbb{R}$ không có phép bện nào. Trên $\mathbb{C}$ có hai phép bện, và không phép nào là phép đối xứng, vì $\sigma \circ \sigma$ nhân các vectơ bậc $(1, 1)$ với $-1$. Vậy một phép bện là một lựa chọn, và có thể không có lựa chọn nào.

::: check chk:brcr-braidings
1. $\sigma_{I, I}$ là gì?
2. $\mathsf{Vect}_{\mathbb{C}}(\mathbb{Z}/2)$ có bao nhiêu phép bện, với phép kết hợp thông thường? Những phép nào là phép đối xứng?
3. Chứng minh rằng $\mathsf{Vect}_K(S_3)$ không có phép bện nào.
:::
