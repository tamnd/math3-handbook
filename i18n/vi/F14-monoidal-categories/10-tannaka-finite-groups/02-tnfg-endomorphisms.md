---
title: "Các tự đồng cấu của hàm tử quên"
source: content/F14-monoidal-categories/10-tannaka-finite-groups/02-tnfg-endomorphisms.md
source_hash: "d58aa2d9"
translator: agent
reviewed_by: ""
---

Với $\mathbb{Z}/2$, các họ tự nhiên là các cặp $(a, b)$. Làm thế nào để tìm tất cả các họ tự nhiên cho một nhóm và một trường mà ta không biết các biểu diễn bất khả quy?

Cho $G$ là một nhóm hữu hạn và $K$ là một trường có đặc số tùy ý. Như trong @sec:mnct-examples, $\operatorname{Rep}_K(G)$ là phạm trù các biểu diễn của $G$ trên các $K$-không gian hữu hạn chiều. Cho $\omega \colon \operatorname{Rep}_K(G) \to \mathsf{Vect}_K$ là hàm tử quên. Ta thường viết $V$ cho không gian $\omega(V)$ của nó. Một họ thỏa mãn @eq:tnfg-natural là một phép biến đổi tự nhiên $\theta \colon \omega \Rightarrow \omega$. Các phép biến đổi này lập thành một đại số $\operatorname{End}(\omega)$ trên $K$, với phép nhân là phép hợp thành.

## Một giá trị quyết định mọi giá trị khác

