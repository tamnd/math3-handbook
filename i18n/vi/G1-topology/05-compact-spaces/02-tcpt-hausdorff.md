---
title: Không gian Hausdorff và tập compact
source: content/G1-topology/05-compact-spaces/02-tcpt-hausdorff.md
source_hash: "30f72850"
translator: agent
reviewed_by: ""
---

Trong một không gian mêtric, hai điểm khác nhau $x$ và $y$ nằm trong hai hình cầu rời nhau bán kính $d(x, y)/2$. Nhiều chứng minh về không gian mêtric compact dùng sự kiện này, và một không gian tôpô có thể không có nó.

::: definition def:tcpt-hausdorff (Không gian Hausdorff)
Một không gian tôpô $X$ là một **không gian Hausdorff** khi với hai điểm khác nhau bất kỳ $x$ và $y$ của $X$ có các tập mở rời nhau $U$ và $V$ với $x \in U$ và $y \in V$.
:::

::: lean def:tcpt-hausdorff
:::

Mỗi không gian mêtric là một không gian Hausdorff, và mỗi không gian con của một không gian Hausdorff cũng vậy. Đường thẳng Sorgenfrey là một không gian Hausdorff, vì tôpô của nó mịn hơn tôpô thông thường của $\mathbb{R}$. Các không gian sau không phải là không gian Hausdorff:

- một không gian thô có từ hai điểm trở lên, và không gian Sierpiński;
- một tập vô hạn với tôpô đối hữu hạn, vì hai tập mở khác rỗng bất kỳ đều giao nhau;
- đường thẳng có hai gốc của @prop:spq-two-origins.

::: proposition prop:tcpt-unique-limits (Giới hạn là duy nhất)
Trong một không gian Hausdorff, một dãy có nhiều nhất một giới hạn.
:::

::: proof
Cho $x_n \to x$ và $x_n \to y$ với $x \ne y$. Lấy các tập mở rời nhau $U \ni x$ và $V \ni y$. Với $n$ lớn, điểm $x_n$ nằm trong $U$ và trong $V$, điều này không thể xảy ra.
:::

::: lean prop:tcpt-unique-limits
:::

Chiều ngược lại sai. Một tập không đếm được với tôpô đối đếm được không phải là không gian Hausdorff, vì hai tập mở khác rỗng bất kỳ đều giao nhau. Nhưng một dãy hội tụ trong nó chỉ khi dãy là hằng kể từ một chỉ số nào đó (@prop:tsp-cocountable-sequences), nên dãy có nhiều nhất một giới hạn.

Bây giờ ta chứng minh các sự kiện làm cho tập compact trở nên hữu ích. Sự kiện đầu tiên không cần tính chất tách nào.

::: theorem thm:tcpt-closed-subset (Tập con đóng)
Một tập con đóng $F$ của một không gian compact $X$ là compact.
:::

::: proof
Cho $\mathcal{U}$ là một họ các tập mở của $X$ có hợp chứa $F$. Thêm tập mở $X \setminus F$ vào họ. Ta được một phủ mở của $X$, phủ này có một phủ con hữu hạn. Các tập của $\mathcal{U}$ trong phủ con đó phủ $F$.
:::

::: lean thm:tcpt-closed-subset
:::

::: theorem thm:tcpt-compact-closed (Tập compact là đóng)
Cho $X$ là một không gian Hausdorff, cho $K \subseteq X$ là compact, và cho $x \in X \setminus K$. Khi đó có các tập mở rời nhau $U \supseteq K$ và $V \ni x$. Nói riêng, $K$ là đóng.
:::

::: proof
Với mỗi $y \in K$ lấy các tập mở rời nhau $U_y \ni y$ và $V_y \ni x$. Các tập $U_y$ phủ $K$, nên hữu hạn tập trong số đó, $U_{y_1}, \dots, U_{y_n}$, phủ $K$. Cho $U$ là hợp của chúng và $V = V_{y_1} \cap \dots \cap V_{y_n}$. Khi đó $U$ và $V$ là mở, $K \subseteq U$, $x \in V$, và $U \cap V = \varnothing$. Vậy mỗi điểm ở ngoài $K$ có một tập mở chứa nó không giao với $K$, và $X \setminus K$ là mở.
:::

::: lean thm:tcpt-compact-closed
:::

