---
title: "Điều kiện Ore và vành các thương"
source: content/A18-noncommutative-rings/02-rings-of-fractions/index.md
source_hash: "434b93f2"
translator: agent
reviewed_by: ""
---

Một miền giao hoán nằm trong trường các thương của nó. Một miền không giao hoán đòi hỏi nhiều hơn. Một thương phải có mẫu số ở một phía, và ta đặt mẫu số ở bên trái: $s^{-1} r$. Để cộng $s^{-1} r$ với $t^{-1} u$, ta cần một mẫu số chung ở bên trái, nên $s$ và $t$ phải có một bội chung trái. Đó là điều kiện Ore. Chương này dựng các vành các thương trái từ điều kiện đó, tìm các miền có vành chia các thương, và chỉ ra rằng đại số Weyl có một vành như vậy. Sau đó chương cho thấy hai điều bất ngờ: một miền có thể nằm trong một vành chia mà không là miền Ore, và có những miền không nằm trong vành chia nào cả.

::: figure fig:oreq-opening {fig=a18-oreq-opening width=0.9}
Bên trái: trong đại số Weyl $A_1(k)$, hai phần tử $x$ và $\partial$ có bội chung trái $x^2 \partial = (x \partial - 1) x$. Bên phải: trong đại số tự do $k\langle a, b \rangle$, mọi từ của một bội trái khác không của $a$ đều tận cùng bằng $a$, và mọi từ của một bội trái khác không của $b$ đều tận cùng bằng $b$. Vậy không có phần tử khác không nào là bội trái của cả hai.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- kiểm tra xem một tập nhân có thỏa điều kiện Ore và có thuận nghịch (reversible) hay không, và dựng vành các thương trái của nó, với tổng và tích của các lớp các cặp;
- tính toán với các thương trái trong vành chia $D_1(k)$ của đại số Weyl, chẳng hạn $x^{-1} \partial + \partial^{-1} x$;
- quyết định khi nào một miền có vành chia các thương, và chứng minh rằng một miền Noether trái có vành chia các thương;
- dùng lưỡng phân Jategaonkar: một miền trên một trường là miền Ore, hoặc chứa một đại số tự do trên hai chữ cái;
- chỉ ra một đại số tự do nằm trong một vành chia, và phát biểu điều kiện Malcev, điều kiện mà mọi miền nằm trong một vành chia đều thỏa.

## Kiến thức cần có

Bạn cần [[ring-of-fractions|vành các thương]] của các miền giao hoán từ A4 (@sec:idom-localization, @thm:idom-universal). Bạn cũng cần [[left-module|môđun trái]] (@def:lmod-left-module), [[opposite-ring|vành đối]] (@def:lmod-opposite-ring), [[free-algebra|đại số tự do]] (@def:talg-free-algebra, @thm:talg-universal) và các điều kiện dây chuyền (@thm:noeth-equivalent, @def:flen-left-artinian). Từ Chương 1, bạn cần đại số Weyl $A_n(k)$. Trên mọi trường $k$, nó có một cơ sở (@prop:weya-basis) và hai lọc (@def:weya-two-filtrations), và nó là một miền Noether (@thm:weya-noetherian). Khi $k$ có đặc số $0$, nó còn là vành đơn (@thm:weya-simple), và tâm của nó là $k$ (@prop:weya-centre). @sec:oreq-modules dùng [[exact-sequence|dãy khớp]] từ A2.
