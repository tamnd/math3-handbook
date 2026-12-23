---
title: "Nhóm con đóng và không gian thuần nhất"
source: content/G12-lie-groups/03-closed-subgroups/index.md
source_hash: "52311974"
translator: agent
reviewed_by: ""
---

Đi dọc theo một đường thẳng trên một mặt xuyến. Nếu hệ số góc là $2/3$, bạn trở lại điểm xuất phát sau một thời gian hữu hạn. Nếu hệ số góc là $\sqrt 2$, bạn không bao giờ trở lại, nhưng bạn đến gần điểm xuất phát bao nhiêu tùy thích, hết lần này đến lần khác. @fig:gsub-opening cho thấy hai đường đi.

::: figure fig:gsub-opening {fig=g12-gsub-opening width=1.0}
Hai đường thẳng qua $(0, 0)$ trên mặt xuyến $\mathbb{R}^2/\mathbb{Z}^2$, được vẽ thành một hình vuông với các cạnh đối diện dán vào nhau. (a) Đường thẳng có hệ số góc $2/3$ đóng lại. Nó là một đường tròn có độ dài $\sqrt{13}$. (b) Đường thẳng có hệ số góc $\sqrt 2$ với $0 \le t \le 29$. Các điểm được đánh dấu của cạnh trái có các độ cao $n\sqrt 2$ modulo $1$ với $n = 5$, $12$ và $29$.
:::

Cả hai đường thẳng là các nhóm con của xuyến. Đường thứ nhất là một đường tròn bên trong nó. Đường thứ hai là một đường cong trơn, nhưng không hình vẽ nào ở gần điểm xuất phát cho thấy nó là một đường cong duy nhất. Sự khác nhau này quyết định nhóm con nào là đa tạp con của nhóm Lie, và thương nào là đa tạp. Phép kiểm thử là một điều kiện duy nhất: nhóm con phải đóng.

Mục 3.1 xét hai đường thẳng. Mục 3.2 chứng minh rằng một nhóm con đóng của bất kỳ nhóm Lie nào là một nhóm Lie, và Mục 3.3 mô tả các nhóm con không đóng. Mục 3.4 biến tập các lớp kề của một nhóm con đóng thành một đa tạp. Trong Mục 3.5, mỗi quỹ đạo là một đa tạp như vậy, và các khung, các không gian con và các cờ là ví dụ. Một nhóm là một phân thớ trên thương của nó (Mục 3.6), và một dãy khớp so sánh các nhóm cơ bản của chúng. Mục 3.7 dùng nó cho $SU(n)$, $U(n)$, $Sp(n)$ và $SO(n)$. Mục 3.8 tách một nhóm ma trận thành một nhóm compact và một không gian vectơ, và Mục 3.9 tính toán.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một nhóm con của một nhóm Lie có nhúng hay không, và tìm đại số Lie của nó;
- dùng cấu trúc trơn của $G/H$, và tìm số chiều của nó;
- mô tả một quỹ đạo như một thương, và tìm số chiều của nó từ đại số Lie;
- tính các nhóm cơ bản và các thành phần bằng dãy khớp của $H \subseteq G \to G/H$;
- tìm nhóm con compact tối đại của một nhóm ma trận được cho bởi các phương trình;
- tính nhân tử cực của một ma trận, với một cận cho sai số.

## Kiến thức cần có

Từ Chương 1: các nhóm cổ điển, các thành phần và $\operatorname{Ad}$. Từ Chương 2: ánh xạ mũ và các số hạng đầu của công thức Baker-Campbell-Hausdorff. Từ G4: Chương 12, phép ngập và bản đồ lát cắt. Từ G5: nhóm cơ bản. Từ A2: phân tích cực ở Chương 9.
