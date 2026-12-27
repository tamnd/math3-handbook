---
title: "Ghi chú"
source: content/A15-finite-group-theory/04-transfer/notes.md
source_hash: "8788dcd8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phép chuyển xuất hiện trong một bài báo ngắn của Schur từ năm 1902 [@schur1902]. Bài báo chứng minh một định lý của Frobenius mà không dùng đặc trưng. Nó cũng có một chứng minh trực tiếp rằng một nhóm con nằm trong tâm có cấp nguyên tố cùng nhau với chỉ số của nó là một nhân tử trực tiếp, tức là @cor:tnsf-central-factor của ta. Nhân tử mang tên ông có nguồn gốc từ bài báo năm 1904 của ông về các biểu diễn xạ ảnh [@schur1904].

Năm 1900, Burnside đưa ra các điều kiện về cấp của một nhóm có cấp lẻ, để với các điều kiện ấy nhóm có một nhóm con chuẩn tắc chỉ số $p$, trong đó $p$ là số nguyên tố nhỏ nhất của nó [@burnside1900]. Lần xuất bản thứ hai của cuốn sách của ông có định lý về phần bù chuẩn tắc ở Mục 243. Chứng minh ở đó dùng các ma trận có đúng một phần tử khác 0 trong mỗi hàng và mỗi cột, và một tích của các phần tử này [@burnside1911]. Cũng ở đó có hệ quả rằng một nhóm là giải được nếu cấp của nó không chia hết cho 12 và cũng không chia hết cho lập phương của bất kỳ số nguyên tố nào. Hệ quả này suy ra từ @cor:tnsf-eight-or-twelve của ta.

Việc tìm các cấp của các nhóm đơn thì xưa hơn. Năm 1892, Hölder chứng minh rằng đến 200 chỉ có 60 và 168 là các cấp như thế [@holder1892]. Cole đi tiếp đến 500 rồi đến 660. Các cấp của nhóm đơn ở đó là 360, 504 và 660, và nhóm cấp 504 là mới [@cole1892; @cole1893]. Burnside tiếp tục đến 1092 [@burnside1895]. Phép đếm của Hölder cho các nhóm có cấp không có ước chính phương có từ năm 1895 [@holder1895].

Năm 1929, Artin chuyển một câu hỏi về các iđêan trong các trường số thành một câu hỏi về phép chuyển của một nhóm hữu hạn [@artin1929].

## Đi tiếp từ đây

Chương 5 xét trường hợp mà @thm:tnsf-burnside bỏ lại, đó là một nhóm con Sylow không abel hoặc không nằm trong tâm của chuẩn hóa tử của nó. Chương ấy tính $P \cap G'$ với mọi $P$, và đưa ra một tiêu chuẩn của Frobenius cho một $p$-phần bù chuẩn tắc. Chương 7 nghiên cứu các nhóm hoàn hảo là nhóm đơn nếu không kể tâm của chúng. Nhóm nhỏ nhất trong đó mà bản thân không phải là nhóm đơn là $\mathrm{SL}_2(5)$. Chương 8 chứng minh tính đơn của các nhóm $\mathrm{PSL}_n(q)$, và năm nhóm trong số đó đã xuất hiện trong cái sàng. Trong A8, định lý Burnside về hai số nguyên tố được chứng minh bằng các đặc trưng (@thm:bpq-burnside). A10 giải thích nhân tử Schur như một nhóm đồng điều (@eq:grss-hopf).

## Sách khác

[@isaacs2008, Chapter 5] gần với các Mục 4.2 đến 4.6, với nhiều định lý hơn về các phần bù chuẩn tắc. [@kurzweil2004, Chapter 7] kết hợp phép chuyển với các thương là $p$-nhóm. [@huppert1967, Chapter IV] có nhiều nội dung nhất. [@rotman1995, Chapter 7] trình bày các mở rộng, phép chuyển và nhân tử Schur trong cùng một chương. [@aschbacher2000, Sections 33 and 37] thì ngắn gọn và có các mở rộng tâm của các nhóm hoàn hảo.

Mathlib có phép chuyển dưới tên `MonoidHom.transfer`, định lý về phần bù chuẩn tắc dưới tên `MonoidHom.ker_transferSylow_isComplement'`, và cấu trúc của các nhóm có nhóm con Sylow cyclic dưới tên `isZGroup_iff_exists_mulEquiv` [@mathlib2026]. Các nhóm hoàn hảo cũng có ở đó, và định lý nhóm con tiêu điểm, `Subgroup.commutator_inf_eq_focalSubgroup`, cũng vậy. Công thức Hölder, mô tả của $V(G)$ trong @thm:tnsf-abelian-sylow và các mở rộng tâm phổ dụng của các nhóm thì không có.
