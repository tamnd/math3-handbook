---
title: "Nhóm lớp ánh xạ"
source: content/G17-geometric-group-theory/10-mapping-class-groups/03-mcgs-definition.md
source_hash: "b55c299f"
translator: agent
reviewed_by: ""
---

::: definition def:mcgs-group (Nhóm lớp ánh xạ)
**Nhóm lớp ánh xạ** $\operatorname{Mod}(S)$ là nhóm các lớp đẳng luân của những phép đồng phôi $f \colon S \to S$ bảo toàn định hướng, cố định mỗi điểm của $\partial S$ và biến $P$ thành $P$. Các phép đẳng luân đi qua những ánh xạ thuộc loại này. Ký hiệu $\operatorname{PMod}(S)$ là nhóm con gồm các lớp cố định mỗi điểm đánh dấu.
:::

Ta cũng viết $f$ cho lớp của $f$. Một phép đẳng luân từ $f$ đến $f'$ di chuyển $f(a)$ đến $f'(a)$, nên nhóm này tác động lên các lớp đẳng luân của đường cong, và $i(f(a), f(b)) = i(a, b)$.

::: lemma lem:mcgs-alexander (Thủ thuật Alexander) {lean="none: not in Mathlib"}
Cho $D$ là đĩa đơn vị trong mặt phẳng, không có điểm đánh dấu hoặc với điểm đánh dấu $0$. Khi đó $\operatorname{Mod}(D) = 1$.
:::

::: proof
Cho $f$ cố định biên, và trong trường hợp thứ hai cố định cả $0$. Với $0 \leq s < 1$, đặt $f_s(x) = (1 - s) f(\frac{x}{1 - s})$ nếu $|x| \leq 1 - s$, và $f_s(x) = x$ nếu $|x| \geq 1 - s$. Đặt $f_1 = \mathrm{id}$. Mỗi $f_s$ là một phép đồng phôi thuộc cùng loại. Họ này liên tục tại $s = 1$, vì $|f_s(x) - x| \leq 2(1 - s)$.
:::

Thủ thuật của Alexander [@alexander1923] thu mọi chuyển động vào một đĩa nhỏ. Nhờ nó, ta nhận ra các lớp trên những mặt khác qua ảnh của các cung.

::: lemma lem:mcgs-arcs (Các cung quyết định) {lean="none: not in Mathlib"}
Cho $e_1, \dots, e_k$ là các cung nhúng trong $S \setminus P$ có các đầu mút trong $\partial S$. Chúng có thể có đầu mút chung, nhưng không có điểm chung nào khác. Giả sử chúng cắt $S$ thành các đĩa, mỗi đĩa có nhiều nhất một điểm đánh dấu. Cho $f$ là một phép đồng phôi như trong @def:mcgs-group. Nếu mỗi $f(e_j)$ đồng luân với $e_j$ trong $S \setminus P$ với các đầu mút cố định, thì $f$ đẳng luân với ánh xạ đồng nhất.
:::

::: proof
Theo @thm:mcgs-homotopy-isotopy, ta có thể thay đổi $f$ bằng một phép đẳng luân sao cho $f(e_1) = e_1$. Ta cũng có thể làm cho $f$ cố định mỗi điểm của $e_1$. Cắt $S$ dọc theo $e_1$. Ta chứng tỏ rằng $f(e_j)$ và $e_j$, với $j \geq 2$, cũng đồng luân trong mặt đã cắt. Trong phủ phổ dụng của $S \setminus P$, lấy các nâng của $e_j$ và $f(e_j)$ có cùng điểm đầu. Chúng có cùng điểm cuối, và chúng không cắt qua các nâng của $e_1$. Chúng xuất phát về cùng một phía, vì $f$ cố định $e_1$ và bảo toàn định hướng. Vậy chúng nằm trong cùng một mảnh của phủ phổ dụng bị cắt dọc theo các nâng này. Mảnh này đơn liên, và nó phủ một mảnh của mặt đã cắt. Bây giờ ta lặp lại lập luận này với $e_2$, và cứ thế tiếp tục. Cuối cùng, $f$ cố định mọi cung, và @lem:mcgs-alexander áp dụng được cho mỗi đĩa.
:::

::: proposition prop:mcgs-annulus (Hình vành khăn) {lean="none: not in Mathlib"}
Nhóm $\operatorname{Mod}(A)$ là cyclic vô hạn, và phép xoắn $T$ của @eq:mcgs-model-twist sinh ra nó.
:::

