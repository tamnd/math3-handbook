---
title: "Cấu xạ không đáng kể"
source: content/F14-monoidal-categories/12-deligne-theorem/07-dlgn-negligible.md
source_hash: "b4fc5f77"
translator: agent
reviewed_by: ""
---

Cho $t = 1$, và cho $e \colon X \to X$ là biểu đồ có hai khối của @ex:dlgn-standard. Khi đó $e - 1 \neq 0$. Một vết có thấy được cấu xạ này không? Ta có $e^2 = e$ và $\operatorname{tr}(e) = \operatorname{tr}(1) = 1$, nên $\operatorname{tr}(g(e - 1)) = 0$ với $g = 1$ và với $g = e$, và hai phần tử này là một cơ sở của $\operatorname{End}(X)$. Hàm tử đến các biểu diễn của $S_1$ gửi $e - 1$ tới $0$. Ta được gì nếu gửi mọi cấu xạ như thế tới $0$?

::: definition def:dlgn-tensor-ideal (Iđêan tensor)
Cho $\mathcal{C}$ là một phạm trù monoidal tuyến tính trên một trường $K$. Một **iđêan tensor** (tensor ideal) $\mathcal{J}$ của $\mathcal{C}$ gồm một không gian con $\mathcal{J}(X, Y) \subseteq \operatorname{Hom}(X, Y)$ với mọi vật $X, Y$ sao cho với mỗi $f \in \mathcal{J}(X, Y)$

- hợp thành $g f h$ thuộc $\mathcal{J}$ với mọi cấu xạ $h$ đi đến $X$ và mọi cấu xạ $g$ đi từ $Y$;
- hai cấu xạ $f \otimes 1_Z$ và $1_Z \otimes f$ thuộc $\mathcal{J}$ với mỗi vật $Z$.

*Phạm trù thương* $\mathcal{C} / \mathcal{J}$ có các vật của $\mathcal{C}$ và các cấu xạ $\operatorname{Hom}(X, Y) / \mathcal{J}(X, Y)$.
:::

Phép hợp thành và $\otimes$ được xác định tốt trên các lớp, vì $f \otimes g = (f \otimes 1)(1 \otimes g)$. Phép kết hợp, các vật đối ngẫu, một cấu trúc pivotal và một phép đối xứng của $\mathcal{C}$ cho ta các dữ liệu tương ứng của phạm trù thương, và các đẳng thức của chúng vẫn đúng. Hạt nhân của một hàm tử monoidal mạnh $K$-tuyến tính là một iđêan tensor. Nếu $1_I \in \mathcal{J}$ thì mọi $1_X = 1_I \otimes 1_X$ đều thuộc $\mathcal{J}$, và $\mathcal{J}$ chứa mọi cấu xạ. Nếu $1_I \notin \mathcal{J}$ thì ta gọi $\mathcal{J}$ là *thực sự*.

::: definition def:dlgn-negligible (Cấu xạ không đáng kể)
Một cấu xạ $f \colon X \to Y$ của một phạm trù cầu là một **cấu xạ không đáng kể** (negligible morphism) nếu $\operatorname{tr}(g f) = 0$ với mọi $g \colon Y \to X$.
:::

::: theorem thm:dlgn-negligible (Iđêan tensor thực sự lớn nhất)
Cho $\mathcal{C}$ là một phạm trù cầu, đồng thời là một phạm trù monoidal tuyến tính trên $K$ với $\operatorname{End}(I) = K$. Các cấu xạ không đáng kể lập thành một iđêan tensor thực sự $\mathcal{N}$, và $\mathcal{N}$ chứa mỗi iđêan tensor thực sự của $\mathcal{C}$. Trong $\mathcal{C} / \mathcal{N}$ chỉ có $0$ là không đáng kể.
:::

