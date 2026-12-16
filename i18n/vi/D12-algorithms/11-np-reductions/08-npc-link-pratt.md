---
title: "Chứng chỉ cho số nguyên tố"
source: content/D12-algorithms/11-np-reductions/08-npc-link-pratt.md
source_hash: "d1b1dbe7"
translator: agent
reviewed_by: ""
---

## Liên kết: chứng chỉ cho số nguyên tố {#sec:npc-pratt-link link=T1}

Mục này nối chương với T1, và phần còn lại của sách không phụ thuộc vào nó. Các hợp số thuộc NP, với một ước làm chứng chỉ, nên các số nguyên tố thuộc coNP. V. R. Pratt chỉ ra năm 1975 rằng các số nguyên tố cũng thuộc NP [@pratt1975]. Chứng chỉ của ông dùng một [[primitive-root|căn nguyên thủy]] (@def:ord-primitive-root) và phép thử Lucas (@thm:prt-lucas): nếu $a^{p-1} \equiv 1 \pmod p$ và $a^{(p-1)/q} \not\equiv 1 \pmod p$ với mọi số nguyên tố $q \mid p - 1$, thì $p$ là số nguyên tố.

Phép thử cần các ước nguyên tố $q$ của $p - 1$, và một bộ kiểm chứng không thể tin rằng chúng là nguyên tố. Vậy chứng chỉ cũng chứng minh rằng mỗi $q$ là nguyên tố, theo cùng cách. Một chứng chỉ Pratt cho một số nguyên tố lẻ $p$ gồm

- một số $a$ với $1 < a < p$, một căn nguyên thủy modulo $p$;
- phân tích thừa số $p - 1 = q_1^{e_1} \cdots q_r^{e_r}$;
- một chứng chỉ Pratt cho mỗi $q_i$ lẻ.

Số nguyên tố 2 không cần chứng chỉ. Bộ kiểm chứng kiểm tra phân tích thừa số bằng phép nhân, kiểm tra các đồng dư của phép thử Lucas bằng lũy thừa nhanh, và gọi chính nó trên các chứng chỉ của các $q_i$. Ví dụ, $97 - 1 = 2^5 \cdot 3$ và $a = 5$ dùng được: $5^{48} \equiv -1$ và $5^{32} \equiv 35 \pmod{97}$, và không số nào bằng 1. Với $q = 3$, chứng chỉ là $a = 2$, với $3 - 1 = 2$ và $2^1 \not\equiv 1 \pmod 3$.

Mỗi số nguyên tố $p$ có một chứng chỉ như vậy, vì mỗi số nguyên tố có một căn nguyên thủy (@thm:ord-primitive-p). Chứng chỉ này ngắn. Cho $C(p)$ là số các số nguyên tố lẻ trong chứng chỉ của $p$, kể cả chính $p$. Khi đó $C(3) = 1 \le \log_2 3$. Nếu $C(q) \le \log_2 q$ với các số nguyên tố lẻ $q_i$ nhỏ hơn $p$, thì, vì $q_1 \cdots q_r \le (p - 1)/2$ với tích lấy trên các $q_i$ lẻ,
$$
C(p) \le 1 + \sum_i \log_2 q_i \le 1 + \log_2 \frac{p - 1}{2} < \log_2 p .
$$
Mỗi nút $q$ chứa $a$, các số nguyên tố $q_i$ và số mũ của chúng, tổng cộng $O(\log q)$ bit. Vậy chứng chỉ có $O((\log p)^2)$ bit, và bộ kiểm chứng thực hiện $O(\log p)$ phép lũy thừa tại mỗi nút, trong thời gian đa thức theo $\log p$. Vậy các số nguyên tố thuộc $\mathrm{NP} \cap \mathrm{coNP}$. Kết quả của @sec:npc-conp rằng chúng thuộc P đến gần 30 năm sau [@agrawal2004]. Mathlib chứng minh phép thử Lucas dưới tên `lucas_primality`.
