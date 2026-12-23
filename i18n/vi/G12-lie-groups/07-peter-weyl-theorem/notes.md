---
title: "Ghi chú"
source: content/G12-lie-groups/07-peter-weyl-theorem/notes.md
source_hash: "87c6c177"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1905, Schur cho lý thuyết đặc trưng của các nhóm hữu hạn một nền tảng mới [@schur1905]. Bổ đề của ông là điểm xuất phát của Mục 7.2. Với tích phân của Hurwitz [@hurwitz1897], các chứng minh ấy cũng đúng cho các nhóm Lie compact. Weyl dùng tích phân này cho các nhóm nửa đơn [@weyl1925]. Năm 1927, Peter và Weyl chứng minh tính đầy đủ của các biểu diễn của một nhóm liên tục đóng [@peterweyl1927]. Bài báo năm 1939 của Tannaka viết về một định lý đối ngẫu cho các nhóm tôpô không giao hoán [@tannaka1939]. @exr:pewe-tannaka là một định lý thuộc loại này.

Diaconis và Shahshahani dùng các đặc trưng để tìm tốc độ của một bước ngẫu nhiên trên các hoán vị: cần bao nhiêu phép chuyển vị ngẫu nhiên để trộn đều một bộ bài [@diaconisshahshahani1981]? Cuốn sách [@diaconis1988] viết về các biểu diễn nhóm trong xác suất và thống kê. Rosenthal đưa phương pháp này sang $SO(n)$, với các phép xoay một góc cố định trong các mặt phẳng ngẫu nhiên [@rosenthal1994]. Trong một số trường hợp, ông tìm ra một ngưỡng cắt: khoảng cách đến độ đo Haar ở gần giá trị lớn nhất trong một thời gian dài, rồi giảm trong một thời gian ngắn.

## Nghiên cứu gần đây

Cận trên của ta cần một phân phối bất biến dưới phép liên hợp. Bây giờ giả sử mỗi bước là một trong hữu hạn phép quay, được chọn với xác suất bằng nhau từ $a_1, \dots, a_k$ và các nghịch đảo của chúng. Khi đó không bao giờ có mật độ (@pit:pewe-finite-steps). Nhưng trên $L^2(SU(2))$, ta có thể xét toán tử $h \mapsto \frac1{2k}\sum_i (R_{a_i}h + R_{a_i^{-1}}h)$. Nó có một khe phổ nếu trên các hàm có trung bình $0$, chuẩn của nó nhỏ hơn $1$. Khi đó các trung bình của mỗi $h \in L^2$ hội tụ nhanh theo cấp số mũ. Bourgain và Gamburd chứng minh sự tồn tại của khe phổ cho các phần tử sinh ra một nhóm con tự do và có các phần tử ma trận là số đại số [@bourgaingamburd2008]. Định lý của họ có một giả thiết yếu hơn, một tính chất Diophantus không giao hoán.

## Sách khác

[@broeckertomdieck1985, Chapter III] viết về các hàm biểu diễn, còn [@knapp2023, Chapter IV] và [@duistermaatkolk2000, Chapter 4] xét các nhóm Lie compact. [@folland2016] là một giáo trình về giải tích điều hòa trừu tượng. Với các nhóm hữu hạn, xem A8. Lý thuyết tổng quát về các biểu diễn unita là chủ đề của N26.

Mathlib có các toán tử compact với tên `IsCompactOperator`, và tính trực giao của các đặc trưng của một nhóm hữu hạn với tên `FDRep.char_orthonormal` [@mathlib2026].

Chương 8 nghiên cứu các xuyến cực đại của một nhóm compact liên thông, và Chương 9 tìm các đặc trưng của mọi biểu diễn bất khả quy của nó.
