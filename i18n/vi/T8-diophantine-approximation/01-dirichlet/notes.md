---
title: "Ghi chú"
source: content/T8-diophantine-approximation/01-dirichlet/notes.md
source_hash: "eac6c1be"
translator: agent
reviewed_by: ""
---

## Lịch sử

Dirichlet đọc bài báo của mình trước Viện Hàn lâm Berlin vào tháng 4 năm 1842 [@dirichlet1842]. Ông xét một dạng tuyến tính bằng nguyên lý chuồng bồ câu, rồi nói rằng cùng những suy xét ấy dùng được cho các hệ dạng.

Bài báo năm 1884 của Kronecker xét các hệ dạng tuyến tính với một điểm đích, và nó mô tả các hệ thức có thể có giữa các số [@kronecker1884]. Cuốn sách của Minkowski chứa cả hai định lý về vật lồi [@minkowski1896]. Khinchin tìm ra các bất đẳng thức chuyển vào năm 1926 [@khinchin1926b], và Jarník chứng minh trong hai bài báo rằng chúng là tốt nhất [@jarnik1936]. Mahler chứng minh các bất đẳng thức giữa các cực tiểu của một vật lồi và của vật đối cực của nó, với hằng số $(n!)^2$. Ông suy ra định lý Khinchin từ các bất đẳng thức ấy [@mahler1939].

Thuật toán LLL năm 1982 là một bước trong một phương pháp phân tích đa thức thành nhân tử [@lenstralenstralovasz1982].

## Đi tiếp từ đây

Chương 2 nghiên cứu kỹ một số. Chương 9 theo dõi các cực tiểu của một vật lồi thay đổi theo một tham số, và nó dùng dàn đối ngẫu. Chương 11 hỏi tập các điểm xấp xỉ kém lớn đến mức nào. C9 Mật mã học dùng LLL để tấn công các hệ mã có khóa yếu.

Mathlib [@mathlib2026] có định lý Dirichlet cho một số dưới tên `Real.exists_int_int_abs_mul_sub_le`, và định lý Minkowski thứ nhất dưới tên `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure`.

## Sách khác

Chuyên khảo nhỏ của Cassels [@cassels1957] là một nhập môn ngắn về chủ đề này. Cuốn sách của ông về hình học của các số chứng minh định lý thứ hai với hằng số tốt nhất [@cassels1997, Chapter VIII]. Tài liệu [@schmidt1980, Chapters 2 and 4] trình bày phép xấp xỉ đồng thời và các điểm nguyên trong các hình hộp. Tài liệu [@hardy2008, Chapter XXIII] chứng minh định lý Kronecker. Tài liệu [@miccianciogoldwasser2002] nghiên cứu các bài toán khó về dàn.
