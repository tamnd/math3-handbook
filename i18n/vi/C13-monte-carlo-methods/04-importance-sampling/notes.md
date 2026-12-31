---
title: "Ghi chú"
source: content/C13-monte-carlo-methods/04-importance-sampling/notes.md
source_hash: "232b836e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kahn và Marshall đã mô tả lấy mẫu quan trọng vào năm 1953 như một trong nhiều cách để giảm cỡ mẫu của các phép tính Monte Carlo [@kahn1953]. Siegmund đã dùng phép nghiêng mũ cho bởi nghiệm của hàm sinh tích lũy để mô phỏng các xác suất sai lầm của các kiểm định tuần tự [@siegmund1976]; @sec:imps-siegmund theo ý tưởng của ông cho một bước ngẫu nhiên. Liu phát biểu quy tắc rằng $n$ lần rút có trọng số có giá trị bằng $n/(1 + \operatorname{Var} w)$ lần rút từ phân phối mục tiêu [@liu1996, p. 922]. Quy tắc này dẫn tới cỡ mẫu hiệu dụng, và về quy tắc này Liu dẫn chiếu tới công trình của Kong, Liu và Wong về phép điền khuyết tuần tự [@kong1994]. Hesterberg đã đề xuất các hỗn hợp phòng vệ vào năm 1995 [@hesterberg1995]. Cùng năm đó, Veach và Guibas đã đưa ra lấy mẫu quan trọng nhiều đề xuất và quy tắc kinh nghiệm cân bằng cho việc kết xuất hình ảnh [@veach1995], và luận án của Veach chứng minh cận của @thm:imps-balance-heuristic [@veach1997, Theorem 9.2]. Chatterjee và Diaconis đã chứng minh cỡ mẫu $e^L$ vào năm 2018 [@chatterjee2018].

## Sách khác

[@owen2013] là một cuốn sách miễn phí về các phương pháp Monte Carlo, có các chương về lấy mẫu quan trọng. [@asmussen2007] là một giáo trình sau đại học về mô phỏng, có các chương về giảm phương sai và về các biến cố hiếm.

Mathlib có phép đổi độ đo dưới tên `MeasureTheory.integral_toReal_rnDeriv_mul`, đạo hàm Radon-Nikodym dưới tên `MeasureTheory.Measure.rnDeriv`, entropy tương đối dưới tên `InformationTheory.klDiv` và luật mạnh số lớn dưới tên `ProbabilityTheory.strong_law_ae` [@mathlib2026]. Các định lý của chương này, từ phân phối giới hạn của ước lượng tự chuẩn hóa đến cận của Veach, không có trong Mathlib.
