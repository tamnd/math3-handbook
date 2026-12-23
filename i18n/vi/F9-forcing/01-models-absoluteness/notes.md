---
title: "Ghi chú"
source: content/F9-forcing/01-models-absoluteness/notes.md
source_hash: "f857e59b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thoralf Skolem đọc một bài giảng về các tiên đề của lý thuyết tập hợp ở Helsinki năm 1922. Từ một định lý của Löwenheim, ông suy ra rằng các tiên đề của Zermelo, nếu phi mâu thuẫn, có một mô hình đếm được. Ông cũng giải thích vì sao đây không phải là một mâu thuẫn [@skolem1923a]. Năm 1930, Ernst Zermelo nghiên cứu các mô hình của hệ tiên đề của ông có thêm tiên đề thay thế và tiên đề chính quy [@zermelo1930]. Năm 1929, John von Neumann đưa ra một chứng minh sớm về tính phi mâu thuẫn tương đối cho các tiên đề của lý thuyết tập hợp [@vonneumann1929d]. Năm 1938, Kurt Gödel dùng phương pháp này cho tiên đề chọn và giả thuyết continuum suy rộng [@godel1938].

Ladislav Rieger chứng minh năm 1957 rằng các tiên đề còn lại phi mâu thuẫn với một tập là phần tử của chính nó, nếu bản thân chúng phi mâu thuẫn [@rieger1957]. Nguyên lý phản chiếu là của Azriel Lévy [@levy1960] và Richard Montague [@montague1961]. Năm 1965, Lévy phân loại các công thức của lý thuyết tập hợp theo các lượng từ không có cận của chúng [@levy1965]. Các công thức $\Delta_0$, $\Sigma_1$ và $\Pi_1$ là phần đầu của phân cấp của ông. Phép co mang tên Andrzej Mostowski. Paul Cohen bắt đầu phương pháp forcing với một mô hình đếm được của các tiên đề [@cohen1963].

## Đi tiếp từ đây

Chương 2 dựng mô hình trong nhỏ nhất $\mathbf{L}$, và Chương 3 chỉ ra rằng GCH và ◊ đúng trong đó. Chương 4 bắt đầu với một mô hình bắc cầu đếm được và một poset, và Chương 5 dựng mở rộng $M[G]$. Mục 5.8 hoàn thành lập luận của Mục 1.7. Các mô hình con sơ cấp đếm được trở lại trong Chương 7, 9 và 10.

## Sách khác

[@kunen2011, Chapters I and II] và [@jech2003, Chapters 12 and 13] trình bày cùng các chủ đề này.

Mathlib có các tập bắc cầu dưới tên `ZFSet.IsTransitive`, hạng dưới tên `ZFSet.rank` và các tầng dưới tên `ZFSet.vonNeumann`. Định lý Löwenheim-Skolem đi xuống là `FirstOrder.Language.exists_elementarySubstructure_card_eq` [@mathlib2026].
