---
title: "Luật thuận nghịch Frobenius"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/03-indr-reciprocity.md
source_hash: "07cee6e9"
translator: agent
reviewed_by: ""
---

Đặc trưng cảm sinh $\operatorname{Ind}_{C_2}^{S_3}\varepsilon = \operatorname{sgn} + \chi$ của Mục 5.2 là khả quy, còn $\operatorname{Ind}_{C_3}^{S_3}\lambda = \chi$ là bất khả quy. Một đồng nhất thức dự đoán được cả hai điều đó: các tích trong của một đặc trưng cảm sinh với các đặc trưng của $G$ là các tích trong trên $H$.

## Công thức thuận nghịch

::: theorem thm:indr-frobenius-reciprocity (Luật thuận nghịch Frobenius)
Cho $\psi$ là một hàm lớp trên $H$ và $\varphi$ là một hàm lớp trên $G$. Khi đó
$$ \langle \operatorname{Ind}_H^G\psi, \varphi \rangle_G = \langle \psi, \operatorname{Res}^G_H\varphi \rangle_H. $$
:::

::: lean thm:indr-frobenius-reciprocity
:::

Ta gọi đồng nhất thức này là **luật thuận nghịch Frobenius**. Nó nói rằng $\operatorname{Ind}$ và $\operatorname{Res}$ là liên hợp với nhau đối với tích trong của các hàm lớp.

::: proof
Theo định nghĩa của $\operatorname{Ind}$,
$$ \langle \operatorname{Ind}\psi, \varphi \rangle_G = \frac{1}{|G|\,|H|}\sum_{x \in G}\sum_{g \in G}\psi^{\circ}(x^{-1}gx)\overline{\varphi(g)}. $$
Đặt $y = x^{-1}gx$. Vì $\varphi$ là một hàm lớp, $\varphi(g) = \varphi(y)$. Với mỗi $x$ cố định, ánh xạ $g \mapsto y$ là một song ánh của $G$. Vậy tổng bên trong bằng $\sum_{y \in G}\psi^{\circ}(y)\overline{\varphi(y)}$ với mỗi giá trị trong $|G|$ giá trị của $x$, và
$$ \langle \operatorname{Ind}\psi, \varphi \rangle_G = \frac{1}{|H|}\sum_{y \in G}\psi^{\circ}(y)\overline{\varphi(y)} = \frac{1}{|H|}\sum_{h \in H}\psi(h)\overline{\varphi(h)} = \langle \psi, \operatorname{Res}\varphi \rangle_H. $$
Bước ở giữa dùng việc $\psi^{\circ}$ bằng $0$ bên ngoài $H$.
:::

Một chứng minh thứ hai đến từ môđun. Cho $\psi$ là đặc trưng của một biểu diễn $W$ của $H$, và $\chi$ là đặc trưng của một biểu diễn $V$ của $G$. Theo @prop:chor-hom-dim và A6, @prop:hadj-frobenius-reciprocity,
$$ \langle \operatorname{Ind}\psi, \chi \rangle_G = \dim \operatorname{Hom}_G(\operatorname{Ind}W, V) = \dim \operatorname{Hom}_H(W, \operatorname{Res}V) = \langle \psi, \operatorname{Res}\chi \rangle_H. $$
Cả hai vế của định lý đều tuyến tính theo $\psi$ và tuyến tính liên hợp theo $\varphi$. Các đặc trưng sinh ra các hàm lớp của $H$ và của $G$ (@thm:chor-basis), nên trường hợp các đặc trưng cho ta định lý. Chứng minh thứ nhất chỉ dùng công thức, còn chứng minh thứ hai chỉ ra công thức đến từ đâu: một đẳng cấu giữa các không gian ánh xạ.

## Đọc công thức như một bảng

Cho $\chi \in \operatorname{Irr}(G)$ và $\psi \in \operatorname{Irr}(H)$, và đặt $m(\chi, \psi) = \langle \operatorname{Ind}\psi, \chi \rangle_G$. Theo @cor:chor-multiplicity, $m(\chi, \psi)$ là bội của $\chi$ trong $\operatorname{Ind}\psi$. Theo định lý, nó cũng là bội của $\psi$ trong $\operatorname{Res}\chi$. Vậy một bảng số nguyên cho cả hai phép phân tích:
$$ \operatorname{Res}\chi = \sum_{\psi \in \operatorname{Irr}(H)} m(\chi, \psi)\,\psi, \qquad \operatorname{Ind}\psi = \sum_{\chi \in \operatorname{Irr}(G)} m(\chi, \psi)\,\chi. $$

Với $C_3$ trong $S_3$, các thu hẹp là $\operatorname{Res}1 = 1$, $\operatorname{Res}\operatorname{sgn} = 1$ và $\operatorname{Res}\chi = \lambda + \bar\lambda$ (Mục 5.1). @fig:indr-reciprocity vẽ các số $m(\chi, \psi)$ thành các cạnh nối $\operatorname{Irr}(S_3)$ với $\operatorname{Irr}(C_3)$. Đọc từ trên xuống, các cạnh cho các thu hẹp. Đọc từ dưới lên, chúng cho các đặc trưng cảm sinh mà không cần tính thêm gì:
$$ \operatorname{Ind}1 = 1 + \operatorname{sgn}, \qquad \operatorname{Ind}\lambda = \chi, \qquad \operatorname{Ind}\bar\lambda = \chi. $$
Các bậc khớp nhau: $\operatorname{Ind}\psi(1) = 2\psi(1)$ bằng $2$ trong mỗi trường hợp.

