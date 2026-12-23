---
title: "Số giao"
source: content/G9-differential-topology/03-intersection-mod-2/02-mint-number.md
source_hash: "1ca588c7"
translator: agent
reviewed_by: ""
---

Ta đếm các điểm của một ánh xạ hoành, và ta chứng minh rằng tính chẵn lẻ chỉ phụ thuộc vào lớp đồng luân của ánh xạ. Mọi đa tạp trong chương này đều trơn. Một đa tạp không kèm cụm từ "có biên" là đa tạp không có biên. Tập rỗng là một đa tạp có số chiều tùy ý.

## Định nghĩa

::: definition def:mint-intersection-number (Số giao modulo 2) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $X$ và $N$ là các đa tạp không có biên, trong đó $X$ compact. Cho $Z \subseteq N$ là một đa tạp con không có biên và là một tập con đóng của $N$, và giả sử $\dim X + \dim Z = \dim N$. Cho $f \colon X \to N$ là một ánh xạ liên tục. Chọn một ánh xạ trơn $g$ đồng luân với $f$ và hoành với $Z$. **Số giao modulo 2** của $f$ và $Z$ là số $I_2(f, Z) \in \{0, 1\}$ thỏa mãn
$$ I_2(f, Z) \equiv \# g^{-1}(Z) \pmod 2 . $$ {#eq:mint-number}
Với một đa tạp con compact $S \subseteq N$ có $\dim S + \dim Z = \dim N$ và phép bao hàm $i$ của nó, ta viết $S \cdot Z = I_2(i, Z)$.
:::

*Có một $g$ như vậy, và số điểm là hữu hạn.* Theo @thm:trnv-whitney-approximation, $f$ đồng luân với một ánh xạ trơn, và theo @thm:trnv-homotopy, ánh xạ trơn này đồng luân với một ánh xạ hoành $g$. Theo @thm:trnv-preimage-boundary, tập $g^{-1}(Z)$ là một đa tạp có số chiều $\dim X - \operatorname{codim} Z = 0$, và nó compact. Một đa tạp compact có số chiều $0$ là một tập hữu hạn. Việc tính chẵn lẻ không phụ thuộc vào $g$ là nội dung của @thm:mint-homotopy bên dưới.

*Đếm với chính $f$.* Cho $f$ trơn ở gần $f^{-1}(Z)$ và hoành với $Z$ tại các điểm của tập này. Khi đó $I_2(f, Z) \equiv \# f^{-1}(Z)$. Để thấy điều này, chọn một lân cận đóng $A$ của $f^{-1}(Z)$ sao cho $f$ trơn ở gần $A$. Tập compact $f(X \setminus \operatorname{int} A)$ không gặp tập đóng $Z$, nên nó cách $Z$ một khoảng cách dương. Theo @thm:trnv-whitney-approximation, $f$ đồng luân với một ánh xạ trơn bằng $f$ trên $A$ và cách $f$ ít hơn khoảng cách này. Ánh xạ trơn đó và $f$ có cùng các điểm trên $Z$, tức là cùng các điểm của $X$ có ảnh nằm trong $Z$. Nói riêng, số giao là $0$ nếu $f(X)$ không gặp $Z$.

*Các trường hợp nhỏ.* Nếu $X$ hoặc $Z$ rỗng, số giao là $0$. Nếu $\dim X = 0$ thì $X$ là một tập hữu hạn và $Z$ có cùng số chiều với $N$. Vậy $Z$ vừa mở vừa đóng, tức là một hợp của các thành phần của $N$. Mọi ánh xạ đều hoành với nó, và $I_2(f, Z)$ là tính chẵn lẻ của số điểm của $X$ có ảnh nằm trong các thành phần này. Nếu $\dim Z = 0$ thì $Z$ là một tập đóng gồm các điểm cô lập, và @sec:mint-degree xét trường hợp một điểm.

## Các ánh xạ đồng luân

