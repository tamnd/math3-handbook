---
title: "Dựng lại cả hai phía"
source: content/A14-lattices-universal-algebra/04-priestley-duality/04-prd-recover.md
source_hash: "4832844d"
translator: agent
reviewed_by: ""
---

Dàn và không gian xác định lẫn nhau. Một bổ đề chứa các lập luận về tính compact cho cả hai chiều, và @fig:prd-compactness vẽ hai bước của bổ đề đó.

::: lemma lem:prd-separate (Tách các tập đóng) {lean="none: Mathlib has exists_isClopen_upper_of_not_le at commit fc4f59e577f and no form of this lemma; the tie waits for Math3/A14/Ch04Priestley.lean"}
Cho $X$ là một không gian Priestley. Cho $\mathcal{U}$ là một tập các tập trên vừa mở vừa đóng của $X$, chứa $\varnothing$ và $X$, và đóng đối với hợp hữu hạn và giao hữu hạn. Giả sử với mọi $x \not\le y$, có một $U \in \mathcal{U}$ chứa $x$ và không chứa $y$. Cho $A$ và $B$ là hai tập con đóng của $X$ sao cho $a \not\le b$ với mọi $a \in A$ và $b \in B$. Khi đó có một $U \in \mathcal{U}$ với $A \subseteq U$ và $U \cap B = \varnothing$.
:::

::: proof
Nếu $A = \varnothing$, lấy $U = \varnothing$. Nếu $B = \varnothing$, lấy $U = X$. Giả sử cả hai tập đều khác rỗng. Các tập $A$ và $B$ compact theo @thm:tcpt-closed-subset.

Cố định $b \in B$. Với mỗi $a \in A$, ta có $a \not\le b$, nên có một $U_a \in \mathcal{U}$ chứa $a$ và không chứa $b$. Các tập mở này phủ $A$, nên hữu hạn tập trong số chúng phủ $A$. Hợp $V_b$ của các tập đó nằm trong $\mathcal{U}$, chứa $A$ và không chứa $b$.

Các tập mở $X \setminus V_b$ với $b \in B$ phủ $B$. Vậy hữu hạn tập trong số chúng, ứng với $b_1, \dots, b_m$, phủ $B$. Khi đó $U = V_{b_1} \cap \dots \cap V_{b_m}$ nằm trong $\mathcal{U}$ và chứa $A$. Mỗi điểm $b \in B$ nằm ngoài ít nhất một tập $V_{b_i}$, nên $U \cap B = \varnothing$.
:::

::: figure fig:prd-compactness {fig=a14-prd-compactness width=0.85}
Hai lần dùng tính compact. Bên trái: với một điểm $b \in B$, hữu hạn tập trên vừa mở vừa đóng phủ $A$ và không chứa $b$, và hợp của chúng là $V_b$. Bên phải: hữu hạn tập $V_{b_i}$ có giao $U$ chứa $A$ và rời nhau với $B$.
:::

::: corollary cor:prd-clopen-basis (Tập trên đóng và tập trên mở) {lean="none: Mathlib has exists_isClopen_upper_of_not_le at commit fc4f59e577f and no form of this result; the tie waits for Math3/A14/Ch04Priestley.lean"}
Cho $X$ là một không gian Priestley.

1. Mỗi tập trên đóng của $X$ là giao của các tập trên vừa mở vừa đóng chứa nó.
2. Mỗi tập trên mở của $X$ là hợp của các tập trên vừa mở vừa đóng nằm trong nó.
:::

::: proof
Tập $\operatorname{ClopUp} X$ chứa $\varnothing$ và $X$, và nó đóng đối với hợp hữu hạn và giao hữu hạn. Theo @def:prd-priestley-space, nó thỏa mãn giả thiết tách của @lem:prd-separate. Các điểm là tập đóng, vì $X$ là Hausdorff (@prop:prd-hausdorff).

(1) Cho $Z$ là một tập trên đóng và $y \notin Z$. Nếu $z \in Z$ và $z \le y$, thì $y \in Z$, vì $Z$ là một tập trên. Vậy $z \not\le y$ với mọi $z \in Z$. Bổ đề với $A = Z$ và $B = \{y\}$ cho một tập trên vừa mở vừa đóng chứa $Z$ và không chứa $y$.

(2) Cho $O$ là một tập trên mở và $x \in O$. Nếu $x \le b$, thì $b \in O$. Vậy $x \not\le b$ với mọi $b$ trong tập đóng $X \setminus O$. Bổ đề với $A = \{x\}$ và $B = X \setminus O$ cho một tập trên vừa mở vừa đóng $U$ với $x \in U \subseteq O$.
:::

