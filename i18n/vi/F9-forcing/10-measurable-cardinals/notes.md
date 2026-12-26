---
title: "Ghi chú"
source: content/F9-forcing/10-measurable-cardinals/notes.md
source_hash: "4e0c8842"
translator: agent
reviewed_by: ""
---

## Lịch sử

Câu hỏi của Mục 10.1 là của Stefan Banach. Bài báo năm 1930 của Stanisław Ulam bắt đầu bằng câu hỏi này, và có ma trận trả lời câu hỏi đó cho $\omega_1$ [@ulam1930]. Trong một thời gian dài, không ai biết bản số không đạt tới được đầu tiên có thể là đo được hay không. Câu trả lời đến từ logic của các công thức dài vô hạn, trong công trình của William Hanf [@hanf1964] và của H. Jerome Keisler và Alfred Tarski [@keislertarski1964]. Chứng minh trong Mục 10.5 là chứng minh hiện đại.

Dana Scott lấy siêu lũy thừa của toàn bộ vũ trụ vào năm 1961 [@scott1961]. Haim Gaifman nghiên cứu các phép nhúng của những mô hình của lý thuyết tập hợp và các phép lặp của chúng [@gaifman1974]. Frederick Rowbottom chứng minh định lý phân hoạch, và chỉ ra rằng $\mathbf{L}$ chỉ có đếm được số thực nếu có một bản số đo được [@rowbottom1971]. Jack Silver tìm ra các phần tử không phân biệt được cho $\mathbf{L}$ [@silver1971]. Định lý về forcing nhỏ là của Azriel Lévy và Robert Solovay [@levysolovay1967], và bức tường trên đỉnh thang là của Kenneth Kunen [@kunen1971]. Hai chủ đề mới hơn là Ultimate L của W. Hugh Woodin [@woodin2017] và tiên đề siêu lũy thừa (Ultrapower Axiom) của Gabriel Goldberg, một tiên đề so sánh các siêu lũy thừa với nhau [@goldberg2022].

## Đi tiếp từ đây

Mục 11.9 dùng siêu lọc chuẩn tắc và định lý phân hoạch của Mục 10.3 để chỉ ra rằng các trò chơi giải tích là trò chơi xác định. Cuốn F16 trình bày $0^\#$, các mô hình trong có các bản số đo được, và các bản số nằm trên chúng. Khi đó @exr:msbl-l-of-u là bước đầu tiên.

## Sách khác

Cuốn sách [@kanamori2003, Sections 2, 5 and 7 to 9] là tài liệu chuẩn về các bản số lớn, và cũng kể lại lịch sử của chúng. Các chương [@jech2003, Chapters 10, 17 and 18] trình bày các bản số đo được, các siêu lũy thừa và $0^\#$.

Mathlib có các siêu lọc với tên `Ultrafilter`, các bộ lọc đóng với các giao của ít hơn $\kappa$ tập với tên `CardinalInterFilter`, và các bản số không đạt tới được với tên `Cardinal.IsInaccessible` [@mathlib2026]. Vậy ở đó ta có thể phát biểu định nghĩa của một bản số đo được trong một dòng. Chúng tôi không tìm thấy trong Mathlib bản số đo được nào và cũng không tìm thấy định lý Scott.
