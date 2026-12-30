---
title: Ghi chú
source: content/S20-sequences-and-series/09-squares-and-cubes/notes.md
source_hash: "8b83207e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Archimedes sống ở Syracuse, và ông mất khi thành phố bị cướp phá vào năm 212 trước Công nguyên [@heath1897, Introduction, Chapter I]. Trong cuốn sách Về các đường xoắn ốc, ông chứng minh một bổ đề về các đoạn thẳng $a, 2a, 3a, \dots, na$ tăng theo các bước bằng nhau. Theo cách nói của chúng ta, bổ đề nói rằng $(n + 1)n^2a^2 + a(a + 2a + \dots + na) = 3\left(a^2 + (2a)^2 + \dots + (na)^2\right)$. Heath chỉ ra rằng đây là công thức của @thm:sqc-squares [@heath1897, pages 107 to 109]. Archimedes dùng nó, cùng với các cận giống như các cận của @prop:sqc-bounds, để tìm diện tích của một đường xoắn ốc và thể tích của các vật thể [@heath1897, page 162].

Nicomachus xứ Gerasa sống vào khoảng năm 100 sau Công nguyên [@heath1921v1, page 97]. Trong cuốn Nhập môn số học, ông viết các số lẻ thành các hàng như trong @fig:sqc-nicomachus, và ông nhận thấy rằng tổng của các hàng là các lập phương 1, 8, 27, 64, và cứ thế [@heath1921v1, page 108]. Heath ghi nhận rằng Nicomachus không phát biểu công thức cho tổng các lập phương. Nhà đại số học Ả Rập al-Karaji, sống vào thế kỷ thứ mười và thứ mười một, đã chứng minh nó bằng một hình vuông được cắt thành các hình chữ L, như trong @fig:sqc-gnomon-square [@heath1921v1, pages 109 and 110].

Ở Ấn Độ, cuốn Aryabhatiya của Aryabhata có niên đại vào khoảng năm 499 sau Công nguyên [@clark1930, page 55]. Một trong các câu thơ của nó cho số quả bóng trong một đống có đáy tam giác, $\frac{n(n + 1)(n + 2)}{6}$. Câu thơ tiếp theo cho tổng các bình phương, $\frac{n(n + 1)(2n + 1)}{6}$, và cho tổng các lập phương là bình phương của tổng các số [@clark1930, pages 37 and 38].

Các đống đạn đại bác xuất hiện trở lại ở nước Anh. Walter Raleigh đề nghị Thomas Harriot giải các bài toán về cách xếp đạn đại bác, và một bản thảo của Harriot đề ngày 12 tháng 12 năm 1591 có một bảng với các câu trả lời của ông. Raleigh cũng hỏi số quả đạn trong một tháp đạn đại bác [@oconnor2000b].

Năm 1875, Édouard Lucas hỏi tìm tất cả các số hình chóp vuông là số chính phương. Chỉ có $P_1 = 1$ và $P_{24} = 4900$. G. N. Watson đưa ra chứng minh đầy đủ đầu tiên vào năm 1918 [@pletser2014]. W. S. Anglin đưa ra một chứng minh ngắn hơn vào năm 1990 [@anglin1990].

## Đọc thêm

Graham, Knuth và Patashnik tìm tổng các bình phương theo nhiều cách, và so sánh các phương pháp [@graham1994, section 2.5]. Gelfand và Shen [@gelfand1993] cùng Rusczyk và Crawford [@rusczyk2008] có thêm các bài toán về tổng các lũy thừa ở trình độ của cuốn sách này. Trong thư viện Mathlib của trợ lý chứng minh Lean, bổ đề `Finset.sum_range_pow` cho tổng các lũy thừa bậc $p$ với mọi $p$, cùng với các số Bernoulli [@mathlib2026].

## Kiến thức này dẫn tới đâu

Chương 10 cho số các số hạng của một tổng tăng mãi không dừng. Trong N1 Giải tích, các cột của @fig:sqc-volume trở nên ngày càng mảnh hơn, và diện tích dưới $y = x^2$ từ 0 đến $a$ trở thành tích phân $\frac{a^3}{3}$. Đây là cách nói mới của việc $\frac{P_n}{n^3}$ gần $\frac13$ bao nhiêu tùy ý khi $n$ tăng. S21 Đếm và xác suất đếm các cách chọn 2 và 3 đối tượng từ $n$ đối tượng, và các số $T_n$ và $\mathrm{Te}_n$ quay lại dưới dạng những số đếm như vậy. Trong S22 Thống kê, tổng của @exr:sqc-spread cho độ phân tán của dữ liệu $1, 2, \dots, n$. D1 Toán rời rạc và F1 Chứng minh tìm tổng của mọi lũy thừa bằng phép tính sai phân và bằng các số Bernoulli.
