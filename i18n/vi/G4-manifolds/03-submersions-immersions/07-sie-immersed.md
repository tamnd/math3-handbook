---
title: Đa tạp con dìm
source: content/G4-manifolds/03-submersions-immersions/07-sie-immersed.md
source_hash: "32eb231a"
translator: agent
reviewed_by: ""
---

Hình số tám và đường thẳng trù mật không phải là đa tạp con nhúng, nhưng chúng là ảnh của các phép dìm đơn ánh, và ta có thể cho chúng cấu trúc của miền xác định. Mục này đặt tên cho các tập con như vậy và chỉ ra điều gì hỏng khi tôpô không phải là tôpô con.

## Định nghĩa và ví dụ

::: definition def:sie-immersed-submanifold (Đa tạp con dìm)
Một **đa tạp con dìm** của $M$ là một tập con $S \subseteq M$ cùng với một tôpô và một cấu trúc trơn, không nhất thiết là tôpô con, sao cho phép bao hàm $\iota \colon S \to M$ là một phép dìm trơn.
:::

::: lean def:sie-immersed-submanifold
:::

Mỗi đa tạp con nhúng là một đa tạp con dìm. Nếu $F \colon P \to M$ là một phép dìm đơn ánh thì ảnh $F(P)$ của nó là một đa tạp con dìm: cho $F(P)$ tôpô và cấu trúc trơn làm cho song ánh $F \colon P \to F(P)$ là một vi phôi. Khi đó phép bao hàm của $F(P)$ là $F \circ F^{-1}$, một phép dìm. Ngược lại, mỗi đa tạp con dìm là ảnh của phép dìm đơn ánh $\iota$. Vậy các đa tạp con dìm chính là ảnh của các phép dìm đơn ánh, với cấu trúc được chuyển sang.

Cấu trúc không được xác định bởi tập con. Cho $E$ là hình số tám, ảnh của $\beta(t) = (\sin 2t, \sin t)$ trên $(-\pi, \pi)$. Ánh xạ $\tilde\beta(t) = \beta(t + \pi) = (\sin 2t, -\sin t)$ trên $(-\pi, \pi)$ cũng là một phép dìm đơn ánh có ảnh $E$. Nó đi qua gốc tọa độ tại $t = 0$, như $\beta$, nhưng theo nhánh kia:
$$ \beta'(0) = (2, 1) , \qquad \tilde\beta'(0) = (2, -1) . $$
Vậy $E$ có hai cấu trúc $E_\beta$ và $E_{\tilde\beta}$ của đa tạp con dìm, với hai đường tiếp tuyến $T_{(0,0)}E$ khác nhau. Trong $E_\beta$, một cung nhỏ quanh gốc tọa độ là cung có hệ số góc $1/2$. Trong $E_{\tilde\beta}$, đó là cung có hệ số góc $-1/2$. Không cấu trúc nào có tôpô con, vì theo @prop:sie-figure-eight không ánh xạ nào trong hai ánh xạ là một đồng phôi lên $E$ với tôpô đó.

Đường thẳng trù mật $\gamma(\mathbb{R}) \subseteq T^2$ của @prop:sie-dense-line là một đa tạp con dìm có số chiều $1$. Tôpô của nó là tôpô của $\mathbb{R}$, và nó khác xa tôpô con: mỗi đĩa mở nhỏ của $T^2$ cắt $\gamma(\mathbb{R})$ theo vô hạn khoảng rời nhau của đường thẳng.

## Ánh xạ vào đa tạp con

Cho $S \subseteq M$ là một đa tạp con và $G \colon P \to M$ là một ánh xạ trơn có giá trị trong $S$. Khi xem là ánh xạ vào $S$, $G$ có trơn không? Với đa tạp con nhúng, câu trả lời luôn là có. Với đa tạp con dìm, tính liên tục là trở ngại duy nhất.

::: theorem thm:sie-immersed-smooth (Ánh xạ vào đa tạp con) {lean="none: chứng minh cần định lý bản đồ lát cắt, mà thư viện này chưa phát biểu"}
Cho $S \subseteq M$ là một đa tạp con dìm và $G \colon P \to M$ là một ánh xạ trơn với $G(P) \subseteq S$.

