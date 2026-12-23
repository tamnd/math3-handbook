---
title: "Ghi chú"
source: content/G9-differential-topology/02-transversality/notes.md
source_hash: "ed42a8de"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1936 của Whitney [@whitney1936] biến các phép nhúng và việc xấp xỉ bằng ánh xạ trơn thành công cụ cho mọi đa tạp. Bài báo năm 1954 của Thom [@thom1954] dùng các ánh xạ hoành với một đa tạp con để nghiên cứu những lớp đồng điều nào được biểu diễn bởi đa tạp con, và để tính các nhóm cobordism. Vì vậy định lý của @sec:trnv-theorem thường mang tên ông. Trước đó Pontryagin đã dùng nghịch ảnh của các giá trị chính quy trong lý thuyết đồng luân, và cuốn sách [@pontryagin1959] của ông trình bày phương pháp này. Chương 8 trở lại với cả hai công trình.

Bài báo năm 1955 của Whitney [@whitney1955] xét các ánh xạ từ mặt phẳng vào mặt phẳng và tìm ra các nếp gấp và các điểm lùi. Bài báo năm 1956 của Thom [@thom1956] xem xét kỳ dị của các ánh xạ trong mọi số chiều bằng jet.

## Đi tiếp từ đây

Chương 3 đếm các điểm của giao hoành theo modulo 2, và Chương 4 đếm chúng có tính dấu. Chương 5 chứng minh tính duy nhất của các ống trong @lem:trnv-compact-tube. Chương 6 xuất phát từ các hàm của @cor:trnv-generic. Chương 9 cần @prop:trnv-discs ở dạng tương đối. Chương 8 và 9 dùng @prop:trnv-complement cho nhóm cơ bản. Chương này cũng chứng minh những gì G4 đã phát biểu mà không chứng minh trong @prop:pou-approximation.

Trong N10, từ "tổng quát" sẽ có cùng nghĩa đó cho các hệ động lực: một tính chất đúng trên một tập phần dư của không gian các hệ.

Mathlib [@mathlib2026] có trường hợp hai số chiều bằng nhau của định lý Sard, các phân hoạch đơn vị, phép ngập tại một điểm dưới tên `Manifold.IsSubmersionAt`, và phép xấp xỉ của @lem:trnv-euclidean dưới tên `Continuous.exists_contMDiff_approx_and_eqOn`. Thư viện này không có tính hoành của ánh xạ với một đa tạp con và không có đa tạp các jet.

## Sách khác

Guillemin và Pollack [@guillemin1974, Chương 1 và 2] làm việc với các đa tạp con của $\mathbb{R}^K$ và có nhiều hình vẽ. Hirsch [@hirsch1976, Chương 2 và 3] chứng minh các định lý về tính trù mật cho các đa tạp không compact. Lee [@lee2013, Chương 6] có các định lý xấp xỉ và đồng luân với chứng minh đầy đủ. Kosinski [@kosinski1993, Chương IV] chuẩn bị cho các quai và phẫu thuật. Golubitsky và Guillemin [@golubitsky1973] đi từ jet đến các ánh xạ ổn định và định lý chuẩn bị.
