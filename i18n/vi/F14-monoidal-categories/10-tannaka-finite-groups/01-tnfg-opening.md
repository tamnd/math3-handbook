---
title: "Những dữ liệu nào cho lại nhóm"
source: content/F14-monoidal-categories/10-tannaka-finite-groups/01-tnfg-opening.md
source_hash: "fb1cef90"
translator: agent
reviewed_by: ""
---

Cho $G$ là nhóm $\mathbb{Z}/2$ với phần tử sinh $g$, và cho $K$ là một trường có đặc số khác 2. Ta thấy được bao nhiêu về $G$ từ các biểu diễn của nó?

Một biểu diễn $V$ là một không gian cùng với một ánh xạ $g$ thỏa mãn $g^2 = 1$. Vậy $V$ là tổng của không gian con $V_+$, trên đó $g$ là $1$, và không gian con $V_-$, trên đó $g$ là $-1$. Cho $K$ là biểu diễn tầm thường có số chiều 1, và $L$ là biểu diễn có số chiều 1 với $g = -1$. Một ánh xạ tuyến tính $V \to W$ giao hoán với $g$ khi và chỉ khi nó đưa $V_+$ vào $W_+$ và đưa $V_-$ vào $W_-$.

Bây giờ hãy quên $g$ và giữ lại các không gian cùng các ánh xạ. Ta tìm các họ ánh xạ tuyến tính $\theta_V \colon V \to V$, mỗi biểu diễn một ánh xạ, sao cho
$$ \theta_W \circ f = f \circ \theta_V \qquad \text{với mỗi ánh xạ giữa các biểu diễn } f \colon V \to W . $$ {#eq:tnfg-natural}
Trên $K$ và $L$, các ánh xạ ấy là các số, $\theta_K = a$ và $\theta_L = b$. Một vectơ $v \in V_+$ là ảnh của $1$ qua một ánh xạ giữa các biểu diễn $K \to V$, nên $\theta_V v = a v$. Tương tự, $\theta_V v = b v$ với $v \in V_-$. Vậy một họ là một cặp $(a, b)$, và mỗi cặp cho một họ. Cặp $(1, 1)$ là phần tử trung hòa, cặp $(1, -1)$ là $g$, còn cặp $(5, 7)$ không phải là phần tử nào của nhóm.

*Tích tensor.* Một phần tử của một nhóm tác động lên $V \otimes W$ bởi $g \otimes g$, và tác động lên biểu diễn tầm thường bởi $1$. Ta đòi hỏi các họ của ta cũng như vậy:
$$ \theta_{V \otimes W} = \theta_V \otimes \theta_W , \qquad \theta_K = 1 . $$ {#eq:tnfg-tensor}
Đẳng thức thứ hai nói rằng $a = 1$. Ánh xạ $L \otimes L \to K$ với $1 \otimes 1 \mapsto 1$ là một ánh xạ giữa các biểu diễn, vì $(-1)(-1) = 1$. Theo @eq:tnfg-natural, họ này tác động lên $L \otimes L$ bởi $a = 1$, và theo @eq:tnfg-tensor, nó tác động lên cùng không gian ấy bởi $b^2$. Vậy $b^2 = 1$, và chỉ còn lại $(1, 1)$ và $(1, -1)$. Đó là hai phần tử của $G$.

::: example ex:tnfg-not-monoidal (Một họ với thừa số 2)
Cho $G \neq 1$ là một nhóm hữu hạn và $K = \mathbb{C}$. Mỗi $V$ là tổng của không gian $V^G$ các vectơ bất biến và của các biểu diễn con bất khả quy không tầm thường. Cho $\theta_V$ là $1$ trên $V^G$ và là $2$ trên phần còn lại. Khi đó $\theta_K = 1$, và @eq:tnfg-natural đúng theo bổ đề Schur.

Cho $V$ bất khả quy và không tầm thường. Khi đó $\theta_V \otimes \theta_{V^*} = 2 \cdot 2 = 4$. Nhưng $V \otimes V^* \cong \operatorname{End}(V)$ chứa ánh xạ đồng nhất. Ánh xạ này bất biến, và trên nó $\theta_{V \otimes V^*}$ là $1$. Vậy @eq:tnfg-tensor không đúng, và $\theta$ không phải là phần tử nào của $G$. Họ này là một phần tử của đại số nhóm: phần tử $e_0 = \frac{1}{\lvert G \rvert} \sum_{g \in G} g$ tác động như phép chiếu lên $V^G$, nên $\theta$ là tác động của $2 - e_0$.
:::

Nói chung, điều kiện thứ nhất cho đại số nhóm, và điều kiện thứ hai chọn ra nhóm bên trong đại số ấy.

::: check chk:tnfg-opening
1. Họ nào đối với $\mathbb{Z}/2$ là tác động của phần tử $3 + 5g$ của $K[G]$?
2. Trong @ex:tnfg-not-monoidal, hãy thay thừa số 2 bằng $-1$. Với những nhóm hữu hạn nào thì họ này thỏa mãn @eq:tnfg-tensor?
:::