1. Nếu $G$ liên tục khi xem là ánh xạ vào $S$ thì nó trơn khi xem là ánh xạ vào $S$.
2. Nếu $S$ là đa tạp con nhúng thì $G$ liên tục khi xem là ánh xạ vào $S$, nên nó trơn khi xem là ánh xạ vào $S$.
:::

::: proof
*Phần 1.* Cho $p \in P$ và $q = G(p)$. Theo @cor:sie-local-forms áp dụng cho phép dìm $\iota$, có một bản đồ $(U_0, \varphi_0)$ của $S$ tại $q$ và một bản đồ $(V, \psi)$ của $M$ tại $q$, với $U_0 \subseteq V$, trong đó $\psi \circ \iota \circ \varphi_0^{-1}(\mathbf{x}) = (\mathbf{x}, \mathbf{0})$. Cho $\pi$ là phép chiếu lên $k = \dim S$ tọa độ đầu tiên. Vì $G$ liên tục khi xem là ánh xạ vào $S$, tập $W = G^{-1}(U_0)$ là một lân cận mở của $p$. Với $p' \in W$, điểm $G(p')$ nằm trong $U_0$, và $\psi(G(p')) = \big( \varphi_0(G(p')), \mathbf{0} \big)$. Vậy trên $W$,
$$ \varphi_0 \circ G = \pi \circ \psi \circ G , $$
và vế phải trơn, vì $G$ trơn khi xem là ánh xạ vào $M$. Vậy $G$ trơn khi xem là ánh xạ vào $S$ gần $p$.

*Phần 2.* Nếu $S$ có tôpô con thì một ánh xạ vào $S$ liên tục khi và chỉ khi nó liên tục khi xem là ánh xạ vào $M$, và $G$ có tính chất này.
:::

Tính liên tục trong phần 1 có thể không thỏa mãn. Lấy $S = E_\beta$ và ánh xạ trơn $\tilde\beta \colon (-\pi, \pi) \to \mathbb{R}^2$, có giá trị trong $E$. Khi xem là ánh xạ vào $E_\beta$, nó là $\beta \circ \tau$, trong đó $\tau = \beta^{-1} \circ \tilde\beta$ là
$$ \tau(t) = t + \pi \text{ với } -\pi < t < 0 , \qquad \tau(0) = 0 , \qquad \tau(t) = t - \pi \text{ với } 0 < t < \pi . $$
Hàm này nhảy tại $t = 0$, nên $\tilde\beta$ không liên tục khi xem là ánh xạ vào $E_\beta$, và không trơn khi xem là ánh xạ vào $E_\beta$, mặc dù nó trơn khi xem là ánh xạ vào $\mathbb{R}^2$.

Phần 2 hoàn thiện bức tranh của @sec:sie-submanifolds. Một đa tạp con nhúng $S \subseteq M$ có một cấu trúc duy nhất, và các ánh xạ trơn vào $S$ chính là các ánh xạ trơn vào $M$ có giá trị trong $S$. Chẳng hạn, ánh xạ $\mathbb{R} \to SO(3)$ biến $t$ thành phép quay một góc $t$ quanh trục $z$ là trơn khi xem là ánh xạ vào $SO(3)$, vì chín phần tử của nó là các hàm trơn theo $t$. Thu hẹp của một ánh xạ trơn $F \colon M \to M'$ lên một đa tạp con nhúng $S$, với giá trị trong một đa tạp con nhúng $S'$, là trơn khi xem là ánh xạ $S \to S'$, vì $F \circ \iota$ trơn.

::: check chk:sie-immersed
1. Tại những điểm nào của $E$ thì hai cấu trúc $E_\beta$ và $E_{\tilde\beta}$ có các đường tiếp tuyến khác nhau?
2. Mỗi tập con mở của một đa tạp con dìm có phải là một đa tạp con dìm không?
3. Cho $S = E_\beta$. Ánh xạ $t \mapsto \beta(t/2)$ từ $(-\pi, \pi)$ có trơn khi xem là ánh xạ vào $S$ không?
:::
