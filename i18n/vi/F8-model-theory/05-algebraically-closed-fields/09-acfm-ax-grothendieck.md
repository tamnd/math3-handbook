---
title: "Đơn ánh thì là toàn ánh"
source: content/F8-model-theory/05-algebraically-closed-fields/09-acfm-ax-grothendieck.md
source_hash: "6e24e338"
translator: agent
reviewed_by: ""
---

F2 đã chứng minh rằng mỗi ánh xạ đa thức đơn ánh $\mathbb{C}^n \to \mathbb{C}^n$ là toàn ánh (@prop:dfn-ax-grothendieck). Các công cụ của chương này cho ta nhiều hơn. Ánh xạ chỉ cần định nghĩa được, miền xác định của nó có thể là một tập định nghĩa được bất kỳ, và trường có thể là một trường đóng đại số bất kỳ. Đây là **định lý Ax-Grothendieck**. Ở đặc số $0$, ta còn tìm được ánh xạ ngược của một ánh xạ đa thức đơn ánh.

## Định lý

::: theorem thm:acfm-ax-grothendieck (Định lý Ax-Grothendieck)
Cho $K$ là một trường đóng đại số, cho $X \subseteq K^n$ là một tập định nghĩa được, và cho $f \colon X \to X$ là một đơn ánh định nghĩa được. Khi đó $f$ là toàn ánh lên $X$.
:::

Chứng minh đi theo kế hoạch của F2, và phần mới là bước trong các trường hữu hạn. F2 đã dùng tính chất rằng tổng và tích của các phần tử của một trường hữu hạn $F$ nằm trong $F$. Một ánh xạ định nghĩa được không được xây dựng từ các tổng và các tích, nên ta dùng @thm:acfm-closure thay cho tính chất ấy.

::: proof
Cho $\varphi(x, z)$ là một công thức định nghĩa $X$ và $\gamma(x, y, z)$ là một công thức định nghĩa đồ thị của $f$, với các tham số $b$ thay cho $z$. Gọi $\tau$ là câu nói rằng: với mọi $z$, nếu $\gamma(x, y, z)$ là đồ thị của một đơn ánh từ $\varphi(K, z)$ vào $\varphi(K, z)$, thì ánh xạ này là toàn ánh lên $\varphi(K, z)$. Nếu $\tau$ đúng trong $K$, thì mệnh đề trong $\tau$ đúng với $z = b$, và đó là định lý. Ta chỉ ra rằng mỗi trường đóng đại số thỏa mãn $\tau$.

*Bao đóng đại số $\overline{\mathbb{F}_p}$.* Cho $c$ là một giá trị của $z$ sao cho giả thiết của $\tau$ đúng, gọi $g$ là ánh xạ tương ứng và đặt $Y = \varphi(\overline{\mathbb{F}_p}, c)$. Cho $y \in Y$. Theo @prop:aclo-fpbar, $\overline{\mathbb{F}_p}$ là một hợp của các trường hữu hạn, và do đó $c$ và $y$ nằm trong cùng một trường con hữu hạn $F$. Với $a \in Y \cap F^n$, điểm $g(a)$ là $y'$ duy nhất với $\gamma(a, y', c)$, nên các thành phần của $g(a)$ nằm trong $\operatorname{dcl}(F)$. Một trường hữu hạn thì hoàn chỉnh (@thm:sepn-perfect-fields), nên $\operatorname{dcl}(F) = F$ theo phần 3 của @thm:acfm-closure. Vậy $g$ ánh xạ tập hữu hạn $Y \cap F^n$ vào chính nó, và là đơn ánh trên tập ấy. Theo nguyên lý chuồng bồ câu, $g$ ánh xạ $Y \cap F^n$ lên toàn bộ $Y \cap F^n$, và $y$ có một nghịch ảnh.

*Mọi trường đóng đại số.* Với mỗi số nguyên tố $p$, ta có $\overline{\mathbb{F}_p} \models \tau$, và $\operatorname{ACF}_p$ đầy đủ (@cor:acfm-complete). Vậy $\operatorname{ACF}_p \models \tau$ với mỗi $p$, và $\operatorname{ACF}_0 \models \tau$ theo @thm:acfm-lefschetz.
:::

