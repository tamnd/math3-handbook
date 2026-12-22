---
title: Ghi chú
source: content/A6-modules/01-modules-over-rings/notes.md
source_hash: "b57b518f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Môđun trên các vành không giao hoán đến từ hai nguồn. Nguồn thứ nhất là lý thuyết iđêan, nơi Dedekind và sau đó Noether (A4, Chương 8) dùng môđun trên các vành giao hoán. Nguồn thứ hai là lý thuyết đại số, chẳng hạn các quaternion của Hamilton [@hamilton1844] và các đại số nhóm của Frobenius và Molien. Năm 1929, Noether nối hai nguồn này lại với nhau [@noether1929]. Bà xem một biểu diễn của một đại số như một môđun trên đại số đó, nhờ vậy các câu hỏi về ma trận trở thành các câu hỏi về môđun. Khi đó các định lý đẳng cấu làm thay công việc mà trước đó các phép tính ma trận phải làm.

Quiver ra đời muộn hơn. Năm 1890, Kronecker phân loại các cặp ma trận, và đó chính là sự phân loại các biểu diễn của quiver Kronecker. Năm 1972, Gabriel đặt tên cho quiver và chứng minh rằng một quiver liên thông chỉ có hữu hạn biểu diễn không phân tích được khi và chỉ khi đồ thị của nó là một sơ đồ Dynkin loại A, D hoặc E [@gabriel1972]. Cũng chính các sơ đồ này phân loại các đại số Lie đơn, mà ta sẽ gặp trong A9.

## Đi tiếp từ đây

Chương 2 xây dựng dãy khớp của các môđun trên một vành bất kỳ, và Chương 3 dùng @thm:lmod-summands-idempotents để mô tả môđun xạ ảnh như các hạng tử trực tiếp của môđun tự do. Chương 9 chứng minh rằng một môđun có độ dài hữu hạn là tổng của các môđun không phân tích được theo một cách duy nhất, và @prop:lmod-two-vertex là trường hợp đầu tiên của kết quả đó. Các Chương 10 và 11 chứng minh rằng $k[G]$, với $G$ hữu hạn và đặc số của $k$ không chia hết $|G|$, là một tích các vành ma trận trên các vành chia. A8 xây dựng lý thuyết biểu diễn trên nền tảng này. Chương 13 trở lại với các quaternion và các tâm hóa tử kép.

Trong Mathlib [@mathlib2026], một môđun trên một vành bất kỳ là `Module R M`, vành đối là `MulOpposite R`, viết là `Rᵐᵒᵖ`, đại số nhóm là `MonoidAlgebra k G`, và vành tự đồng cấu là `Module.End R M`. @thm:lmod-end-of-r là `RingEquiv.moduleEndSelf`, và số cơ sở bất biến là lớp `InvariantBasisNumber`, với một instance cho mọi vành giao hoán không tầm thường. Mathlib có quiver (`Quiver`) và các đường đi của chúng, nhưng chưa có các biểu diễn của quiver dưới dạng môđun trên đại số đường đi.

## Sách khác

[@lam1999, Chapter 1] trình bày môđun tự do và số cơ sở bất biến, với vành của @prop:lmod-no-ibn và nhiều ví dụ khác. [@andersonfuller1992, Chapters 1 and 2] trình bày môđun trái và môđun phải, song môđun và vành tự đồng cấu, và cố định cẩn thận phía của mỗi tác động.