::: proof
*$\mathcal{N}$ là một iđêan tensor.* Vết là tuyến tính, nên $\mathcal{N}(X, Y)$ là một không gian con. Cho $f \colon X \to Y$ là một cấu xạ không đáng kể. Với $h \colon X' \to X$, $k \colon Y \to Y'$ và $g \colon Y' \to X'$, phần 1 của @prop:rgpv-trace-rules cho ta $\operatorname{tr}(g k f h) = \operatorname{tr}((h g k) f) = 0$. Với $g \colon Y \otimes Z \to X \otimes Z$, ta khép sợi $Z$ lại. Theo phần 2 và phần 1 của @lem:dlgn-partial-trace,
$$ \operatorname{tr}(g \circ (f \otimes 1_Z)) = \operatorname{tr}(\operatorname{ptr}_Z(g \circ (f \otimes 1_Z))) = \operatorname{tr}(\operatorname{ptr}_Z(g) \circ f) = 0 . $$
Với $1_Z \otimes f$, ta khép $Z$ lại ở bên trái. Ảnh gương của bổ đề đúng cho vết trái, và phạm trù là phạm trù cầu, nên vết trái là $\operatorname{tr}$. Cuối cùng, $\operatorname{tr}(1_I) = 1$, nên $\mathcal{N}$ là thực sự.

*Đó là iđêan lớn nhất.* Cho $\mathcal{J}$ là một iđêan tensor thực sự, $f \in \mathcal{J}(X, Y)$ và $g \colon Y \to X$. Vết của $g f$ là một hợp thành có chứa $g f \otimes 1_{X^*}$, nên nó thuộc $\mathcal{J}(I, I)$. Đây là một không gian con của $\operatorname{End}(I) = K$ không chứa $1_I$, nên nó là $0$. Vậy $f$ là không đáng kể.

*Phạm trù thương.* Hàm tử đến $\mathcal{C} / \mathcal{N}$ bảo toàn các vết. Nếu lớp của $f$ là không đáng kể ở đó thì $\operatorname{tr}(g f) = 0$ với mọi $g$, và $f \in \mathcal{N}$.
:::

::: example ex:dlgn-natural-quotient (Phạm trù Deligne tại một số tự nhiên)
Cho $K$ có đặc số 0 và $t = n$. Hàm tử $F \colon \operatorname{Rep}(S_t) \to \operatorname{Rep}_K(S_n)$ của @cor:dlgn-interpolation đầy đủ và bảo toàn các vết. Vậy $f$ là không đáng kể khi và chỉ khi $F(f)$ là không đáng kể. Trong $\operatorname{Rep}_K(S_n)$, điều này chỉ đúng với $0$: nếu $a \colon V \to W$ khác $0$ thì theo @thm:rphf-maschke có $b \colon W \to V$ sao cho $b a$ là một phép chiếu lên một phần bù của $\ker a$. Vết của phép chiếu này là hạng của $a$, và hạng ấy khác $0$ trong $K$. Vậy hạt nhân của $F$ là $\mathcal{N}$, và $F$ cho ta một tương đương $\operatorname{Rep}(S_t) / \mathcal{N} \simeq \operatorname{Rep}_K(S_n)$.
:::

## Phạm trù thương là nửa đơn

Một vật là *không phân tích được* nếu nó khác $0$ và không phải là tổng trực tiếp của hai vật khác $0$.

::: theorem thm:dlgn-semisimplification (Phép nửa đơn hóa)
Cho $\mathcal{C}$ như trong @thm:dlgn-negligible. Giả sử thêm rằng $\mathcal{C}$ có các tổng trực tiếp hữu hạn và mỗi lũy đẳng chẻ ra, rằng mọi không gian $\operatorname{Hom}(X, Y)$ có số chiều hữu hạn, và rằng mỗi tự đồng cấu lũy linh có vết $0$. Khi đó:

1. phạm trù $\mathcal{C} / \mathcal{N}$ là phạm trù abel, và mỗi vật là một tổng trực tiếp hữu hạn các vật đơn;
2. một vật không phân tích được $X$ của $\mathcal{C}$ trở thành $0$ trong $\mathcal{C} / \mathcal{N}$ nếu $1_X$ là không đáng kể, và trở thành một vật đơn trong trường hợp còn lại. Điều này cho ta một song ánh giữa các lớp đẳng cấu của các vật không phân tích được của $\mathcal{C}$ với $1_X \notin \mathcal{N}$ và các lớp đẳng cấu của các vật đơn của $\mathcal{C} / \mathcal{N}$;
3. nếu $\operatorname{End}(X)$ là $K$ cộng với một iđêan lũy linh thì $1_X$ là không đáng kể khi và chỉ khi $\dim X = 0$.
:::