::: example ex:acfm-ax-grothendieck (Các ánh xạ thỏa mãn và không thỏa mãn giả thiết)
1. Ánh xạ $(x, y) \mapsto (x, xy)$ của $K^2$ không là đơn ánh, vì nó đưa mỗi điểm $(0, y)$ đến $(0, 0)$, và cũng không là toàn ánh: theo @ex:acfm-shadows, ảnh của nó là $\{u \neq 0\} \cup \{(0, 0)\}$.
2. Trên $X = \{(x, y) : x \neq 0\}$, cũng ánh xạ ấy là đơn ánh, và đưa $X$ lên toàn bộ $X$, với ánh xạ ngược $(u, v) \mapsto (u, v / u)$ của @ex:acfm-functions. Định lý áp dụng được cho hạn chế này, và ánh xạ ngược không phải là một ánh xạ đa thức.
3. Ánh xạ $x \mapsto x^3$ là đơn ánh trên $\overline{\mathbb{F}_3}$ và không là đơn ánh trên $\overline{\mathbb{F}_p}$ nào khác, theo @ex:acfm-lefschetz-limits. Trên một trường hữu hạn, ánh xạ này là toàn ánh khi và chỉ khi nó là đơn ánh, như @fig:acfm-cubes cho thấy.
:::

::: figure fig:acfm-cubes {fig=f8-acfm-cubes width=0.95}
Ánh xạ $x \mapsto x^3$ trên $\mathbb{F}_5$, $\mathbb{F}_7$ và $\mathbb{F}_{11}$. Trên $\mathbb{F}_5$ và $\mathbb{F}_{11}$, mỗi giá trị có một nghịch ảnh. Trên $\mathbb{F}_7$, các giá trị chỉ là $0$, $1$ và $6$, và bốn phần tử không có nghịch ảnh. Hình vẽ bỏ qua các trường hữu hạn lớn hơn ở mỗi đặc số, mà chứng minh cũng cần đến.
:::

## Ánh xạ ngược

Với một ánh xạ đa thức ở đặc số $0$, ta có thể nói ánh xạ ngược là gì. Ta dùng một kết quả về các đa thức: trên một trường vô hạn $K$, một đa thức $P \in K[x_1, \dots, x_n]$ khác đa thức không thì khác $0$ tại một điểm nào đó. Với $n = 1$, đây là @prop:idom-roots. Với $n > 1$, viết $P = \sum_i P_i x_n^i$ trong đó có một $P_i \neq 0$, chọn $a \in K^{n - 1}$ với $P_i(a) \neq 0$ theo giả thiết quy nạp, và dùng trường hợp $n = 1$ cho $P(a, x_n)$. Vậy một đa thức bằng $0$ tại mỗi điểm của $K^n$ là đa thức không.

::: theorem thm:acfm-inverse (Ánh xạ ngược của một song ánh đa thức)
Cho $K$ là một trường đóng đại số đặc số $0$, và cho $f \colon K^n \to K^n$ là một ánh xạ đa thức đơn ánh. Khi đó $f$ là toàn ánh, và ánh xạ ngược của $f$ là một ánh xạ đa thức.
:::

::: proof
Theo @thm:acfm-ax-grothendieck, $f$ là toàn ánh. Gọi $g$ là ánh xạ ngược, và gọi $k$ là trường con sinh bởi các hệ số của $f$. Đồ thị của $g$ là $\{(y, x) : f(x) = y\}$, nên $g$ định nghĩa được trên $k$. Cố định $j \leq n$. Theo @thm:acfm-functions, với $e = 0$ ở đặc số $0$, có các mảnh rời nhau $X_1, \dots, X_s$ có hợp là $K^n$, và các đa thức $P_i$ và $Q_i$ sao cho $Q_i \neq 0$ trên $X_i$ và $g_j = P_i / Q_i$ trên $X_i$.

