---
title: Tập compact
source: content/N2-multivariable-calculus/02-open-sets-continuity/03-top-compact.md
source_hash: "924b474e"
translator: agent
reviewed_by: ""
---

Trên đường thẳng, một khoảng đóng $[a, b]$ có một tính chất mà các khoảng mở và cả đường thẳng không có: mỗi dãy trong nó có một dãy con hội tụ tới một điểm của khoảng. N1 đã dùng tính chất này để chứng minh định lý giá trị lớn nhất nhỏ nhất. Mục này tìm mọi tập của $\mathbb{R}^n$ có cùng tính chất.

Một tập $A \subseteq \mathbb{R}^n$ là [bị chặn]{.idx} nếu nó nằm trong một hình cầu $B(\mathbf{0}, R)$ nào đó. Một dãy là bị chặn nếu tập các số hạng của nó bị chặn. Theo @eq:rn-coordinate-bound và @eq:rn-norm-inequalities, một tập là bị chặn khi và chỉ khi mỗi tọa độ bị chặn trên nó, tức là khi nó nằm trong một hình hộp $[-R, R]^n$.

::: theorem thm:bolzano-weierstrass-rn (Định lý Bolzano-Weierstrass trong $\mathbb{R}^n$)
Mỗi dãy bị chặn trong $\mathbb{R}^n$ có một dãy con hội tụ.
:::

::: proof
Các số hạng nằm trong một hình lập phương $Q_0 = [-R, R]^n$ cạnh $L = 2R$. Chia đôi mỗi cạnh của $Q_0$. Điều này cắt $Q_0$ thành $2^n$ hình lập phương đóng cạnh $L/2$, như trong @fig:top-boxes-bw. Có vô hạn chỉ số $k$ với $\mathbf{x}_k$ nằm trong $Q_0$, nên có vô hạn chỉ số với $\mathbf{x}_k$ nằm trong một trong $2^n$ hình lập phương nhỏ hơn. Gọi hình lập phương đó là $Q_1$. Chia đôi $Q_1$ theo cùng cách và chọn một hình lập phương $Q_2$ cạnh $L/4$ chứa $\mathbf{x}_k$ với vô hạn $k$. Tiếp tục như vậy, ta được các hình lập phương $Q_0 \supseteq Q_1 \supseteq Q_2 \supseteq \cdots$, với $Q_j$ có cạnh $L/2^j$ và mỗi hình chứa vô hạn số hạng.

Chọn $k_1$ với $\mathbf{x}_{k_1} \in Q_1$, rồi $k_2 > k_1$ với $\mathbf{x}_{k_2} \in Q_2$, và cứ thế. Điều này làm được vì mỗi $Q_j$ chứa các số hạng có chỉ số lớn tùy ý. Với mỗi tọa độ $i$, các cạnh của các hình lập phương theo hướng $i$ tạo thành các khoảng đóng lồng nhau có độ dài dần tới 0. Theo @prop:reals-nested-intervals chúng có đúng một điểm chung $a_i$. Điểm $\mathbf{a} = (a_1, \dots, a_n)$ nằm trong mỗi hình lập phương $Q_j$. Hai điểm của một hình lập phương cạnh $s$ có khoảng cách không vượt quá $\sqrt{n} \, s$, độ dài đường chéo của nó. Vậy
$$ \lVert \mathbf{x}_{k_j} - \mathbf{a} \rVert \le \sqrt{n} \, \frac{L}{2^j} \to 0 , $$
và dãy con $(\mathbf{x}_{k_j})$ hội tụ tới $\mathbf{a}$.
:::

::: lean thm:bolzano-weierstrass-rn
:::

::: figure fig:top-boxes-bw {fig=n2-boxes-bw width=0.65}
Chứng minh của @thm:bolzano-weierstrass-rn trong mặt phẳng. Hình vuông $Q_0$ được cắt thành bốn hình vuông, và $Q_1$ là một hình chứa vô hạn số hạng của dãy. Rồi $Q_1$ được cắt thành bốn, và cứ thế. Các hình vuông lồng nhau $Q_0 \supseteq Q_1 \supseteq Q_2 \supseteq Q_3$ co lại về một điểm $\mathbf{a}$, giới hạn của một dãy con.
:::

