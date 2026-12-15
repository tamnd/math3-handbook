---
title: Dạng chuẩn, đại số Boole và bài toán thỏa được
source: content/F2-logic/02-boolean-algebras-sat/index.md
source_hash: "70508748"
translator: agent
reviewed_by: ""
---

Chương 1 kết thúc bằng một phép đếm: có $2^{2^n}$ hàm chân trị của $n$ biến, và bảng chân trị với $2^n$ hàng là phép thử duy nhất ta có. Chương này đi hai bước từ đó. Bước thứ nhất đưa trật tự vào các công thức. Mỗi công thức tương đương với một công thức có dạng chuẩn, một phép “và” của các phép “hoặc” hoặc một phép “hoặc” của các phép “và”. Các công thức sai khác một phép tương đương tạo thành một đại số với cùng các luật như các tập con của một tập. Bước thứ hai xét chi phí. Quyết định một công thức ở dạng chuẩn có thể đúng hay không là bài toán thỏa được, và các thuật toán tốt cho bài toán này thử ít phép gán hơn bảng rất nhiều. @fig:bool-opening cho thấy một thuật toán như vậy chạy trên sáu mệnh đề tuyển với bốn biến: nó đoán một lần, và các quy tắc của thuật toán làm phần còn lại.

::: figure fig:bool-opening {fig=f2-bool-opening width=0.95}
Thuật toán DPLL trên sáu mệnh đề tuyển ở trên cùng. Nó đoán $p = 1$ trước. Lan truyền đơn vị khi đó ép $r = 1$ và $r = 0$ cùng lúc, và nhánh đóng lại. Trên nhánh $p = 0$, lan truyền đơn vị lần lượt ép $q$, $s$ và $r$, và cả sáu mệnh đề tuyển đều được thỏa. Thuật toán thăm 3 nút, còn bảng chân trị có 16 hàng.
:::

Đại số và thuật toán có cùng một nguồn. Một đại số Boole là đại số của các giá trị 0 và 1 và của các tập phép gán, và định lý Stone nói rằng mỗi đại số Boole là một đại số tập hợp. Chứng minh của định lý cần đến siêu lọc, và siêu lọc trở lại ở Chương 8 để xây dựng siêu tích. Phần thuật toán kết thúc bằng định lý Cook, nói rằng bài toán thỏa được khó như cả một lớp rộng các bài toán. Phần này cũng đưa ra một họ công thức mà trên đó thuật toán DPLL cần thời gian mũ.

## Mục tiêu

Học xong chương này, bạn có thể:

- đưa một công thức về dạng chuẩn tuyển và dạng chuẩn hội, bằng bảng chân trị và bằng phép viết lại, và nói vì sao dạng thứ hai có thể dài;
- quyết định một tập phép nối có đầy đủ hàm hay không;
- tính toán trong một đại số Boole, và chứng minh các luật của nó từ các tiên đề;
- tìm các nguyên tử của một đại số Boole hữu hạn và chứng minh rằng nó đẳng cấu với tập lũy thừa của tập các nguyên tử;
- làm việc với lọc và siêu lọc, và chứng minh định lý biểu diễn Stone cho một đại số Boole đếm được;
- quyết định một công thức Horn trong thời gian tuyến tính, và biến một công thức thành một CNF có kích thước tuyến tính, thỏa được khi và chỉ khi công thức ban đầu thỏa được;
- chạy thuật toán DPLL bằng tay và bằng chương trình, và giải thích vì sao các công thức chuồng bồ câu khó với nó.

## Kiến thức cần có

Bạn cần Chương 1 của cuốn sách này. Từ F1, bạn cần Chương 1 về phép nối, bảng chân trị và tương đương logic, với luật De Morgan (@prop:de-morgan-logic) và các luật logic (@prop:stmt-laws), cùng các bài tập về dạng chuẩn và tập đầy đủ. Ta trích dẫn các bài tập này (@exr:stmt-dnf, @exr:stmt-complete-sets, @exr:stmt-nand) và không nhắc lại chúng. Từ F1 bạn cũng cần tập lũy thừa, thứ tự bộ phận (@def:partial-order), lớp tương đương và tập thương (@def:quotient-set), và tập đếm được (@def:countable).
