---
title: "Ghi chú"
source: content/F14-monoidal-categories/11-tannakian-categories/notes.md
source_hash: "fe464690"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn sách năm 1972 của Saavedra Rivano [@saavedra1972] xây dựng lý thuyết các phạm trù Tannaka. Deligne và Milne [@delignemilne1982] đưa ra một chứng minh trực tiếp của @thm:tnag-deligne-milne, đó là Định lý 2.11 của họ. Trong mục 3.15, họ cũng chỉ ra rằng một định nghĩa trong cuốn sách ấy cần thêm một điều kiện: $\operatorname{End}(I)$ phải là trường $K$. Bài báo năm 1990 của Deligne [@deligne1990] hoàn tất chứng minh của định lý tổng quát về các gerbe và chứng minh @thm:tnag-exterior.

Trong [@delignemilne1982], vật $P_X$ của @sec:tnag-coalgebra là vật con lớn nhất mà các phần tử của nó tương thích với mọi vật con của các lũy thừa của $X$. Bổ đề 2.12 ở đó nói rằng đó là vật con nhỏ nhất chứa ánh xạ đồng nhất, và ta bắt đầu từ điều này.

## Đi tiếp từ đây

Cuốn A11 nghiên cứu các nhóm đại số với nhiều hình học hơn, và F10 có lý thuyết hạ (descent) và các gerbe. Chương 12 tìm các hàm tử đến các siêu không gian vectơ khi không có hàm tử thớ.

## Mathlib

Mathlib [@mathlib2026] có các đại số Hopf, nhóm các đồng cấu với tích chập, và các lược đồ nhóm afin trong `AlgebraicGeometry/Group/Affine.lean`. Ta không tìm thấy ở đó đối môđun, cũng không tìm thấy dạng nào của @thm:tnag-coalgebra hay @thm:tnag-deligne-milne.

## Sách khác

Cuốn [@waterhouse1979] bắt đầu với các lược đồ nhóm afin như các hàm tử. Cuốn [@milne2017] bắt đầu với các lược đồ nhóm không nhất thiết afin, và các Chương 3 và 4 của sách này có các đại số Hopf và các đối môđun. Cuốn [@etingof2015] có phép dựng lại các đại số Hopf trong Chương 5.