*Có một mảnh chứa một tập $\{h \neq 0\}$ với $h \neq 0$.* Mỗi mảnh là một hợp hữu hạn của các tập $Z(f_1, \dots, f_r) \cap \{h \neq 0\}$. Giả sử không mảnh nào chứa một tập $\{h \neq 0\}$ với $h \neq 0$. Khi đó mỗi tập trong hợp hoặc có một $f_l \neq 0$, hoặc là $\{h \neq 0\}$ với $h = 0$, tức là tập rỗng. Vậy $K^n$ là tập con của hợp của các tập không điểm của các đa thức $f_l$ khác đa thức không này. Khi đó tích của chúng là một đa thức khác đa thức không và bằng $0$ trên $K^n$, điều này không thể xảy ra. Vậy có một mảnh $X_i$ chứa một tập $\{h \neq 0\}$ với $h \neq 0$. Đặt $P = P_i$ và $Q = Q_i$. Khi đó $Q \neq 0$.

*Một đồng nhất thức đa thức.* Nếu $h(f(x)) \neq 0$, thì $f(x) \in X_i$, và $x_j = g_j(f(x)) = P(f(x)) / Q(f(x))$. Vậy
$$ x_j \, Q(f(x)) \, h(f(x)) = P(f(x)) \, h(f(x)) $$
với mọi $x \in K^n$, vì cả hai vế bằng $0$ nếu $h(f(x)) = 0$. Cả hai vế là các đa thức theo $x$, nên chúng bằng nhau như hai đa thức. Vì $f$ là toàn ánh và $h$ khác $0$ tại một điểm nào đó, $h \circ f$ không phải là đa thức không. Ta giản ước đa thức này trong miền nguyên $K[x]$ và được $x_j \, Q(f(x)) = P(f(x))$.

*Đa thức $Q$ là một hằng số.* Trong UFD $K[y]$ (@cor:pring-z-ufd), gọi $c$ là một ước chung lớn nhất của $P$ và $Q$. Khi đó $c \circ f \neq 0$ như trên, và ta có thể giản ước nó. Vậy ta có thể giả sử rằng $P$ và $Q$ không có nhân tử nguyên tố chung. Nếu $Q(y) = 0$, viết $y = f(x)$. Khi đó $P(y) = x_j Q(y) = 0$. Vậy $P$ bằng $0$ trên tập không điểm của $Q$. Giả sử $Q$ không phải là một hằng số, và cho $\pi$ là một nhân tử nguyên tố của $Q$. Khi đó $P$ bằng $0$ trên tập không điểm của iđêan $(\pi)$, và $P^m \in (\pi)$ với một $m$ nào đó theo phần 2 của @thm:acfm-nullstellensatz. Các phần tử bất khả quy của một UFD là nguyên tố (@prop:ufd-ufd-irreducible-prime), nên $\pi$ chia hết $P$. Điều này mâu thuẫn với cách chọn $P$ và $Q$.

Vậy $Q$ là một hằng số khác $0$, và $x_j = (P / Q)(f(x))$ với mọi $x$. Vì $f$ là toàn ánh, $g_j = P / Q$ là một đa thức.
:::

Phát biểu này sai ở đặc số $p$. Ánh xạ Frobenius $x \mapsto x^p$ là một ánh xạ đa thức đơn ánh của $\overline{\mathbb{F}_p}$. Theo @ex:acfm-functions, ánh xạ ngược $x \mapsto x^{1/p}$ của nó không phải là một đa thức. Định lý của Mục 5.6 với $e > 0$ cho ta dạng đúng ở đặc số $p$, và @exr:acfm-inverse-p yêu cầu tìm dạng này.

::: check chk:acfm-ax-grothendieck
1. Chỉ ra rằng $(x, y) \mapsto (x, y + x^2)$ là một song ánh của $\mathbb{C}^2$, và tìm ánh xạ ngược của nó.
2. Chứng minh của @thm:acfm-ax-grothendieck dùng tính hoàn chỉnh của trường hữu hạn $F$ ở chỗ nào?
3. Với những $q \in \{4, 8, 9, 13, 16\}$ nào thì $x \mapsto x^3$ là một song ánh của $\mathbb{F}_q$?
:::
