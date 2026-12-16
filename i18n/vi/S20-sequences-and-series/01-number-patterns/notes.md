---
title: "Ghi chú"
source: content/S20-sequences-and-series/01-number-patterns/notes.md
source_hash: "0f3728ac"
translator: agent
reviewed_by: ""
---

## Lịch sử

Con người đã sưu tầm các mẫu hình số từ lâu, nhưng ngày nay một danh mục chứa hầu hết chúng. Đầu năm 1964, N. J. A. Sloane là một nghiên cứu sinh ở Cornell, và ông bắt đầu ghi các dãy số mà ông gặp lên các tấm thẻ. Cuốn sách đầu tiên của ông, A Handbook of Integer Sequences, ra đời năm 1973 với 2372 dãy số. Cuốn sách thứ hai, The Encyclopedia of Integer Sequences, viết cùng Simon Plouffe, ra đời năm 1995 với 5487 dãy số. Năm 1996 bộ sưu tập được đưa lên Internet với tên On-Line Encyclopedia of Integer Sequences, và ngày nay nó chứa hơn 400 000 dãy số [@oeis2026]. Hãy gõ các số hạng đầu của một dãy số tại oeis.org, và trang web sẽ cho các dãy số bắt đầu như vậy, cùng với công thức của chúng và các bài toán dẫn tới chúng (@fig:npt-timeline).

::: figure fig:npt-timeline {fig=s20-npt-timeline width=0.9}
Bộ sưu tập các dãy số của Sloane, từ những tấm thẻ năm 1964 đến trang web ngày nay.
:::

Với một phần đầu ngắn, việc tìm kiếm cho nhiều câu trả lời, và đây là bài học của @sec:npt-many-rules. Các số hạng $1, 2, 4, 8, 16, 31$ của bài toán đường tròn có trong danh mục với tên dãy số A000127, cùng với công thức của @sec:npt-many-rules.

Năm 1988 Richard Guy viết một bài báo có tên “The strong law of small numbers” (Luật mạnh của các số nhỏ). Bài báo đưa ra 35 dãy số mà các số hạng đầu gợi ý một mẫu hình, và hỏi người đọc những mẫu hình nào là đúng. Các miền của một hình tròn là một trong các ví dụ của ông [@guy1988]. Ông tóm tắt bài học ngắn gọn như sau: không có đủ số nhỏ cho bấy nhiêu đòi hỏi đặt lên chúng. Conway và Guy đếm các miền bằng một hình vẽ và tìm ra công thức $1 + \frac{n(n-1)}{2} + \frac{n(n-1)(n-2)(n-3)}{24}$ [@conway1996, pages 76 to 79].

Hiệu của một dãy số là khởi đầu của một phép tính vi tích phân cho dãy số, với tổng ở vị trí của tích phân. Graham, Knuth và Patashnik phát triển nó [@graham1994, Section 2.6]. Gelfand và Shen viết một cuốn nhập môn đại số cho học sinh với nhiều bài toán loại này [@gelfand1993], và Zeitz giải thích cách xem xét các trường hợp nhỏ rồi chứng minh mẫu hình [@zeitz2017].

## Kiến thức này dẫn tới đâu

Phần còn lại của tập sách này nghiên cứu các loại dãy số đặc biệt. Chương 2 xét các dãy số có hiệu không đổi, tức các cấp số cộng, và Chương 3 cộng các số hạng của chúng (@thm:gau-sum). Chương 4 xét các dãy số có tỉ số không đổi, và Chương 5 cộng các số hạng của chúng cho tiền tiết kiệm và tiền vay. Chương 6 viết các tổng bằng ký hiệu $\sum$, và ý tưởng của @exr:npt-sums trở thành một tổng thu gọn ở đó. Chương 7 định nghĩa dãy số bằng một quy tắc bước, như các số Fibonacci. Chương 8 trình bày chứng minh quy nạp, công cụ biến một mẫu hình thành một sự kiện đúng với mọi $n$. Chương 9 dùng các hiệu bậc ba của @exr:npt-cubes cho tổng các bình phương. Chương 10 và Chương 11 cộng vô hạn số hạng, và sự ổn định của @sec:npt-behaviour trở thành tổng của một chuỗi vô hạn.

N1 Giải tích làm cho sự ổn định trở nên chính xác bằng giới hạn của dãy số. Việc đếm trong bài toán đường tròn dùng các hệ số nhị thức của F1, và D1 nghiên cứu các quy tắc bước và sai phân hữu hạn sâu hơn.