::: theorem thm:mint-homotopy (Số giao là một bất biến đồng luân) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $X$, $N$ và $Z$ như trong @def:mint-intersection-number.

1. Nếu $g_0, g_1 \colon X \to N$ trơn, đồng luân với nhau và hoành với $Z$ thì $\# g_0^{-1}(Z) \equiv \# g_1^{-1}(Z) \pmod 2$.
2. Vậy $I_2(f, Z)$ được xác định tốt, và các ánh xạ liên tục đồng luân với nhau có cùng số giao.
:::

::: proof
1. Theo @cor:trnv-smooth-homotopy, có một ánh xạ trơn $G \colon X \times \mathbb{R} \to N$ với $G(x, t) = g_0(x)$ khi $t \leq 0$ và $G(x, t) = g_1(x)$ khi $t \geq 1$. Đặt $W = X \times [0, 1]$. Vì $X$ không có biên, $W$ không có góc. Nó là một đa tạp compact có biên gồm hai bản sao $X \times \{0\}$ và $X \times \{1\}$. Trên hai bản sao này, $G$ là $g_0$ và $g_1$, nên $\partial (G|_W) \pitchfork Z$. Theo @cor:trnv-fixed-boundary, có một ánh xạ trơn $H \colon W \to N$ với $H \pitchfork Z$ và $H = G$ ở gần $\partial W$.

Theo @thm:trnv-preimage-boundary, tập $L = H^{-1}(Z)$ là một đa tạp compact có biên. Số chiều của nó là $\dim X + 1 - \operatorname{codim} Z = 1$. Biên của nó là $L \cap \partial W$, gồm $g_0^{-1}(Z) \times \{0\}$ và $g_1^{-1}(Z) \times \{1\}$. Theo @prop:pou-one-manifolds, một đa tạp compact có số chiều $1$ có một số chẵn điểm biên. Vậy $\# g_0^{-1}(Z) + \# g_1^{-1}(Z)$ là số chẵn.

2. Hai ánh xạ $g_0$ và $g_1$ mà định nghĩa cho phép đối với $f$ đều đồng luân với $f$, nên chúng đồng luân với nhau. Theo phần 1, chúng cho cùng tính chẵn lẻ. Nếu $f$ và $f'$ đồng luân với nhau thì một ánh xạ $g$ dùng được cho $f$ cũng dùng được cho $f'$.
:::

@fig:mint-homotopy cho thấy các đường cong trong chứng minh. Một cung có thể nối hai điểm của cùng một ánh xạ. Khi đó hai giao điểm có thể khử nhau trong đồng luân.

::: figure fig:mint-homotopy {fig=g9-mint-homotopy width=0.9}
Tập $L = H^{-1}(Z)$ trong $X \times [0, 1]$ với $X$ là một đường tròn, được vẽ thành một đoạn thẳng có hai đầu dán với nhau. Ánh xạ $g_0$ có năm điểm trên $Z$ và $g_1$ có ba. Ba cung đi từ phía này sang phía kia, một cung quay về phía của nó, và một thành phần là đường tròn. Các cung ghép tám điểm đầu mút thành từng cặp.
:::

::: pitfall pit:mint-hypotheses (Các điểm có thể thoát ra)
Cả hai loại điều kiện về tính compact đều cần thiết.

*$X$ không compact.* Cho $X = N = \mathbb{R}$ và $Z = \{0\}$. Các ánh xạ $x \mapsto x$ và $x \mapsto e^x$ hoành với $Z$, và chúng đồng luân với nhau qua $(1 - t)x + te^x$. Ánh xạ thứ nhất có một điểm trên $Z$, còn ánh xạ thứ hai không có điểm nào. Với $0 < t < 1$, phương trình $(1 - t)x + te^x = 0$ có một nghiệm, và nghiệm này chạy ra $-\infty$ khi $t \to 1$.

