---
title: "Ghi chú"
source: content/G17-geometric-group-theory/11-cube-complexes/notes.md
source_hash: "dbc78b8f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Baudisch nghiên cứu các nhóm này năm 1981 dưới tên các nhóm nửa tự do (semifree) [@baudisch1981]. Charney viết một bài tổng quan [@charney2007]. Salvetti dựng các phức cho phần bù của các siêu phẳng năm 1987 [@salvetti1987]. Cùng năm đó, Gromov phát biểu điều kiện về các phức liên kết là phức cờ [@gromov1987]. Sageev dựng các phức lập phương từ các nhóm con đối chiều 1 năm 1995 [@sageev1995]. Năm 2000, Davis và Januszkiewicz chứng tỏ rằng mỗi nhóm Artin vuông góc có chỉ số hữu hạn trong một nhóm Coxeter vuông góc [@davisjanuszkiewicz2000]. Haglund và Wise đưa ra các phức lập phương đặc biệt và phép bổ sung [@haglundwise2008]. Haglund nghiên cứu các nhóm con có chỉ số hữu hạn trong các tích tổng quát hơn dọc theo một đồ thị [@haglund2008]. Các định lý của Kahn và Markovic, của Bergeron và Wise và của Agol xuất hiện từ năm 2012 đến năm 2013 [@kahnmarkovic2012; @bergeronwise2012; @agol2013].

## Đi tiếp từ đây

A25 xét chi tiết các nhóm tác động lên các phức lập phương và phép dựng của Sageev. G25 có các nhóm Coxeter và các phức của chúng, và G31 có hình học của các đa tạp $3$ chiều.

## Sách khác

Các chương II.5 và III.$\Gamma$ của Bridson và Haefliger xét các phức lập phương và các nhóm của chúng [@bridsonhaefliger1999]. Cuốn sách của Wise là nguồn cho các phân cấp đứng sau định lý của Agol [@wise2021]. Về hình học của các nhóm nói chung, xem [@drutukapovich2018].

Mathlib có `PresentedGroup`, và có thể dùng nó để định nghĩa $A_\Gamma$, cùng với `Group.ResiduallyFinite` [@mathlib2026]. Định nghĩa `Equiv.extendSubtype` là @thm:spcc-completion cho một chữ cái. Nó chọn các mũi tên mới mà không theo quy tắc nào, nên với các chữ cái được nối với nhau, các hoán vị không nhất thiết giao hoán. Ta không tìm thấy phức lập phương hay nhóm con tách được ở đó.