Phạm trù $\mathcal{C} / \mathcal{N}$ là phạm trù nửa đơn hóa của $\mathcal{C}$, nghĩa là kết quả của **phép nửa đơn hóa** (semisimplification).

::: proof
Cho $A = \operatorname{End}_{\mathcal{C}}(X)$ với căn $R$, iđêan lũy linh lớn nhất của $A$. Với $r \in R$ và $g \in A$, phần tử $g r$ là lũy linh, nên $\operatorname{tr}(g r) = 0$. Vậy $R \subseteq \mathcal{N}(X, X)$, và đại số $\overline{A} = A / \mathcal{N}(X, X)$ là một thương của đại số nửa đơn $A / R$.

*Bước 1: các vật không phân tích được.* Vì $\operatorname{End}(X)$ có số chiều hữu hạn, mỗi vật của $\mathcal{C}$ là một tổng trực tiếp hữu hạn các vật không phân tích được. Cho $X$ là một vật không phân tích được. Các lũy đẳng chẻ ra trong $\mathcal{C}$, nên $A$ chỉ có các lũy đẳng $0$ và $1$. Các lũy đẳng của $A / R$ nâng được lên $A$, vì $R$ là lũy linh. Vậy đại số nửa đơn $A / R$ cũng chỉ có các lũy đẳng $0$ và $1$, và nó là một đại số chia. Thương $\overline{A}$ của nó là $0$ hoặc $A / R$. Thương này là $0$ khi và chỉ khi $1_X \in \mathcal{N}$.

*Bước 2: các cấu xạ giữa chúng.* Cho $X$ và $Y$ là các vật không phân tích được trong $\mathcal{C}$, với $1_X, 1_Y \notin \mathcal{N}$, và cho $f \colon X \to Y$ là một cấu xạ không thuộc $\mathcal{N}$. Có một $g$ với $\operatorname{tr}(g f) = \operatorname{tr}(f g) \neq 0$. Vậy $g f \notin R$. Một phần tử của $A$ không thuộc $R$ thì khả nghịch modulo $R$, và khi đó nó khả nghịch. Điều tương tự đúng cho $f g$ trong $\operatorname{End}(Y)$. Vậy $f$ là một đẳng cấu, ngay trong $\mathcal{C}$.

*Bước 3: phạm trù thương.* Theo bước 1 và bước 2, mỗi vật của $\mathcal{C} / \mathcal{N}$ là một tổng các vật $S_i^{m_i}$, trong đó $D_i = \operatorname{End}(S_i)$ là một đại số chia. Với $i \neq j$, không có cấu xạ khác $0$ nào giữa $S_i$ và $S_j$. Vậy một cấu xạ là một họ hữu hạn các ma trận trên các $D_i$. Phép khử hàng cho ta một hạt nhân và một đối hạt nhân, mỗi ma trận đơn ánh là một hạt nhân, và mỗi ma trận toàn ánh là một đối hạt nhân. Các $S_i$ là đơn. Đó là phần 1, và phần 2 nằm trong bước 1 và bước 2.

*Phần 3.* Ta viết $g \in \operatorname{End}(X)$ thành $c + r$ với $c \in K$ và $r$ lũy linh. Khi đó $\operatorname{tr}(g) = c \dim X$.
:::

Nếu $\mathcal{C}$ là phạm trù đóng compact thì phạm trù thương cũng thế. Điều kiện về các tự đồng cấu lũy linh đúng nếu có một hàm tử monoidal mạnh, đối xứng và $K$-tuyến tính đến $\mathsf{Vect}_K$, vì một hàm tử như thế bảo toàn các vết.

## Phạm trù Verlinde