Biểu diễn chính quy $K[G]$ chứa phần tử 1, và từ đó ta đi tới được mỗi vectơ $v \in V$: ánh xạ
$$ r_v \colon K[G] \to V , \qquad r_v(a) = av $$ {#eq:tnfg-orbit-map}
là một ánh xạ giữa các biểu diễn, vì $r_v(ga) = g \, r_v(a)$.

::: theorem thm:tnfg-end (Các tự đồng cấu tự nhiên của hàm tử quên)
Cho $G$ là một nhóm hữu hạn và $K$ là một trường. Ánh xạ $K[G] \to \operatorname{End}(\omega)$ đưa $a$ đến họ $\theta_V(v) = av$ là một đẳng cấu đại số. Nghịch đảo của nó đưa $\theta$ đến $\theta_{K[G]}(1)$.
:::

::: proof
Họ của $a$ là tự nhiên, vì các ánh xạ giữa các biểu diễn là các ánh xạ giữa các $K[G]$-môđun (@thm:rgal-modules). Tích $ab$ tác động như hợp thành, nên ta có một đồng cấu đại số. Đồng cấu này là đơn ánh, vì họ của $a$ đưa $1 \in K[G]$ đến $a$.

Bây giờ cho $\theta \in \operatorname{End}(\omega)$, và đặt $a = \theta_{K[G]}(1)$. Lấy một biểu diễn $V$ và một vectơ $v \in V$. Theo @eq:tnfg-natural cho $r_v$ (@fig:tnfg-evaluate),
$$ \theta_V(v) = \theta_V(r_v(1)) = r_v(\theta_{K[G]}(1)) = r_v(a) = av . $$ {#eq:tnfg-evaluate}
Vậy $\theta$ là họ của $a$.
:::

::: figure fig:tnfg-evaluate {fig=f14-tnfg-evaluate width=0.95}
Một giá trị quyết định cả họ. Bên trái: hình vuông tự nhiên cho ánh xạ $r_v$. Bên phải: phần tử $1$ đi qua hình vuông theo cả hai đường, và góc dưới bên phải nói rằng $\theta_V(v) = av$.
:::

Đây là một dạng của [[yoneda-lemma|bổ đề Yoneda]]: các ánh xạ $v \mapsto r_v$ là một đẳng cấu $\omega(V) \cong \operatorname{Hom}(K[G], V)$, nên biểu diễn chính quy biểu diễn hàm tử $\omega$. Chứng minh cần giả thiết $G$ hữu hạn: với một nhóm vô hạn, $K[G]$ không phải là một vật của $\operatorname{Rep}_K(G)$.

Với một đại số hữu hạn chiều $A$, gọi $\mathsf{mod}_A$ là phạm trù các $A$-môđun trái hữu hạn chiều.

::: corollary cor:tnfg-end-algebra (Trường hợp của một đại số)
Cho $A$ là một đại số hữu hạn chiều trên $K$ và $\omega \colon \mathsf{mod}_A \to \mathsf{Vect}_K$ là hàm tử quên. Khi đó $A \to \operatorname{End}(\omega)$, $a \mapsto (v \mapsto av)$, là một đẳng cấu đại số.
:::

::: proof
Thay $K[G]$ bằng môđun trái $A$ trong chứng minh của @thm:tnfg-end.
:::

Vậy các môđun trên $A$ cùng với $\omega$ cho lại $A$. Phạm trù không kèm theo $\omega$ thì không cho lại $A$: hàm tử $W \mapsto W \otimes K^2$ là một tương đương $\mathsf{mod}_K \to \mathsf{mod}_{M_2(K)}$.

## Hai biến và phép đối nhân

Đẳng thức @eq:tnfg-tensor nói gì về $a$? Để trả lời, ta cần các họ tự nhiên trên các tích tensor.

::: lemma lem:tnfg-two-variables (Họ tự nhiên theo nhiều biến)
Cho $A$ là một đại số hữu hạn chiều trên $K$ và $n \geq 1$. Cho $\Theta$ là một họ ánh xạ tuyến tính từ $V_1 \otimes \dots \otimes V_n$ đến chính nó, với các môđun $V_1, \dots, V_n$ trong $\mathsf{mod}_A$, tự nhiên theo mỗi $V_i$. Khi đó có đúng một phần tử của $A^{\otimes n}$ tác động lên tất cả các $V_1 \otimes \dots \otimes V_n$ như $\Theta$. Ở đây $a_1 \otimes \dots \otimes a_n$ tác động bởi $v_1 \otimes \dots \otimes v_n \mapsto a_1 v_1 \otimes \dots \otimes a_n v_n$.
:::

::: proof
Cho $T \in A^{\otimes n}$ là giá trị của $\Theta_{A, \dots, A}$ tại $1 \otimes \dots \otimes 1$. Nếu một phần tử tác động như $\Theta$ thì phần tử ấy bằng $T$, nên có nhiều nhất một phần tử như thế. Bây giờ cho $v_i \in V_i$. Các ánh xạ $r_{v_i} \colon A \to V_i$ là các ánh xạ giữa các môđun. Do tính tự nhiên theo mỗi biến, ta có $\Theta(v_1 \otimes \dots \otimes v_n) = (r_{v_1} \otimes \dots \otimes r_{v_n})(T)$, và đây là tác động của $T$ lên $v_1 \otimes \dots \otimes v_n$.
:::

Cho $\theta \in \operatorname{End}(\omega)$ là họ của $a \in K[G]$. Các ánh xạ $\theta_{V \otimes W}$ tự nhiên theo $V$ và theo $W$, nên theo bổ đề, chúng là tác động của cùng một phần tử của $K[G] \otimes K[G]$. Ta biết phần tử này. Với $a = \sum_g a_g g$, ta có $a (v \otimes w) = \sum_g a_g \, (gv \otimes gw)$, và đây là tác động của phần tử $\Delta(a) = \sum_g a_g \, g \otimes g$, ảnh của $a$ qua phép đối nhân. Trên biểu diễn tầm thường, $a$ tác động bởi $\sum_g a_g = \varepsilon(a)$.

::: check chk:tnfg-endomorphisms
1. Với hai phần tử $g_1 \ne g_2$ của $G$, các ánh xạ $\theta_V = \rho_V(g_1) + \rho_V(g_2)$ lập thành một họ tự nhiên. Phần tử nào của $K[G] \otimes K[G]$ cho $\theta_V \otimes \theta_W$, và phần tử nào cho $\theta_{V \otimes W}$?
2. Số chiều của $\operatorname{End}(\omega)$ đối với $S_3$ là bao nhiêu? Hãy so sánh với các ma trận trên các biểu diễn bất khả quy $K$, $L$, $V$ trên $\mathbb{C}$.
:::
