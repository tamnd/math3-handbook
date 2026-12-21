---
title: "Ghi chú"
source: content/A8-representations-of-finite-groups/04-character-tables/notes.md
source_hash: "9f2ac98e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Frobenius viết các bảng đặc trưng đầu tiên trong bài báo năm 1896 của ông [@frobenius1896b]. Ông tìm các đặc trưng từ các hằng số lớp $a_{ijk}$, như khi đọc ngược @thm:ctab-class-constants, và đưa ra bảng của các nhóm quay của tứ diện đều, khối tám mặt đều và khối hai mươi mặt đều. Về thực chất, ông đã giải các phương trình $\omega(z_i)\omega(z_j) = \sum_k a_{ijk}\omega(z_k)$, đó chính là phương pháp của @sec:ctab-dixon. Burnside biến phương pháp này thành một công cụ chuẩn trong lần xuất bản thứ hai của cuốn sách của ông [@burnside1911], với các ma trận lớp của @sec:ctab-dixon và nhiều bảng của các nhóm nhỏ. Dixon biến nó thành một chương trình vào năm 1967 [@dixon1967]. Ông làm việc theo modulo một số nguyên tố để tránh sai số làm tròn, và ông khôi phục các giá trị phức từ các giá trị theo modulo $p$, như trong @alg:ctab-dixon. Về sau Schneider làm cho phương pháp nhanh hơn nhờ một cách chọn các ma trận lớp tốt hơn, và các hệ đại số máy tính vẫn dùng phương pháp của Burnside và Dixon.

Bảng của các nhóm lớn hơn cần nhiều lý thuyết hơn, phần lớn nằm trong các Chương 5 đến 7. Cuốn Atlas of finite groups, do Conway, Curtis, Norton, Parker và Wilson xuất bản năm 1985, cho bảng của các nhóm đơn sporadic và của nhiều nhóm đơn khác. Nó in các ánh xạ lũy thừa của @sec:ctab-limits bên cạnh mỗi bảng, vì các hàng không xác định được chúng.

## Đi tiếp từ đây

Chương 5 dựng các đặc trưng mới bằng phép cảm sinh từ các nhóm con, và cách này cho phần lớn các hàng của bảng của các nhóm lớn hơn. Chương 7 chứng minh rằng $\chi(1)$ chia hết $|G|$, sự kiện mà @alg:ctab-check kiểm tra, và dùng các hằng số lớp của @sec:ctab-class-algebra để chứng minh định lý Burnside về các nhóm cấp $p^aq^b$. Chương 8 tìm bảng của $S_n$, với các cột là các kiểu chu trình. Các hạt nhân của @sec:ctab-kernels trở lại trong lý thuyết nhóm hữu hạn của A15, chẳng hạn trong định lý Frobenius về hạt nhân. Trong cuốn sách này, bảng đọc ra các sự kiện của A3: phương trình lớp (A3, @thm:act-class-equation), tính đơn của $A_5$ (A3, @thm:alt-a5-simple), nhóm abel $G/G'$ (A3, @thm:fab-structure), và tính giải được (A3, @prop:solv-composition).

Trong Mathlib [@mathlib2026], các lớp liên hợp là `ConjClasses G`, và @prop:ctab-commuting-pairs là `card_comm_eq_card_conjClasses_mul_card`, được dùng trong @exr:ctab-lean-commuting. Phương trình lớp, với các số hạng mà các cột cho trong @sec:ctab-columns, là `Group.nat_card_center_add_sum_card_noncenter_eq_card`. Nhóm $A_5$ là `alternatingGroup (Fin 5)`, và tính đơn của nó là `alternatingGroup.isSimpleGroup_five`. Bảng của @thm:ctab-a5 chưa có trong Mathlib, và @thm:ctab-column-orthogonality, @thm:ctab-normal-subgroups và @thm:ctab-class-constants cũng vậy.

## Sách khác

[@serre1977, Chapter 5] cho bảng của các nhóm cyclic và các nhóm nhị diện, của $A_4$ và $S_4$, và của nhóm của hình lập phương ở dạng ngắn gọn. [@fultonharris1991, Lectures 2 and 3] tìm bảng của $S_4$, $A_4$, $S_5$ và $A_5$ với nhiều hình vẽ, cùng các bình phương đối xứng và bình phương ngoài. [@jamesliebeck2001, Chapters 16 to 18 and 25 to 27] có nhiều bảng được tính chi tiết nhất, trong đó có bảng của các nhóm cấp $pq$, của một số $p$-nhóm và của nhóm đơn cấp $168$. Chương 17 của sách đó đọc các nhóm con chuẩn tắc và các nâng từ bảng. [@isaacs1976, Chapters 2 and 3] chứng minh các kết quả của @sec:ctab-kernels và @sec:ctab-class-algebra cho mọi nhóm hữu hạn, với các hằng số lớp và tính nguyên của Chương 7.
