---
title: Lưới và bộ lọc là một lý thuyết
source: content/G1-topology/08-filters-nets/04-fil-nets-filters.md
source_hash: "6a9d286a"
translator: agent
reviewed_by: ""
---

Hai mục trước đã chứng minh cùng các định lý hai lần. Mục này cho thấy lý do: mỗi lưới cho một bộ lọc, mỗi bộ lọc cho một lưới, và hai đối tượng này có cùng các giới hạn và cùng các điểm tụ.

*Bộ lọc của một lưới.* Cho $(x_d)_{d \in D}$ là một lưới trong $X$. Các *phần đuôi* của nó là các tập $T_d = \{ x_e : e \ge d \}$. Chúng khác rỗng, và nếu $f$ là một cận trên của $d$ và $d'$ thì $T_d \cap T_{d'} \supseteq T_f$. Vậy các phần đuôi tạo thành một cơ sở lọc, và bộ lọc của nó là *bộ lọc các phần đuôi* của lưới. Một tập $A$ thuộc bộ lọc này khi và chỉ khi $A$ chứa một phần đuôi, tức là khi lưới cuối cùng nằm trong $A$. @fig:fil-tails cho thấy các phần đuôi của một dãy trong mặt phẳng.

::: figure fig:fil-tails {fig=g1-fil-tails width=0.85}
Các phần đuôi của dãy $x_n = (1/n) (\cos n, \sin n)$, dãy này xoắn ốc vào gốc tọa độ. Các phần đuôi $T_1$, $T_3$ và $T_6$ được vẽ với sắc độ đậm dần từ ngoài vào trong, mỗi phần đuôi cùng với bao lồi của nó. Mỗi phần đuôi chứa phần đuôi tiếp theo, và mỗi đĩa quanh gốc tọa độ chứa một phần đuôi; đĩa nét đứt chứa $T_6$.
:::

*Lưới của một bộ lọc.* Cho $\mathcal{F}$ là một bộ lọc trên $X$. Cho $D_{\mathcal{F}}$ là tập các cặp $(x, A)$ với $A \in \mathcal{F}$ và $x \in A$, và đặt $(x, A) \le (y, B)$ khi $B \subseteq A$. Quan hệ này phản xạ và bắc cầu. Hai cặp $(x, A)$ và $(y, B)$ có một cận trên $(z, A \cap B)$, với $z$ bất kỳ trong tập $A \cap B$, tập này khác rỗng. Vậy $D_{\mathcal{F}}$ là một tập định hướng. *Lưới của* $\mathcal{F}$ là lưới $x_{(x, A)} = x$ có chỉ số trong $D_{\mathcal{F}}$. Chỉ số của nó mang một điểm và một tập lớn chứa điểm đó, và một chỉ số đứng sau có tập lớn nhỏ hơn.

::: theorem thm:fil-nets-filters (Lưới và bộ lọc) {lean="none: thư viện này chỉ có lọc của một lưới, chưa có lưới của một lọc"}
1. Một lưới hội tụ tới $x$ khi và chỉ khi bộ lọc các phần đuôi của nó hội tụ tới $x$, và $x$ là một điểm tụ của lưới khi và chỉ khi nó là một điểm tụ của bộ lọc các phần đuôi của lưới.
2. Bộ lọc các phần đuôi của lưới của một bộ lọc $\mathcal{F}$ là $\mathcal{F}$.
3. Một bộ lọc hội tụ tới $x$ khi và chỉ khi lưới của nó hội tụ tới $x$, và hai đối tượng này có cùng các điểm tụ.
4. Bộ lọc các phần đuôi của một lưới con chứa bộ lọc các phần đuôi của lưới.
:::

::: proof
1. Lưới hội tụ tới $x$ khi nó cuối cùng nằm trong mỗi $N \in \mathcal{N}(x)$, tức là khi mỗi $N$ thuộc bộ lọc các phần đuôi. Lưới có điểm tụ $x$ khi mỗi $N$ gặp mỗi phần đuôi $T_d$. Mỗi phần tử của bộ lọc chứa một phần đuôi, nên điều này đúng khi và chỉ khi mỗi $N$ gặp mỗi phần tử của bộ lọc.

