---
title: "Ghi chú"
source: content/G12-lie-groups/04-lie-correspondence/notes.md
source_hash: "f570955f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lie làm việc với các phép biến đổi vô cùng bé và với các nhóm ở gần phần tử đơn vị [@lie1888]. Schreier nghiên cứu các nhóm liên tục trừu tượng và dựng nhóm phủ phổ dụng [@schreier1925]. Cũng trong năm ấy, Weyl đi qua lại giữa một nhóm compact và một nhóm phức để nghiên cứu các biểu diễn của các nhóm nửa đơn [@weyl1925]. Bài tổng quan năm 1930 của Cartan xem các nhóm Lie như những đối tượng toàn cục [@cartan1930]. Cuốn sách năm 1946 của Chevalley có sự tương ứng cho các đa tạp [@chevalley1946].

Năm 1936, Birkhoff chứng minh rằng thương của nhóm Heisenberg theo một nhóm con cyclic vô hạn nằm trong tâm không đẳng cấu với một nhóm tuyến tính [@birkhoff1936]. @exr:lcor-heisenberg-not-matrix chứng minh điều này. @exr:lcor-solvable-subgroups là một phần của Mệnh đề 4.3 trong một bài viết tổng quan của Witte, và bài ấy dẫn một cuốn sách của Hochschild cho kết quả này [@witte2001]. Định lý Ado ra đời trong cùng những năm ấy. Chúng tôi chưa xem các bài báo của ông, và [@jacobson1962] có một chứng minh.

## Vật lý

Nhóm $SL(2, \mathbb{C})$ tác động lên không gian của thuyết tương đối hẹp theo phần 5 của @thm:lcor-low-rank. Các phần tử của $\mathbb{C}^2$ mà nó tác động lên được gọi là các spinor, và chúng đổi dấu sau một vòng xoay đầy đủ. C14 xét spin trong cơ học lượng tử.

## Sách khác

[@lee2013, Chapters 19 to 21] dùng các lá của phân bố cho @thm:lcor-subgroup. [@hall2015, Chapters 3 and 5] chỉ xét các nhóm ma trận. [@knapp2023, Chapter I] xét các nhóm Lie tổng quát và các phép phủ, và [@chevalley1946, Chapter IV] là cách trình bày đầu tiên cho các đa tạp.

Mathlib có các ánh xạ phủ trong `Mathlib/Topology/Covering`, và nhóm spin của một dạng toàn phương dưới tên `spinGroup` [@mathlib2026].
