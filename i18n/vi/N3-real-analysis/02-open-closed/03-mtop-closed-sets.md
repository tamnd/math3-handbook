---
title: Tập đóng, điểm giới hạn và điểm cô lập
source: content/N3-real-analysis/02-open-closed/03-mtop-closed-sets.md
source_hash: "ae15ccfc"
translator: agent
reviewed_by: ""
---

::: definition def:mtop-closed-set (Tập đóng)
Một tập $F \subseteq X$ là một **tập đóng** của $X$ khi phần bù $X \setminus F$ của nó là mở. Khi đó ta cũng nói rằng $F$ là **đóng** trong $X$.
:::

::: lean def:mtop-closed-set
:::

Khoảng $[a, b]$ là một tập đóng của $\mathbb{R}$, vì phần bù của nó là hợp của các tập mở $(-\infty, a)$ và $(b, \infty)$. Mỗi hình cầu đóng $\overline{B}(x, r)$ là một tập đóng. Nếu $d(x, y) > r$, thì hình cầu quanh $y$ bán kính $s = d(x, y) - r$ không giao $\overline{B}(x, r)$: một điểm $z$ với $d(y, z) < s$ có $d(x, z) \ge d(x, y) - d(y, z) > r$. Cùng lập luận đó dùng được cho $r = 0$, nên mỗi tập $\{x\}$ có một điểm là đóng.

Mở và đóng không phải là hai điều trái ngược. Khoảng $[0, 1)$ không mở cũng không đóng trong $\mathbb{R}$. Các tập $\emptyset$ và $X$ vừa mở vừa đóng, và trong mêtric rời rạc mỗi tập đều vừa mở vừa đóng, vì phần bù của nó là mở. Lấy phần bù trong @thm:mtop-open-set-algebra, với các quy tắc De Morgan (@prop:sets-de-morgan-families), ta được các quy tắc cho tập đóng.

::: corollary cor:mtop-closed-set-algebra (Giao và hợp của các tập đóng)
Các tập $\emptyset$ và $X$ là đóng. Giao của một họ bất kỳ các tập đóng là đóng, và hợp của hữu hạn tập đóng là đóng.
:::

::: lean cor:mtop-closed-set-algebra
:::

Một lần nữa chữ “hữu hạn” là quan trọng: các khoảng đóng $[1/n, 1]$ có hợp là $(0, 1]$, tập này không chứa điểm giới hạn $0$ của nó. Mỗi tập hữu hạn là đóng, vì nó là hợp hữu hạn các tập có một điểm.

## Tập đóng và giới hạn

Khoảng đóng $[0, 1]$ giữ lại giới hạn của các dãy của nó, và đây là tính chất mà định nghĩa qua phần bù nắm bắt được.

::: theorem thm:mtop-closed-sequential (Tập đóng giữ lại giới hạn của nó)
Một tập $F \subseteq X$ là đóng khi và chỉ khi nó có tính chất sau: nếu $x_n \in F$ với mỗi $n$ và $x_n \to x$ trong $X$, thì $x \in F$.
:::

::: proof
Cho $F$ là đóng, và cho $x_n \in F$ với $x_n \to x$. Giả sử $x \notin F$. Phần bù của $F$ là mở, nên một hình cầu $B(x, r)$ nào đó không giao $F$. Nhưng $x_n \in B(x, r)$ với $n$ lớn, và $x_n \in F$. Đây là một mâu thuẫn, nên $x \in F$.

Ngược lại, cho $F$ có tính chất đó, và cho $x \notin F$. Ta chứng minh rằng một hình cầu nào đó quanh $x$ không giao $F$. Nếu không, mỗi hình cầu $B(x, 1/n)$ chứa một điểm $x_n$ của $F$. Khi đó $d(x_n, x) < 1/n$, nên $x_n \to x$, và tính chất đó cho $x \in F$, một mâu thuẫn. Vậy phần bù của $F$ là mở, và $F$ là đóng.
:::

::: lean thm:mtop-closed-sequential
:::

Định lý biến một câu hỏi về mọi điểm của phần bù thành một câu hỏi về các dãy, và dạng thứ hai thường dễ kiểm tra hơn (@fig:mtop-closed-limit). Câu trả lời cho câu hỏi một tập có đóng hay không có thể phụ thuộc vào mêtric, như ví dụ tiếp theo cho thấy.

::: figure fig:mtop-closed-limit {fig=n3-mtop-closed-limit width=0.55}
Một tập đóng $F$ của mặt phẳng, với mép vẽ bằng nét liền vì nó thuộc $F$. Một dãy $x_n$ trong $F$ hội tụ về điểm $x$ trên mép, và $x$ thuộc $F$. Một điểm $y$ nằm ngoài $F$ có một hình cầu quanh nó không giao $F$.
:::

::: example ex:mtop-closed-depends (Một tập đóng theo mêtric này nhưng không đóng theo mêtric khác)
Cho $F$ là tập các hàm liên tục $f$ trên $[0, 1]$ với $f(0) = 0$. Với khoảng cách đều $d_\infty$, tập $F$ là một tập đóng. Nếu $f_n \in F$ và $d_\infty(f_n, f) \to 0$, thì $|f(0)| = |f(0) - f_n(0)| \le d_\infty(f_n, f) \to 0$, nên $f(0) = 0$. Với khoảng cách $L^1$ $d_1$ của @prop:ms-l1-distance, tập $F$ không đóng. Các hàm $f_n(x) = \min(nx, 1)$ thuộc $F$, còn hằng số $1$ thì không. Diện tích giữa các đồ thị của chúng là một tam giác, nên $d_1(f_n, 1) = \tfrac{1}{2n} \to 0$.
:::

