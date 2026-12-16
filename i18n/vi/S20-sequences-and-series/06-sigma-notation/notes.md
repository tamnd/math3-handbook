---
title: Ghi chú
source: content/S20-sequences-and-series/06-sigma-notation/notes.md
source_hash: "ee0f7837"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leonhard Euler đưa ra ký hiệu $\Sigma$ cho một tổng trong cuốn sách giáo khoa về phép tính vi phân năm 1755 của ông [@euler1755, Chapter 1, section 26]. Trong mục đó, ông đã viết hiệu của một hàm số $y$ là $\Delta y$. Sau đó ông nói rằng ông sẽ viết tổng bằng ký hiệu $\Sigma$, để $z = \Delta y$ trở thành $y = \Sigma z$ [@euler1755bruce, section 26]. Với Euler, tổng là phép ngược của hiệu, như ở @sec:sig-telescoping.

Florian Cajori, trong cuốn lịch sử các ký hiệu toán học của ông, trích câu tiếng Latinh “summam indicabimus signo $\Sigma$”, nghĩa là “ta sẽ biểu thị tổng bằng ký hiệu $\Sigma$” [@cajori1928, Volume 2, section 438]. Ông cho biết Lagrange đã dùng ký hiệu này, nhưng ngoài ra nó ít được chú ý trong thế kỷ mười tám. Nhiều tác giả dùng chữ S viết hoa cho tổng của một chuỗi. Euler không viết cận trên ký hiệu của ông. Trong thế kỷ mười chín, ký hiệu này xuất hiện trong cuốn Lý thuyết về nhiệt của Joseph Fourier (1822) và trong công trình của Carl Jacobi (1829). Cauchy viết các cận của chỉ số ngay tại ký hiệu [@cajori1928, Volume 2, section 438].

Dấu tích phân $\int$ của N1 Giải tích cũng là một ký hiệu cho tổng. Gottfried Wilhelm Leibniz viết nó như một chữ S dài, cho từ tiếng Latinh summa, trong một bản thảo ngày 29 tháng 10 năm 1675 [@cajori1928, Volume 2, section 570].

## Đọc thêm

Graham, Knuth và Patashnik dành trọn một chương cho tổng, với nhiều cách tính tổng và một phép tính sai phân hữu hạn [@graham1994, Chapter 2]. Giáo trình miễn phí OpenStax trình bày chuỗi và ký hiệu của chúng với nhiều ví dụ có lời giải [@abramson2021, section 11.4]. Gelfand và Shen [@gelfand1993] cùng Rusczyk và Crawford [@rusczyk2008] đưa ra các bài toán về tổng và tổng thu gọn ở trình độ của cuốn sách này. Trong trợ lý chứng minh Lean, thư viện Mathlib viết các tổng này là `Finset.sum`, và quy tắc thu gọn của @thm:sig-telescope là bổ đề `Finset.sum_range_sub` [@mathlib2026].

## Kiến thức này dẫn tới đâu

Chương 8 chứng minh các công thức tổng bằng quy nạp, và trong các chứng minh đó nó dùng bước $\sum_{k=1}^{n+1} a_k = \sum_{k=1}^{n} a_k + a_{n+1}$ của @sec:sig-counting. Chương 9 tìm $\sum k^2$ và $\sum k^3$, và một trong các phương pháp của nó là một tổng thu gọn. Chương 10 và 11 cho cận trên tăng mãi không dừng, và tổng của @ex:sig-unit-fractions trở thành chuỗi vô hạn đầu tiên có tổng. S21 Đếm và xác suất dùng ký hiệu này cho tổng các xác suất, và S22 Thống kê viết số trung bình cộng là $\frac1n \sum_{k=1}^{n} x_k$. Trong N1 Giải tích, diện tích bên dưới một đường cong là giới hạn của một tổng các cột mỏng. D1 Toán rời rạc và F1 Chứng minh dùng các tổng có hai chỉ số và đổi thứ tự lấy tổng.