Có một chứng minh thứ hai, chỉ dùng định lý của N1. Các tọa độ thứ nhất $x_{k,1}$ tạo thành một dãy số bị chặn, nên một dãy con của $(\mathbf{x}_k)$ có các tọa độ thứ nhất hội tụ (@thm:bolzano-weierstrass). Lấy một dãy con của dãy con đó có các tọa độ thứ hai hội tụ, và cứ thế trong $n$ bước. Một dãy con của một dãy hội tụ có cùng giới hạn, nên sau $n$ bước mọi tọa độ đều hội tụ. Chứng minh bằng các hình lập phương là chứng minh được tổng quát hóa cho các hình lập phương của tích phân trong Chương 10.

::: definition def:compact-rn (Tập compact)
Một tập $K \subseteq \mathbb{R}^n$ là **compact** nếu mỗi dãy các điểm của $K$ có một dãy con hội tụ tới một điểm của $K$.
:::

::: lean def:compact-rn
:::

::: theorem thm:heine-borel (Định lý Heine-Borel)
Một tập $K \subseteq \mathbb{R}^n$ là compact khi và chỉ khi nó đóng và bị chặn.
:::

::: proof
Cho $K$ đóng và bị chặn, và cho $(\mathbf{x}_k)$ là một dãy trong $K$. Dãy bị chặn, nên theo @thm:bolzano-weierstrass-rn nó có một dãy con hội tụ tới một $\mathbf{a}$ nào đó. Các số hạng nằm trong tập đóng $K$, nên $\mathbf{a} \in K$ theo @prop:top-closed-sequences. Do đó $K$ là compact.

Ngược lại, cho $K$ compact. Nếu $K$ không bị chặn, sẽ có các điểm $\mathbf{x}_k \in K$ với $\lVert \mathbf{x}_k \rVert > k$. Khi đó mỗi dãy con không bị chặn, nhưng một dãy hội tụ thì bị chặn (chứng minh của @prop:convergent-bounded vẫn đúng với chuẩn). Vậy không dãy con nào hội tụ, mâu thuẫn. Nếu $K$ không đóng, sẽ có một dãy trong $K$ hội tụ tới một điểm $\mathbf{a} \notin K$, theo @prop:top-closed-sequences. Mỗi dãy con của nó cũng hội tụ tới $\mathbf{a}$, nên không dãy con nào hội tụ tới một điểm của $K$, lại mâu thuẫn.
:::

::: lean thm:heine-borel
:::

::: example ex:top-compact-sets (Các tập compact và các tập không compact)
1. Các hình cầu đóng $\overline{B}(\mathbf{a}, r)$, các hình hộp đóng $[a_1, b_1] \times \dots \times [a_n, b_n]$, các mặt cầu $\{\lVert \mathbf{x} \rVert = r\}$ và các tập hữu hạn là đóng và bị chặn, nên chúng là compact.
2. Hình cầu mở $B(\mathbf{0}, 1)$ bị chặn nhưng không đóng. Dãy $(1 - 1/k) \mathbf{e}_1$ trong nó hội tụ tới $\mathbf{e}_1$, ở ngoài hình cầu, nên không dãy con nào có giới hạn trong hình cầu.
3. Hypebol $\{(x, y) : xy = 1\}$ đóng nhưng không bị chặn. Dãy $(k, 1/k)$ trong nó không có dãy con hội tụ.
:::

::: remark rem:top-open-covers (Tính compact theo phủ mở)
Nhiều sách định nghĩa tính compact theo cách khác. Một họ các tập mở có hợp chứa $K$ là một [phủ mở]{.idx} của $K$. Tập $K$ là compact theo nghĩa đó nếu mỗi phủ mở của $K$ có một họ con hữu hạn phủ $K$. Trong $\mathbb{R}^n$ hai định nghĩa trùng nhau, và cả hai đều có nghĩa là đóng và bị chặn. @exr:top-lebesgue-number chứng minh một nửa của điều này. Trong các không gian của các tập sau, chẳng hạn các không gian hàm, định nghĩa bằng phủ là định nghĩa đúng trong trường hợp tổng quát, và các tập đóng và bị chặn không nhất thiết là compact.
:::

::: check chk:top-compact
Tập nào trong các tập sau là compact: hình vuông $[0, 1]^2$; đường thẳng $y = 2x$; tập $\{(x, y) : x^2 + 4y^2 \le 4\}$; tập $\{1/k : k \ge 1\}$ trong $\mathbb{R}$?
:::
