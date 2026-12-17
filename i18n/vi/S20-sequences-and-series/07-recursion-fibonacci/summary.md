---
title: Tóm tắt
source: content/S20-sequences-and-series/07-recursion-fibonacci/summary.md
source_hash: "112cc8ca"
translator: agent
reviewed_by: ""
---

1. Một công thức truy hồi cho số hạng đầu của một dãy số và một bước tính mỗi số hạng từ các số hạng đứng trước nó. Một công thức tường minh cho số hạng $a_n$ trực tiếp từ $n$.
2. Hai dãy số có cùng số hạng đầu và cùng quy tắc bước thì bằng nhau (@prop:rcs-same-start). Vậy để chứng minh một công thức tường minh, hãy kiểm tra số hạng đầu và kiểm tra rằng công thức tuân theo quy tắc.
3. Trò chơi tháp Hà Nội cần $M_n = 2^n - 1$ nước đi, từ quy tắc $M_{n+1} = 2M_n + 1$.
4. Quy tắc $a_{n+1} = ra_n + c$ với $r \ne 1$ có điểm bất động $p = \frac{c}{1 - r}$, và $a_n = p + r^{n-1}(a_1 - p)$.
5. Dãy Fibonacci có $F_1 = F_2 = 1$ và $F_{n+2} = F_{n+1} + F_n$. Nó bắt đầu bằng 1, 1, 2, 3, 5, 8, 13, 21, 34, 55. Một quy tắc nhìn lùi lại hai bước cần hai số hạng đầu.
6. Leonardo xứ Pisa đặt ra bài toán những con thỏ trong cuốn *Liber Abaci* năm 1202. Các học giả Ấn Độ đã đếm cùng các số này từ trước đó, dưới dạng các nhịp điệu của âm tiết ngắn và âm tiết dài.
7. Số cách leo $n$ bậc với các bước dài 1 và 2, hay số cách lát một dải dài $n$ bằng ô vuông và quân domino, là $F_{n+1}$. Để tìm một số đếm như vậy, hãy nhìn vào bước đầu tiên hoặc viên gạch đầu tiên.
8. Các tổng thu gọn cho $F_1 + \dots + F_n = F_{n+2} - 1$ và $F_1^2 + \dots + F_n^2 = F_n F_{n+1}$. Cứ ba số Fibonacci thì có một số chẵn.
9. Đẳng thức Cassini $F_{n+1}F_{n-1} - F_n^2 = (-1)^n$ giải thích câu đố về hình vuông 64 và hình chữ nhật 65. Chương 8 chứng minh đẳng thức này.
10. Các tỉ số $F_{n+1} / F_n$ ổn định gần tỉ số vàng $\phi = \frac{1 + \sqrt5}{2} \approx 1.618$, nghiệm dương của $x^2 = x + 1$. Chúng lần lượt ở trên và ở dưới $\phi$.
11. Công thức Binet là $F_n = \frac{\phi^n - \psi^n}{\sqrt5}$ với $\psi = \frac{1 - \sqrt5}{2}$. Vậy $F_n$ là số tự nhiên gần $\frac{\phi^n}{\sqrt5}$ nhất.
