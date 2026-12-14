---
title: Ghi chú
source: content/S11-expressions-and-equations/04-same-expressions/notes.md
source_hash: "132a3f8c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Quy tắc bình phương của một tổng có trước cả việc dùng chữ thay cho số. Quyển II của bộ *Cơ sở* (Elements) của Euclid, một bộ sách Hy Lạp mà người ta đã học trong khoảng 24 thế kỷ, phát biểu quy tắc này như một sự kiện về hình vuông và hình chữ nhật. Mệnh đề 4 chia một đoạn thẳng thành hai phần. Nó nói rằng hình vuông dựng trên cả đoạn thẳng bằng tổng hai hình vuông dựng trên hai phần cộng với hai lần hình chữ nhật dựng trên hai phần [@joyce1996]. Đó chính là @fig:sam-area-letters được nói bằng lời.

Leonhard Euler viết cuốn *Cơ sở đại số* (*Elements of Algebra*) bằng tiếng Đức, và cuốn sách được in năm 1770. Trong chương về bình phương của các đại lượng phức hợp, ông nhân $a + b$ với $a + b$, từng dòng một, và được $a^2 + 2ab + b^2$ [@euler1984, Part I, Section II, Chapter VI]. Đó chính là chứng minh của @prop:sam-square-of-sum.

::: note {for=history}
Bạn có biết? Euler dùng quy tắc này để tính nhẩm bình phương của các số. Ông viết 13 thành $10 + 3$, nên $13^2 = 100 + 60 + 9 = 169$ [@euler1984, Part I, Section II, Chapter VI]. Hãy thử với $21^2$ và với $32^2$.
:::

## Kiến thức này dẫn tới đâu

Trong Chương 5, dấu “$=$” đứng giữa hai biểu thức không tương đương, và ta tìm những số làm cho chúng bằng nhau. Những câu như vậy là phương trình. Để giải một phương trình, bạn biến đổi nó từng bước thành một phương trình đơn giản hơn, và mỗi bước dùng các tính chất của chương này. Các chương sau chứng minh thêm những quy tắc giống @prop:sam-square-of-sum, cho $(a - b)^2$ và cho $(a + b)(a - b)$. Các tập sau cho thấy phép thử hai giá trị của @prop:sam-two-values phát triển thành một quy tắc cho các biểu thức có $x^2$, $x^3$ và các lũy thừa cao hơn. Trong trợ lý chứng minh Lean, lệnh `ring` của thư viện Mathlib kiểm tra những sự tương đương như vậy từ các tính chất của phép toán [@mathlib2026].

## Sách tham khảo

Gelfand và Shen [@gelfand1993] chứng minh nhiều quy tắc giống bình phương của một tổng bằng những chuỗi bước ngắn, và họ đề nghị người đọc tìm phản ví dụ. Wu [@wu2020] viết cho giáo viên. Ông giải thích vì sao mỗi bước của một chuỗi phải dựa trên một tính chất của phép toán, và vì sao một bảng giá trị không phải là chứng minh.