::: proof
Cho $f$ cố định $\partial A$. Nó có đúng một nâng $F$ lên dải $\mathbb{R} \times [0, 1]$ với $F(x, 0) = (x, 0)$. Trên đường thẳng trên, $F(x, 1) = (x + n, 1)$ với một số nguyên $n = n(f)$, không đổi qua các phép đẳng luân. Ta có $n(fg) = n(f) + n(g)$ và $n(T) = 1$. Cho $n(f) = 0$, và cho $e = \{ 0 \} \times [0, 1]$. Nâng $F(e)$ có cùng các đầu mút với $e$. Trong dải, ta có thể di chuyển mỗi điểm của $F(e)$ dọc theo một đoạn thẳng đến $e$, nên $f(e)$ và $e$ đồng luân với các đầu mút cố định. Đây chỉ là một phép đồng luân, nhưng $e$ cắt $A$ thành một đĩa, và theo @lem:mcgs-arcs thì $f$ đẳng luân với ánh xạ đồng nhất. Vậy $n$ là một đẳng cấu đến $\mathbb{Z}$.
:::

::: theorem thm:mcgs-torus (Mặt xuyến) {lean="none: not in Mathlib"}
Tác động lên $H_1(\mathbb{T}) = \mathbb{Z}^2$ cho các đẳng cấu từ $\operatorname{Mod}(\mathbb{T})$ và từ $\operatorname{Mod}(\mathbb{T}, 0)$ đến $\mathrm{SL}(2, \mathbb{Z})$. Ở đây $(\mathbb{T}, 0)$ là mặt xuyến với điểm đánh dấu $0$.
:::

::: proof
Một phép đồng phôi bảo toàn định hướng thì bảo toàn số giao đại số. Theo @eq:mcgs-algebraic, các số này là những định thức, sai khác dấu, nên ma trận $f_*$ có định thức $1$. Ngược lại, $M \in \mathrm{SL}(2, \mathbb{Z})$ là một ánh xạ tuyến tính của $\mathbb{R}^2$ với $M\mathbb{Z}^2 = \mathbb{Z}^2$. Nó cho một phép đồng phôi của $\mathbb{T}$ cố định $0$ và tác động như $M$ lên $H_1$. Vậy cả hai ánh xạ đều là toàn ánh.

*Đơn ánh khi không có điểm đánh dấu.* Cho $f_* = 1$. Theo @prop:mcgs-torus-curves, đường cong $f(a)$ đẳng luân với $a$, và các hướng trùng nhau. Vậy ta có thể giả sử rằng $f$ cố định mỗi điểm của $a$. Nó bảo toàn định hướng, nên nó không đổi chỗ hai phía của $a$. Vậy nó cho một phép đồng phôi cố định biên của hình vành khăn thu được khi cắt $\mathbb{T}$ dọc theo $a$. Theo @prop:mcgs-annulus, phép đồng phôi này đẳng luân với một lũy thừa $T^n$. Đường cong $b$ đi ngang qua hình vành khăn một lần, nên $f_*(b) = b \pm na$. Vậy $n = 0$.

*Đơn ánh khi có điểm đánh dấu.* Cho $f(0) = 0$ và $f_* = 1$. Theo trường hợp thứ nhất, có một phép đẳng luân $f_t$ của $\mathbb{T}$ từ $f$ đến $\mathrm{id}$, và phép này có thể di chuyển $0$. Khi đó $g_t(x) = f_t(x) - f_t(0)$ là một phép đẳng luân từ $f$ đến $\mathrm{id}$ với $g_t(0) = 0$.
:::

Tổng quát, các phép đồng phôi đồng luân của một mặt đóng thì đẳng luân với nhau, theo các định lý của Baer và Epstein [@epstein1966].

## Đổi tọa độ

Mọi đường cong cùng loại trông giống nhau, nên thường chỉ cần kiểm tra một mệnh đề cho một đường cong.

::: proposition prop:mcgs-change (Đổi tọa độ) {lean="none: not in Mathlib"}
1. Với hai đường cong không tách, có định hướng $c, c'$ bất kỳ của $S$, có $f \in \operatorname{PMod}(S)$ với $f(c) = c'$.
2. Cho $a, b$ cắt nhau đúng một lần, và cho $a', b'$ cắt nhau đúng một lần. Khi đó có $f \in \operatorname{PMod}(S)$ với $f(a) = a'$ và $f(b) = b'$.
3. Cho $c, c'$ là các đường cong tách. Giả sử các mảnh của $S$ bị cắt dọc theo $c$ và dọc theo $c'$ có cùng các giống và chứa cùng các đường tròn biên và điểm đánh dấu. Khi đó có $f \in \operatorname{PMod}(S)$ với $f(c) = c'$.
:::

