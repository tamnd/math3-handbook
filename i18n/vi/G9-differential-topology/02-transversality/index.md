---
title: "Tính hoành"
source: content/G9-differential-topology/02-transversality/index.md
source_hash: "44a0ce37"
translator: agent
reviewed_by: ""
---

Đường thẳng $y = 1/2$ cắt parabol $y = x^2$ tại hai điểm, còn đường thẳng $y = -1/2$ không gặp nó. Nếu bạn đẩy nhẹ một trong hai đường thẳng này, số điểm chung vẫn giữ nguyên. Đường thẳng $y = 0$ tiếp xúc với parabol tại một điểm. Hầu như mọi phép đẩy nhẹ đường thẳng này đều cho hai điểm chung hoặc không có điểm chung nào, như @fig:trnv-opening cho thấy. Các hình thuộc loại thứ nhất vẫn giữ nguyên dạng sau một thay đổi nhỏ, còn một hình thuộc loại thứ hai có thể được biến thành một hình thuộc loại thứ nhất.

::: figure fig:trnv-opening {fig=g9-trnv-opening width=1.0}
Một parabol và các đường thẳng $y = c$ với $c = 1/2$, $0$ và $-1/2$, cùng với số điểm chung như một hàm của $c$. (a) Đường thẳng $y = 1/2$ cắt parabol hai lần. (b) Đường thẳng $y = 0$ tiếp xúc với parabol. (c) Đường thẳng $y = -1/2$ không gặp parabol. (d) Số điểm chung là hằng ở gần mỗi $c \neq 0$ và nhảy tại $c = 0$.
:::

Chương này biến cả hai nhận xét thành định lý cho các ánh xạ giữa các đa tạp. Nhờ các định lý đó, ta tìm ra một ánh xạ ở vị trí tổng quát trông như thế nào. Mỗi chương sau của cuốn này đều dùng các công cụ này để đưa một đối tượng nào đó về vị trí tổng quát.

## Mục tiêu

Sau chương này bạn có thể:

- xác định một ánh xạ từ một đa tạp có biên có hoành với một đa tạp con hay không, và tìm nghịch ảnh của đa tạp con đó cùng với biên của nghịch ảnh đó;
- thay một ánh xạ liên tục bằng một ánh xạ trơn ở gần nó, và thay một đồng luân giữa các ánh xạ trơn bằng một đồng luân trơn;
- đẩy một ánh xạ cho đến khi nó hoành với một đa tạp con, đồng thời giữ cố định nó ở gần một tập đóng mà tại đó nó đã hoành;
- tìm xem phần bù của một đa tạp con liên thông ra sao, và biến một ánh xạ của một mặt thành một phép nhúng khi số chiều của đích ít nhất là 5;
- chứng minh rằng các phép dìm, các phép nhúng và các ánh xạ hoành của một đa tạp compact vẫn giữ tính chất của mình sau những thay đổi nhỏ có đạo hàm cấp một nhỏ;
- dùng jet để liệt kê các điểm kỳ dị mà một ánh xạ ở vị trí tổng quát có thể có;
- đếm các giao điểm của hai đường cong đóng bằng một chương trình, và chứng nhận rằng kết quả đếm là đúng.

## Kiến thức cần có

Từ G4 bạn cần các ánh xạ [[transverse-maps|hoành]] cùng với nghịch ảnh và các họ của chúng (@def:pou-transverse, @prop:pou-transversality, @prop:pou-parametric), các [[smooth-homotopy|đồng luân trơn]] (@def:pou-smooth-homotopy), các [[smooth-partition-of-unity|phân hoạch đơn vị]] (@thm:pou-partition-exists) và định lý Sard (@thm:pou-sard). Bạn cũng cần các [[manifold-with-boundary|đa tạp có biên]] (@def:smf-manifold-with-boundary) và [[normal-bundle|phân thớ pháp]] (@def:vbd-normal-bundle). Từ Chương 1 bạn cần các nghịch ảnh có biên (@thm:msrd-preimage-boundary) và các phép nhúng đóng (@thm:msrd-whitney). @sec:trnv-complement dùng [[fundamental-group|nhóm cơ bản]] của G5 (@def:fgrp-fundamental-group). Nếu bỏ qua mục đó, bạn không cần nhóm đồng luân nào.
