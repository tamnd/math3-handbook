---
title: "Đại số chia: đại số cyclic và tích chéo"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/index.md
source_hash: "5932ee68"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{R}$ chỉ có ba đại số chia hữu hạn chiều: $\mathbb{R}$, $\mathbb{C}$ và $\mathbb{H}$. Trên $\mathbb{Q}$ có nhiều đại số chia hơn nhiều, và chương này dựng chúng. Ta bắt đầu với một trường $K$ và một nhóm hữu hạn $G$ các tự đẳng cấu của $K$. Tích chéo có một cơ sở $u_\sigma$ trên $K$, mỗi $\sigma \in G$ cho một phần tử, với $u_\sigma a = \sigma(a) u_\sigma$. Tích chéo là một đại số đơn tâm trên trường cố định $F$. Khi $G$ là nhóm cyclic, tích chéo là một đại số cyclic $(K/F, \sigma, b)$, và một phép thử bằng các chuẩn từ $K$ có thể chỉ ra rằng nó là một đại số chia. Với phép thử này, ta tìm được một đại số chia có số chiều $9$ trên $\mathbb{Q}$. Sau đó, các chuỗi Laurent xoắn cho các đại số chia có mọi bậc. @fig:divr-opening cho thấy đại số có số chiều $9$.

::: figure fig:divr-opening {fig=a18-divr-opening width=0.9}
Chín phần tử cơ sở $\theta^i u^j$ của đại số $A = (K/\mathbb{Q}, \sigma, 2)$ của @sec:divr-opening, với $\theta^3 = 1 + 2\theta - \theta^2$, $u \theta = (\theta^2 - 2) u$ và $u^3 = 2$. Mỗi cột chứa một lũy thừa của $u$, và ba phần tử của cột đó sinh ra không gian $K u^j$. Trong @sec:divr-degree-three, ta chứng minh rằng mọi phần tử khác không của $A$ đều có nghịch đảo.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng một nhóm hữu hạn $G$ các tự đẳng cấu của một trường $K$ có $[K : K^G] = \lvert G \rvert$, và tính các chuẩn trên trường cố định;
- dựng tích chéo của $K$ và $G$ từ một hệ nhân tử, và chứng minh rằng nó là một đại số đơn tâm có số chiều $\lvert G \rvert^2$;
- dùng các chuẩn để quyết định khi nào một đại số cyclic là một đại số ma trận, và dùng các chuẩn để chỉ ra rằng nó là một đại số chia;
- dùng các giá trị $2$-adic để chứng minh rằng một đại số cyclic bậc $3$ trên $\mathbb{Q}$ là một đại số chia;
- dựng các đại số chia có mọi bậc từ các chuỗi Laurent xoắn.

## Kiến thức cần có

Từ A6, bạn cần [[central-simple-algebra|đại số đơn tâm]] (@def:csa-central-simple), [[skolem-noether-theorem|định lý Skolem-Noether]] (@thm:csa-skolem-noether), các trường con tối đại và [[centralizer-of-subalgebra|tâm hóa tử]] của chúng (@prop:csa-maximal-subfield). Bạn cũng cần [[quaternion-algebra|đại số quaternion]] (@def:csa-quaternion-algebra, @lem:csa-quaternion-maps, @prop:csa-quaternion-simple), [[wedderburn-little-theorem|định lý nhỏ Wedderburn]] (@thm:csa-little-wedderburn) và định lý Wedderburn về các vành Artin đơn (@thm:artw-wedderburn). Từ A2, bạn cần công thức tháp cho [[extension-degree|bậc]] (@thm:fld-tower). Từ A1, bạn cần [[linear-independence|độc lập tuyến tính]], các hệ thuần nhất (@cor:more-unknowns) và quy tắc tích cho [[determinant|định thức]] (@thm:det-product). Từ A4, bạn cần phép chia cho một đa thức monic (@thm:pring-division) và các đa thức bậc ba bất khả quy (@thm:irrt-degree-three). Từ Chương 2, bạn cần vành đa thức xoắn $K[t; \sigma]$ (@prop:oreq-one-sided).