@fig:tcpt-separate minh họa chứng minh. Không có tính chất Hausdorff thì định lý sai: trong một không gian đối hữu hạn vô hạn, mỗi tập con là compact, nhưng chỉ các tập con hữu hạn và toàn không gian là đóng.

::: figure fig:tcpt-separate {fig=g1-tcpt-separate width=0.8}
Một tập compact $K$ và một điểm $x$ ở ngoài nó. Mỗi điểm $y_i$ của $K$ có một tập mở $U_i$ không giao với một tập mở $V_i$ chứa $x$. Ba tập $U_i$ phủ $K$, và giao của ba tập $V_i$ là tập được tô chứa $x$.
:::

::: theorem thm:tcpt-image (Ảnh liên tục)
Cho $f \colon X \to Y$ liên tục và cho $K \subseteq X$ là compact. Khi đó $f(K)$ là compact.
:::

::: proof
Cho $\mathcal{V}$ là một họ các tập mở của $Y$ có hợp chứa $f(K)$. Các nghịch ảnh $f^{-1}(V)$ với $V \in \mathcal{V}$ là mở, và hợp của chúng chứa $K$. Hữu hạn nghịch ảnh trong số đó, $f^{-1}(V_1), \dots, f^{-1}(V_n)$, chứa $K$. Khi đó $V_1, \dots, V_n$ chứa $f(K)$.
:::

::: lean thm:tcpt-image
:::

Vì vậy một ánh xạ liên tục từ một không gian compact vào $\mathbb{R}$ là bị chặn và có một giá trị lớn nhất và một giá trị nhỏ nhất, như trong @thm:mcont-extreme-value. Ảnh của nó là một tập con compact của $\mathbb{R}$, nên đóng và bị chặn. Ba định lý trên cho ta kết quả tiếp theo, mà N3 đã chứng minh cho không gian mêtric ở @thm:mcont-compact-bijection.

::: theorem thm:tcpt-homeomorphism (Song ánh từ một không gian compact)
Cho $X$ là compact, cho $Y$ là một không gian Hausdorff, và cho $f \colon X \to Y$ liên tục. Khi đó $f$ là một ánh xạ đóng. Nếu $f$ là một song ánh thì nó là một phép đồng phôi.
:::

::: proof
Cho $F \subseteq X$ là đóng. Khi đó $F$ là compact theo @thm:tcpt-closed-subset, nên $f(F)$ là compact theo @thm:tcpt-image, và là đóng theo @thm:tcpt-compact-closed. Nếu $f$ là một song ánh thì ánh xạ ngược $g$ thỏa mãn $g^{-1}(F) = f(F)$ với mỗi tập đóng $F$. Vậy $g$ liên tục, và $f$ là một phép đồng phôi.
:::

::: lean thm:tcpt-homeomorphism
:::

Định lý này là một cách thường dùng để chứng minh hai không gian đồng phôi. Ví dụ, ánh xạ $[0, 1] \to S^1$ với $t \mapsto (\cos 2\pi t, \sin 2\pi t)$ dán $0$ với $1$, và nó cho một song ánh liên tục từ thương $[0, 1]/\{0, 1\}$ lên $S^1$. Thương là compact vì là ảnh liên tục của $[0, 1]$, và $S^1$ là một không gian Hausdorff, nên hai không gian đồng phôi. Cả hai điều kiện đều cần. Ánh xạ đồng nhất từ $[0, 1]$ với tôpô rời rạc vào $[0, 1]$ với tôpô thông thường là một song ánh liên tục lên một không gian Hausdorff. Nó không phải là phép đồng phôi, vì không gian rời rạc đó không compact.

::: check chk:tcpt-hausdorff
1. Những không gian nào sau đây là không gian Hausdorff: $\mathbb{Q}$, không gian Sierpiński, $\mathbb{R}$ với tôpô đối đếm được?
2. Trong đường thẳng có hai gốc $L$, chứng minh rằng tập $K = q([-1, 1] \times \{ 1 \})$ là compact và $0_2$ nằm trong bao đóng của nó. Vậy $K$ không đóng.
3. Tìm một song ánh liên tục từ $[0, 1)$ lên $S^1$. Vì sao @thm:tcpt-homeomorphism không áp dụng được?
:::
