---
title: "Những gì bảng biết"
source: content/A8-representations-of-finite-groups/04-character-tables/08-ctab-limits.md
source_hash: "c5cfa038"
translator: agent
reviewed_by: ""
---

## Những gì bảng cho biết

Giờ ta có thể liệt kê những gì bảng đặc trưng của $G$ cho biết, với các cỡ của lớp được tìm từ các cột.

- Cấp $|G| = \sum_\chi \chi(1)^2$, số lớp, và cỡ của mỗi lớp (@thm:ctab-column-orthogonality).
- Mọi nhóm con chuẩn tắc, cấp của nó, và nhóm con chuẩn tắc nào chứa nhóm con chuẩn tắc nào (@thm:ctab-normal-subgroups).
- Bảng của mỗi nhóm thương $G/N$ theo một nhóm con chuẩn tắc (@prop:ctab-lift).
- Tâm (@prop:ctab-centre) và nhóm con dẫn xuất cùng chỉ số của nó (@prop:ctab-derived).
- Các hằng số lớp, và số các cặp giao hoán (@thm:ctab-class-constants, @prop:ctab-commuting-pairs).
- $G$ có là nhóm abel, nhóm đơn hay nhóm giải được hay không.

Abel hóa $G/G'$ được xác định sai khác một đẳng cấu, chứ không chỉ cấp của nó. Các đặc trưng tuyến tính tạo thành một nhóm với phép nhân các hàm, và bảng cho thấy hàng nào là tích của hai hàng. Nhóm này là nhóm các đồng cấu $G/G' \to \mathbb{C}^\times$. Với một nhóm cyclic $C_m$, nhóm các đồng cấu này lại là nhóm cyclic cấp $m$, và một nhóm abel hữu hạn là tích của các nhóm cyclic. Vậy nhóm các đặc trưng tuyến tính đẳng cấu với $G/G'$.

Tính giải được cần một lập luận. Gọi một dãy $1 = N_0 \subset N_1 \subset \dots \subset N_m = G$ các nhóm con chuẩn tắc của $G$ là một dãy lũy thừa nguyên tố nếu mỗi $|N_{t}/N_{t-1}|$ là một lũy thừa của số nguyên tố. Bảng cho thấy một dãy như vậy có tồn tại hay không, vì nó cho mọi nhóm con chuẩn tắc cùng cấp của chúng. Ta khẳng định rằng $G$ giải được đúng khi có một dãy như vậy. Nếu dãy đó tồn tại, mỗi nhân tử là một nhóm có cấp là lũy thừa của số nguyên tố, và một nhóm như vậy giải được. Mở rộng của các nhóm giải được là nhóm giải được, nên $G$ giải được.

Ngược lại, cho $G$ giải được. Chọn một dãy các nhóm con chuẩn tắc của $G$ không thể làm mịn thêm bằng một nhóm con chuẩn tắc khác của $G$. Khi đó mỗi nhân tử $M = N_t/N_{t-1}$ là một nhóm con chuẩn tắc tối tiểu của nhóm giải được $G/N_{t-1}$. Nhóm con dẫn xuất $M'$ của nó chuẩn tắc trong $G/N_{t-1}$ và nhỏ hơn $M$, nên $M' = 1$ và $M$ là nhóm abel. Với một số nguyên tố $q$ chia hết $|M|$, các phần tử của $M$ với $x^q = 1$ tạo thành một nhóm con chuẩn tắc khác $1$, theo định lý Cauchy. Vậy nó là toàn bộ $M$, và $|M|$ là một lũy thừa của $q$.

Với $S_4$, dãy $1 \subset V_4 \subset A_4 \subset S_4$ có các nhân tử cấp $4$, $3$ và $2$. Với $A_5$ không có dãy nào như vậy, vì các nhóm con chuẩn tắc duy nhất là $1$ và $A_5$.

## Những gì bảng không cho biết

Bảng không xác định nhóm. Theo @prop:ctab-d4-q8, $D_4$ và $Q_8$ có cùng một bảng. Trong phép tương ứng giữa các lớp, phép phản xạ $s$ cấp $2$ đứng dưới cùng một cột với phần tử $j$ cấp $4$. Vậy bảng không cho cấp của các phần tử. Nó không cho số phần tử cấp $2$, và nó không cho các nhóm con không chuẩn tắc.

Cái còn thiếu là ánh xạ lũy thừa, ánh xạ biến lớp của $g$ thành lớp của $g^l$. Trong $D_4$, bình phương của mỗi phép phản xạ bằng $1$, còn trong $Q_8$, bình phương của $j$ bằng $-1$. Hai ánh xạ lũy thừa khác nhau, nên các bảng cùng với ánh xạ lũy thừa của chúng phân biệt được $D_4$ và $Q_8$. Các bảng in sẵn của các nhóm lớn, như trong cuốn Atlas of finite groups, ghi các ánh xạ lũy thừa cùng với bảng. Thuật toán của Mục 4.7 tính chúng ở bước 1.

## Hai nhóm ma trận

Các nhóm $\mathrm{SL}_2(\mathbb{F}_3)$ và $\mathrm{GL}_2(\mathbb{F}_3)$ cho thấy bảng đi xa được đến đâu. Nhóm $\mathrm{GL}_2(\mathbb{F}_3)$ có cấp $48$ và có $8$ lớp. Tâm của nó là $\{\pm I\}$, và $\mathrm{GL}_2(\mathbb{F}_3)/\{\pm I\} \cong S_4$ qua tác động trên bốn đường thẳng của $\mathbb{F}_3^2$. Chương trình của Mục 4.7 cho các bậc $1, 1, 2, 2, 2, 3, 3, 4$. Năm hàng có $-I$ trong hạt nhân, và chúng là các nâng của năm hàng của $S_4$. Ba hàng còn lại, có bậc $2$, $2$ và $4$, là trung thành, và $4 + 4 + 16 = 48 - 24$. Hai trong các hàng trung thành nhận các giá trị $\pm i\sqrt{2}$ tại các phần tử cấp $8$, nên bảng này có những giá trị không phải là số thực.

Nhóm con $\mathrm{SL}_2(\mathbb{F}_3)$ có cấp $24$ và có $7$ lớp, và thương của nó theo $\{\pm I\}$ là $A_4$. @exr:ctab-sl2f3 tìm ra các bậc $1, 1, 1, 2, 2, 2, 3$ của nó từ các sự kiện này. Nó có cùng cấp với $S_4$, nhưng có số lớp khác. Vậy hai nhóm này được phân biệt bởi cột thứ nhất.

::: check chk:ctab-limits
1. $\mathrm{GL}_2(\mathbb{F}_3)$ có bao nhiêu đặc trưng tuyến tính, và nhóm con dẫn xuất của nó có cấp bằng bao nhiêu?
2. Tìm một dãy lũy thừa nguyên tố cho $A_4$.
3. Số phần tử cấp $4$ trong một nhóm cấp $8$ có đọc được từ bảng không?
:::
