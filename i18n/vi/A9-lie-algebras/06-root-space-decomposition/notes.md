---
title: "Ghi chú"
source: content/A9-lie-algebras/06-root-space-decomposition/notes.md
source_hash: "9871183f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Killing tìm ra các nghiệm trong một loạt bài báo bắt đầu năm 1888 [@killing1888]. Với một phần tử $x$ của một đại số Lie, ông nghiên cứu phương trình đặc trưng $\det(t - \operatorname{ad} x) = 0$, có các nghiệm là hàm của $x$. Đây là nguồn gốc của tên gọi nghiệm. Ông lấy một $x$ mà $0$ có bội nhỏ nhất. Các dây nghiệm và các số nguyên của Mục 6.7 nằm trong bài báo thứ hai [@killing1888b], và đại số $G_2$ cũng vậy. Một vài chứng minh của ông có lỗ hổng. Cartan đưa ra các chứng minh đầy đủ trong luận án năm 1894 của ông [@cartan1894], và đại số con $H$ ngày nay mang tên ông. Hawkins kể lại lịch sử này trong [@hawkins2000]. Định lý liên hợp (@thm:rtsp-conjugacy) là của Chevalley.

## Đi tiếp từ đây

Chương 7 lấy các tính chất của @thm:rtsp-euclidean làm định nghĩa của một hệ nghiệm và nghiên cứu các tập vectơ như vậy mà không cần một đại số Lie. Chương 8 nghiên cứu nhóm mà các phép phản xạ sinh ra. Chương 9 phân loại các hệ nghiệm và trở lại từ chúng đến các đại số. Chương 10 gom thông tin của mọi móc vào một đại số, và các Chương 11 và 12 nghiên cứu các trọng của mọi môđun.

Trong Mathlib [@mathlib2026] một đại số con Cartan là `LieSubalgebra.IsCartanSubalgebra`, và một không gian nghiệm là `LieAlgebra.rootSpace`. Với các đại số có dạng Killing không suy biến, @thm:rtsp-dim-one là `LieAlgebra.IsKilling.finrank_rootSpace_eq_one`, và `LieAlgebra.IsKilling.rootSystem` cho các nghiệm dưới dạng một hệ nghiệm. Định lý liên hợp chưa có trong Mathlib.

## Sách khác

[@humphreys1972, Section 8] có cùng con đường từ các đại số con xuyến tối đại đến không gian euclid, và các Mục 15 và 16 của nó xử lý các đại số con Cartan trong trường hợp tổng quát. [@erdmannwildon2006, Chapter 10] đi chậm rãi, với nhiều ví dụ. [@fultonharris1991, Part III] tính các nghiệm và các môđun của mỗi dãy cổ điển trong các bài giảng riêng.
