---
title: "Đáp án bài kiểm tra"
source: content/T3-analytic-number-theory/99-back/01-t3-answers.md
source_hash: "d7a02253"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:t3-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó rồi làm lại câu hỏi.

1. $60 = 2^2 \cdot 3 \cdot 5$. Vậy $\varphi(60) = 2 \cdot 2 \cdot 4 = 16$, $\mu(60) = 0$ vì 4 là ước của 60, $\mu(30) = -1$ và $\tau(60) = 3 \cdot 2 \cdot 2 = 12$. $\Lambda(32) = \log 2$, và $\Lambda(60) = 0$ vì 60 không phải là lũy thừa của một số nguyên tố. Các ước có $\Lambda(d) \ne 0$ là 2, 4, 3 và 5, và tổng là $\log 2 + \log 2 + \log 3 + \log 5 = \log 60$. (T1, Mục 5.1 và 5.5.)
2. Công thức nghịch đảo Möbius cho $n = \sum_{d \mid n} \varphi(d)$ cho ta $\varphi(n) = \sum_{d \mid n} \mu(d)\,n/d$. Vậy $f(n) = \varphi(n)/n$, và $f(30) = \frac12 \cdot \frac23 \cdot \frac45 = \frac{4}{15}$. $\varphi$ là tích chập của $\mu$ với hàm $n \mapsto n$. (T1, Mục 5.4 và 5.5.)
3. Các giá trị là 1, 2, 2, 3, 2, 4, 2, 4, 3 và 4, với tổng 27. Để đếm các cặp, hãy đếm các cặp có $a \le 3$, đếm các cặp có $b \le 3$, rồi trừ đi 9 cặp đã được đếm hai lần. Với $a = 1, 2, 3$ có 10, 5 và 3 giá trị của $b$. Vậy số cặp là $2 \cdot 18 - 9 = 27$. (T1, Mục 5.6.)
4. Các lũy thừa của 3 modulo 7 là 3, 2, 6, 4, 5, 1, nên cả sáu lớp đều xuất hiện, và chỉ số của 2 là 2. Viết $x \equiv 3^k$. Phương trình thứ nhất nói rằng $3k \equiv 0$ modulo 6, nên $k$ là 0, 2 hoặc 4, và $x$ là 1, 2 hoặc 4. Phương trình thứ hai nói rằng $2k \equiv 2$ modulo 6, nên $k$ là 1 hoặc 4, và $x$ là 3 hoặc 4. (T1, Mục 2.3 và 2.5.)
5. Cả 3 và 43 đều đồng dư với 3 modulo 4, nên $\left(\frac{3}{43}\right) = -\left(\frac{43}{3}\right) = -\left(\frac{1}{3}\right) = -1$. Vì 5 đồng dư với 1 modulo 4 nên $\left(\frac{5}{43}\right) = \left(\frac{43}{5}\right) = \left(\frac{3}{5}\right) = -1$. Tích là $\left(\frac{15}{43}\right) = 1$. Quả thật $12^2 = 144 = 3 \cdot 43 + 15$. (T1, Mục 4.1.)
6. $e^{\theta(10)} = 2 \cdot 3 \cdot 5 \cdot 7 = 210$. Các lũy thừa của số nguyên tố không vượt quá 10 là 2, 3, 4, 5, 7, 8 và 9, nên $e^{\psi(10)} = 2^3 \cdot 3^2 \cdot 5 \cdot 7 = 2520$, bội chung nhỏ nhất của $1, 2, \ldots, 10$. Các cận Chebyshev nói rằng $\pi(x)$ nằm giữa hai hằng số dương nhân với $x/\log x$ với $x \ge 2$. (T1, Mục 10.1 và 10.4.)
7. Hàm tích phân theo nhảy một bước 1 tại 1, 2 và 3, nên tích phân là $1 + 4 + 9 = 14$. Tổng là tích phân của $1/x$ với hàm tích phân theo $\lfloor x \rfloor$ từ $1/2$ đến $N$. Lấy tích phân từng phần, nó bằng $\frac{\lfloor N \rfloor}{N} - 0 + \int_{1/2}^N \frac{\lfloor x \rfloor}{x^2} \, dx = 1 + \int_1^N \frac{\lfloor x \rfloor}{x^2} \, dx$. (N3, Mục 12.4 và 12.5.)
8. Với $x \ge 2$, các số hạng không vượt quá $n^{-2}$, nên tiêu chuẩn M cho hội tụ đều. Với $x > 1$, sự hội tụ không đều. Nếu nó đều thì có một $N$ thỏa mãn $\sum_{n = N}^{M} n^{-x} \le 1$ với mọi $M > N$ và mọi $x > 1$. Khi $x$ tiến tới 1, điều này cho $\sum_{n = N}^{M} 1/n \le 1$ với mọi $M$, và điều đó sai. (N3, Mục 7.3.)
9. $n^{-s} = e^{-s\log n}$, nên $|n^{-s}| = n^{-\sigma}$. Trên nửa mặt phẳng $\sigma \ge 1 + \delta$ với $\delta > 0$, tiêu chuẩn M cho hội tụ đều. Theo định lý Weierstrass, một giới hạn đều địa phương của các hàm chỉnh hình là chỉnh hình, và có thể lấy đạo hàm từng số hạng. Đạo hàm là $-\sum (\log n)\,n^{-s}$. (N5, Mục 2.7 và 4.4.)
10. Các cực điểm là 0 và $-1$, và cả hai đều đơn. Thặng dư tại 0 là $x^0/1 = 1$. Thặng dư tại $-1$ là $x^{-1}/(-1) = -1/x$. (N5, Mục 6.1.)
11. Tích phân bằng $2\pi i$ nhân với số không điểm trừ số cực điểm ở bên trong, tính cả bội. Bên trong $|s| = 2$ có một không điểm kép tại 0 và một không điểm tại 1, nên nó bằng $6\pi i$. Bên trong $|s| = 4$ còn có cực điểm đơn tại 3, nên nó bằng $4\pi i$. (N5, Mục 7.2.)
12. Trên đoạn thẳng, $s = \sigma + iT$ với $0 \le \sigma \le 2$. Ở đó $|x^s| = x^\sigma \le x^2$ và $|s^2| = |s|^2 \ge T^2$. Đoạn thẳng có độ dài 2, nên tích phân không vượt quá $2 \cdot x^2/T^2$. (N5, Mục 3.2.)
13. Các cực điểm là các số nguyên $0, -1, -2, \ldots$, và $\Gamma$ không có không điểm. Từ $\Gamma(s + 1) = s\,\Gamma(s)$ ta được $\Gamma(5/2) = \frac32 \cdot \frac12\sqrt{\pi} = \frac34\sqrt{\pi}$ và $\Gamma(-1/2) = \Gamma(1/2)/(-1/2) = -2\sqrt{\pi}$. (N5, Mục 12.4 và 12.5.)
14. Cực điểm duy nhất là $s = 1$, và nó đơn, với thặng dư 1. Với $s = 2$, giá trị là $\pi^{-1} \cdot 1 \cdot \pi^2/6 = \pi/6$. Với $s = -1$, nó là $\pi^{1/2}\,\Gamma(-1/2)\,\zeta(-1) = -2\pi\,\zeta(-1)$. Vậy $\zeta(-1) = -1/12$. Khi $s$ tiến tới $-2$, vế phải tiến tới số hữu hạn $\pi^{-3/2}\,\Gamma(3/2)\,\zeta(3)$. Ở vế trái, $\Gamma(s/2)$ có một cực điểm, nên $\zeta(-2)$ phải bằng 0. (N5, Mục 12.6 và 12.7.)
15. $f(z) = e^{A + Bz}\prod_k (1 - z/a_k)\,e^{z/a_k}$ với các hằng số $A$ và $B$. Với $\sin(\pi z)/(\pi z)$, các không điểm là các số nguyên $n \ne 0$. Các thừa số cho $n$ và $-n$ cùng nhau cho $1 - z^2/n^2$. Giá trị tại 0 là 1, nên $e^A = 1$, và hàm này chẵn, nên $B = 0$. Do đó $\frac{\sin \pi z}{\pi z} = \prod_{n \ge 1}\left(1 - \frac{z^2}{n^2}\right)$. (N5, Mục 11.2 và 11.7.)