2. Phần đuôi của lưới của $\mathcal{F}$ tại chỉ số $(x, A)$ là tập các điểm $y$ với $y \in B \subseteq A$ cho một $B \in \mathcal{F}$ nào đó. Với $B = A$, nó bằng $A$. Vậy các phần đuôi chính là các phần tử của $\mathcal{F}$, và chúng sinh ra $\mathcal{F}$.

3. Điều này suy ra từ các phần 1 và 2.

4. Đây là @exr:fil-nets-filters-proof.
:::

Vậy hai ngôn ngữ nói cùng những điều, và mỗi định lý trong ngôn ngữ này có một chứng minh trong ngôn ngữ kia. @fig:fil-correspondence vẽ hai ánh xạ giữa chúng. Ánh xạ từ bộ lọc sang lưới rồi quay lại cho cùng bộ lọc, theo phần 2. Ánh xạ từ lưới sang bộ lọc rồi quay lại cho một lưới mới, với các chỉ số mới, có cùng bộ lọc các phần đuôi và do đó cùng các giới hạn.

::: figure fig:fil-correspondence {fig=g1-fil-correspondence width=0.9}
Hai ánh xạ giữa lưới và bộ lọc. Một lưới đi tới bộ lọc các phần đuôi của nó, và một bộ lọc đi tới lưới của nó, có chỉ số là các cặp $(x, A)$ với $x \in A \in \mathcal{F}$. Từ bộ lọc sang lưới rồi quay lại là ánh xạ đồng nhất. Từ lưới sang bộ lọc rồi quay lại cho một lưới có cùng bộ lọc các phần đuôi.
:::

Bảng sau liệt kê các từ của hai ngôn ngữ, cho một lưới $(x_d)_{d \in D}$ và bộ lọc các phần đuôi $\mathcal{F}$ của nó.

| Lưới | Bộ lọc |
| --- | --- |
| lưới cuối cùng nằm trong $A$ | $A \in \mathcal{F}$ |
| lưới thường xuyên nằm trong $A$ | $A$ gặp mỗi phần tử của $\mathcal{F}$ |
| $x_d \to x$ | $\mathcal{N}(x) \subseteq \mathcal{F}$ |
| $x$ là một điểm tụ | $x \in \overline{A}$ với mỗi $A \in \mathcal{F}$ |
| một lưới con | một bộ lọc mịn hơn |
| lưới $(f(x_d))$ | bộ lọc ảnh $f(\mathcal{F})$ |
| một lưới phổ dụng (@sec:fil-ultrafilters) | một siêu lọc |

Mỗi ngôn ngữ có công dụng riêng. Lưới trông giống dãy, nên một chứng minh từ N3 thường trở thành một chứng minh bằng lưới khi đọc $n$ thành $d$. Bộ lọc là các tập con của $\mathcal{P}(X)$, nên các bộ lọc trên $X$ tạo thành một tập, sắp theo quan hệ bao hàm, và bổ đề Zorn tìm ra các bộ lọc tối đại. Các lưới trong $X$ không tạo thành một tập, vì tập chỉ số của chúng có thể lớn tùy ý. Bộ lọc cũng cần ít phép chọn hơn: @thm:fil-closure-nets đã chọn một điểm trong mỗi lân cận, còn phần 1 của @thm:fil-closure-filters không chọn gì cả. Vì những lý do này, Bourbaki, và sau đó là Mathlib, lấy bộ lọc làm ngôn ngữ của giới hạn, trong khi nhiều nhà giải tích dùng lưới.

::: check chk:fil-nets-filters
1. Bộ lọc các phần đuôi của lưới $(\alpha)_{\alpha < \omega_1}$ trong $[0, \omega_1]$ là gì? Nó có hội tụ không?
2. Tìm bộ lọc các phần đuôi của một lưới là hằng kể từ một chỉ số nào đó, với giá trị $a$.
3. Cho $\mathcal{F} = \mathcal{N}(0)$ trong $\mathbb{R}$. Cho một chỉ số của lưới của $\mathcal{F}$ đứng sau chỉ số $(1, (-2, 2))$.
:::
