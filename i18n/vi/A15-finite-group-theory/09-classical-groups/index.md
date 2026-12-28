---
title: "Các nhóm cổ điển là nhóm kiểu Lie"
source: content/A15-finite-group-theory/09-classical-groups/index.md
source_hash: "d69c7ddf"
translator: agent
reviewed_by: ""
---

Sáu chữ cái có 15 cặp, chẳng hạn $\{1, 2\}$. Có 15 cách chia sáu chữ cái thành ba cặp, chẳng hạn $\{1,2\}, \{3,4\}, \{5,6\}$. Bây giờ lấy 15 vectơ khác không của $\mathbb{F}_2^4$ và dạng $B(x, y) = x_1y_2 + x_2y_1 + x_3y_4 + x_4y_3$. Dạng này bằng 0 trên 15 mặt phẳng. Hai bức tranh là một, và đó là @fig:liet-opening. Nhóm đối xứng của nó có $720 = 6!$ phần tử. Vì sao một nhóm ma trận lại biết đến sáu chữ cái?

::: figure fig:liet-opening {fig=a15-liet-opening width=0.72}
Các điểm là 15 vectơ khác không của $\mathbb{F}_2^4$, và các đường thẳng là 15 mặt phẳng mà trên đó dạng $B$ bằng 0: năm cạnh, năm đoạn thẳng đi qua một đỉnh và năm cung. Mỗi đường thẳng có ba điểm, và mỗi điểm nằm trên ba đường thẳng. Đường thẳng được đánh dấu gồm $1000$, $0010$ và $1010$.
:::

Các ma trận đứng sau bức tranh này bảo toàn một dạng. Một dạng thay phiên cho các nhóm symplectic, một dạng Hermite cho các nhóm unita, và một dạng toàn phương cho các nhóm trực giao. Cùng với $\mathrm{PSL}_n(q)$, đó là các nhóm cổ điển. Chỉ một phương pháp xử lý được tất cả: đếm các vectơ mà tại đó dạng bằng 0, di chuyển chúng, và sinh ra nhóm bằng các phần tử đơn giản.

Các Mục 9.2 đến 9.4 tìm mọi dạng không suy biến trên các trường hữu hạn, chứng minh định lý mở rộng Witt và tính cấp của các nhóm. Các Mục 9.5 đến 9.7 xét các nhóm symplectic, unita và trực giao, và giải thích con số $6!$. Mục 9.8 liệt kê mọi nhóm đơn kiểu Lie, và trong Mục 9.9 một máy tính chọn các phần tử ngẫu nhiên.

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận ra một dạng trên một trường hữu hạn từ một vài con số, và đếm các vectơ đẳng hướng của nó;
- mở rộng một phép đẳng cự giữa các không gian con ra toàn không gian;
- tính cấp của các nhóm symplectic, unita và trực giao;
- chứng minh rằng $\mathrm{PSp}_{2m}(q)$ và $\mathrm{PSU}_n(q)$ là nhóm đơn, và kể ra các ngoại lệ;
- giải thích các đẳng cấu $\mathrm{SL}_4(2) \cong A_8$ và $\mathrm{Sp}_4(2) \cong S_6$;
- tìm một nhóm đơn hữu hạn kiểu Lie trong danh sách các họ, cùng với cấp của nó.

## Kiến thức cần có

Từ A2, bạn cần các dạng song tuyến tính, thay phiên và toàn phương trên một trường (@def:form-nondegenerate, @def:form-alternating, @def:form-quadratic-field, @thm:form-orthogonal-basis, @thm:form-symplectic-basis). Mục 9.7 dùng lũy thừa ngoài bậc hai của một không gian có số chiều 4 (@thm:wedge-basis, @prop:wedge-induced, @thm:wedge-det-top, @prop:wedge-subspace, @thm:wedge-decomposable). Từ A3, bạn cần cách đếm các quỹ đạo (@thm:act-orbit-stabilizer, @thm:act-burnside), các định lý Sylow (@thm:syl-second), nhóm cyclic $\mathbb{F}_q^\times$ (@prop:fab-field-cyclic), các nhóm $S_n$ và $A_n$ (@prop:alt-transpositions-generate, @thm:alt-an-simple, @thm:solv-sn) và, cho phần bài tập, các nhóm giải được (@thm:solv-closure). Mục 9.9 nhắc đến thuật toán của Schreier và Sims (@alg:alt-schreier-sims).

Từ Chương 1, bạn cần khối và tác động nguyên thủy (@def:prim-block, @def:prim-primitive, @prop:prim-two-transitive). Từ Chương 8, bạn cần các trường hữu hạn (@prop:pslq-finite-field), cấp và các phép co dịch của $\mathrm{SL}_n(q)$ (@lem:pslq-points, @thm:pslq-orders, @def:pslq-transvection, @thm:pslq-generate, @thm:pslq-perfect), các nhóm đơn $\mathrm{PSL}_n(q)$ (@lem:pslq-iwasawa, @thm:pslq-simple, @thm:pslq-isomorphisms, @thm:pslq-168) và các cờ (@def:pslq-flag, @cor:pslq-flag-count).