Cho $K$ là một trường có đặc số $p > 0$ và $\mathbb{Z}/p = \langle g \rangle$. Theo @prop:modr-cyclic-p, các biểu diễn không phân tích được của $\mathbb{Z}/p$ là $J_1, \dots, J_p$, trong đó $g$ tác động lên $J_j = K[x] / ((x - 1)^j)$ như phép nhân với $x$. Đây là một khối Jordan cỡ $j$ với giá trị riêng 1. Các tự đồng cấu của nó là các phép nhân với các phần tử của $J_j$, nghĩa là $K$ cộng với một iđêan lũy linh. Số chiều của nó trong $K$ là $j$. Số chiều này chỉ bằng $0$ khi $j = p$.

::: definition def:dlgn-verlinde (Phạm trù Verlinde)
Cho $K$ là một trường có đặc số $p > 0$. **Phạm trù Verlinde** (Verlinde category) $\mathsf{Ver}_p$ là phạm trù nửa đơn hóa của $\operatorname{Rep}_K(\mathbb{Z}/p)$. Ta viết $L_j$ cho ảnh của $J_j$.
:::

Vậy $\mathsf{Ver}_p$ là một phạm trù hợp nhất đối xứng với các vật đơn $I = L_1, \dots, L_{p - 1}$, và $L_p = 0$. Ta cần các tích của các khối Jordan, như trong @fig:dlgn-jordan.

::: lemma lem:dlgn-jordan-two (Tích với khối cỡ 2)
Với $1 \leq k < p$, ta có $J_2 \otimes J_k \cong J_{k - 1} \oplus J_{k + 1}$, trong đó $J_0 = 0$.
:::

::: proof
Cho $g$ tác động lên $K[x, y]$ bằng phép thế $x \mapsto x$, $y \mapsto y + x$, và gọi $V_k$ là không gian các đa thức thuần nhất bậc $k - 1$. Với $k \leq p$, đó là một bản sao của $J_k$: số chiều của nó là $k$, và $(g - 1)^{k - 1}$ gửi $y^{k - 1}$ tới $(k - 1)! \, x^{k - 1} \neq 0$. Xét
$$ 0 \to V_{k - 1} \xrightarrow{ i } V_2 \otimes V_k \xrightarrow{ m } V_{k + 1} \to 0 , \qquad i(f) = x \otimes y f - y \otimes x f , \qquad m(a \otimes b) = a b . $$
Cả hai ánh xạ đều giao hoán với $g$. Đối với $i$, ta dùng đẳng thức $x \otimes (y + x) - (y + x) \otimes x = x \otimes y - y \otimes x$. Ánh xạ $i$ là đơn ánh, $m$ là toàn ánh, $m i = 0$, và $(k - 1) + (k + 1) = 2k$. Vậy dãy này khớp. Bây giờ đặt $s(h) = x \otimes \partial_x h + y \otimes \partial_y h$ với $h \in V_{k + 1}$. Theo quy tắc đạo hàm của hàm hợp, $\partial_x (g h) = g(\partial_x h) + g(\partial_y h)$ và $\partial_y (g h) = g(\partial_y h)$, nên $s$ giao hoán với $g$. Công thức Euler nói rằng $m(s(h)) = k h$, vì $h$ có bậc $k$. Vì $k \neq 0$ trong $K$, dãy này chẻ ra.
:::

::: figure fig:dlgn-jordan {fig=f14-dlgn-jordan width=0.95}
Các tích $J_r \otimes J_s$ với $p = 5$. Mỗi hàng ô là một khối Jordan. Các hàng bị gạch ngang có độ dài 5. Số chiều của chúng là $0$ trong $K$, và chúng trở thành $0$ trong $\mathsf{Ver}_5$.
:::

::: proposition prop:dlgn-verlinde-small (Ba phạm trù Verlinde đầu tiên)
Cho $K$ là một trường có đặc số $p$.

1. Với $p = 2$, phạm trù $\mathsf{Ver}_2$ tương đương với $\mathsf{Vect}_K$, hạn chế ở số chiều hữu hạn.
2. Với $p = 3$, nó tương đương với $\mathsf{sVect}_K$, phạm trù các siêu không gian hữu hạn chiều.
3. Với $p = 5$, vật $X = L_3$ thỏa mãn $X \otimes X \cong I \oplus X$. Không có hàm tử monoidal mạnh $K$-tuyến tính nào từ $\mathsf{Ver}_5$ đến các không gian hoặc các siêu không gian hữu hạn chiều.

