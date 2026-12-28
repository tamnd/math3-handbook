---
title: "Ghi chú"
source: content/A15-finite-group-theory/05-fusion/notes.md
source_hash: "fa72ad07"
translator: agent
reviewed_by: ""
---

## Lịch sử

Frobenius công bố định lý của ông năm 1901, cùng năm với bài báo về các nhóm mà ngày nay mang tên ông [@frobenius1901a]. Ông chứng minh điều sau: nếu mỗi phần tử có cấp nguyên tố cùng nhau với $p$ mà chuẩn hóa một $p$-nhóm con cũng giao hoán với mọi phần tử của nó, thì các phần tử có cấp như vậy tạo thành một nhóm con đặc trưng. Đây là bước từ 3 đến 1 trong @thm:fusn-frobenius. Ở cuối bài, ông dùng định lý để chứng minh một kết quả của Burnside: một nhóm cấp $p^4qr$ với ba số nguyên tố lẻ khác nhau $p, q, r$ là giải được.

Grün nghiên cứu các $p$-thương abel của một nhóm trong một bài báo năm 1935 và so sánh chúng với các $p$-thương abel của một chuẩn hóa tử [@grun1936]. Higman đưa ra các dãy tiêu điểm và nhóm con tiêu điểm năm 1953 [@higman1953]. Định lý Alperin là từ năm 1967 [@alperin1967]. Ba năm sau, Goldschmidt cho một danh sách nhóm con ngắn hơn mà vẫn đủ [@goldschmidt1970a]. Các nhóm con cốt yếu của Mục 5.5 gần với danh sách của ông.

Hai bài báo của Thompson năm 1959 và 1964 có cùng tên [@thompson1959; @thompson1964]. Bài thứ nhất có 23 trang, bài thứ hai có bốn trang. Tiếp theo, Glauberman có một định lý về một phép đối hợp nằm trong tâm và có nhóm con $Z(J(P))$ [@glauberman1966; @glauberman1968].

Phạm trù trong Mục 5.8 có nguồn gốc từ Puig, người gọi nó là một phạm trù Frobenius [@puig2006]. Broto, Levi và Oliver nối nó với tôpô học năm 2003 [@broto2003]. Các cuốn sách của Craven và của Aschbacher, Kessar và Oliver là các sách nhập môn về hệ fusion [@craven2011; @aschbacher2011].

## Đi tiếp từ đây

Chương 6 dùng @thm:fusn-thompson để chứng minh rằng một hạt nhân Frobenius là lũy linh. Chương 11 giải thích vị trí của các nhóm con $p$-địa phương trong sự phân loại các nhóm đơn hữu hạn. Ở đó, ta biết tâm hóa tử của một phép đối hợp và muốn tìm nhóm. A26 dùng fusion cho các khối: mỗi khối có một $p$-nhóm con và một hệ fusion trên nhóm con ấy.

Fusion của một nhóm con $P$ cũng quyết định những lớp đối đồng điều nào của $P$ đến từ $G$. Với $n \ge 1$, $p$-phần của $H^n(G, \mathbb{Z})$ gồm các lớp của $H^n(P, \mathbb{Z})$ tương thích với mọi ánh xạ trong @eq:fusn-maps [@cartaneilenberg1956, Chapter XII]. A10 có các công cụ cho việc này.

## Sách khác

Isaacs trình bày fusion và định lý Frobenius trong chương về phép chuyển, và định lý Thompson hai chương sau đó [@isaacs2008, Chapters 5 and 7]. Kurzweil và Stellmacher dùng tác động lên $Z(Q)$ một cách có hệ thống hơn [@kurzweil2004, Chapter 9]. Về hệ fusion, phần thứ nhất của cuốn sách của Aschbacher, Kessar và Oliver là một bước tiếp theo tốt [@aschbacher2011, Part I].

Mathlib có nhóm con tiêu điểm dưới tên `Subgroup.focalSubgroup` và định lý dưới tên `Subgroup.commutator_inf_eq_focalSubgroup` [@mathlib2026]. Định lý Alperin, các nhóm con cốt yếu, các định lý của Frobenius và Thompson về các nhóm $p$-lũy linh, và các hệ fusion thì không có ở đó.