::: figure fig:indr-reciprocity {fig=a8-indr-reciprocity width=0.9}
Các đặc trưng bất khả quy của $S_3$ (phía trên) và của $C_3$ (phía dưới). Một cạnh nối $\chi$ với $\psi$ khi $m(\chi, \psi) = \langle \operatorname{Res}\chi, \psi \rangle = \langle \chi, \operatorname{Ind}\psi \rangle$ khác $0$, và ở đây mỗi số như vậy đều bằng $1$. Các cạnh bên dưới một đặc trưng của $S_3$ cho thu hẹp của nó. Các cạnh bên trên một đặc trưng của $C_3$ cho đặc trưng cảm sinh của nó.
:::

::: corollary cor:indr-constituent (Các thành phần của đặc trưng cảm sinh) {lean="none: Mathlib có biểu diễn cảm sinh nhưng chưa có công thức cho đặc trưng của chúng, và chứng minh được để lại cho một lượt sau"}
Cho $\chi \in \operatorname{Irr}(G)$.

1. Có một $\psi \in \operatorname{Irr}(H)$ với $m(\chi, \psi) \ne 0$. Mỗi $\psi$ như vậy là một thành phần của $\operatorname{Res}\chi$, và khi đó $\chi$ là một thành phần của $\operatorname{Ind}\psi$.
2. Nếu $\chi$ là một thành phần của $\operatorname{Ind}\psi$, thì $\chi(1) \le [G : H]\psi(1)$.
3. Với mỗi $\psi \in \operatorname{Irr}(H)$, $\sum_{\chi} m(\chi, \psi)\chi(1) = [G : H]\psi(1)$.
:::

::: proof
Đặc trưng $\operatorname{Res}\chi$ có bậc $\chi(1) \ge 1$, nên nó có một thành phần bất khả quy $\psi$, và $m(\chi, \psi) \ne 0$. Theo định lý, khi đó $\chi$ là một thành phần của $\operatorname{Ind}\psi$. Đây là phần 1. Với phần 2, $\chi(1) \le \operatorname{Ind}\psi(1) = [G : H]\psi(1)$. Phần 3 là bậc của $\operatorname{Ind}\psi = \sum_\chi m(\chi, \psi)\chi$.
:::

Vậy mỗi đặc trưng bất khả quy của $G$ xuất hiện trong một đặc trưng cảm sinh từ một đặc trưng bất khả quy của $H$. Mục 5.5 dùng điều này để dựng các bảng.

## Cảm sinh một tích

::: proposition prop:indr-push-pull (Cảm sinh một tích)
Cho $\psi$ là một hàm lớp trên $H$ và $\varphi$ là một hàm lớp trên $G$. Khi đó
$$ \operatorname{Ind}_H^G(\psi \cdot \operatorname{Res}^G_H\varphi) = (\operatorname{Ind}_H^G\psi) \cdot \varphi. $$
Đặc biệt, $\operatorname{Ind}\operatorname{Res}\varphi = \varphi \cdot \operatorname{Ind}_H^G 1$.
:::

::: proof
Với $x, g \in G$, nếu $x^{-1}gx \in H$, thì $\varphi(x^{-1}gx) = \varphi(g)$. Vậy $(\psi \cdot \operatorname{Res}\varphi)^{\circ}(x^{-1}gx) = \psi^{\circ}(x^{-1}gx)\varphi(g)$ với mọi $x$, và điều này cũng đúng khi $x^{-1}gx \notin H$, vì khi đó cả hai vế đều bằng $0$. Lấy tổng theo $x$ rồi chia cho $|H|$. Khẳng định thứ hai là trường hợp $\psi = 1$.
:::

::: lean prop:indr-push-pull
:::

Dạng môđun là $\operatorname{Ind}(W \otimes \operatorname{Res}V) \cong \operatorname{Ind}W \otimes V$ (@exr:indr-push-pull-modules). Chẳng hạn, cho $H = C_2 = \{1, (1\ 2)\}$ trong $S_3$, khi đó $\operatorname{Ind}1 = 3, 1, 0$. Ta có
$$ \operatorname{Ind}\operatorname{Res}\chi = \chi \cdot \operatorname{Ind}1 = (2, 0, -1) \cdot (3, 1, 0) = 6, 0, 0, $$
đó là đặc trưng chính quy $1 + \operatorname{sgn} + 2\chi$. Ta có thể kiểm tra điều này bằng bảng của $S_3$ và $C_2$. Từ $\operatorname{Res}\chi = 1 + \varepsilon$, luật thuận nghịch cho $\operatorname{Ind}1 = 1 + \chi$ và $\operatorname{Ind}\varepsilon = \operatorname{sgn} + \chi$, và tổng của chúng là $1 + \operatorname{sgn} + 2\chi$.

Luật thuận nghịch cũng cho chuẩn của một đặc trưng cảm sinh, $\langle \operatorname{Ind}\psi, \operatorname{Ind}\psi \rangle_G = \langle \psi, \operatorname{Res}\operatorname{Ind}\psi \rangle_H$. Để dùng nó, ta cần $\operatorname{Res}\operatorname{Ind}\psi$. Chương 6 tính nó bằng các lớp kép $HxH$. Trong mục tiếp theo, $\psi = 1$, và các lớp kép trở thành các quỹ đạo của $H$.

::: check chk:indr-reciprocity
1. Dùng @fig:indr-reciprocity để tìm $\operatorname{Ind}_{C_3}^{S_3}\bar\lambda$, trong đó $\bar\lambda(r) = \omega^2$. Kiểm tra kết quả bằng công thức theo lớp.
2. Chứng minh rằng nếu $\operatorname{Ind}\psi$ bất khả quy, thì $\psi$ bất khả quy.
3. Cho $G$ là nhóm abel, và cho $\lambda$ là một đặc trưng tuyến tính của $H$. Chứng minh rằng có đúng $[G : H]$ đặc trưng tuyến tính của $G$ có thu hẹp bằng $\lambda$.
:::
