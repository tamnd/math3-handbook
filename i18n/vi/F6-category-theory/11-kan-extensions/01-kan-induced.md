---
title: G-tập cảm sinh
source: content/F6-category-theory/11-kan-extensions/01-kan-induced.md
source_hash: "cbf737bf"
translator: agent
reviewed_by: ""
---

Mục này dựng liên hợp trái và liên hợp phải của phép thu hẹp các $G$-tập về một nhóm con. Chúng là những ví dụ đầu tiên của mở rộng Kan.

## Thu hẹp về một nhóm con

Cho $G$ là một nhóm. Một $G$-tập là một tập hợp với một tác động trái của $G$ (@def:act-action). Theo @prop:fnt-actions, một $G$-tập là một hàm tử $\mathsf{B}G \to \mathsf{Set}$, và một ánh xạ đẳng biến là một phép biến đổi tự nhiên, nên các $G$-tập lập thành phạm trù hàm tử $[\mathsf{B}G, \mathsf{Set}]$. Ta viết $\operatorname{Hom}_G(Y, Y')$ cho tập các ánh xạ đẳng biến.

Cho $H$ là một nhóm con của $G$. Phép bao hàm $H$ vào $G$ là một hàm tử $i \colon \mathsf{B}H \to \mathsf{B}G$. Phép hợp thành với $i$ là một hàm tử
$$ i^\ast \colon [\mathsf{B}G, \mathsf{Set}] \to [\mathsf{B}H, \mathsf{Set}] , \qquad i^\ast Y = Y \circ i . $$
Nó gửi một $G$-tập $Y$ tới chính tập đó, trên đó chỉ các phần tử của $H$ tác động, và nó giữ các ánh xạ đẳng biến như cũ. Ta gọi $i^\ast Y$ là thu hẹp của $Y$ về $H$, và ta tìm hai liên hợp của phép thu hẹp này.

## G-tập cảm sinh và G-tập đối cảm sinh

Một liên hợp trái cần tạo ra một $G$-tập từ một $H$-tập $X$ theo cách tự do nhất. Ta lấy một bản sao của $X$ cho mỗi phần tử của $G$, rồi dán các bản sao theo tác động của $H$.

Cho $X$ là một $H$-tập. Trên $G \times X$, gọi $\sim$ là quan hệ tương đương sinh bởi
$$ (g h, x) \sim (g, h \cdot x) \qquad \text{với } g \in G, \ h \in H, \ x \in X . $$ {#eq:kan-induced}
$G$-tập cảm sinh $G \times_H X$ là tập các lớp $[g, x]$, với tác động $g' \cdot [g, x] = [g' g, x]$. Tác động này xác định tốt, vì phép nhân bên trái với $g'$ gửi hai vế của @eq:kan-induced tới $(g' g h, x)$ và $(g' g, h \cdot x)$, và hai phần tử này lại có quan hệ với nhau.

$G$-tập đối cảm sinh là tập các ánh xạ
$$ \operatorname{Hom}_H(G, X) = \{ \varphi \colon G \to X : \varphi(h g) = h \cdot \varphi(g) \text{ với mọi } h \in H, \ g \in G \} , $$
với tác động $(g' \cdot \varphi)(g) = \varphi(g g')$. Ánh xạ $g' \cdot \varphi$ lại thuộc tập này, vì $(g' \cdot \varphi)(h g) = \varphi(h g g') = h \cdot (g' \cdot \varphi)(g)$. Quy tắc này là một tác động trái, vì $(g_1 \cdot (g_2 \cdot \varphi))(g) = \varphi(g g_1 g_2) = ((g_1 g_2) \cdot \varphi)(g)$.

