---
title: "Ghi chú"
source: content/N9-partial-differential-equations/05-heat-equation/notes.md
source_hash: "f3cc9d6c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn sách năm 1822 của Joseph Fourier đưa ra phương trình truyền nhiệt và giải nó bằng chuỗi cho các vật hữu hạn và bằng tích phân cho một đường thẳng vô hạn [@fourier1822]. Jean-Marie Duhamel nghiên cứu một vật trong môi trường xung quanh có nhiệt độ thay đổi theo thời gian. Ông xây dựng nghiệm từ các nghiệm ứng với môi trường xung quanh không đổi [@duhamel1833]. Nguyên lý mang tên ông ngày nay tổng quát hơn.

Thomson trình bày bài báo của ông về sự nguội đi của Trái Đất tại Edinburgh năm 1862 [@thomson1862]. Ước lượng của ông vào khoảng $100$ triệu năm, với biên độ rộng, vì nhiệt độ nóng chảy và hệ số khuếch tán của đá chưa được biết rõ. Các nhà địa chất và sinh học cần nhiều thời gian hơn cho các tầng đá và cho sự tiến hóa, và cuộc tranh cãi kéo dài hàng chục năm. Hiện tượng phóng xạ được phát hiện năm 1896.

Bài báo năm 1935 của Tychonoff chứa ví dụ của @sec:pht-tychonoff và một định lý về tính duy nhất cho các nghiệm tăng không nhanh hơn $e^{a|x|^2}$ [@tychonoff1935b]. Bài báo viết bằng tiếng Pháp, và ở trang đầu tên ông có dạng tiếng Pháp mà ta dùng ở đây. Điều kiện @eq:pht-parabolic-condition có trong bài báo của Courant, Friedrichs và Lewy [@courant1928].

## Đi tiếp từ đây

Chương 7 giải phương trình truyền nhiệt trên một thanh, rồi trên mọi tập mở bị chặn, bằng chuỗi các hàm riêng. Chương 8 nghiên cứu phương trình truyền nhiệt bằng một năng lượng, và chứng minh rằng quá khứ là duy nhất trên một tập bị chặn. Chương 10 dùng nhân cho các luật bảo toàn có độ nhớt nhỏ. Chương 11 trở lại với nhân bằng biến đổi Fourier. Khía cạnh xác suất của nhân thuộc về P4 và P6.

## Sách khác

[@evans2010, Section 2.3] có nhân nhiệt, nguyên lý Duhamel, tính chất giá trị trung bình và nguyên lý cực đại mạnh, cùng một chứng minh bằng năng lượng rằng quá khứ là duy nhất. [@john1982, Chapter 7] có ví dụ của Tychonoff với cùng ước lượng bằng một đường tròn trong mặt phẳng phức, và định lý của Widder. [@strauss2008, Chapters 2 and 3] xét đường thẳng và nửa đường thẳng với nhiều ví dụ.

Mathlib có tích phân Gauss dưới tên `integral_gaussian` và phép lấy đạo hàm dưới dấu tích phân dưới tên `hasDerivAt_integral_of_dominated_loc_of_deriv_le` [@mathlib2026]. Bài toán Cauchy cho phương trình truyền nhiệt, nguyên lý cực đại của nó và ví dụ của Tychonoff chưa có trong Mathlib.
