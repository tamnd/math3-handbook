---
title: Ảnh, hợp và bao đóng
source: content/N3-real-analysis/06-connectedness/03-mcon-images.md
source_hash: "756beda1"
translator: agent
reviewed_by: ""
---

Các khoảng là các tập liên thông đầu tiên. Mục này dựng thêm các tập liên thông từ chúng, với ba công cụ: ảnh liên tục, hợp có điểm chung, và bao đóng. Mỗi chứng minh dùng phép thử của @prop:mcon-two-values với các ánh xạ vào $\{ 0, 1 \}$.

## Ảnh liên tục

::: theorem thm:mcon-image (Ảnh liên tục của các tập liên thông)
Cho $f \colon X \to Y$ liên tục và cho $A \subseteq X$ liên thông. Khi đó $f(A)$ là một tập liên thông.
:::

::: proof
Cho $g \colon f(A) \to \{ 0, 1 \}$ liên tục. Ánh xạ $g \circ f$ từ không gian con $A$ vào $\{ 0, 1 \}$ là liên tục, nên nó là hằng, vì $A$ liên thông. Mỗi điểm của $f(A)$ là $f(a)$ với một $a \in A$ nào đó, nên $g$ là hằng trên $f(A)$. Vậy $f(A)$ vượt qua phép thử của @prop:mcon-two-values.
:::

::: lean thm:mcon-image
:::

Một phép đồng phôi và ánh xạ ngược của nó đều biến các tập liên thông thành các tập liên thông. Vậy tính liên thông là một tính chất tôpô theo nghĩa của @def:mcont-topological-property. Với một hàm thực, định lý cùng với @thm:mcon-intervals cho kết quả của N1 rằng ảnh của một khoảng là một khoảng (@cor:int-image-interval).

::: example ex:mcon-images (Các tập liên thông dưới dạng ảnh)
1. Đường tròn $S = \{ (\cos t, \sin t) : t \in [0, 2\pi] \}$ là ảnh của $[0, 2\pi]$ qua một ánh xạ liên tục, nên nó là một tập liên thông.
2. Cho $f$ liên tục trên một khoảng $I$. Đồ thị $\{ (x, f(x)) : x \in I \}$ là ảnh của $I$ qua ánh xạ liên tục $x \mapsto (x, f(x))$, nên nó là một tập liên thông.
3. Đoạn thẳng $[x, y] = \{ x + t (y - x) : t \in [0, 1] \}$ giữa hai điểm của $\mathbb{R}^n$ là ảnh của $[0, 1]$, nên nó là một tập liên thông.
:::

::: example ex:mcon-opposite-points (Các điểm đối xứng tâm của một đường tròn)
Cho $f$ là một hàm thực liên tục trên đường tròn $S$, chẳng hạn nhiệt độ dọc theo xích đạo. Ta chỉ ra rằng có hai điểm đối xứng tâm nào đó có cùng giá trị. Đặt $g(p) = f(p) - f(-p)$ với $p \in S$. Khi đó $g$ liên tục và $g(-p) = -g(p)$. Vậy $g$ nhận một giá trị $\ge 0$ và một giá trị $\le 0$, và $0$ nằm giữa chúng. Theo @cor:mcon-ivt có một $p$ với $g(p) = 0$, tức là $f(p) = f(-p)$.
:::

## Hợp

Hợp của hai tập liên thông có thể rã ra, như $[0, 1] \cup [2, 3]$ cho thấy. Nếu hai tập có chung một điểm, như trong @fig:mcon-union-common-point, thì hợp vẫn là một mảnh.

::: proposition prop:mcon-unions (Hợp của các tập liên thông)
1. Cho $(A_i)_{i \in I}$ là các tập liên thông có một điểm chung $p$. Khi đó $\bigcup_{i} A_i$ là một tập liên thông.
2. Cho $A_0$ liên thông và cho mỗi tập liên thông $A_i$ giao với $A_0$. Khi đó $A_0 \cup \bigcup_{i} A_i$ là một tập liên thông.
:::

::: proof
*Phần 1.* Cho $g$ là một ánh xạ liên tục từ $B = \bigcup_i A_i$ vào $\{ 0, 1 \}$. Trên mỗi tập liên thông $A_i$, ánh xạ $g$ là hằng, và giá trị của nó ở đó là $g(p)$. Mỗi điểm của $B$ nằm trong một $A_i$ nào đó, nên $g$ là hằng, và @prop:mcon-two-values áp dụng được.