## Điểm giới hạn và điểm cô lập

::: definition def:mtop-limit-point (Điểm giới hạn)
Cho $A \subseteq X$. Một điểm $x \in X$ là một **điểm giới hạn** của $A$ khi mỗi hình cầu $B(x, r)$ chứa một điểm của $A$ khác $x$.
:::

::: lean def:mtop-limit-point
:::

::: definition def:mtop-isolated-point (Điểm cô lập)
Một điểm $a \in A$ là một **điểm cô lập** của $A$ khi một hình cầu $B(a, r)$ nào đó không chứa điểm nào của $A$ khác $a$.
:::

::: lean def:mtop-isolated-point
:::

Một điểm giới hạn của $A$ không nhất thiết thuộc $A$, và một điểm của $A$ hoặc là một điểm giới hạn của $A$ hoặc là một điểm cô lập của $A$. Trong $\mathbb{R}$, mỗi điểm của $[0, 1]$ là một điểm giới hạn của $(0, 1)$. Mỗi điểm của $\mathbb{Z}$ là một điểm cô lập của $\mathbb{Z}$, và $\mathbb{Z}$ không có điểm giới hạn nào. Mỗi số thực là một điểm giới hạn của $\mathbb{Q}$. Trong mêtric rời rạc, không tập nào có điểm giới hạn.

::: example ex:mtop-limit-isolated (Điểm giới hạn và điểm cô lập của một tập)
Cho $A = [0, 1) \cup \{2\} \cup \{ 4 - \tfrac1n : n \ge 1 \}$ trong $\mathbb{R}$. Các điểm giới hạn của $A$ là các điểm của $[0, 1]$ và điểm $4$. Các điểm cô lập của $A$ là $2$ và các điểm $3, 3\tfrac12, 3\tfrac23, \dots$ (@fig:mtop-limit-isolated). Điểm $1$ và điểm $4$ là các điểm giới hạn không thuộc $A$.
:::

::: figure fig:mtop-limit-isolated {fig=n3-mtop-limit-isolated width=0.85}
Tập $A = [0, 1) \cup \{2\} \cup \{ 4 - 1/n : n \ge 1 \}$ trên đường thẳng. Các điểm giới hạn của nó là các điểm của $[0, 1]$ và điểm $4$, vẽ ở bên dưới đường thẳng. Các điểm cô lập của nó, vẽ bằng các chấm đặc, là $2$ và các điểm $4 - 1/n$, dồn dần về phía $4$.
:::

::: proposition prop:mtop-limit-point-sequence (Điểm giới hạn qua dãy)
Với $A \subseteq X$ và $x \in X$, các điều sau là tương đương:

1. $x$ là một điểm giới hạn của $A$;
2. có một dãy các điểm của $A \setminus \{x\}$ hội tụ về $x$;
3. mỗi hình cầu quanh $x$ chứa vô hạn điểm của $A$.
:::

::: proof
Từ 1 suy ra 2: chọn $a_n \in A \cap B(x, 1/n)$ với $a_n \ne x$; khi đó $a_n \to x$. Từ 2 suy ra 3: cho $a_n \to x$ với $a_n \in A \setminus \{x\}$, và cho $r > 0$. Nếu $B(x, r)$ chỉ chứa hữu hạn điểm của $A$, các số dương $d(a_n, x)$ sẽ chỉ nhận hữu hạn giá trị, và chúng không thể dần tới 0. Từ 3 suy ra 1: một hình cầu chứa vô hạn điểm của $A$ có một điểm khác $x$.
:::

::: lean prop:mtop-limit-point-sequence
:::

Theo @thm:mtop-closed-sequential và phần 2, một tập đóng chứa mọi điểm giới hạn của nó. Ngược lại, một tập $F$ chứa các điểm giới hạn của nó là đóng: nếu $x_n \in F$ và $x_n \to x$, thì hoặc $x_n = x$ với một $n$ nào đó, hoặc $x$ là một điểm giới hạn của $F$ theo phần 2. Trong cả hai trường hợp $x \in F$. Vậy một tập là đóng khi và chỉ khi nó chứa mọi điểm giới hạn của nó. Đây là định nghĩa đầu tiên của tập đóng, do Cantor đưa ra năm 1884, cho các tập số.

::: check chk:mtop-closed-sets
1. Tập nào trong các tập $\mathbb{Z}$, $\{1/n : n \ge 1\}$ và $\{0\} \cup \{1/n : n \ge 1\}$ là đóng trong $\mathbb{R}$? Hãy tìm các điểm giới hạn của mỗi tập.
2. Chứng minh rằng đường tròn đơn vị $\{ x \in \mathbb{R}^2 : x_1^2 + x_2^2 = 1 \}$ là đóng trong mặt phẳng, bằng dãy.
3. Trong $\ell^\infty$, chứng minh rằng tập các dãy với $x_k \ge 0$ với mỗi $k$ là đóng.
:::