*$Z$ không đóng.* Cho $Z = (0, \infty) \times \{0\}$ trong $N = \mathbb{R}^2$, và cho $X$ là đường tròn bán kính $1$ quanh $(c, 0)$. Với $c = 0$, nó chỉ gặp $Z$ tại $(1, 0)$. Với $c = -2$, nó không gặp $Z$. Với $c$ gần $-1$, giao điểm chạy đến điểm $(0, 0)$, là điểm không nằm trong $Z$.
:::

::: lemma lem:mint-constant (Ánh xạ vào một điểm) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $X$, $N$ và $Z$ như trong @def:mint-intersection-number, giả sử $\dim X \geq 1$, và cho $f$ đồng luân với một ánh xạ hằng. Khi đó $I_2(f, Z) = 0$.
:::

::: proof
Cho $f$ đồng luân với ánh xạ hằng có giá trị $p$. Đối chiều của $Z$ là $\dim X \geq 1$, nên $Z$ không chứa tập mở khác rỗng nào của $N$. Do đó mỗi lân cận liên thông của $p$ chứa một điểm $q \notin Z$. Một đường đi từ $p$ đến $q$ là một đồng luân từ ánh xạ hằng này đến ánh xạ hằng kia. Ánh xạ hằng có giá trị $q$ hoành với $Z$, và nó không có điểm nào trên $Z$.
:::

## Các đường thẳng trên mặt xuyến

::: example ex:mint-torus (Sáu con số)
Cho các số nguyên $c$ và $d$ không có ước chung lớn hơn $1$. Gọi $Z_{(c,d)}$ là ảnh trong $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ của đường thẳng đi qua $\mathbf{0}$ và $(c, d)$. Đây là một đường tròn, và $s \mapsto s(c, d)$ chạy qua nó một lần khi $0 \leq s < 1$. Cho $f \colon S^1 \to T^2$ là một vòng thuộc lớp $(a, b)$. Vòng này đồng luân với $t \mapsto t(a, b)$, qua một đồng luân gồm các đoạn thẳng trong mặt phẳng.