Các tương đương này là $K$-tuyến tính, đối xứng và monoidal mạnh.
:::

::: proof
*Phần 1.* Vật đơn duy nhất là $I$, với $\operatorname{End}(I) = K$. Vậy $K^n \mapsto I^n$ là một tương đương.

*Phần 2.* Các vật đơn là $I$ và $L = L_2$. Theo @lem:dlgn-jordan-two, $J_2 \otimes J_2 \cong J_1 \oplus J_3$, nên có một đẳng cấu $u \colon L \otimes L \to I$. Phép đối xứng $\sigma_{L, L}$ là một vô hướng $s$, vì $\operatorname{End}(L \otimes L) \cong K$. Theo @prop:dlgn-cycles, $\dim L = \operatorname{tr}(\sigma_{L, L}) = s (\dim L)^2$. Trong $K$ ta có $\dim L = 2 = -1$, nên $s = -1$. Ta gửi $V_0 \oplus V_1$ tới $V_0 \otimes I \oplus V_1 \otimes L$ và dùng $u$ cho tích của hai phần lẻ. Với ba phần lẻ, ta cần $u \otimes 1_L = 1_L \otimes u$, sai khác phép kết hợp. Theo lục giác, $\sigma_{L, L \otimes L} = s^2 = 1$, và tính tự nhiên của $\sigma$ đối với $u$ cho ta đẳng thức này. Hàm tử này đối xứng vì $u \circ \sigma_{L, L} = -u$. Nó là một tương đương, vì $I$ và $L$ là các vật đơn và có các tự đồng cấu là $K$.

*Phần 3.* Theo bổ đề, $J_2 \otimes J_2 \cong J_1 \oplus J_3$, $J_2 \otimes J_3 \cong J_2 \oplus J_4$ và $J_2 \otimes J_4 \cong J_3 \oplus J_5$. Ta tính $J_2 \otimes J_2 \otimes J_3$ theo hai cách:
$$ J_3 \oplus (J_3 \otimes J_3) \cong J_2 \otimes (J_2 \oplus J_4) \cong J_1 \oplus J_3 \oplus J_3 \oplus J_5 . $$
Số khối của mỗi cỡ được xác định duy nhất, nên $J_3 \otimes J_3 \cong J_1 \oplus J_3 \oplus J_5$. Trong $\mathsf{Ver}_5$, khối cuối cùng là $0$. Một hàm tử như trong khẳng định sẽ gửi $X$ tới một không gian có $N$ vectơ cơ sở với $N^2 = 1 + N$. Không có số tự nhiên nào có tính chất này.
:::

Số chiều của $X$ là $3$, và $3^2 = 9 = 1 + 3$ trong đặc số 5. Vật $X^{\otimes n}$ là ảnh của $J_3^{\otimes n}$, nên độ dài của nó nhiều nhất là $3^n$. Vậy $\mathsf{Ver}_5$ là một phạm trù hợp nhất đối xứng, các vật của nó có tăng trưởng vừa phải, và nó không phải là phạm trù các biểu diễn của một siêu nhóm. Các từ “đặc số 0” trong @thm:dlgn-deligne và @cor:dlgn-fusion là cần thiết.

::: check chk:dlgn-negligible
1. Trong chứng minh của @thm:dlgn-semisimplification, ta dùng ở đâu việc các tự đồng cấu lũy linh có vết $0$?
2. Trong $\operatorname{Rep}_K(\mathbb{Z}/p)$, tìm một cấu xạ không đáng kể $J_1 \to J_2$ khác $0$. Hàm tử đến $\mathsf{Ver}_p$ có khớp không?
3. Đọc $J_4 \otimes J_4$ với $p = 5$ trong @fig:dlgn-jordan. Vật nào của $\mathsf{Ver}_5$ hành xử như đường thẳng lẻ?
:::