::: proof
*Một công cụ.* Cho $X$ và $Y$ là các mặt compact, liên thông, có định hướng và có cùng giống. Khi đó mỗi phép đồng phôi $\partial X \to \partial Y$ phù hợp với các định hướng, cùng với một song ánh giữa các điểm đánh dấu, mở rộng được thành phép đồng phôi $X \to Y$ bảo toàn định hướng. Để thấy điều này, hãy bịt mọi đường tròn bằng các đĩa. Theo @cor:cw-distinct-surfaces, các mặt đóng đồng phôi với nhau, và vì $S_g$ có một phép phản xạ nên ta có thể bảo toàn định hướng. Di chuyển ảnh của các đĩa và các điểm đến những đĩa và điểm đã cho. Trong một vành cổ của mỗi đường tròn, hãy sửa ánh xạ trên đường tròn đó, vì hai phép đồng phôi của một đường tròn bảo toàn hướng của nó thì đẳng luân với nhau.

1. Cho $S$ có giống $g$ và $r$ đường tròn biên. Cắt dọc theo $c$. Mặt đã cắt liên thông với $r + 2$ đường tròn, và đặc trưng Euler của nó vẫn là $2 - 2g - r$. Vậy giống của nó là $g - 1$, và điều tương tự đúng với $c'$. Dùng công cụ với một ánh xạ giữa các đường tròn mới phù hợp với phép dán và biến phía trái của $c$ thành phía trái của $c'$.
2. Một lân cận mỏng của $a \cup b$ là một mặt xuyến có một lỗ. Đặc trưng Euler của nó là $-1$, nên phần còn lại của $S$ có giống $g - 1$ và một đường tròn mới. Nếu ta cắt $S$ dọc theo $a \cup b$, thì đường tròn mới là một hình vuông có các cạnh $a, b, a^{-1}, b^{-1}$. Cho $a$ và $b$ các hướng sao cho $b \cdot a = 1$, và làm tương tự với $a', b'$. Bây giờ dùng công cụ với ánh xạ giữa hai hình vuông phù hợp với các cạnh.
3. Dùng công cụ cho cả hai mảnh.
:::

::: lemma lem:mcgs-partner (Các đường cong cắt một đường cong cho trước) {lean="none: not in Mathlib"}
1. Với một đường cong cốt yếu $a$, có một đường cong $b$ với $i(a, b) = 1$ nếu $a$ không tách, và với $i(a, b) = 2$ nếu $a$ tách.
2. Cho $a$ và $b$ là các đường cong cốt yếu, rời nhau, không đẳng luân với nhau. Khi đó có một đường cong $c$ với $i(a, c) \geq 1$ và $i(b, c) = 0$.
:::

::: proof
1. Nếu $a$ không tách, thì có một đường cong $b$ cắt $a$ đúng một lần, và $a \cdot b = \pm 1$ cho thấy không phép đẳng luân nào khử được giao điểm này. Cho $a$ tách, và cho $X$ là một trong hai mảnh. Nó có giống dương, hoặc nó có ít nhất hai đường tròn biên hoặc điểm đánh dấu ngoài $a$, vì $a$ cốt yếu. Vậy trong $X$ có một cung có các đầu mút trên $a$ không cắt ra một đĩa không có điểm đánh dấu. Hai cung như vậy, mỗi cung ở một phía của $a$, tạo thành một đường cong $b$ có hai giao điểm và không có đa giác hai đỉnh.
2. Cắt $S$ dọc theo $b$, và cho $X$ là mảnh chứa $a$. Trong $X$, đường cong $a$ không tầm thường, và nó không ngoại biên, vì nó không ngoại biên trong $S$ và cũng không đẳng luân với $b$. Theo phần 1, trong $X$ có $c$ căng với $a$ và cắt $a$. Như ta đã thấy sau @lem:mcgs-tight-family, $a$ và $c$ cũng căng với nhau trong $S$.
:::

::: check chk:mcgs-definition
1. Vì sao $-1 \in \mathrm{SL}(2, \mathbb{Z})$ không phải là lớp của ánh xạ đồng nhất, mặc dù $-1$ biến mỗi đường cong của mặt xuyến thành một đường cong đẳng luân với nó?
2. Sai khác các phép đồng phôi, $S_4$ có bao nhiêu loại đường cong tách cốt yếu?
:::
