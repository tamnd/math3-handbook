---
title: "Từ điển"
source: content/G7-algebraic-varieties/01-affine-varieties/03-avar-dictionary.md
source_hash: "23dc220d"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng ta biết ba loại tập đóng bất khả quy: mặt phẳng, các đường cong bất khả quy và các điểm. Vành đa thức $k[x, y]$ có ba loại iđêan nguyên tố: $(0)$, các iđêan $(f)$ với $f$ bất khả quy, và các iđêan tối đại $(x - a, y - b)$ (A7, @ex:nlst-plane-primes). @fig:avar-dictionary đặt hai danh sách cạnh nhau. Mục này chứng minh rằng hai danh sách luôn khớp nhau, với mọi đa tạp afin.

::: figure fig:avar-dictionary {fig=g7-avar-dictionary width=0.95}
Mặt phẳng, đường cong $y^2 = x^3 + x^2$ và điểm $(3, 6)$ trên nó, vẽ bằng các điểm thực, bên cạnh các iđêan của chúng trong $k[x, y]$. Từ trên xuống dưới, các tập nhỏ dần và các iđêan lớn dần.
:::

## Hai sự kiện từ đại số

Iđêan của một tập điểm có thể lớn hơn iđêan mà ta đã bắt đầu: $V(x^2) = V(x)$ trong $\mathbb{A}^1$. Khái niệm [[radical-of-ideal|căn của iđêan]] mô tả sự khác nhau này. Vì $k$ đóng đại số, [[hilbert-nullstellensatz|định lý không điểm mạnh]] (A7, @thm:nlst-strong) nói rằng với mọi iđêan $J$ của $k[x_1, \dots, x_n]$,
$$ I(V(J)) = \operatorname{rad}(J) = \{ f : f^N \in J \text{ với một } N \geq 1 \} . $$ {#eq:avar-nullstellensatz}
Vậy nếu $f$ triệt tiêu tại mọi không điểm chung của $J$ thì một lũy thừa của $f$ nằm trong $J$. Nói riêng, $V(J) = \emptyset$ buộc $1 \in J$.

[[coordinate-ring|Vành tọa độ]] của một đa tạp $X \subseteq \mathbb{A}^n$ là
$$ k[X] = k[x_1, \dots, x_n]/I(X) $$ {#eq:avar-coordinate-ring}
(A7, @def:nlst-coordinate-ring). Hai đa thức có cùng lớp khi và chỉ khi chúng có cùng các giá trị trên $X$. Vậy $k[X]$ là vành các hàm $X \to k$ được cho bởi các đa thức, và một phần tử của nó có một giá trị $f(p)$ tại mỗi $p \in X$. Ta gọi các phần tử của nó là các hàm đa thức trên $X$. Các lớp của $x_1, \dots, x_n$ là các hàm tọa độ, và ta lại viết chúng là $x_1, \dots, x_n$. Nếu $f^N$ bằng $0$ trên $X$ thì $f$ bằng $0$ trên $X$, nên $k[X]$ là vành rút gọn.

Với đường bậc ba có điểm nút $C$ của @sec:avar-opening, $k[C] = k[x, y]/(y^2 - x^3 - x^2) \cong k[t^2 - 1, t^3 - t]$ theo @prop:avar-node-ring.

## Định lý

Ta có thể nói về các tập không điểm và các iđêan bên trong $X$, với $k[X]$ thay cho vành đa thức. Với một iđêan $J$ của $k[X]$ và một tập con $Y$ của $X$, đặt
$$ V(J) = \{ p \in X : f(p) = 0 \text{ với mọi } f \in J \} , \qquad I_X(Y) = \{ f \in k[X] : f(q) = 0 \text{ với mọi } q \in Y \} . $$ {#eq:avar-relative}
Với một điểm $p \in X$ cho $\mathfrak{m}_p = I_X(\{p\})$, là hạt nhân của phép lấy giá trị $k[X] \to k$, $f \mapsto f(p)$. Vì $k[X]/\mathfrak{m}_p \cong k$ là một trường, $\mathfrak{m}_p$ là một iđêan tối đại.

::: theorem thm:avar-dictionary (Từ điển của một đa tạp afin) {lean="none: thư viện này chỉ có căn và các iđêan cực đại cho toàn bộ không gian affine, chưa có từ điển cho một đa tạp affine bất kỳ"}
Cho $X \subseteq \mathbb{A}^n$ là một đa tạp afin.

1. Với mọi iđêan $J$ của $k[X]$, $I_X(V(J)) = \operatorname{rad}(J)$. Các ánh xạ $J \mapsto V(J)$ và $Y \mapsto I_X(Y)$ là hai song ánh ngược nhau giữa các iđêan căn của $k[X]$ và các đa tạp con đóng của $X$. Cả hai đảo ngược quan hệ bao hàm.
2. Một đa tạp con đóng $Y$ là bất khả quy khi và chỉ khi $I_X(Y)$ là một iđêan nguyên tố.
3. Ánh xạ $p \mapsto \mathfrak{m}_p$ là một song ánh từ các điểm của $X$ đến các iđêan tối đại của $k[X]$.
4. Với một đa tạp con đóng $Y$ của $X$, phép hạn chế các hàm cho $k[X]/I_X(Y) \cong k[Y]$.
:::

::: proof
Cho $P = k[x_1, \dots, x_n]$, và cho $\pi : P \to k[X]$ là ánh xạ thương. Với $X = \mathbb{A}^n$ các phần 1 đến 3 là A7, @thm:nlst-strong và @prop:nlst-varieties. Ta chuyển chúng sang $X$.

1. Cho $J$ là một iđêan của $k[X]$. Iđêan $\pi^{-1}(J)$ chứa $I(X)$, và nó có cùng các không điểm như $J$. Vậy $V(J)$ là đóng. Theo @eq:avar-nullstellensatz một đa thức $F$ triệt tiêu trên $V(J)$ khi và chỉ khi $F^N \in \pi^{-1}(J)$ với $N \geq 1$ nào đó, tức là khi $\pi(F)^N \in J$. Điều này chứng minh $I_X(V(J)) = \operatorname{rad}(J)$. Khi $J$ là iđêan căn, vế này là $J$. Mọi $I_X(Y)$ là iđêan căn, vì $f^N = 0$ trên $Y$ cho $f = 0$ trên $Y$. Bây giờ cho $Y$ là một tập con đóng của $X$. Khi đó $I_X(Y) = \pi(I(Y))$ có cùng các không điểm trong $X$ như $I(Y)$, nên $V(I_X(Y)) = V(I(Y)) = Y$. Vậy hai ánh xạ là ngược nhau. Một iđêan lớn hơn có ít không điểm hơn, và ít hàm hơn triệt tiêu trên một tập lớn hơn.

2. Vì $\pi^{-1}(I_X(Y)) = I(Y)$, ánh xạ $\pi$ cảm sinh một đẳng cấu $P/I(Y) \cong k[X]/I_X(Y)$. Vậy $I_X(Y)$ là nguyên tố khi và chỉ khi $I(Y)$ là nguyên tố. Theo A7, @prop:nlst-varieties, điều này đúng khi và chỉ khi $Y$ là bất khả quy.

3. Phép lấy nghịch ảnh qua $\pi$ cho một song ánh từ các iđêan tối đại của $k[X]$ đến các iđêan tối đại của $P$ chứa $I(X)$. Các iđêan tối đại của $P$ là các iđêan $I(\{p\})$ với $p \in \mathbb{A}^n$, mỗi điểm một iđêan. Một iđêan như vậy chứa $I(X)$ khi và chỉ khi $p \in V(I(X)) = X$, và khi đó nó là $\pi^{-1}(\mathfrak{m}_p)$.

4. Trong phần 2 vành $P/I(Y)$ là $k[Y]$, và ánh xạ ngược của đẳng cấu là phép hạn chế các hàm.
:::

Định lý có một dạng ngắn gọn:

| Hình học của $X$ | Đại số của $k[X]$ |
| --- | --- |
| một điểm $p$ | một iđêan tối đại $\mathfrak{m}_p$ |
| một đa tạp con đóng $Y$ | một iđêan căn $I_X(Y)$ |
| một đa tạp con đóng bất khả quy | một iđêan nguyên tố |
| $Y \cap Z$ | $\operatorname{rad}(I_X(Y) + I_X(Z))$ |
| $Y \cup Z$ | $I_X(Y) \cap I_X(Z)$ |
| $X$ là bất khả quy | $k[X]$ là một miền nguyên |

Hàng cho $Y \cap Z$ đúng vì $V(I_X(Y) + I_X(Z)) = Y \cap Z$. Ở đó cần lấy căn, như ví dụ sau cho thấy.

::: example ex:avar-tangent-lost (Điều mà từ điển quên mất)
Cho $Y = V(y - x^2)$ là một parabol và $Z = V(y)$ là tiếp tuyến của nó tại gốc tọa độ. Khi đó $Y \cap Z = \{(0, 0)\}$. Iđêan $I(Y) + I(Z) = (y - x^2, y) = (x^2, y)$ không phải là iđêan căn, và căn của nó là $(x, y)$. Đường thẳng $V(y - x)$ cắt parabol tại $(0, 0)$ và $(1, 1)$. Ở đó $(y - x^2, y - x) = (x^2 - x, y - x)$ là một iđêan căn (@exr:avar-two-points).

Trong cả hai trường hợp $k[x, y]/(I(Y) + I(Z))$ có số chiều $2$ trên $k$. Vậy iđêan vẫn đếm được hai điểm chung, còn tập điểm thì không. Chương 7 làm cho phép đếm này chính xác.
:::

## Các đường cong trong mặt phẳng

Với $X = \mathbb{A}^2$ định lý biến danh sách các iđêan nguyên tố của $k[x, y]$ thành một danh sách các tập. Mọi tập con đóng bất khả quy của $\mathbb{A}^2$ là mặt phẳng, một đường cong $V(f)$ với $f$ bất khả quy, hoặc một điểm.

Cho $Z \neq V(f)$ là một tập con đóng của một đường cong bất khả quy $V(f)$. Có một $g \in I(Z)$ không chia hết cho $f$, nên $Z \subseteq V(f, g)$ là hữu hạn theo @prop:avar-plane-closed. Vậy một đường cong phẳng bất khả quy có tôpô đối hữu hạn, giống như đường thẳng afin.

## Phổ

A7 gắn với mỗi vành $A$ không gian $\operatorname{Spec} A$ các iđêan nguyên tố của nó. Các điểm đóng của nó là các iđêan tối đại (A7, @sec:prsp-correspondence). Vậy với $A = k[X]$ các điểm đóng là các điểm của $X$. Các tôpô cũng khớp nhau.

::: proposition prop:avar-closed-points (Một đa tạp là các điểm đóng của một phổ) {lean="none: Mathlib has the closed points of PrimeSpectrum, but not the homeomorphism from an affine variety as a set of points onto them"}
Cho $X$ là một đa tạp afin. Ánh xạ $\mu : X \to \operatorname{Spec} k[X]$, $p \mapsto \mathfrak{m}_p$, là một phép đồng phôi từ $X$ lên không gian con các điểm đóng của $\operatorname{Spec} k[X]$. Ánh xạ $Z \mapsto \mu^{-1}(Z)$ là một song ánh từ các tập con đóng của $\operatorname{Spec} k[X]$ đến các tập con đóng của $X$.
:::

::: proof
Theo @thm:avar-dictionary, $\mu$ là một song ánh từ $X$ đến tập $M$ các iđêan tối đại, tức các điểm đóng. Một tập con đóng của $\operatorname{Spec} k[X]$ là tập $\mathcal{V}(J)$ các iđêan nguyên tố chứa một iđêan $J$. Với $p \in X$,
$$ \mu(p) \in \mathcal{V}(J) \iff J \subseteq \mathfrak{m}_p \iff f(p) = 0 \text{ với mọi } f \in J \iff p \in V(J) . $$ {#eq:avar-closed-match}
Vậy $\mu^{-1}(\mathcal{V}(J)) = V(J)$, và $\mu$ là liên tục. Tập đóng $V(J)$ của $X$ có ảnh $\mathcal{V}(J) \cap M$, là đóng trong $M$. Vậy $\mu : X \to M$ là một phép đồng phôi.

Các iđêan căn $J$ tương ứng với các tập $\mathcal{V}(J)$ theo A7, @thm:prsp-correspondence, và với các tập $V(J)$ theo @thm:avar-dictionary. Vậy $\mathcal{V}(J) \mapsto V(J)$ là một song ánh.
:::

Phổ có nhiều điểm hơn $X$: một điểm $I_X(Y)$ cho mỗi đa tạp con đóng bất khả quy $Y$ có nhiều hơn một điểm. Phổ của $k[C]$ là đường cong $C$ và một điểm tổng quát. Trong cuốn sách này các điểm của một đa tạp là các điểm đóng của nó.

::: check chk:avar-dictionary
1. Cho $X = V(y - x^2) \subseteq \mathbb{A}^2$ và $p = (1, 1)$. Chứng tỏ rằng $\mathfrak{m}_p \subseteq k[X]$ được sinh bởi một phần tử.
2. Iđêan $(x^2 + y^2)$ của $\mathbb{C}[x, y]$ có nguyên tố không? Trả lời bằng đại số và bằng đa tạp.
3. Những tập con đóng nào của đường thẳng $\mathbb{A}^1$ ứng với các iđêan $(x^3 - x^2)$, $(0)$ và $(1)$ của $k[x]$? Những iđêan nào là iđêan căn?
:::
