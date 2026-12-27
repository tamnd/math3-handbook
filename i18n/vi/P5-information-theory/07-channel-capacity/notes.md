---
title: "Ghi chú"
source: content/P5-information-theory/07-channel-capacity/notes.md
source_hash: "18c5ba86"
translator: agent
reviewed_by: ""
---

## Lịch sử

Claude Shannon định nghĩa dung lượng của một kênh vào năm 1948 [@shannon1948]. Năm 1956, ông đặt câu hỏi về dung lượng khi không có bất kỳ sai số nào [@shannon1956]. Ông đưa ra mã gồm năm từ cho ngũ giác, và László Lovász chứng minh vào năm 1979 rằng mã này là tối ưu [@lovasz1979a]. Suguru Arimoto [@arimoto1972] và Richard Blahut [@blahut1972] công bố thuật toán của chương này vào năm 1972.

Neri Merhav và Meir Feder thuật lại rằng Robert Gallager là người đầu tiên nhận ra rằng cái giá cho một nguồn chưa biết là một dung lượng. L. Davisson và A. Leon-Garcia, B. Ryabko và những người khác tìm ra điều này một cách độc lập [@merhavfeder1998]. Cũng bài tổng quan đó mô tả kết quả của @exr:cpty-most-sources.

## Đi tiếp từ đây

Chương 8 chứng minh rằng không mã nào có thể vượt qua dung lượng, và chương đó cũng xét phản hồi. Chương 9 chứng minh rằng có các mã đạt tới dung lượng. Chương 10 thay các bảng chữ cái hữu hạn bằng các số thực với một cận cho công suất. D5 đã chứng minh định lý Shannon cho kênh nhị phân đối xứng bằng các mã ngẫu nhiên, và gọi $1 - h(p)$ là dung lượng của kênh này. Chương này cho lý do của tên gọi đó. Cận của Lovász thuộc về tối ưu hóa, vì cận này là giá trị của một quy hoạch nửa xác định.

## Sách khác

Thomas Cover và Joy Thomas trình bày dung lượng trong Chương 7 [@coverthomas2006]. Yury Polyanskiy và Yihong Wu trình bày dung lượng trong Chương 19. Trong sách của họ, hình ảnh về bán kính nằm ở Mục 5.3, thuật toán ở Mục 5.6, độ dư thừa ở Chương 13 và các mã không có sai số ở Mục 23.3 [@polyanskiywu2025]. Imre Csiszár và János Körner trình bày các kênh với bảng chữ cái hữu hạn và phương pháp kiểu [@csiszarkorner2011].

## Lean

Mathlib có entropy nhị phân với tên `Real.binEntropy`, cùng các định lý cho biết hàm này tăng ở đâu và đạt giá trị $\ln 2$ ở đâu [@mathlib2026]. Các kênh có đầu vào hữu hạn xuất hiện ở đó dưới dạng các hạch Markov, `ProbabilityTheory.Kernel`. Chúng tôi không tìm thấy ở đó dung lượng của một kênh, phép kiểm tra cho một phân phối tốt nhất và thuật toán của chương này. @exr:cpty-lean-half chứng minh một phần nhỏ. Bản thảo tháng 7 năm 2026 về chu trình độ dài 7 có một chứng minh trong Lean cho cận của nó, nằm ngoài Mathlib [@buys2026].