Nếu $\det \begin{pmatrix} a & c \\ b & d \end{pmatrix} = ad - bc \neq 0$ thì vòng thẳng hoành với $Z_{(c,d)}$. Các điểm trên $Z_{(c, d)}$ là các nghiệm của $t(a, b) - s(c, d) \in \mathbb{Z}^2$ với $s$ và $t$ trong $[0, 1)$. Gọi $A$ là ma trận có các cột $(a, b)$ và $-(c, d)$. Các nghiệm là các phần tử của $A^{-1}\mathbb{Z}^2/\mathbb{Z}^2$, một nhóm đẳng cấu với $\mathbb{Z}^2 / A\mathbb{Z}^2$. Nhóm này có $|\det A|$ phần tử. Nếu $ad - bc = 0$ thì một ảnh tịnh tiến của vòng thẳng không gặp $Z_{(c, d)}$. Vậy trong mọi trường hợp
$$ I_2(f, Z_{(c, d)}) \equiv ad - bc \pmod 2 . $$ {#eq:mint-torus}
Với bốn lớp $(1, 0)$, $(0, 1)$, $(1, 1)$ và $(2, 1)$, công thức này cho sáu con số.

| các lớp | $\lvert ad - bc \rvert$ | $I_2$ |
| --- | --- | --- |
| $(1, 0)$ và $(0, 1)$ | 1 | 1 |
| $(1, 0)$ và $(1, 1)$ | 1 | 1 |
| $(1, 0)$ và $(2, 1)$ | 1 | 1 |
| $(0, 1)$ và $(1, 1)$ | 1 | 1 |
| $(0, 1)$ và $(2, 1)$ | 2 | 0 |
| $(1, 1)$ và $(2, 1)$ | 1 | 1 |

Số giao của một cặp lớp chỉ phụ thuộc vào các lớp đó modulo $2$, và $(2, 1) \equiv (0, 1)$. Chương trình trong @sec:mint-computing đếm các giao điểm của các vòng thẳng và tìm thấy đúng sáu con số này. Với các vòng bị uốn cong, nó tìm thấy cùng các tính chẵn lẻ đó.
:::

Trong ví dụ này, ta có thể đổi vai trò của hai đường cong. Đây là một sự kiện tổng quát, và chứng minh của nó cũng cho một con số ứng với hai ánh xạ.

::: proposition prop:mint-symmetry (Hai ánh xạ) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $X$ và $Y$ là các đa tạp compact và cho $N$ là một đa tạp, tất cả đều không có biên, với $\dim X + \dim Y = \dim N$. Gọi $\Delta \subset N \times N$ là đường chéo. Với các ánh xạ liên tục $f \colon X \to N$ và $g \colon Y \to N$, đặt
$$ I_2(f, g) = I_2(f \times g, \Delta) , \qquad (f \times g)(x, y) = (f(x), g(y)) . $$ {#eq:mint-two-maps}

1. $I_2(f, g) = I_2(g, f)$, và số này chỉ phụ thuộc vào các lớp đồng luân của $f$ và $g$.
2. Nếu $g$ là phép bao hàm của một đa tạp con compact $Z$ thì $I_2(f, g) = I_2(f, Z)$. Vậy $S \cdot Z = Z \cdot S$ với các đa tạp con compact $S$ và $Z$.
:::

::: proof
Các số chiều phù hợp, vì $\Delta$ có số chiều $\dim N$ và là tập đóng. Với phần 1, ta đổi chỗ hai nhân tử: ánh xạ $(p, q) \mapsto (q, p)$ của $N \times N$ biến $\Delta$ thành chính nó. Các đồng luân của $f$ và của $g$ cho một đồng luân của $f \times g$.

Với phần 2, nhờ một đồng luân, ta có thể giả sử $f$ trơn và hoành với $Z$. Các điểm $(x, z)$ với $f(x) = z$ tương ứng với các điểm $x \in f^{-1}(Z)$. Tại một điểm như vậy, đặt $V = T_zN$, $A = df_x(T_xX)$ và $B = T_zZ$. Một cặp $(u, w) \in V \times V$ là tổng của một cặp $(a, b) \in A \times B$ và một cặp $(v, v)$ khi và chỉ khi $u - w = a - b$. Vậy $f \times g$ hoành với $\Delta$ tại $(x, z)$ khi và chỉ khi $A + B = V$, và đẳng thức này đúng. Do đó cả hai con số đếm cùng các điểm.
:::

::: proposition prop:mint-torus-loops (Hai vòng trên mặt xuyến) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $f$ và $g$ là các vòng trên $T^2$ thuộc các lớp $(a, b)$ và $(c, d)$, với các số nguyên bất kỳ $a, b, c, d$. Khi đó $I_2(f, g) \equiv ad - bc \pmod 2$.
:::

::: proof
Nhờ các đồng luân, ta có thể giả sử $f(t) = t(a, b)$ và $g(s) = s(c, d)$. Nếu $ad - bc \neq 0$, các cặp $(t, s)$ với $f(t) = g(s)$ tạo thành nhóm trong @ex:mint-torus, và nhóm này có $|ad - bc|$ phần tử với mọi số nguyên như vậy. Các vectơ $(a, b)$ và $(c, d)$ sinh ra mặt phẳng, nên $f \times g$ hoành với $\Delta$ tại mỗi cặp, như trong chứng minh ngay trên.

Nếu $ad - bc = 0$, cả hai vectơ là bội của cùng một vectơ nguyên $\mathbf{e} \neq \mathbf{0}$. Chọn $\mathbf{p} \in \mathbb{R}^2$ với $\det(\mathbf{e}, \mathbf{p}) = \frac12$. Trên $\mathbb{Z}^2 + \mathbb{R}\mathbf{e}$, hàm $\det(\mathbf{e}, \cdot)$ chỉ nhận các giá trị nguyên, nên tập này không chứa $\mathbf{p}$. Do đó ảnh tịnh tiến $f + \mathbf{p}$, vốn đồng luân với $f$, không gặp $g$, và số giao là $0$.
:::

## Các ánh xạ mở rộng được

::: theorem thm:mint-boundary (Các ánh xạ mở rộng được) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $W$ là một đa tạp compact có biên $X = \partial W$, cho $N$ là một đa tạp không có biên, và cho $Z \subseteq N$ là một đa tạp con không có biên và là một tập con đóng, với $\dim X + \dim Z = \dim N$. Nếu $f \colon X \to N$ mở rộng được thành một ánh xạ liên tục $F \colon W \to N$ thì $I_2(f, Z) = 0$.
:::

::: proof
Theo @thm:trnv-whitney-approximation, $F$ đồng luân với một ánh xạ trơn, và theo @thm:trnv-homotopy, ánh xạ này đồng luân với một ánh xạ trơn $H \colon W \to N$ với $H \pitchfork Z$ và $\partial H \pitchfork Z$. Hạn chế $\partial H$ đồng luân với $f$, nên $I_2(f, Z) \equiv \# (\partial H)^{-1}(Z)$. Theo @thm:trnv-preimage-boundary, $H^{-1}(Z)$ là một đa tạp compact có số chiều $1$ với biên $(\partial H)^{-1}(Z)$. Vậy số này là số chẵn theo @prop:pou-one-manifolds.
:::

@fig:mint-boundary minh họa định lý cho một mặt $W$ có biên gồm ba đường tròn. Số giao ứng với một đường tròn có thể là số lẻ. Tổng của ba số là số chẵn.

::: figure fig:mint-boundary {fig=g9-mint-boundary width=0.75}
Một đĩa có hai lỗ, $W$, và các cung của $H^{-1}(Z)$ trong đó. Đường tròn ngoài có ba điểm đầu mút, lỗ bên trái có một và lỗ bên phải có hai. Các cung ghép cả sáu điểm thành từng cặp.
:::

::: example ex:mint-plane-curves (Các đường cong trong mặt phẳng)
Cho $f \colon S^1 \to \mathbb{R}^2$ là một đường cong đóng, có hoặc không có điểm tự cắt, và cho $Z \subset \mathbb{R}^2$ là một tập con đóng và là một đa tạp con có số chiều $1$, ví dụ một đường tròn hoặc một đường thẳng. Công thức $F(r\mathbf{u}) = r f(\mathbf{u})$ mở rộng $f$ lên đĩa $D^2$, nên $I_2(f, Z) = 0$. Các đoạn thẳng $r f(\mathbf{u})$ là các tam giác trong @sec:mint-opening với $\mathbf{o} = \mathbf{0}$. Hai đường cong đóng $f$ và $g$ có điểm tự cắt cũng có $I_2(f, g) = 0$. Thật vậy, $f$ đồng luân với một ánh xạ hằng có giá trị nằm ngoài tập compact $g(S^1)$. Khi thay $f$ bằng ánh xạ hằng này, $f \times g$ không gặp $\Delta$, và phần 1 của @prop:mint-symmetry cho điều cần chứng minh. Tương tự, một đường cong đóng trong $\mathbb{R}^3$ gặp một mặt đóng tại một số chẵn điểm, nếu chúng hoành với nhau.
:::

::: check chk:mint-number
1. Hãy tính số giao modulo 2 của một vòng thuộc lớp $(3, 5)$ trên mặt xuyến với $Z_{(1, 2)}$. Các vòng thẳng có bao nhiêu giao điểm?
2. Cho $f \colon S^1 \to S^1 \times \mathbb{R}$ là ánh xạ $f(\mathbf{u}) = (\mathbf{u}, 0)$ và cho $Z = \{\mathbf{p}\} \times \mathbb{R}$. Hãy tìm $I_2(f, Z)$. Ánh xạ $f$ có mở rộng được lên đĩa không?
3. Trong chứng minh của @thm:mint-homotopy, vì sao ta cần $H = G$ trên $\partial W$, chứ không chỉ cần $H$ gần $G$ theo nghĩa khoảng cách ở đó?
:::
