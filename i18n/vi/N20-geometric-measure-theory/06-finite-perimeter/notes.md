---
title: "Ghi chú"
source: content/N20-geometric-measure-theory/06-finite-perimeter/notes.md
source_hash: "7afac319"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1952, Caccioppoli viết hai bài ngắn về độ đo và tích phân cho các tập định hướng có số chiều cho trước [@caccioppoli1952]. De Giorgi định nghĩa chu vi của một tập đo được và phát triển lý thuyết của nó, cùng với định lý cấu trúc, trong các bài báo năm 1954 [@degiorgi1954] và 1955. Một tập có chu vi hữu hạn địa phương còn được gọi là một *tập Caccioppoli*.

Federer chứng minh công thức đối diện tích cho các ánh xạ Lipschitz vào năm 1959 [@federer1959]. Fleming và Rishel chứng minh nó cho các hàm có biến phân bị chặn vào năm 1960 [@flemingrishel1960]. Định lý của @sec:fper-gauss-green về biên cốt yếu là của Federer, và cuốn sách của ông có một trình bày đầy đủ [@federer1969].

Năm 1992, Rudin, Osher và Fatemi dùng biến phân toàn phần để khử nhiễu trong ảnh [@rudinosherfatemi1992]. Một hàm có bước nhảy dọc theo một cạnh vẫn có biến phân hữu hạn, nên phương pháp này có thể giữ được các cạnh. @exr:fper-rof là trường hợp đơn giản nhất. Boykov và Kolmogorov dùng các lát cắt cực tiểu với nhiều điểm ảnh kề cho các đường cong và các mặt có diện tích nhỏ nhất vào năm 2003 [@boykovkolmogorov2003].

## Đi tiếp từ đây

Chương 7 tìm hằng số tốt nhất trong @eq:fper-isoperimetric, và đó là hằng số của hình cầu. Trong Mục 8.5, một tập có chu vi hữu hạn trở thành một dòng $n$ chiều, và $D1_E$ trở thành biên của nó. Các chương sau hỏi một tập có chu vi nhỏ nhất trơn đến mức nào.

N33 dùng các tập có chu vi hữu hạn cho các biên tự do. Các luồng cực đại của @alg:fper-min-cut là một chủ đề của D12, và C6 xét các ảnh.

## Sách khác

[@maggi2012] là một giáo trình về các tập có chu vi hữu hạn với nhiều bài toán biến phân. [@ambrosiofuscopallara2000] xét tất cả các hàm có biến phân bị chặn, kể cả các hàm có giá trị vectơ. [@evansgariepy2015] có một trình bày ngắn bên cạnh công thức diện tích và công thức đối diện tích. [@giusti1984] đi từ định nghĩa đến tính chính quy của các mặt cực tiểu.

Thư viện Mathlib [@mathlib2026] có biến phân của một hàm trên đường thẳng dưới tên `eVariationOn`, các độ đo vectơ, và định lý divergence trên các hình hộp. Ta không tìm thấy các tập có chu vi hữu hạn hay một biên rút gọn ở đó.
