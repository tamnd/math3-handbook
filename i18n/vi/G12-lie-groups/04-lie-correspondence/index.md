---
title: "Tương ứng Lie"
source: content/G12-lie-groups/04-lie-correspondence/index.md
source_hash: "80214a25"
translator: agent
reviewed_by: ""
---

Hãy đặt một cái khay trên lòng bàn tay mở phẳng và xoay nó một vòng quanh trục thẳng đứng, tức là $360°$. Cái khay đã trở lại, nhưng cánh tay bạn bị vặn. Xoay nó thêm một vòng nữa theo cùng chiều, và cánh tay lại có thể thẳng. Vòng ứng với một lần xoay đầy đủ không thể co lại được trong $SO(3)$, còn vòng ứng với hai lần xoay đầy đủ thì có thể. @fig:lcor-opening cho thấy hai vòng ấy và các đường cong nằm trên chúng trong $SU(2)$.

::: figure fig:lcor-opening {fig=g12-lcor-opening width=1.0}
(a) Một đĩa xoay từ $0°$ đến $720°$ quanh trục của nó. Dấu nằm ở trên cùng tại $0°$, $360°$ và $720°$. (b) Quaternion đơn vị $\cos(\theta/2) + \sin(\theta/2)k$ nằm trên phép xoay góc $\theta$. Sau $360°$ nó ở $-1$, và chỉ sau $720°$ nó mới trở lại $1$.
:::

Hai nhóm $SO(3)$ và $SU(2)$ có cùng đại số Lie, và một đại số Lie không biết gì về các vòng như vậy. Ta có thể khôi phục được bao nhiêu phần của một nhóm từ đại số của nó? Câu trả lời có ba phần. Mỗi đại số con đến từ đúng một nhóm con liên thông. Mỗi đồng cấu giữa các đại số đến từ một đồng cấu giữa các nhóm, nếu các vòng trong nhóm thứ nhất có thể co lại được. Và mỗi đại số Lie đến từ một nhóm.

Mục 4.1 xét $SU(2)$ và $SO(3)$. Mục 4.2 dựng nhóm con liên thông của một đại số con. Mục 4.3 biến phủ phổ dụng của một nhóm thành một nhóm, và Mục 4.4 lấy tích phân các đồng cấu. Mục 4.5 nói về định lý thứ ba của Lie, và nó liệt kê mọi nhóm liên thông có một đại số cho trước. Mục 4.6 tìm các nhóm spin đến số chiều $6$. Nhóm của Mục 4.7 không phải là một nhóm các ma trận. Mục 4.8 đi qua lại giữa $SU(n)$ và $SL(n, \mathbb{C})$, và Mục 4.9 tính các phép nâng và các số vòng quấn.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả nhóm con Lie liên thông ứng với một đại số con;
- tính hạt nhân của phép phủ phổ dụng của một nhóm Lie, và từ đó tìm nhóm cơ bản của nhóm ấy;
- xác định một đồng cấu giữa các đại số Lie có đến từ một đồng cấu giữa các nhóm Lie hay không;
- liệt kê mọi nhóm Lie liên thông có một đại số Lie cho trước;
- dùng các phép phủ của $SO(3)$, $SO(4)$, $SO(5)$, $SO(6)$ và $SO(1, 3)_0$;
- tính phép nâng của một đường gồm các phép quay, và số vòng quấn của một đường đóng trong $SL(2, \mathbb{R})$.

## Kiến thức cần có

Từ Chương 1 và Chương 2: các nhóm cổ điển, hạng hằng, $\operatorname{Ad}$, tích nửa trực tiếp và tích $X * Y$. Từ Chương 3: các nhóm con Lie, các thương, phân tích cực và các nhóm cơ bản của các nhóm cổ điển. Từ G4: các phân bố trong Chương 11 và các quaternion trong Mục 12.7. Từ G5: các không gian phủ trong Chương 4. Từ A9: các đại số Lie nửa đơn và giải được.
