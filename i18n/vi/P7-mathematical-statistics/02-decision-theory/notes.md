---
title: "Ghi chú"
source: content/P7-mathematical-statistics/02-decision-theory/notes.md
source_hash: "b7fdb264"
translator: agent
reviewed_by: ""
---

## Lịch sử

Abraham Wald đưa các quyết định thành đối tượng của thống kê, trong các bài báo từ năm 1939 trở đi và trong một cuốn sách năm 1950. Ông chứng minh rằng, dưới một số điều kiện, các quy tắc Bayes cùng với các giới hạn của chúng tạo thành một lớp đầy đủ [@wald1949a]. Joseph Hodges và Erich Lehmann tìm ra ước lượng minimax của một tỉ lệ [@hodgeslehmann1950]. Năm 1951 họ suy ra từ cận Cramér-Rao rằng trung bình của dữ liệu chuẩn chấp nhận được trong một chiều [@hodgeslehmann1951], còn Colin Blyth chứng minh điều đó bằng dãy tiên nghiệm của ông [@blyth1951]. Charles Stein đưa ra một điều kiện tổng quát cho tính chấp nhận được vào năm 1955 [@stein1955].

Năm 1956 Stein chứng minh rằng với tổng sai số bình phương, trung bình không chấp nhận được trong ba chiều trở lên [@stein1956a]. Công thức @eq:dcsn-james-stein lấy từ một bài báo năm 1961 của Willard James và Stein, và bài báo đó cũng chứng minh tính chấp nhận được trong hai chiều. Ta theo chứng minh bằng tích phân từng phần trong bài báo năm 1981 của Stein [@stein1981]. Lawrence Brown liên hệ tính chấp nhận được trong $\mathbb{R}^d$ với câu hỏi liệu một chuyển động ngẫu nhiên có trở lại gần điểm xuất phát hay không [@brown1971a]. Bài báo của E. J. G. Pitman về vị trí và tỉ lệ ra đời năm 1939 [@pitman1939].

## Đi tiếp từ đây

Chương 4 tìm các kiểm định tốt nhất dưới một điều kiện đối xứng. Chương 8 chặn dưới rủi ro minimax cho các hàm và các mật độ. Trong Chương 12, các rủi ro của một mô hình trơn được so sánh ở gần một điểm. Ở đó một định lý minimax đúng cho mọi quy tắc, và sự co chỉ có ích trên một tập nhỏ.

## Sách khác

Lehmann và Casella trình bày tính đẳng biến, các quy tắc Bayes, các quy tắc minimax và sự co trong các Chương 3 đến 5 [@lehmann1998]. Bài báo của Bradley Efron và Carl Morris trên Scientific American kể câu chuyện về các cầu thủ cho độc giả phổ thông [@efronmorris1977].

## Lean

Mathlib có `ProbabilityTheory.bayesRisk`, `ProbabilityTheory.minimaxRisk` và bất đẳng thức `ProbabilityTheory.iSup_bayesRisk_le_minimaxRisk`, chính là @eq:dcsn-prior-bound. Thư viện này cũng có các ước lượng Bayes và hạch hậu nghiệm [@mathlib2026]. Nó không có quy tắc chấp nhận được, đồng nhất thức Stein và định lý minimax cho $\Theta$ hữu hạn.
