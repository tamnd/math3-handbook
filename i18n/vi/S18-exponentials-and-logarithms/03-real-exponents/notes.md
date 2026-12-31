---
title: "Ghi chú"
source: content/S18-exponentials-and-logarithms/03-real-exponents/notes.md
source_hash: "ddc42ce7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ký hiệu $a^3$ cho một số mũ nguyên xuất hiện trong cuốn Hình học của Descartes, năm 1637. Các số mũ không nguyên đến ngay sau đó. Wallis làm việc với các “chỉ số” âm và phân số trong cuốn Arithmetica Infinitorum năm 1656 [@wallis1656], và trong một lá thư năm 1676, Newton viết $a^{1/2}$ cho $\sqrt{a}$ và $a^{-1}$ cho $\frac{1}{a}$ mà không giải thích gì. Cajori lần theo các bước này trong cuốn lịch sử ký hiệu của ông [@cajori1928].

Trong một thời gian dài, không ai hỏi $2^{\sqrt{2}}$ có nghĩa gì. Các nhà toán học coi các số thực là có sẵn, và họ cho rằng một lũy thừa với số mũ vô tỉ là giá trị mà các lũy thừa với các phân số ở gần tiến tới. Câu hỏi số thực là gì chỉ đến vào thế kỷ 19. Năm 1872, Dedekind định nghĩa các số thực bằng các lát cắt của tập số hữu tỉ, và ông chứng minh tính đầy đủ mà @rem:rexp-complete thừa nhận [@dedekind1872].

Trong bài giảng năm 1900 tại Paris, Hilbert nêu ra 23 bài toán cho thế kỷ mới. Bài toán thứ bảy hỏi $2^{\sqrt{2}}$ có phải là số siêu việt không, tức là không là nghiệm của bất kỳ đa thức nào với hệ số nguyên [@hilbert1902b]. Năm 1930, Rodion Kuzmin chứng minh rằng câu trả lời là có [@kuzmin1930]. Năm 1934, Gelfond và Schneider, mỗi người một cách độc lập, đã giải bài toán tổng quát.

## Kiến thức này dẫn tới đâu

Chương này biến $x \mapsto b^x$ thành một hàm số trên toàn bộ tập số thực, với quy tắc thứ tự và các quy tắc tính lũy thừa. Chương 4 vẽ đồ thị của nó và nghiên cứu nó như một hàm số. Quy tắc thứ tự nói rằng hàm số này là đơn ánh, nên nó có hàm ngược: lôgarit của Chương 7. Chương 6 gặp cơ số quan trọng nhất, số $e$.

N1 Giải tích đi một con đường khác tới cùng hàm số này. Nó định nghĩa $e^x$ bằng một chuỗi, lôgarit tự nhiên là hàm ngược của nó, rồi $b^x = e^{x \ln b}$. Ở đó tính đầy đủ của tập số thực là một tiên đề, và phép kẹp của Mục 2 trở thành phát biểu rằng $b^x$ liên tục.

## Sách tham khảo

Axler [@axler2012] trình bày số mũ hữu tỉ và số mũ thực với đầy đủ lập luận, như một bước tiến tới các hàm số mũ và lôgarit. Simmons [@simmons1981] cho một trình bày ngắn về số mũ và các quy tắc của chúng. Abbott [@abbott2015] bắt đầu giáo trình giải tích của ông từ tính vô tỉ của $\sqrt{2}$ và tính đầy đủ của tập số thực, hai sự kiện mà chương này dựa vào.
