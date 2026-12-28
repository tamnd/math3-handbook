---
title: "Ghi chú"
source: content/A15-finite-group-theory/07-fitting-subgroups/notes.md
source_hash: "ef8edee2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo dài của Fitting về các nhóm hữu hạn xuất hiện năm 1938 [@fitting1938]. Trong bài báo này, ông chứng minh rằng tích của hai nhóm con chuẩn tắc lũy linh là lũy linh. Nhóm con chuẩn tắc lũy linh lớn nhất nay mang tên ông.

Wielandt nghiên cứu các nhóm con á chuẩn tắc năm 1939 dưới tên "nachinvariante Untergruppen" [@wielandt1939]. Ông chứng minh rằng họ các nhóm con này đóng dưới phép lấy giao và phép lấy nhóm con sinh bởi hai nhóm con, nếu nhóm có một dãy hợp thành. Định lý Baer lấy từ một bài báo năm 1957 về các phần tử Engel [@baer1957]. Alperin và Lyons đưa ra một chứng minh dài hai trang năm 1971 [@alperinlyons1971].

Hall và Higman cần bổ đề của họ cho một câu hỏi của Burnside: một nhóm hữu hạn có số phần tử sinh cho trước và số mũ cho trước thì lớn đến đâu [@hallhigman1956]? Nhóm $F^*(G)$ lấy từ một bài báo năm 1970 của Bender về các nhóm có 2-nhóm con Sylow abel [@bender1970].

Sylvester đếm các hệ năm bộ ghép cặp năm 1844 [@sylvester1844]. Kết quả rằng $S_n$ không có tự đẳng cấu ngoài với $n \ne 6$ thường được ghi công cho một bài báo năm 1895 của Hölder [@holder1895a]. Janusz và Rotman trình bày ngắn gọn và hiện đại tự đẳng cấu ngoài của $S_6$ [@janusz1982].

## Đi tiếp từ đây

Chương 10 dùng các lũy thừa $T^k$ của một nhóm đơn làm đế của các nhóm hoán vị nguyên thủy. Trong sự phân loại các nhóm đơn hữu hạn, chủ đề của Chương 11, người ta xét $F^*$ của tâm hóa tử của một phép đối hợp. Ở đó, một thành phần là dấu vết đầu tiên của một nhóm đơn đã biết.

## Sách khác

Isaacs trình bày các nhóm con á chuẩn tắc và định lý Baer từ sớm, và các thành phần muộn hơn nhiều [@isaacs2008, Chapters 2 and 9]. Kurzweil và Stellmacher đặt các nhóm con á chuẩn tắc và các thành phần trong cùng một chương [@kurzweil2004, Chapter 6]. Aschbacher có một chương về $F^*(G)$ hướng tới sự phân loại [@aschbacher2000, Chapter 11].

Mathlib có các nhóm con á chuẩn tắc dưới tên `Subgroup.IsSubnormal`, cùng với giao, ảnh và nghịch ảnh [@mathlib2026]. Chúng tôi không tìm thấy ở đó nhóm con Fitting, các thành phần và các nhóm $p$-giải được.