::: theorem thm:kan-induced (G-tập cảm sinh và G-tập đối cảm sinh) {lean="none: Mathlib có biểu diễn tuyến tính cảm sinh và đối cảm sinh nhưng không có G-tập cảm sinh và đối cảm sinh, và việc xây dựng tập thương cùng tác động của nó, tập đối cảm sinh và hai song ánh tự nhiên thì dài"}
Cho $H$ là một nhóm con của một nhóm $G$. Với mỗi $H$-tập $X$ và mỗi $G$-tập $Y$, có các song ánh
$$ \operatorname{Hom}_G(G \times_H X, Y) \cong \operatorname{Hom}_H(X, i^\ast Y) , \qquad \operatorname{Hom}_H(i^\ast Y, X) \cong \operatorname{Hom}_G(Y, \operatorname{Hom}_H(G, X)) , $$ {#eq:kan-frobenius}
tự nhiên theo $X$ và $Y$. Vậy $G \times_H -$ là liên hợp trái của $i^\ast$, và $\operatorname{Hom}_H(G, -)$ là liên hợp phải của $i^\ast$.
:::

::: proof
Song ánh thứ nhất gửi một ánh xạ đẳng biến $f \colon G \times_H X \to Y$ tới $u(x) = f([e, x])$. Ánh xạ $u$ là $H$-đẳng biến, vì $f([e, h \cdot x]) = f([h, x]) = h \cdot f([e, x])$. Ánh xạ ngược gửi $u$ tới ánh xạ $f([g, x]) = g \cdot u(x)$. Ánh xạ này xác định tốt, vì $g h \cdot u(x) = g \cdot u(h \cdot x)$, và nó là $G$-đẳng biến.

Song ánh thứ hai gửi một ánh xạ $H$-đẳng biến $u \colon Y \to X$ tới ánh xạ $f$ với $f(y)(g) = u(g \cdot y)$. Ở đây $f(y)(h g) = h \cdot f(y)(g)$, nên $f(y)$ nằm trong $\operatorname{Hom}_H(G, X)$. Ngoài ra $f(g' \cdot y)(g) = u(g g' \cdot y) = (g' \cdot f(y))(g)$, nên $f$ đẳng biến. Ánh xạ ngược gửi $f$ tới ánh xạ $y \mapsto f(y)(e)$. Cả hai song ánh tác động lên các ánh xạ bằng phép hợp thành, nên chúng tự nhiên theo $X$ và theo $Y$.
:::

Các phép liên hợp của @thm:kan-induced là một dạng của luật thuận nghịch Frobenius. Với các biểu diễn tuyến tính, phép cảm sinh từ $H$ lên $G$ là liên hợp trái của phép thu hẹp, và điều này cho luật thuận nghịch cho các đặc trưng.

## Đếm

::: proposition prop:kan-counts (Kích thước của G-tập cảm sinh và G-tập đối cảm sinh) {lean="none: các tập được đếm là các G-tập cảm sinh và đối cảm sinh của định lý ngay trước, mà chưa có dạng Lean"}
Cho $G$ là một nhóm hữu hạn, cho $H$ là một nhóm con có chỉ số $[G : H]$ (@def:cos-index), và cho $X$ là một $H$-tập hữu hạn. Khi đó
$$ |G \times_H X| = [G : H] \, |X| , \qquad |\operatorname{Hom}_H(G, X)| = |X|^{[G : H]} . $$ {#eq:kan-counts}
:::

::: proof
Ta chứng minh phép đếm thứ hai, còn @exr:kan-induced-orbits cho phép đếm thứ nhất. Đặt $n = [G : H]$, và chọn một phần tử $g_j$ trong mỗi lớp kề phải $H g_j$. Một ánh xạ $\varphi$ trong $\operatorname{Hom}_H(G, X)$ được xác định bởi $n$ giá trị $\varphi(g_j)$ của nó, vì $\varphi(h g_j) = h \cdot \varphi(g_j)$. Ngược lại, mỗi cách chọn $n$ giá trị $x_j$ cho một ánh xạ như vậy qua $\varphi(h g_j) = h \cdot x_j$, vì mỗi phần tử của $G$ bằng $h g_j$ với đúng một cặp $(h, j)$.
:::

@fig:kan-induced cho thấy một ví dụ trong $S_3$, trong đó $X$ là $H$ tác động lên chính nó, qua $s^k \mapsto s^k \cdot 0$. Vậy $G \times_H X$ là $G$ tác động lên chính nó, qua $[g, h] \mapsto g h$.

Ba ví dụ nữa cho thấy phạm vi của cách dựng này.

1. *Một điểm.* Với $H$-tập $X = \{\ast\}$, lớp $[g, \ast]$ là lớp kề $g H$, nên $G \times_H \{\ast\}$ là $G$-tập $G / H$ các lớp kề trái.
2. *Nhóm con tầm thường.* Với $H = \{e\}$, quan hệ @eq:kan-induced là quan hệ bằng nhau, nên $G \times_{\{e\}} X = G \times X$, với $G$ tác động lên thừa số thứ nhất. Đây là $G$-tập tự do trên tập $X$.
3. *Cả nhóm.* Với $H = G$, ánh xạ $[g, x] \mapsto g \cdot x$ là một đẳng cấu $G \times_G X \cong X$, và cả hai liên hợp của $i^\ast = 1$ đều là hàm tử đồng nhất.

@sec:kan-definition định nghĩa các liên hợp của phép hợp thành với một hàm tử bất kỳ, và @sec:kan-pointwise tìm lại @eq:kan-induced dưới dạng một đối giới hạn.

::: check chk:kan-induced
1. Cho $G = \mathbb{Z}/4$ và $H = \{0, 2\}$, và cho $2$ tác động lên $X = \{0, 1\}$ như phép đổi chỗ. $G \times_H X$ có bao nhiêu phần tử và bao nhiêu quỹ đạo?
2. Cho $X$ và $X'$ là các $H$-tập. Chứng minh rằng $G \times_H (X \sqcup X')$ đẳng cấu với $(G \times_H X) \sqcup (G \times_H X')$ như $G$-tập.
3. Với $H = \{e\}$, chứng minh rằng $\operatorname{Hom}_H(G, X)$ là tập mọi ánh xạ $G \to X$, và tìm kích thước của nó khi $|G| = 3$ và $|X| = 2$.
:::
