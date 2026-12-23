---
title: "Ghi chú và lịch sử"
source: content/N16-ergodic-theory/01-measure-preserving/notes.md
source_hash: "01e7fb26"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1931 Koopman viết một dòng của cơ học Hamilton thành một họ toán tử unita [@koopman1931]. Năm sau đó von Neumann biến phương pháp này thành một lý thuyết [@vonneumann1932b]. Toán tử $U_T$ mang tên Koopman.

Năm 1942 Halmos và von Neumann mô tả các không gian xác suất đẳng cấu với một khoảng có độ đo Lebesgue [@halmosvonneumann1942]. Năm 1949 Rokhlin còn cho phép có thêm các điểm có khối lượng dương, nhiều nhất là đếm được [@rokhlin1949]. Bài tổng quan của Halmos cho thấy tình trạng của lý thuyết vào năm 1949 [@halmos1949].

Rényi nghiên cứu các khai triển của số thực bao gồm các chữ số nhị phân, các liên phân số và các chữ số theo một cơ số $\beta$ không nguyên [@renyi1957]. Parry tìm ra công thức cho mật độ bất biến của $x \mapsto \beta x \bmod 1$ [@parry1960].

Phương pháp Ulam là một đề xuất trong cuốn sách về các bài toán của ông [@ulam1960]. Năm 1976 Li chứng minh rằng nó hội tụ với các ánh xạ trơn từng mảnh có $\lvert T' \rvert > 2$ và có một mật độ bất biến duy nhất [@li1976].

Năm 1857 Boole tìm ra rằng $x \mapsto x - \frac1x$ không làm thay đổi tích phân trên đường thẳng [@boole1857]. Năm 1973 Adler và Weiss chứng minh rằng ánh xạ Boole là ergodic đối với độ đo Lebesgue trên đường thẳng [@adlerweiss1973]. Lời giải của ta cho @exr:mps-boole-ergodic không phải là chứng minh của họ.

## Đi tiếp đến đâu

Chương 2 hỏi một điểm quay lại một tập thường xuyên tới mức nào, và Chương 3 chứng minh rằng các trung bình dọc theo một quỹ đạo hội tụ. Chương 4 cho thấy ánh xạ con mèo là ergodic và trộn. Phép biến đổi Gauss và toán tử chuyển của nó trở lại trong Chương 6, và toán tử $U_T$ trong Chương 7. Chương 9 định nghĩa khi nào hai hệ là đẳng cấu.

## Sách khác

Einsiedler và Ward trình bày các ánh xạ bảo toàn độ đo, tính ergodic và toán tử $U_T$ trong các Mục 2.1, 2.3 và 2.4 của cuốn sách của họ [@einsiedler2011]. Walters trình bày các ánh xạ bảo toàn độ đo và tính ergodic trong Chương 1 [@walters1982], còn Petersen trong các Chương 1 và 2 [@petersen1983]. Viana và Oliveira có nhiều ví dụ trong Mục 1.3, các mở rộng tự nhiên trong Mục 2.4 và các phép hoán vị các đoạn trong Mục 7.3 [@viana2016].

Trong Mathlib, `MeasureTheory.MeasurePreserving` là khái niệm ánh xạ bảo toàn độ đo của @def:mps-system, và `Ergodic` là khái niệm của @def:mps-ergodic. Các định lý `AddCircle.ergodic_add_left` và `AddCircle.ergodic_nsmul` chứa các kết quả của ta về các phép quay vô tỉ và về ánh xạ nhân đôi [@mathlib2026].
