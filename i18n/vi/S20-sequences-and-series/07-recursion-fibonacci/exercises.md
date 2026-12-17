---
title: Bài tập
source: content/S20-sequences-and-series/07-recursion-fibonacci/exercises.md
source_hash: "fc45b89d"
translator: agent
reviewed_by: ""
---

::: exercise exr:rcs-first-terms {level=1}
Viết năm số hạng đầu của mỗi dãy số. (a) $a_1 = 3$ và $a_{n+1} = 2a_n - 1$. (b) $a_1 = 1$ và $a_{n+1} = a_n + 2n$. (c) $a_1 = 1$ và $a_{n+1} = \frac{1}{1 + a_n}$. Bạn thấy điều gì ở các phân số của câu (c)?
:::

::: exercise exr:rcs-to-rule {level=1}
Cho một công thức truy hồi và một công thức tường minh của mỗi dãy số. (a) 5, 8, 11, 14, và cứ thế. (b) 3, 6, 12, 24, và cứ thế. (c) 1, 4, 9, 16, và cứ thế, với một quy tắc chỉ dùng phép cộng.
:::

::: exercise exr:rcs-fib-table {level=1}
Kéo dài bảng của @sec:rcs-rabbits đến $F_{25}$. Sau đó dùng @prop:rcs-sum để tìm $F_1 + F_2 + \dots + F_{20}$.
:::

::: exercise exr:rcs-backwards {level=1}
Dùng quy tắc $F_{n+2} = F_{n+1} + F_n$ theo chiều ngược lại để tính $F_0, F_{-1}, F_{-2}, \dots, F_{-6}$. So sánh $F_{-n}$ với $F_n$. Quy luật là gì?
:::

::: exercise exr:rcs-stairs-five {level=1}
Liệt kê tất cả các cách leo 5 bậc với các bước dài 1 và 2. Kiểm tra rằng có $F_6$ cách như vậy, và sắp xếp chúng theo bước đầu tiên như trong chứng minh của @prop:rcs-stairs.
:::

::: exercise exr:rcs-pond-limit {level=1}
Một bể chứa 100 lít nước. Mỗi ngày 10 % lượng nước rò rỉ ra ngoài, rồi 50 lít chảy vào. Vậy $a_1 = 100$ và $a_{n+1} = 0.9a_n + 50$. Tìm điểm bất động, công thức tường minh và $a_{10}$ làm tròn đến một chữ số thập phân.
:::

::: exercise exr:rcs-lucas {level=1}
Các số Lucas có $L_1 = 1$, $L_2 = 3$ và $L_{n+2} = L_{n+1} + L_n$. Viết $L_1$ đến $L_{10}$. Kiểm tra rằng $L_n = F_{n-1} + F_{n+1}$ với $n = 2$ đến $6$.
:::

::: exercise exr:rcs-odd-sum {level=2}
Tính $F_1 + F_3 + F_5 + \dots + F_{2n-1}$ với $n = 1, 2, 3, 4$ và đoán một công thức. Sau đó chứng minh nó bằng @thm:sig-telescope. Dùng $F_{2k-1} = F_{2k} - F_{2k-2}$.
:::

::: exercise exr:rcs-even-sum {level=2}
Chứng minh rằng $F_2 + F_4 + \dots + F_{2n} = F_{2n+1} - 1$. Dùng @prop:rcs-sum và @exr:rcs-odd-sum, hoặc một tổng thu gọn.
:::

::: exercise exr:rcs-three {level=2}
Viết số dư của $F_1, F_2, \dots, F_{16}$ khi chia cho 3. Chứng minh rằng các số dư lặp lại với chu kỳ 8, và 3 chia hết $F_n$ khi 4 chia hết $n$, và chỉ khi đó.
:::

::: exercise exr:rcs-strings {level=2}
Một xâu độ dài $n$ là một danh sách gồm $n$ chữ số, mỗi chữ số là 0 hoặc 1. Đếm các xâu độ dài $n$ không có hai chữ số kề nhau cùng bằng 1, với $n = 1, 2, 3, 4$. Nhìn vào chữ số đầu tiên và chứng minh rằng các số đếm tuân theo quy tắc Fibonacci. Số đếm là số Fibonacci nào?
:::

