---
title: "Topos hiện thực hóa là một topos"
source: content/F10-topos-theory/11-effective-topos/07-eftp-topos.md
source_hash: "e48cbd91"
translator: agent
reviewed_by: ""
---

Mục này dựng các vật tập lũy thừa trong $\mathsf{RT}(\mathbb{A})$, tính logic của nó trong tripos, và đặt các assembly vào bên trong nó. Như trước, $\mathbb{A}$ là một đại số tổ hợp tử bộ phận không tầm thường, và ta chứng minh các dãy suy diễn nhờ @lem:eftp-deduction.

Cố định một vật $(X, \delta)$. Một vị từ trên $X$ là một phần tử của tập $\mathcal{P}(\mathbb{A})^X$, nên biểu thức $\phi(x)$ là một vị từ trên $\mathcal{P}(\mathbb{A})^X \times X$: đó là vị từ generic đổi chỉ số theo phép lấy giá trị. Dùng vị từ này, với $\phi$ là một biến thuộc loại $\mathcal{P}(\mathbb{A})^X$, ta viết
$$ \operatorname{St}(\phi) = \forall x \, (\phi(x) \Rightarrow E(x)) \wedge \forall x \, \forall x' \, (\phi(x) \wedge \delta(x, x') \Rightarrow \phi(x')) . $$
Cho $PX$ là tập $\mathcal{P}(\mathbb{A})^X$ với
$$ \delta_P(\phi, \phi') = \operatorname{St}(\phi) \wedge \operatorname{St}(\phi') \wedge \forall x \, (\phi(x) \Leftrightarrow \phi'(x)) , $$
trong đó $\phi \Leftrightarrow \psi$ là $(\phi \Rightarrow \psi) \wedge (\psi \Rightarrow \phi)$. Tính đối xứng và tính bắc cầu suy ra từ các quy tắc, nên $PX$ là một vật. Vị từ $\theta(\phi, x) = \operatorname{St}(\phi) \wedge E(x) \wedge \phi(x)$ trên $PX \times X$ là ngặt và ngoại diên. Cho $\in_X$ là vật con $m_\theta$ của $PX \times X$.

::: theorem thm:eftp-effective-topos (Topos hiện thực hóa là một topos) {lean="none: chương này không có liên kết với Lean"}
Với mỗi đại số tổ hợp tử bộ phận không tầm thường $\mathbb{A}$, phạm trù $\mathsf{RT}(\mathbb{A})$ là một topos, với các vật tập lũy thừa $PX$ và quan hệ thuộc $\in_X$ như trên. Đặc biệt, $\mathsf{Eff}$ là một topos.
:::

::: proof
Các giới hạn hữu hạn tồn tại theo @prop:eftp-finite-limits. Cho $R \rightarrowtail Y \times X$ là một đơn cấu. Theo @lem:eftp-subobjects, nó là $m_\psi$ với một vị từ ngặt và ngoại diên $\psi(y, x)$ trên $Y \times X$. Định nghĩa $N(y, \phi) = E(y) \wedge \operatorname{St}(\phi) \wedge \forall x \, (\phi(x) \Leftrightarrow \psi(y, x))$.

*$N$ là một quan hệ hàm $Y \to PX$.* Tính ngặt là rõ ràng. Tính ngoại diên dùng tính ngoại diên của $\psi$ theo $y$: từ $\varepsilon(y, y')$ và $\psi(y, x)$ ta được $\psi(y', x)$, vì $\psi(y, x)$ cho $E(x)$. Tính đơn trị: hai vị từ tương đương với $\psi(y, {-})$ thì tương đương với nhau. Tính toàn phần: hàm $y \mapsto \psi(y, {-})$ là một hạng thức loại $\mathcal{P}(\mathbb{A})^X$. Tính ngặt và tính ngoại diên của $\psi$ cho $E(y) \vdash \operatorname{St}(\psi(y, {-}))$, nên hạng thức này là một nhân chứng.

*$N$ là tên của $R$.* Theo phần 5 của @lem:eftp-subobjects, kéo lùi của $\in_X$ theo $N \times 1_X$ là $m_{\psi'}$ với $\psi'(y, x) \dashv\vdash \exists \phi \, (N(y, \phi) \wedge \theta(\phi, x))$. Từ vế phải, $\phi(x)$ và $\phi(x) \Leftrightarrow \psi(y, x)$ cho $\psi(y, x)$. Ngược lại, $\psi(y, x)$ cho $E(y)$, $E(x)$ và nhân chứng $\psi(y, {-})$. Vậy $\psi' \dashv\vdash \psi$, và theo phần 3, kéo lùi đó là $R$.

*Tên là duy nhất.* Giả sử $G : Y \to PX$ cũng kéo lùi $\in_X$ về $R$, tức là $\exists \phi \, (G(y, \phi) \wedge \theta(\phi, x)) \dashv\vdash \psi(y, x)$. Từ $G(y, \phi)$ ta được $E(y)$ và $\operatorname{St}(\phi)$. Nếu có $\phi(x)$, thì có $E(x)$ và $\theta(\phi, x)$, nên có $\psi(y, x)$. Nếu có $\psi(y, x)$, thì có một $\phi'$ sao cho $G(y, \phi') \wedge \phi'(x)$. Tính đơn trị của $G$ cho $\delta_P(\phi, \phi')$, nên có $\phi(x)$. Như vậy $G \vdash N$, và $G \dashv\vdash N$ theo @lem:eftp-category.

Đây là @def:etop-topos.
:::

Bộ phân loại vật con là $P1$. Trên $1$, vị từ $\operatorname{St}(\phi)$ luôn được hiện thực hóa, nên $\Omega \cong (\mathcal{P}(\mathbb{A}), \Leftrightarrow)$ với $\delta_\Omega(p, q) = (p \Rightarrow q) \wedge (q \Rightarrow p)$. Ánh xạ “đúng” chọn $\mathbb{A}$.

## Logic của topos

::: lemma lem:eftp-logic (Logic trong topos hiện thực hóa) {lean="none: chương này không có liên kết với Lean"}
Theo @lem:eftp-subobjects, đồng nhất $\operatorname{Sub}(X)$ với tập các vị từ ngặt và ngoại diên trên $(X, \delta)$ sai khác $\dashv\vdash$. Khi đó phép giao và phép hợp là $\phi \wedge \psi$ và $\phi \vee \psi$, vật con nhỏ nhất và vật con lớn nhất là $\varnothing$ và $E$, phép kéo theo là $E \wedge (\phi \Rightarrow \psi)$, và $\neg \phi = E \wedge (\phi \Rightarrow \varnothing)$. Với phép chiếu $\pi : X \times Y \to X$ và $\eta$ trên $X \times Y$:
$$ \exists_\pi \eta (x) = \exists y \, \eta(x, y) , \qquad \forall_\pi \eta (x) = E(x) \wedge \forall y \, (E(y) \Rightarrow \eta(x, y)) . $$
:::

::: proof
Mỗi vị từ được nêu là ngặt và ngoại diên; với phép kéo theo, tính ngoại diên của $\phi$ và $\psi$ chuyển $\phi(x) \Rightarrow \psi(x)$ dọc theo $\delta(x, x')$. Phép giao, phép hợp và các cận suy ra từ @prop:eftp-tripos và thứ tự $\vdash$. Với $\xi$ ngặt, ta có $\xi \wedge \phi \vdash \psi$ khi và chỉ khi $\xi \vdash E \wedge (\phi \Rightarrow \psi)$, vì $\xi \vdash E$. Theo phần 5 của @lem:eftp-subobjects, $\pi^{-1}$ gửi $\phi$ đến $E(y) \wedge \phi(x)$, sai khác $\dashv\vdash$. Khi đó $\exists y \, \eta(x, y) \vdash \phi(x)$ khi và chỉ khi $\eta(x, y) \vdash E(y) \wedge \phi(x)$, vì $\eta$ là ngặt. Cũng vậy, $E(y) \wedge \phi(x) \vdash \eta(x, y)$ khi và chỉ khi $\phi(x) \vdash E(x) \wedge \forall y \, (E(y) \Rightarrow \eta(x, y))$, vì $\phi$ là ngặt.
:::

Vậy nghĩa của một công thức trong $\mathsf{RT}(\mathbb{A})$ được tính trong tripos, từng mục một, như trong @def:intl-interpretation. Một câu là hằng đúng khi vị từ của nó trên $1$ là $\dashv\vdash \mathbb{A}$, tức là khi nó có một phần tử hiện thực hóa. Nói chung topos này không phải là một topos Boole; @sec:eftp-arithmetic cho một ví dụ. Theo @chk:eftp-tripos, vị từ $\neg \neg \phi$ của tripos bằng $\mathbb{A}$ tại những điểm mà $\phi$ khác rỗng và bằng $\varnothing$ tại những điểm còn lại.

## Các assembly bên trong topos

Với một assembly $X$, đặt $I X = (|X|, \delta_X)$, trong đó $\delta_X(x, x) = E_X(x)$ và $\delta_X(x, x') = \varnothing$ với $x \ne x'$. Với một ánh xạ $f$, cho $I f$ là quan hệ $F_f(x, y) = E_X(x)$ nếu $y = f(x)$ và $F_f(x, y) = \varnothing$ trong trường hợp ngược lại. Nếu $t$ theo dõi $f$, thì $\lambda^* a . \, \mathsf{p} \, a \, (t \, a)$ hiện thực hóa tính ngặt, và các luật khác có các phần tử hiện thực hóa cùng loại. Hơn nữa $F_{g f}$ là $\dashv\vdash$ hợp thành của $F_f$ và $F_g$, và $F_1 = \delta_X$. Vậy $I$ là một hàm tử.

Một vật $(X, \delta)$ là *tách đối với* $\neg\neg$ nếu đường chéo của nó đóng đối với tôpô của @def:lawt-double-negation, như trong @prop:lawt-separated. Đường chéo là bộ cân bằng của các phép chiếu, tức là $\delta$ xem như một vị từ trên $X \times X$, và theo @lem:eftp-logic bao đóng của nó là $E(x) \wedge E(x') \wedge \neg \neg \delta(x, x')$. Vậy $(X, \delta)$ là tách khi và chỉ khi
$$ E(x) \wedge E(x') \wedge \neg \neg \delta(x, x') \vdash \delta(x, x') . \tag{2} $$

::: proposition prop:eftp-assemblies-embed (Các assembly là các vật tách) {lean="none: chương này không có liên kết với Lean"}
$I : \mathsf{Asm}(\mathbb{A}) \to \mathsf{RT}(\mathbb{A})$ là một hàm tử đầy đủ, trung thành và bảo toàn các giới hạn hữu hạn. Một vật của $\mathsf{RT}(\mathbb{A})$ đẳng cấu với một $I X$ nào đó khi và chỉ khi nó tách đối với $\neg\neg$.
:::

::: proof
*Trung thành.* $F_f(x, f(x)) = E_X(x) \ne \varnothing$. Nếu $F_f \vdash F_g$, thì $F_g(x, f(x)) \ne \varnothing$, nên $g(x) = f(x)$.

*Đầy đủ.* Cho $G : I X \to I Y$ là một quan hệ hàm. Theo tính đơn trị, $G(x, y)$ và $G(x, y')$ cùng khác rỗng chỉ khi $y = y'$. Theo tính toàn phần, với mỗi $x$ có một $y$ sao cho $G(x, y) \ne \varnothing$, vì $E_X(x) \ne \varnothing$. Cho $f(x)$ là $y$ duy nhất này; không cần phép chọn nào. Nếu $c$ hiện thực hóa tính toàn phần và $s$ hiện thực hóa tính ngặt, thì $\lambda^* a . \, \mathsf{p}_1 (s \, (c \, a))$ theo dõi $f$, và $G \dashv\vdash F_f$.

*Các giới hạn.* $I 1 = 1$, và $I (X \times Y)$ bằng tích của @prop:eftp-finite-limits, vì cả hai đều có các phần tử hiện thực hóa $\mathsf{p} \, a \, b$ trên đường chéo. Một vị từ ngặt $\phi$ trên $I X$ cho vật con $I S$, trong đó $S$ là assembly gồm các $x$ sao cho $\phi(x) \ne \varnothing$, và $E_S = \phi$. Với bộ cân bằng $S$ của $f, g$, vị từ $\exists y \, (F_f(x, y) \wedge F_g(x, y))$ khác rỗng tại $x$ khi và chỉ khi $x \in S$, và trên $S$ nó $\dashv\vdash E_X$.

*Các vật tách.* Với $I X$, vế trái của (2) rỗng trừ khi $x = x'$, và khi đó phần thứ nhất của một phần tử hiện thực hóa nằm trong $\delta_X(x, x)$. Ngược lại, giả sử $(X, \delta)$ thỏa mãn (2), với phần tử hiện thực hóa $s$. Đặt $X^+ = \{ x : E(x) \ne \varnothing \}$, với $x \sim x'$ khi $\delta(x, x') \ne \varnothing$; đây là một quan hệ tương đương. Cho $A$ là assembly của các lớp $\xi$, với $E_A(\xi) = \bigcup_{x \in \xi} E(x)$. Đặt $G(\xi, x) = E(x)$ với $x \in \xi$, và $G(\xi, x) = \varnothing$ trong trường hợp ngược lại. Khi đó $G : I A \to (X, \delta)$ là một quan hệ hàm. Về tính đơn trị, $x, x' \in \xi$ cho $\delta(x, x') \ne \varnothing$, nên $\neg \neg \delta(x, x') = \mathbb{A}$, và $s$ biến các phần tử hiện thực hóa của $E(x)$ và $E(x')$ thành một phần tử hiện thực hóa của $\delta(x, x')$. Quan hệ ngược $G^{\circ}$ cũng là một quan hệ hàm. Nó là toàn phần, vì $E(x) \ne \varnothing$ cho $x \in [x]$. Nó là đơn trị, vì $x$ chỉ nằm trong một lớp và $E(x) \subseteq E_A([x])$. Vậy $G$ là một đẳng cấu theo @lem:eftp-category.
:::

::: example ex:eftp-not-assembly (Một vật không phải là một assembly)
Vật $(\mathbb{A}, \delta_R)$ của @ex:eftp-quotient-object không thỏa mãn (2). Mỗi $\delta_R(a, b)$ đều khác rỗng, nên $\neg \neg \delta_R = \mathbb{A}$. Một phần tử hiện thực hóa của (2) sẽ tính $\mathsf{p} \, a \, (\mathsf{p} \, b \, w_{ab})$ từ các phần tử hiện thực hóa của $E(a)$ và $E(b)$. Với $b = \mathsf{k}$, nó tính $a \mapsto w_{a \mathsf{k}}$, điều mà @sec:eftp-assemblies đã chỉ ra là không thể. Vậy $\mathsf{RT}(\mathbb{A})$ có nhiều vật hơn $\mathsf{Asm}(\mathbb{A})$.
:::

::: check chk:eftp-topos
Chỉ ra rằng $\delta_\Omega(p, q) \ne \varnothing$ khi và chỉ khi $p$ và $q$ cùng rỗng hoặc cùng khác rỗng. Sau đó hãy so sánh: ánh xạ $\neg \neg : \Omega \to \Omega$ có bằng ánh xạ đồng nhất của $\Omega$ không?
:::
