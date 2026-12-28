---
title: Vật đối ngẫu
source: content/F14-monoidal-categories/06-rigid-categories/02-rgpv-duals.md
source_hash: "d22cc7a3"
translator: agent
reviewed_by: ""
---

Ta biến hai ánh xạ của phần mở đầu thành một định nghĩa. Trong một phạm trù không có phép bện, $X^* \otimes X$ và $X \otimes X^*$ là hai vật khác nhau, nên ta phải nói vật đối ngẫu đứng ở phía nào. Như trong Chương 3, ta bỏ $\alpha$, $\lambda$ và $\rho$; ta được phép làm vậy theo @cor:mlch-diagrams.

## Đối ngẫu trái và đối ngẫu phải

::: definition def:rgpv-dual (Vật đối ngẫu)
Cho $X$ là một vật của một phạm trù monoidal. Một *vật đối ngẫu trái* của $X$ là một vật $X^*$ cùng với các cấu xạ
$$ \operatorname{ev}_X \colon X^* \otimes X \to I , \qquad \operatorname{coev}_X \colon I \to X \otimes X^* , $$
gọi là *phép lấy giá trị* và *phép đối lấy giá trị*, sao cho
$$ (1_X \otimes \operatorname{ev}_X) \circ (\operatorname{coev}_X \otimes 1_X) = 1_X , \qquad (\operatorname{ev}_X \otimes 1_{X^*}) \circ (1_{X^*} \otimes \operatorname{coev}_X) = 1_{X^*} . $$ {#eq:rgpv-zigzag}
Một *vật đối ngẫu phải* của $X$ là một vật ${}^*X$ nhận $X$ làm vật đối ngẫu trái. Vậy nó có các cấu xạ $X \otimes {}^*X \to I$ và $I \to {}^*X \otimes X$. Một **vật đối ngẫu** là một vật đối ngẫu trái hoặc phải, và một vật có ít nhất một vật như vậy được gọi là *có đối ngẫu*.
:::

@fig:rgpv-zigzag cho thấy @eq:rgpv-zigzag. Một chỗ quay ở phía dưới đọc vật đối ngẫu trước, và một chỗ quay ở phía trên đọc vật ban đầu trước. Vật đơn vị $I$ là vật đối ngẫu trái và phải của chính nó, với các cấu xạ đồng nhất.

::: pitfall pit:rgpv-sides (Tên của hai phía)
Các sách không thống nhất phía nào là phía trái. Mathlib gọi $X^*$ của ta là một vật đối ngẫu phải: lớp `ExactPairing X Y` của nó có các ánh xạ $I \to X \otimes Y$ và $Y \otimes X \to I$, và khi đó $Y$ là vật đối ngẫu phải của $X$. Trước khi dùng một công thức của một tài liệu khác, hãy xem phép lấy giá trị ở đó có nguồn là vật nào.
:::

Nếu ta đảo ngược thứ tự của mọi tích tensor thì một vật đối ngẫu trái trở thành một vật đối ngẫu phải. Vậy mỗi khẳng định dưới đây về các vật đối ngẫu trái đều có một ảnh gương, và ta dùng ảnh gương đó mà không chứng minh lại.

## Uốn cong một sợi

::: theorem thm:rgpv-dual-adjunction (Một vật đối ngẫu cho hai cặp liên hợp)
Cho $X$ là một vật có vật đối ngẫu trái $X^*$ trong một phạm trù monoidal $\mathcal{C}$. Khi đó $- \otimes X$ là liên hợp trái của $- \otimes X^*$, và $X^* \otimes -$ là liên hợp trái của $X \otimes -$. Vậy với mọi vật $A$, $B$, $C$ và $Z$, có các song ánh tự nhiên
$$ \operatorname{Hom}(A \otimes X, Z) \cong \operatorname{Hom}(A, Z \otimes X^*) , \qquad h \mapsto (h \otimes 1_{X^*}) \circ (1_A \otimes \operatorname{coev}_X) , $$ {#eq:rgpv-bend-right}
$$ \operatorname{Hom}(X^* \otimes B, C) \cong \operatorname{Hom}(B, X \otimes C) , \qquad h \mapsto (1_X \otimes h) \circ (\operatorname{coev}_X \otimes 1_B) . $$ {#eq:rgpv-bend-left}
Các ánh xạ ngược của chúng là $k \mapsto (1_Z \otimes \operatorname{ev}_X) \circ (k \otimes 1_X)$ và $k \mapsto (\operatorname{ev}_X \otimes 1_C) \circ (1_{X^*} \otimes k)$.
:::

::: proof
Ta dùng @thm:adj-unit-counit. Với $L = - \otimes X$ và $R = - \otimes X^*$, đặt $\eta_A = 1_A \otimes \operatorname{coev}_X \colon A \to A \otimes X \otimes X^*$ và $\varepsilon_Z = 1_Z \otimes \operatorname{ev}_X \colon Z \otimes X^* \otimes X \to Z$. Chúng là tự nhiên theo luật hoán đổi. Hai hợp thành trong các đẳng thức tam giác là
$$ \begin{aligned} \varepsilon_{A \otimes X} \circ (\eta_A \otimes 1_X) &= 1_A \otimes \bigl( (1_X \otimes \operatorname{ev}_X) (\operatorname{coev}_X \otimes 1_X) \bigr) , \\ (\varepsilon_Z \otimes 1_{X^*}) \circ \eta_{Z \otimes X^*} &= 1_Z \otimes \bigl( (\operatorname{ev}_X \otimes 1_{X^*}) (1_{X^*} \otimes \operatorname{coev}_X) \bigr) . \end{aligned} $$
Theo @eq:rgpv-zigzag, cả hai đều là cấu xạ đồng nhất. Với $L = X^* \otimes -$ và $R = X \otimes -$, đặt $\eta_B = \operatorname{coev}_X \otimes 1_B$ và $\varepsilon_C = \operatorname{ev}_X \otimes 1_C$. Lúc này $\varepsilon L \circ L \eta$ là đẳng thức thứ hai của @eq:rgpv-zigzag được tensor với $1_B$, và $R \varepsilon \circ \eta R$ là đẳng thức thứ nhất được tensor với $1_C$. Các song ánh của @thm:adj-unit-counit chính là các song ánh đã nêu.
:::

Nói bằng lời: một sợi $X$ ở đầu bên phải của nguồn có thể quay sang đầu bên phải của đích, và ở đó nó trở thành $X^*$. Ở đầu bên trái, một sợi $X^*$ của nguồn trở thành một sợi $X$ của đích. Đối với một vật đối ngẫu phải, ảnh gương nói rằng $X \otimes -$ là liên hợp trái của ${}^*X \otimes -$ và $- \otimes {}^*X$ là liên hợp trái của $- \otimes X$.

::: proposition prop:rgpv-dual-unique (Vật đối ngẫu là duy nhất)
Cho $(X^*, \operatorname{ev}, \operatorname{coev})$ và $(Y, \operatorname{ev}', \operatorname{coev}')$ là hai vật đối ngẫu trái của $X$. Có đúng một cấu xạ $u \colon X^* \to Y$ thỏa $\operatorname{ev}' \circ (u \otimes 1_X) = \operatorname{ev}$. Cấu xạ này là một đẳng cấu, và $(1_X \otimes u) \circ \operatorname{coev} = \operatorname{coev}'$.
:::

::: proof
Theo @eq:rgpv-bend-right cho vật đối ngẫu $Y$ và $Z = I$, ánh xạ $k \mapsto \operatorname{ev}' \circ (k \otimes 1_X)$ là một song ánh $\operatorname{Hom}(A, Y) \to \operatorname{Hom}(A \otimes X, I)$ với mỗi $A$. Vậy có đúng một $u$ như đã nêu. Tương tự, có đúng một $v \colon Y \to X^*$ thỏa $\operatorname{ev} \circ (v \otimes 1_X) = \operatorname{ev}'$. Khi đó $\operatorname{ev}' \circ (u v \otimes 1_X) = \operatorname{ev}'$, nên $u v = 1_Y$, và $v u = 1_{X^*}$ theo cùng lập luận ấy. Đối với khẳng định cuối, công thức của ánh xạ ngược cho $u = (\operatorname{ev} \otimes 1_Y) \circ (1_{X^*} \otimes \operatorname{coev}')$. Ta thay nó vào $(1_X \otimes u) \circ \operatorname{coev}$ rồi dời $\operatorname{coev}'$ lên trên $\operatorname{coev}$:
$$ (1_X \otimes \operatorname{ev} \otimes 1_Y) \circ (\operatorname{coev} \otimes 1_X \otimes 1_Y) \circ \operatorname{coev}' = \operatorname{coev}' . $$
:::

Vậy ta có thể nói đến vật đối ngẫu trái $X^*$ như một vật *xác định*. Từ đây trở đi, ta chọn một vật đối ngẫu trái cho mỗi vật có ít nhất một, với $I^* = I$.

## Đối tác

Chuyển vị của một ma trận có một khái niệm tương tự cho mỗi cấu xạ giữa các vật có đối ngẫu.

::: proposition prop:rgpv-mates (Đối tác của một cấu xạ)
Cho $X$, $Y$ và $Z$ là các vật có vật đối ngẫu trái. Với $f \colon X \to Y$, đặt
$$ f^* = (\operatorname{ev}_Y \otimes 1_{X^*}) \circ (1_{Y^*} \otimes f \otimes 1_{X^*}) \circ (1_{Y^*} \otimes \operatorname{coev}_X) \colon Y^* \to X^* . $$ {#eq:rgpv-mate}

1. Ta có
$$ \operatorname{ev}_X \circ (f^* \otimes 1_X) = \operatorname{ev}_Y \circ (1_{Y^*} \otimes f) , \qquad (1_Y \otimes f^*) \circ \operatorname{coev}_Y = (f \otimes 1_{X^*}) \circ \operatorname{coev}_X , $$ {#eq:rgpv-slide}
và $f^*$ là cấu xạ duy nhất thỏa đẳng thức thứ nhất.
2. Ánh xạ $f \mapsto f^*$ là một song ánh $\operatorname{Hom}(X, Y) \to \operatorname{Hom}(Y^*, X^*)$, với $1_X^* = 1_{X^*}$ và $(g f)^* = f^* g^*$ khi $g \colon Y \to Z$.
3. Vật $Y^* \otimes X^*$ là một vật đối ngẫu trái của $X \otimes Y$, với
$$ \operatorname{ev}_{X \otimes Y} = \operatorname{ev}_Y \circ (1_{Y^*} \otimes \operatorname{ev}_X \otimes 1_Y) , \qquad \operatorname{coev}_{X \otimes Y} = (1_X \otimes \operatorname{coev}_Y \otimes 1_{X^*}) \circ \operatorname{coev}_X . $$ {#eq:rgpv-dual-tensor}
Với các vật đối ngẫu này, $(f \otimes g)^* = g^* \otimes f^*$ cho mọi cấu xạ $f \colon X \to X'$ và $g \colon Y \to Y'$ giữa các vật có vật đối ngẫu trái.
:::

Cấu xạ $f^*$ là *đối tác (mate)* của $f$. Trong một hình, ta lấy hộp $f$ trên sợi của nó và lật ngược nó bằng hai chỗ uốn (@fig:rgpv-mate). Đẳng thức @eq:rgpv-slide nói rằng một hộp trượt được qua một chỗ quay, và nó trở thành đối tác của nó ở phía bên kia.

::: figure fig:rgpv-mate {fig=f14-rgpv-mate width=0.95}
Các đối tác. Bên trái: đối tác $f^* \colon Y^* \to X^*$ của $f \colon X \to Y$. Sợi của $Y^*$ đi từ trên xuống, quay lên ở $\operatorname{ev}$, đi lên xuyên qua hộp $f$ và quay xuống ở $\operatorname{coev}$. Bên phải: đối tác của $g f$ là $f^* g^*$. Sợi giữa $f$ và $g$ có thêm hai chỗ quay, và ta kéo thẳng nó được.
:::

::: proof
*Phần 1.* Theo @thm:rgpv-dual-adjunction, $k \mapsto \operatorname{ev}_X \circ (k \otimes 1_X)$ là một song ánh từ $\operatorname{Hom}(Y^*, X^*)$ đến $\operatorname{Hom}(Y^* \otimes X, I)$, với ánh xạ ngược $h \mapsto (h \otimes 1_{X^*}) \circ (1_{Y^*} \otimes \operatorname{coev}_X)$. Theo @eq:rgpv-mate, $f^*$ là ảnh của $h = \operatorname{ev}_Y \circ (1_{Y^*} \otimes f)$ qua ánh xạ ngược này. Vậy nó là nghiệm duy nhất của đẳng thức thứ nhất. Đối với đẳng thức thứ hai, ta thay @eq:rgpv-mate vào vế trái rồi dời $\operatorname{coev}_X$ và $f$ lên trên $\operatorname{coev}_Y$. Ta được
$$ (1_Y \otimes \operatorname{ev}_Y \otimes 1_{X^*}) \circ (\operatorname{coev}_Y \otimes 1_Y \otimes 1_{X^*}) \circ (f \otimes 1_{X^*}) \circ \operatorname{coev}_X = (f \otimes 1_{X^*}) \circ \operatorname{coev}_X . $$

*Phần 2.* Ánh xạ này là hợp thành của $f \mapsto \operatorname{ev}_Y \circ (1_{Y^*} \otimes f)$, tức là ánh xạ ngược trong @eq:rgpv-bend-left cho vật đối ngẫu $Y^*$ với $B = X$ và $C = I$, và của song ánh ở phần 1. Đối tác của $1_X$ là zigzag thứ hai. Đối với hợp thành, ta dùng đẳng thức thứ nhất của @eq:rgpv-slide hai lần:
$$ \operatorname{ev}_X \circ (f^* g^* \otimes 1_X) = \operatorname{ev}_Y \circ (g^* \otimes f) = \operatorname{ev}_Z \circ (1_{Z^*} \otimes g f) . $$
Vì $(gf)^*$ là nghiệm duy nhất của đẳng thức này nên $(gf)^* = f^* g^*$.

*Phần 3.* Các cung trong @eq:rgpv-dual-tensor lồng vào nhau, với $X$ ở ngoài trong $\operatorname{coev}_{X \otimes Y}$ và $Y$ ở ngoài trong $\operatorname{ev}_{X \otimes Y}$. Trong zigzag thứ nhất, ta dời $\operatorname{ev}_X$ lên trên $\operatorname{coev}_Y$ và được
$$ \bigl( 1_X \otimes (1_Y \otimes \operatorname{ev}_Y)(\operatorname{coev}_Y \otimes 1_Y) \bigr) \circ \bigl( (1_X \otimes \operatorname{ev}_X)(\operatorname{coev}_X \otimes 1_X) \otimes 1_Y \bigr) = 1_X \otimes 1_Y . $$
Cùng thao tác ấy trong zigzag thứ hai kéo thẳng sợi của $X^*$ trước, rồi đến sợi của $Y^*$. Đối với các cấu xạ, @eq:rgpv-slide cho $f$ ở trong và cho $g$ ở ngoài cho ta $\operatorname{ev}_{X \otimes Y} \circ (g^* \otimes f^* \otimes 1_{X \otimes Y}) = \operatorname{ev}_{X' \otimes Y'} \circ (1 \otimes f \otimes g)$. Khẳng định suy ra từ phần 1 cho $f \otimes g$.
:::

Đối với $\mathsf{Vect}_K$ và các cơ sở đối ngẫu, ma trận của $f^*$ là chuyển vị của ma trận của $f$. Thứ tự của tích thay đổi trong $(gf)^* = f^* g^*$ và cả trong $(X \otimes Y)^* \cong Y^* \otimes X^*$.

## Hàm tử bảo toàn đối ngẫu

::: proposition prop:rgpv-functor-dual (Hàm tử monoidal mạnh bảo toàn đối ngẫu)
Cho $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử monoidal mạnh, và cho $X$ là một vật có vật đối ngẫu trái. Khi đó $F(X^*)$ là một vật đối ngẫu trái của $F(X)$ với
$$ \operatorname{ev}^F_X = \varphi_0^{-1} \circ F(\operatorname{ev}_X) \circ \varphi_{X^*, X} , \qquad \operatorname{coev}^F_X = \varphi_{X, X^*}^{-1} \circ F(\operatorname{coev}_X) \circ \varphi_0 . $$ {#eq:rgpv-functor-dual}
:::

::: proof
Theo @eq:mnct-lax-assoc, cả hai cách ghép ba nhân tử đều cho cùng một đẳng cấu
$$ \varphi_3 = \varphi_{X \otimes X^*, X} \circ (\varphi_{X, X^*} \otimes 1) = \varphi_{X, X^* \otimes X} \circ (1 \otimes \varphi_{X^*, X}) \colon F(X) \otimes F(X^*) \otimes F(X) \to F(X \otimes X^* \otimes X) . $$
Vì $\varphi$ là tự nhiên và tương thích với các vật đơn vị theo @eq:mnct-lax-unit, dạng thứ nhất cho $\varphi_3 \circ (\operatorname{coev}^F_X \otimes 1) = F(\operatorname{coev}_X \otimes 1_X)$. Tương tự, dạng thứ hai cho $1 \otimes \operatorname{ev}^F_X = F(1_X \otimes \operatorname{ev}_X) \circ \varphi_3$. Vậy
$$ (1 \otimes \operatorname{ev}^F_X) \circ (\operatorname{coev}^F_X \otimes 1) = F(1_X \otimes \operatorname{ev}_X) \circ \varphi_3 \circ \varphi_3^{-1} \circ F(\operatorname{coev}_X \otimes 1_X) = F(1_X) = 1_{F(X)} . $$
Zigzag thứ hai được chứng minh tương tự.
:::

::: definition def:rgpv-rigid (Phạm trù cứng)
Một **phạm trù cứng** là một phạm trù monoidal trong đó mỗi vật có một vật đối ngẫu trái và một vật đối ngẫu phải. Một vật $X$ của một phạm trù monoidal là một **vật khả nghịch** nếu có một vật $Y$ sao cho $X \otimes Y \cong I$ và $Y \otimes X \cong I$.
:::

Một vật khả nghịch nhận $Y$ làm vật đối ngẫu trái và cả vật đối ngẫu phải (@exr:rgpv-invertible). Trong một phạm trù cứng, $X$ là một vật đối ngẫu phải của $X^*$ theo định nghĩa, nên ${}^*(X^*) \cong X \cong ({}^*X)^*$. Nhưng $X^{**}$ không nhất thiết đẳng cấu với $X$.

::: check chk:rgpv-duals
1. Cho $f \colon X \to Y$ là một đẳng cấu giữa các vật có vật đối ngẫu trái. Nghịch đảo của $f^*$ là gì?
2. Nếu $X$ có một vật đối ngẫu trái thì những hàm tử nào trong bốn hàm tử $X \otimes -$, $- \otimes X$, $X^* \otimes -$ và $- \otimes X^*$ có liên hợp trái?
3. Các lũy thừa của một vật có vật đối ngẫu trái cũng có vật đối ngẫu trái. Với $X \otimes X$, $\operatorname{ev}$ và $\operatorname{coev}$ là những hình nào?
:::
