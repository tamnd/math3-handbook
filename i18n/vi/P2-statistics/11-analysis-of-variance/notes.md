---
title: "Ghi chú"
source: content/P2-statistics/11-analysis-of-variance/notes.md
source_hash: "8bf8301a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ronald Fisher đưa ra từ variance (phương sai) năm 1918, trong một bài báo về sự di truyền các tính trạng, bài báo này tách một phương sai thành các phần do những nguyên nhân khác nhau [@fisher1918; @miller2026v]. Bảng phân tích phương sai đầu tiên xuất hiện trong một ghi chú của Fisher trong bài báo năm 1923 của Student về các thí nghiệm giống ngũ cốc [@miller2026v]. Cuốn sách năm 1925 của Fisher làm cho phương pháp được biết đến rộng rãi. Chương VII của sách viết về các tương quan nội lớp, như trong @ex:anova-seed-lots, và về phân tích phương sai. Nó mô tả “việc tách phần phương sai quy được cho một nhóm nguyên nhân khỏi phần phương sai quy được cho các nhóm khác”, và cho một bảng của $z = \frac12\ln F$ [@fisher1925].

George Snedecor lập bảng cho chính tỉ số của các bình phương trung bình năm 1934 và đặt tên nó là $F$ theo tên Fisher [@snedecor1934; @miller2026f]. Tên ngắn ANOVA xuất hiện trong một bài báo của John Tukey năm 1949 [@miller2026v]. Trong cùng bài báo đó, Tukey đề xuất so sánh từng trung bình sau kiểm định $F$ bằng các khoảng trống giữa các trung bình đã sắp thứ tự [@tukey1949]. Henry Scheffé đưa ra phương pháp của ông cho mọi tương phản năm 1953 và so sánh nó với phương pháp Tukey [@scheffe1953]. Các nguyên tắc lặp lại, ngẫu nhiên hóa và kiểm soát cục bộ của Fisher đến từ công trình của ông về các thí nghiệm đồng ruộng ở Rothamsted và cuốn sách năm 1935 của ông về thiết kế thí nghiệm [@fisher1935; @krishnan1997].

## Đi tiếp từ đây

Chương 12 phát triển mô hình tuyến tính chuẩn tổng quát: các phân phối không trung tâm, định lý Cochran và kiểm định $F$ cho mọi giả thuyết tuyến tính, với kiểm định $F$ một nhân tố là một hệ quả. P7 mở rộng phân tích phương sai sang các hiệu ứng ngẫu nhiên và các thành phần phương sai, cho bố trí một nhân tố cân bằng. Các mô hình hỗn hợp tổng quát và các phép đo lặp lại là những mở rộng xa hơn, mà P7 không xét. Trong học máy, cùng phép so sánh các mô hình lồng nhau dùng để chọn giữa các mô hình, và việc tách một phương sai thành các phần đo mức độ mà mỗi đầu vào giải thích được.

## Đọc thêm

Cuốn sách năm 1925 của Fisher trình bày phương pháp như cách ông dạy nó lần đầu, với các ví dụ tính toán của thời đó [@fisher1925]. Bài báo năm 1953 của Scheffé là một trình bày ngắn và rõ ràng về ba phương pháp so sánh bội [@scheffe1953]. Cuốn sách năm 1935 của Fisher về thiết kế thí nghiệm giải thích các khối ngẫu nhiên và hình vuông Latin ngay từ đầu, với các lý do của việc ngẫu nhiên hóa và phép phân tích cho mỗi thiết kế [@fisher1935]. Bài tổng quan ngắn của Krishnan về công trình của Fisher liệt kê các thiết kế này, cùng phân tích phương sai của chúng, trong số các đóng góp của ông [@krishnan1997].

## Lean

@thm:anova-decomposition là một đẳng thức về tổng hữu hạn: sau phép thế $Y_{ij} - \overline{Y} = (\overline{Y}_{i\cdot} - \overline{Y}) + (Y_{ij} - \overline{Y}_{i\cdot})$, số hạng chéo triệt tiêu nhờ `Finset.sum_sub_distrib` và `Finset.mul_sum`. Các chứng minh bằng phép chiếu của @thm:anova-f-null và @thm:anova-two-way-decomposition dùng các phép chiếu trực giao lên các không gian con, `Submodule.orthogonalProjection` trong Mathlib, và phân phối của một vectơ chuẩn được chiếu, điều mà Mathlib chưa có. @thm:anova-scheffe dựa trên bất đẳng thức Cauchy-Schwarz, `inner_mul_le_norm_mul_norm`. Một mô-đun Lean `Math3/P2/Ch11Anova.lean` sẽ chứng minh bốn kết quả này.