Với một không gian Priestley $X$ và $x \in X$, đặt
$$ \varepsilon(x) = \{U \in \operatorname{ClopUp} X : x \in U\} . $$ {#eq:prd-epsilon}

::: theorem thm:prd-recover (Dựng lại cả hai phía) {lean="none: Mathlib has PriestleySpace and Order.PFilter at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch04Priestley.lean"}
1. Cho $L$ là một dàn phân phối bị chặn. Ánh xạ $a \mapsto \widehat{a}$ là một đẳng cấu từ $L$ lên $\operatorname{ClopUp} X(L)$.
2. Cho $X$ là một không gian Priestley. Với mỗi $x \in X$, tập $\varepsilon(x)$ là một lọc nguyên tố của $\operatorname{ClopUp} X$. Ánh xạ $\varepsilon$ là một phép đồng phôi và là một đẳng cấu thứ tự từ $X$ lên $X(\operatorname{ClopUp} X)$. Với mỗi $U \in \operatorname{ClopUp} X$, ảnh $\varepsilon(U)$ là $\widehat{U}$.
:::

Phần 1 cần biết rằng mỗi tập trên vừa mở vừa đóng của $X(L)$ là một tập $\widehat{a}$, và @lem:prd-separate cho điều này. Phần 2 cần biết rằng mỗi lọc nguyên tố của $\operatorname{ClopUp} X$ đến từ một điểm, và tính compact phát biểu bằng các tập đóng cho điều này.

::: proof
(1) Theo @thm:prd-dual-space (2), ánh xạ này là một đồng cấu bị chặn vào $\operatorname{ClopUp} X(L)$. Cho $a \ne b$, chẳng hạn $a \not\le b$. Theo nhận xét sau @thm:mdi-prime-ideal, có một lọc nguyên tố chứa $a$ và không chứa $b$, nên $\widehat{a} \ne \widehat{b}$. Vậy ánh xạ này là đơn ánh.

Ánh xạ này là toàn ánh. Cho $U$ là một tập trên vừa mở vừa đóng của $X(L)$, và cho $\mathcal{U}$ là tập các tập $\widehat{a}$. Theo @thm:prd-dual-space và chứng minh của nó, $\mathcal{U}$ thỏa mãn các giả thiết của @lem:prd-separate. Đặt $A = U$ và $B = X(L) \setminus U$, đây là hai tập đóng. Nếu $F \in A$ và $G \in B$, thì $F \not\subseteq G$, vì $U$ là một tập trên. Vậy bổ đề cho một $a$ với $U \subseteq \widehat{a}$ và $\widehat{a} \cap B = \varnothing$, tức là $\widehat{a} = U$.

(2) Tập $\varepsilon(x)$ chứa $X$, và nó là một tập trên đóng đối với phép giao. Nó không chứa $\varnothing$. Nếu $x \in U \cup V$, thì $x \in U$ hoặc $x \in V$. Vậy $\varepsilon(x)$ là một lọc nguyên tố.

Nếu $x \le y$, thì mỗi tập trên chứa $x$ đều chứa $y$, nên $\varepsilon(x) \subseteq \varepsilon(y)$. Nếu $x \not\le y$, định nghĩa không gian Priestley cho một $U \in \varepsilon(x) \setminus \varepsilon(y)$. Vậy $x \le y$ khi và chỉ khi $\varepsilon(x) \subseteq \varepsilon(y)$, và $\varepsilon$ là đơn ánh theo tính phản đối xứng.

Với $U \in \operatorname{ClopUp} X$, ta có $\varepsilon^{-1}(\widehat{U}) = U$, và ảnh ngược của phần bù của $\widehat{U}$ là $X \setminus U$. Các tập này mở, nên $\varepsilon$ liên tục theo @prop:tmap-subbasis-test.

Cho $H$ là một lọc nguyên tố của $\operatorname{ClopUp} X$. Cho $\mathcal{K}$ là họ các tập đóng $U$ với $U \in H$ và $X \setminus V$ với $V \notin H$. Lấy $U_1, \dots, U_m \in H$ và $V_1, \dots, V_n \notin H$. Khi đó $U = U_1 \cap \dots \cap U_m$ nằm trong $H$, với $U = X$ khi $m = 0$. Vì $H$ là nguyên tố, $V = V_1 \cup \dots \cup V_n$ không nằm trong $H$, với $V = \varnothing$ khi $n = 0$. Nếu $U \setminus V$ rỗng, thì $U \subseteq V$, nên $V$ nằm trong $H$, vô lý. Vậy $\mathcal{K}$ có tính chất giao hữu hạn. Theo @thm:tcpt-fip, có một điểm $x$ nằm trong mỗi thành viên của $\mathcal{K}$. Khi đó $H \subseteq \varepsilon(x)$, và không tập $V \notin H$ nào chứa $x$. Vậy $\varepsilon(x) = H$, và $\varepsilon$ là toàn ánh.

Không gian $X$ compact, và $X(\operatorname{ClopUp} X)$ là Hausdorff theo @thm:prd-dual-space và @prop:prd-hausdorff. Vậy song ánh liên tục $\varepsilon$ là một phép đồng phôi theo @thm:tcpt-homeomorphism. Cuối cùng, $\varepsilon(x) \in \widehat{U}$ khi và chỉ khi $x \in U$, và $\varepsilon$ là toàn ánh, nên $\varepsilon(U) = \widehat{U}$.
:::

Vậy, sai khác một đẳng cấu, các dàn phân phối bị chặn là các dàn $\operatorname{ClopUp} X$ của các không gian Priestley. Các không gian Priestley là các không gian đối ngẫu $X(L)$.

Các chứng minh dùng tiên đề chọn theo hai cách. Định lý iđêan nguyên tố (@thm:mdi-prime-ideal) cho các lọc nguyên tố trong phần 1, trong @thm:prd-maps (4), @prop:prd-filters và @thm:prd-esakia. Định lý Tychonoff làm cho $2^L$ và $2^S$ compact trong @thm:prd-dual-space và @ex:prd-cube. Khi các thừa số là Hausdorff, chứng minh của định lý này chỉ dùng bổ đề siêu lọc (@sec:tych-proof), và G1 ghi chú rằng bổ đề này yếu hơn tiên đề chọn (@sec:tych-choice). Cornish ghi chú rằng chứng minh của ông về đẳng cấu giữa các phạm trù, tức Định lý 2.3 của ông, dựa trên hai lần áp dụng tiên đề chọn [@cornish1975, p. 331].

::: check chk:prd-recover

1. Cho $X = \{x, y\}$ với tôpô rời rạc và $x < y$. Tìm $\varepsilon(x)$ và $\varepsilon(y)$.
2. Trong @ex:prd-omega-dual, chứng minh rằng tập $N$ không phải là tập $\widehat{c}$ nào, mà không dùng @thm:prd-recover.
:::
