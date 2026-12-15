---
title: "Tập hợp, hàm và thương trong Lean"
source: content/F4-formal-mathematics/08-sets-functions-quotients/index.md
source_hash: "0185cafc"
translator: agent
reviewed_by: ""
---

F1 xây dựng toán học trên tập hợp, hàm và quan hệ tương đương. Lean xây dựng nó trên các kiểu. Chương này cho thấy các khái niệm của F1 sống bên trong lý thuyết kiểu ra sao. Một tập hợp là một vị từ trên một kiểu, và một song ánh là một cấu trúc kèm một hàm ngược. Một tập hữu hạn là một danh sách không có thứ tự và không lặp lại, và một thương là một kiểu mới với quy tắc bằng nhau của riêng nó. @fig:sfq-opening cho thấy ý tưởng đầu tiên trong số đó.

::: figure fig:sfq-opening {fig=f4-sfq-opening width=1.0}
Tập các số chẵn nhỏ hơn 8 được vẽ theo ba cách. Bên trái: một vùng của kiểu `ℕ`. Ở giữa: vị từ gửi mỗi số tới phát biểu `Even x`, đúng hoặc sai. Bên phải: kiểu con `↥s`, mà các hạng thức của nó là các cặp gồm một số và một chứng minh rằng số đó thuộc `s`.
:::

Mục 8.1 định nghĩa tập hợp như vị từ và chứng minh lại các đẳng thức của F1. Mục 8.2 bàn về ảnh và nghịch ảnh. Mục 8.3 bàn về các ánh xạ đơn ánh, toàn ánh và song ánh, và cấu trúc `Equiv` giữ một ánh xạ cùng với ánh xạ ngược của nó. Mục 8.4 bàn về tập hữu hạn, kiểu hữu hạn và nguyên lý chuồng bồ câu. Mục 8.5 biến một tập hợp thành một kiểu. Mục 8.6 xây dựng các thương, các số nguyên modulo $n$ và các số hữu tỉ. Mục 8.7 giải thích hai nguyên lý ngoại diên, cho hàm và cho mệnh đề, và cho thấy nguyên lý thứ nhất là một định lý trong Lean.

## Mục tiêu

Học xong chương này, bạn có thể:

- đọc và viết tập hợp trong Lean, và chứng minh các đẳng thức tập hợp bằng `ext`, `rintro` và `simp`;
- chứng minh các sự kiện về ảnh và nghịch ảnh bằng mẫu `⟨x, hx, rfl⟩`;
- chứng minh rằng một ánh xạ là đơn ánh hay toàn ánh, và xây dựng một `Equiv` cùng ánh xạ ngược của nó;
- giải thích vì sao một song ánh cho một `Equiv` chỉ khi có tiên đề chọn;
- tính toán với `Finset`, chứng minh các tổng bằng quy nạp, và dùng nguyên lý chuồng bồ câu;
- dùng một tập hợp như một kiểu, cùng phép ép kiểu của nó sang kiểu bao quanh;
- xây dựng một thương từ một setoid, định nghĩa một hàm trên nó bằng `Quotient.lift`, và chứng minh rằng hàm đó xác định tốt;
- giải thích tính ngoại diên của hàm và tính ngoại diên của mệnh đề, và chứng minh tính chất thứ nhất từ `Quot.sound`.

## Kiến thức cần có

Bạn cần Chương 1 tới Chương 7 của cuốn sách này. Cụ thể, bạn cần các cấu trúc và kiểu con từ Chương 4 (@def:cls-subtype), các tiên đề của nhân kiểm tra từ Mục 3.7 (@def:tac-standard-axioms), và các tactic của Chương 7. Từ F1, bạn cần tập hợp (Chương 4), hàm (Chương 5), quan hệ tương đương và thương (Chương 6), và tập hữu hạn cùng phép đếm (Chương 10).
