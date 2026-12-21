---
title: "Bảng đặc trưng"
source: content/A8-representations-of-finite-groups/04-character-tables/index.md
source_hash: "3d500715"
translator: agent
reviewed_by: ""
---

$24$ phép quay của một hình lập phương hoán vị bốn đường chéo của nó, và theo cách này chúng chính là nhóm $S_4$. @fig:ctab-opening cho thấy hình lập phương bên cạnh một bảng vuông gồm $25$ số. Các hàng là năm đặc trưng bất khả quy của $S_4$, và các cột là năm lớp liên hợp của nó. Hàng cuối cùng chứa vết của các phép quay, xem như các ma trận cỡ $3 \times 3$. Một bảng như vậy chứa được bao nhiêu thông tin về một nhóm?

::: figure fig:ctab-opening {fig=a8-ctab-opening width=0.95}
Bên trái: một hình lập phương với bốn đường chéo, được đánh số từ $1$ đến $4$. Các phép quay của nó hoán vị các đường chéo, và điều này cho toàn bộ $S_4$. Bên phải: bảng đặc trưng của $S_4$. Hàng các cỡ lớp $1, 6, 3, 8, 6$ nằm dưới các lớp. Các hệ số dương được tô một màu và các hệ số âm được tô một màu khác. Hàng $\chi_3'$ chứa vết của các phép quay trên $\mathbb{R}^3$.
:::

Chương này cho thấy bảng chứa được bao nhiêu. Theo Chương 3, các hàng là trực chuẩn, và các cột cũng trực giao, với chuẩn là cấp của các tâm hóa tử. Hạt nhân của các hàng cho mọi nhóm con chuẩn tắc, nên bảng cho biết nhóm có đơn hay giải được hay không. Cùng với cỡ các lớp, bảng cũng cho các hằng số của đại số lớp, và do đó cho số cách viết một phần tử thành tích của hai phần tử lấy từ hai lớp. Ta dựng bảng của các nhóm cyclic và nhóm nhị diện, của $A_4$ và của $A_5$, nơi tỉ số vàng xuất hiện. Một thuật toán của Burnside và Dixon tính bảng từ phép nhân của nhóm, và một gói Go chạy thuật toán này cho các nhóm có cấp tới $120$. Bảng không chứa mọi thứ. Hai nhóm $D_4$ và $Q_8$ không đẳng cấu, nhưng chúng có cùng một bảng.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng bảng đặc trưng của một nhóm nhỏ theo từng hàng, từ các đặc trưng tuyến tính, các đặc trưng hoán vị và các hệ thức trực giao;
- đọc cấp của các tâm hóa tử từ các cột, và hoàn thành một bảng còn thiếu một hàng;
- đọc các nhóm con chuẩn tắc, tâm và nhóm con dẫn xuất từ bảng, và xác định nhóm có đơn hay không;
- viết bảng của các nhóm cyclic, nhóm nhị diện và tích trực tiếp, của $A_4$, và của $A_5$ với tỉ số vàng;
- tính các hằng số đại số lớp và đếm các cặp giao hoán từ bảng;
- tính một bảng bằng thuật toán Burnside và Dixon, bằng tay cho $S_3$ và bằng chương trình cho các nhóm lớn hơn;
- nói được điều bảng không thể cho biết, với $D_4$ và $Q_8$ làm ví dụ.

## Kiến thức cần có

Từ Chương 3, bạn cần các đặc trưng (@def:chor-character), tích trong (@def:chor-inner-product), các hệ thức trực giao (@thm:chor-orthogonality), định lý cơ sở (@thm:chor-basis), tổng các bình phương (@cor:chor-sum-squares), và các đặc trưng trung tâm (@def:chor-central-character). Từ Chương 1, bạn cần các đặc trưng tuyến tính (@def:rgal-linear-character) và mối liên hệ của chúng với abel hóa (@prop:rgal-linear-abelianization). Từ A3, bạn cần [[normal-subgroup|các nhóm con chuẩn tắc]] và [[quotient-group|các nhóm thương]] (Chương 3), [[conjugacy-class|các lớp liên hợp]] và [[centralizer|các tâm hóa tử]] (Chương 4), các lớp của $S_n$ và $A_n$ (Chương 6), và [[solvable-group|các nhóm giải được]] (Chương 10). Mục 4.7 cũng dùng các trường hữu hạn $\mathbb{F}_p$ và các đa thức chia đường tròn bất khả quy của A5, Chương 5 và 7. Bạn đọc chưa gặp chúng có thể chấp nhận hai sự kiện này và đi tiếp.