::: exercise exr:rcs-three-steps {level=2}
Bây giờ bạn có thể leo với các bước dài 1, 2 hoặc 3 bậc. Gọi $t_n$ là số cách leo $n$ bậc. Tìm $t_1$, $t_2$ và $t_3$, cho một quy tắc tính $t_{n+3}$, và tính $t_4$ đến $t_7$.
:::

::: exercise exr:rcs-dose {level=2}
Một bệnh nhân uống 100 mg một loại thuốc mỗi buổi sáng. Trong một ngày, cơ thể đào thải 25 % lượng thuốc có trong nó. Gọi $a_n$ là khối lượng thuốc trong cơ thể ngay sau liều của ngày $n$, nên $a_1 = 100$. Cho quy tắc tính $a_{n+1}$, điểm bất động và công thức tường minh. Cần bao nhiêu liều cho đến khi $a_n$ lớn hơn 390 mg?
:::

::: exercise exr:rcs-golden-power {level=2}
Dùng $\phi^2 = \phi + 1$ để viết $\phi^3$, $\phi^4$ và $\phi^5$ dưới dạng $a\phi + b$ với các số tự nhiên $a$ và $b$. Chứng minh rằng nếu $\phi^n = F_n \phi + F_{n-1}$ thì $\phi^{n+1} = F_{n+1}\phi + F_n$. Dùng điều đó để tính $\phi^{10}$ làm tròn đến ba chữ số thập phân.
:::

::: exercise exr:rcs-puzzle-two {level=2}
Cắt một hình vuông $13 \times 13$ theo cách của @ex:rcs-puzzle, với các độ dài 5 và 8 thay cho 3 và 5. Các mảnh dường như lấp đầy một hình chữ nhật $8 \times 21$. So sánh các diện tích, và giải thích sự chênh lệch bằng đẳng thức Cassini. Có một khe hở hay một chỗ chồng lên nhau?
:::

::: exercise exr:rcs-gap {level=3}
Đặt $d_n = F_{n+1} - \phi F_n$. Dùng $\phi + \psi = 1$ và $\phi\psi = -1$ để chứng minh rằng $d_{n+1} = \psi d_n$. Sau đó chứng minh rằng $d_n = \psi^n$ với mọi $n \ge 1$.
:::

::: exercise exr:rcs-gcd {level=3}
Chứng minh rằng hai số Fibonacci kề nhau $F_n$ và $F_{n+1}$ không có ước chung nào lớn hơn 1.
:::

::: exercise exr:rcs-pell {level=3}
Một dải dài $n$ được lát bằng các quân domino và các ô vuông, và mỗi ô vuông có màu đỏ hoặc màu xanh. Gọi $p_n$ là số cách lát. Chứng minh rằng $p_1 = 2$, $p_2 = 5$ và $p_{n+2} = 2p_{n+1} + p_n$. Tính $p_3$ đến $p_6$. Các tỉ số $\frac{p_{n+1}}{p_n}$ ổn định gần số nào?
:::

## Cùng trao đổi

1. Một công thức truy hồi và một công thức tường minh có thể cho cùng một dãy số. Khi nào dùng quy tắc dễ hơn, và khi nào dùng công thức dễ hơn? Hãy nghĩ tới một bảng tính và một máy tính cầm tay.
2. Người ta thường nói rằng tỉ số vàng có trong hoa, vỏ ốc và các công trình kiến trúc nổi tiếng. Bạn sẽ kiểm tra một khẳng định như vậy bằng thước kẻ và bằng các con số như thế nào? Điều gì được coi là bằng chứng?
3. Các số Fibonacci đã được biết đến ở Ấn Độ từ rất lâu trước Leonardo (xem phần ghi chú). Theo bạn, vì sao các số này mang tên ông?
