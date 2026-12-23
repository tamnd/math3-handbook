---
title: "Một tự đẳng cấu làm phần tử đơn trị hóa dịch chuyển bao xa?"
source: content/T5-local-fields/07-ramification-groups/01-lrmg-opening.md
source_hash: "01b617e3"
translator: agent
reviewed_by: ""
---

Lấy $\zeta$ là một căn của đơn vị có cấp $8$ và $L = \mathbb{Q}_2(\zeta)$. Theo @thm:lunr-cyclotomic, trường này phân nhánh hoàn toàn và có bậc $4$ trên $\mathbb{Q}_2$, và $\Pi = \zeta - 1$ là một phần tử đơn trị hóa. Ta dùng định giá $v_L$ với $v_L(\Pi) = 1$. Vậy $v_L(2) = 4$.

Nhóm Galois có bốn phần tử $\sigma_1, \sigma_3, \sigma_5, \sigma_7$ với $\sigma_a(\zeta) = \zeta^a$. Tự đẳng cấu $\sigma_a$ làm $\Pi$ dịch chuyển bao xa? Ta có
$$ \sigma_a(\Pi) - \Pi = \zeta^a - \zeta = \zeta(\zeta^{a - 1} - 1) . $$ {#eq:lrmg-opening}
Với $a = 3$, hiệu này là $\zeta(\zeta^2 - 1)$. Số $i = \zeta^2$ thỏa mãn $(i - 1)^2 = -2i$, nên $v_L(i - 1) = 2$. Với $a = 7$, ta được $\zeta(\zeta^6 - 1)$, và $\zeta^6 = -i$ cho cùng định giá $2$. Với $a = 5$, ta có $\zeta^4 = -1$, nên hiệu là $-2\zeta$, có định giá $4$.

Vậy $\sigma_5$ gần phép đồng nhất hơn $\sigma_3$ và $\sigma_7$. @fig:lrmg-opening biểu diễn bốn phần tử liên hợp của $\zeta$ như các đầu mút của một cây.

::: figure fig:lrmg-opening {fig=t5-lrmg-opening width=0.95}
Bốn nghiệm của $x^4 + 1$ trong $\mathbb{Q}_2(\zeta_8)$. Hai nghiệm tách nhau ở mức bằng định giá $v_L$ của hiệu của chúng. Trong mỗi cặp $\{\zeta, \zeta^5\}$ và $\{\zeta^3, \zeta^7\}$, hai nghiệm tách nhau ở mức $4$, còn hai cặp này tách nhau ở mức $2$. Cả bốn nghiệm đều thuộc lớp của $1$, vì chúng đồng dư với nhau modulo $\Pi$.
:::

Các số này nói gì về tác động của $\sigma_a$ lên các phần tử khác? Mỗi $y \in \mathcal{O}_L$ là một đa thức theo $\Pi$ với hệ số trong $\mathbb{Z}_2$. Do đó $\sigma_a(y) - y$ chia hết cho $\sigma_a(\Pi) - \Pi$. Vậy $\sigma_3$ và $\sigma_7$ là phép đồng nhất trên vành $\mathcal{O}_L/\Pi^2$ nhưng không phải trên $\mathcal{O}_L/\Pi^3$. Tự đẳng cấu $\sigma_5$ là phép đồng nhất ngay cả trên $\mathcal{O}_L/\Pi^4$, nhưng không phải trên $\mathcal{O}_L/\Pi^5$.

Ta so sánh điều này với một mở rộng phân nhánh hiền. Với $L = \mathbb{Q}_3(\sqrt3)$ và $\Pi = \sqrt3$, tự đẳng cấu không tầm thường biến $\Pi$ thành $-\Pi$. Hiệu $-2\Pi$ có định giá $1$, nên $\sigma$ không phải là phép đồng nhất trên $\mathcal{O}_L/\Pi^2$. Một mở rộng không phân nhánh còn xa điều này hơn nữa: tự đẳng cấu Frobenius làm thay đổi các phần tử của trường thặng dư.

Như vậy nhóm $G = \operatorname{Gal}(L/K)$ có một dãy các nhóm con. Nhóm con đầu tiên gồm các tự đẳng cấu tầm thường trên trường thặng dư, nhóm con tiếp theo gồm các tự đẳng cấu tầm thường modulo $\Pi^2$, và cứ thế tiếp tục. Dãy trở thành tầm thường càng muộn thì sự phân nhánh càng sâu. Chương này nghiên cứu dãy nhóm đó. Bốn câu hỏi sau dẫn đường cho ta.

1. Các nhóm thương của dãy là gì? Câu trả lời cho thấy $G$ là nhóm giải được (@sec:lrmg-quotients).
2. Dãy có dáng điệu như thế nào đối với một trường $M$ với $K \subseteq M \subseteq L$? Với nhóm con $\operatorname{Gal}(L/M)$, câu trả lời là dễ. Với nhóm thương, ta phải thay đổi các số thứ tự (@sec:lrmg-herbrand).
3. Dãy nói gì về các chuẩn từ $L$ xuống $K$ (@sec:lrmg-norm-index)?
4. Làm thế nào để tìm dãy từ một đa thức (@sec:lrmg-computing)?

Nếu chỉ nhìn vào nhóm Galois thì có thể không thấy sự khác nhau. Trường $\mathbb{Q}_2(\sqrt5, \sqrt3)$ có cùng nhóm $\mathbb{Z}/2 \times \mathbb{Z}/2$ với $\mathbb{Q}_2(\zeta_8)$. Nhưng dãy của nó thì khác, vì trường này chứa trường không phân nhánh $\mathbb{Q}_2(\sqrt5)$.

::: check chk:lrmg-opening
1. Tính $v_L(\sigma(\Pi) - \Pi)$ với $L = \mathbb{Q}_2(\sqrt2)$, $\Pi = \sqrt2$ và tự đẳng cấu $\sigma \neq 1$.
2. Cho $L = \mathbb{Q}_2(\zeta_8)$. Tìm tổng của các số $v_L(\sigma_a(\Pi) - \Pi)$ với $a = 3, 5, 7$, và so sánh nó với $v_L(g'(\Pi))$, trong đó $g(x)$ là đa thức tối tiểu của $\Pi$.
3. Tự đẳng cấu $\sigma_3\sigma_7$ có gần phép đồng nhất hơn $\sigma_3$ không?
:::