*Phần 2.* Nếu $A_0$ rỗng, thì không có tập $A_i$ nào và không có gì để chứng minh. Trong trường hợp còn lại, lấy $p \in A_0$. Với mỗi $i$, chọn một điểm $q_i \in A_0 \cap A_i$. Phần 1 với điểm chung $q_i$ cho thấy $A_0 \cup A_i$ là một tập liên thông. Các tập này đều chứa $p$, và phần 1 lại áp dụng được cho chúng.
:::

::: lean prop:mcon-unions
:::

::: figure fig:mcon-union-common-point {fig=n3-mcon-union-common-point width=0.6}
Một đoạn thẳng $A_1$, một đường tròn $A_2$ và một đường lượn sóng $A_3$, mỗi tập đều liên thông, đi qua một điểm chung $p$. Hợp của chúng là một tập liên thông.
:::

Phần thứ nhất cho các không gian liên thông của $\mathbb{R}^n$ mà ta dùng nhiều nhất. Mỗi đường thẳng $\{ t v : t \in \mathbb{R} \}$ qua $0$ là ảnh của $\mathbb{R}$, nên nó là một tập liên thông, và tất cả chúng đều chứa $0$. Vậy $\mathbb{R}^n$ là một không gian liên thông. Tương tự, một hình cầu mở hoặc đóng của $\mathbb{R}^n$ với tâm $c$ là hợp của các đoạn thẳng từ $c$ tới các điểm của nó. Mỗi đoạn thẳng như vậy nằm trong hình cầu, vì điểm $c + t (x - c)$ có khoảng cách $t \lVert x - c \rVert \le \lVert x - c \rVert$ tới $c$. Vậy mỗi hình cầu của $\mathbb{R}^n$ là một tập liên thông.

## Bao đóng

::: proposition prop:mcon-closure (Các tập nằm giữa một tập liên thông và bao đóng của nó)
Cho $A$ là một tập liên thông và cho $A \subseteq B \subseteq \overline{A}$. Khi đó $B$ là một tập liên thông. Nói riêng, $\overline{A}$ là một tập liên thông.
:::

::: proof
Cho $g \colon B \to \{ 0, 1 \}$ liên tục. Nếu $A$ rỗng, thì $B$ cũng vậy. Trong trường hợp còn lại, $g$ là hằng trên $A$, với một giá trị $v$. Mỗi $b \in B$ nằm trong $\overline{A}$, nên theo @thm:mtop-closure-limits có một dãy $(a_n)$ trong $A$ với $a_n \to b$. Vì $g$ liên tục, $g(b) = \lim g(a_n) = v$. Vậy $g$ là hằng trên $B$.
:::

::: lean prop:mcon-closure
:::

Thêm các điểm giới hạn vào một tập liên thông thì tập vẫn liên thông. Khoảng $(0, 1)$ cho các khoảng $(0, 1]$, $[0, 1)$ và $[0, 1]$ theo cách này. Một trường hợp kém hiền lành hơn là đồ thị $G$ của $\sin(1/x)$ với $0 < x \le 1$. Nó là một tập liên thông theo @ex:mcon-images, và bao đóng của nó cũng vậy. @sec:mcon-paths chỉ ra rằng bao đóng này có hai điểm mà không đường cong liên tục nào nối được.

Phần trong của một tập liên thông có thể rã ra. Hai hình tròn đóng của mặt phẳng tiếp xúc nhau tại một điểm có hợp liên thông, nhưng phần trong của hợp là hai hình tròn mở không có điểm chung (@exr:mcon-closure-interior).

::: check chk:mcon-images
1. Chứng minh rằng tập $\{ (x, y) \in \mathbb{R}^2 : y = x^2 \} \cup \{ (x, 0) : x \in \mathbb{R} \}$ không có phép tách nào.
2. So sánh $(0, 1) \cup (1, 2)$ với $(0, 1) \cup [1, 2)$. Tập nào liên thông? Dùng @prop:mcon-closure hoặc @prop:mcon-unions cho tập liên thông.
3. Chứng minh rằng một ánh xạ liên tục từ một không gian liên thông vào $\mathbb{Z}$ là hằng.
:::
