---
title: "Các nhóm cơ bản của các nhóm cổ điển compact"
source: content/G12-lie-groups/03-closed-subgroups/07-gsub-pi1.md
source_hash: "a5c330dc"
translator: agent
reviewed_by: ""
---

Các mặt cầu là các thương của $SU(n)$, $Sp(n)$ và $SO(n)$. Dãy khớp chuyển những gì ta biết về các mặt cầu sang các nhóm, lần lượt từng cỡ một.

::: lemma lem:gsub-sphere-maps (Các ánh xạ từ mặt cầu hai chiều vào các mặt cầu) {lean="none: chứng minh cần phép xấp xỉ trơn các ánh xạ liên tục, mà Mathlib không có"}
Cho $m \ge 3$. Mỗi ánh xạ liên tục $S^2 \to S^m$ đồng luân với một ánh xạ hằng.
:::

::: proof
Ánh xạ đồng luân với một ánh xạ trơn $f$ (@prop:pou-approximation, mà G4 phát biểu không chứng minh). Vì $2 < m$, ảnh $f(S^2)$ có độ đo không trong $S^m$, theo trường hợp dễ @prop:pou-mini-sard của [[sard-theorem|định lý Sard]]. Vậy một điểm $q \in S^m$ nào đó không nằm trong ảnh. Không gian $S^m \setminus \{q\}$ đồng phôi với $\mathbb{R}^m$ qua phép chiếu nổi. Trong $\mathbb{R}^m$, mỗi ánh xạ đồng luân với một ánh xạ hằng, bằng $(x, s) \mapsto (1 - s)f(x)$.
:::

::: theorem thm:gsub-pi1-classical (Các nhóm cơ bản của các nhóm cổ điển compact) {lean="none: chứng minh cần dãy khớp dài của một phân thớ, mà Mathlib không có"}
1. $SU(n)$ và $Sp(n)$ [[simply-connected-space|đơn liên]] với $n \ge 1$.
2. $\pi_1(U(n)) \cong \mathbb{Z}$ với $n \ge 1$, và $\det \colon U(n) \to U(1)$ cảm sinh một đẳng cấu giữa các nhóm cơ bản.
3. $\pi_1(SO(2)) \cong \mathbb{Z}$. Với $n \ge 3$, $\pi_1(SO(n)) \cong \mathbb{Z}/2$, và vòng xoay đầy đủ trong một mặt phẳng tọa độ là một vòng có lớp không tầm thường.
:::

::: proof
Mọi nhóm này đều liên thông (@prop:gliea-connected).

1\. Ta dùng quy nạp theo $n$. $SU(1)$ là một điểm, và $Sp(1) = SU(2)$ là mặt cầu $S^3$, nó đơn liên (@prop:fgrp-sphere). Cho $n \ge 2$. Trong dãy của $SU(n)/SU(n - 1) \cong S^{2n-1}$,
$$ \pi_1(SU(n - 1)) \to \pi_1(SU(n)) \to \pi_1(S^{2n-1}) , $$
nhóm thứ nhất tầm thường theo quy nạp. Nhóm cuối tầm thường vì $2n - 1 \ge 3$. Theo tính khớp, nhóm ở giữa tầm thường. Với $Sp(n)/Sp(n - 1) \cong S^{4n-1}$, lập luận cũng như vậy.

2\. Theo @exr:gliea-un-quotient, ánh xạ $B \mapsto (B D(\det B)^{-1}, \det B)$ với $D(z) = \operatorname{diag}(z, 1, \dots, 1)$ là một vi phôi $U(n) \to SU(n) \times U(1)$. Theo @prop:fgrp-product và phần 1, thành phần thứ hai $\det$ cảm sinh một đẳng cấu lên $\pi_1(U(1)) \cong \mathbb{Z}$ (@thm:fgrp-circle).

3\. $SO(2)$ là một đường tròn. Với $SO(3)$, khẳng định là @prop:covr-so3. Cho $n \ge 4$ và $SO(n)/SO(n - 1) \cong S^{n-1}$, với $n - 1 \ge 3$. Vì $\pi_1(S^{n-1})$ tầm thường, $i_* \colon \pi_1(SO(n - 1)) \to \pi_1(SO(n))$ là toàn ánh. Theo @lem:gsub-sphere-maps và @thm:gsub-exact-sequence, nó là đơn ánh. Vậy $i_*$ là một đẳng cấu với mỗi $n \ge 4$. Nó đưa vòng xoay đầy đủ trong một mặt phẳng tọa độ của $\mathbb{R}^{n-1}$ đến vòng xoay đầy đủ trong cùng mặt phẳng đó của $\mathbb{R}^n$. Với một mặt phẳng khác của $\mathbb{R}^n$, lấy liên hợp bởi một đường đi trong $SO(n)$ từ $I$ đến một ma trận đưa mặt phẳng có hướng này đến mặt phẳng có hướng kia. Đó là một đồng luân của các vòng tại $I$.
:::

@fig:gsub-chain cho thấy các bước với $SO(n)$. Bước đầu tiên khác các bước kia, theo @ex:gsub-sequence-so3.

::: figure fig:gsub-chain {fig=g12-gsub-chain width=1.0}
Dây chuyền $SO(3) \subset SO(4) \subset SO(5)$. Mỗi nhóm tác động lên một mặt cầu, và nhóm đứng trước nó là nhóm con ổn định của một điểm. Các mặt cầu $S^3$ và $S^4$ đơn liên, và các ánh xạ từ $S^2$ vào chúng đồng luân với các ánh xạ hằng. Vậy các phép bao hàm không đổi $\pi_1$. Bước đầu tiên $SO(2) \subset SO(3)$ có mặt cầu $S^2$, và ở đó $\mathbb{Z}$ trở thành $\mathbb{Z}/2$.
:::

Chương 4 dựng nhóm đơn liên nằm trên $SO(n)$ như một phủ hai lá.

::: check chk:gsub-pi1
1. Bước nào của chứng minh phần 3 không đúng với $n = 3$?
2. Tìm $\pi_1(U(2) \times SO(5))$.
3. Chứng minh rằng $V_2(\mathbb{C}^3)$ đơn liên.
:::
