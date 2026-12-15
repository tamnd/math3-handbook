---
title: Đáp án bài kiểm tra
source: content/T1-elementary-number-theory/99-back/01-t1-answers.md
source_hash: "297e23d0"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:t1-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Giả sử $\sqrt{3} = a/b$ với các số nguyên $a$ và $b > 0$ và $\gcd(a, b) = 1$. Khi đó $a^2 = 3b^2$, nên 3 chia hết $a^2$, và theo bổ đề Euclid 3 chia hết $a$. Viết $a = 3c$. Khi đó $9c^2 = 3b^2$, nên $b^2 = 3c^2$, và 3 chia hết $b$ theo cùng cách đó. Vậy 3 chia hết cả $a$ lẫn $b$, mâu thuẫn với $\gcd(a, b) = 1$. (F1, Mục 3.4 và 9.1.)
2. $a - a = 0 = 5 \cdot 0$, nên $\sim$ có tính phản xạ. Nếu $a - b = 5k$ thì $b - a = 5(-k)$, nên $\sim$ có tính đối xứng. Nếu $a - b = 5k$ và $b - c = 5l$ thì $a - c = 5(k + l)$, nên $\sim$ có tính bắc cầu. Các lớp là năm tập $[r] = \{5k + r : k \in \mathbb{Z}\}$ với $r = 0, 1, 2, 3, 4$. (F1, Mục 6.2 và 6.3.)
3. $391 = 1 \cdot 299 + 92$, $299 = 3 \cdot 92 + 23$ và $92 = 4 \cdot 23$, nên $d = 23$. Thế ngược lại cho $23 = 299 - 3 \cdot 92 = 299 - 3 \cdot (391 - 299) = 4 \cdot 299 - 3 \cdot 391$, nên $u = -3$ và $v = 4$. (F1, Mục 8.4 và 8.5.)
4. Theo đẳng thức Bézout có các số nguyên $u$ và $v$ với $au + bv = 1$. Khi đó $c = acu + bcv$. Số $a$ chia hết $acu$, và nó chia hết $bcv$ vì $a \mid bc$. Vậy $a$ chia hết tổng $c$. (F1, Mục 8.5.)
5. $1260 = 2^2 \cdot 3^2 \cdot 5 \cdot 7$. Một ước có dạng $2^i 3^j 5^k 7^l$ với $0 \le i, j \le 2$ và $0 \le k, l \le 1$, nên có $3 \cdot 3 \cdot 2 \cdot 2 = 36$ ước. (F1, Mục 9.3.)
6. $7 \cdot 13 = 91 = 3 \cdot 30 + 1$, nên nghịch đảo của 7 modulo 30 là 13. Nhân cả hai vế với 13: $x \equiv 13 \cdot 4 = 52 \equiv 22 \pmod{30}$. Kiểm tra: $7 \cdot 22 = 154 = 5 \cdot 30 + 4$. (F1, Mục 9.5.)
7. $2^{12} \equiv 1 \pmod{13}$ theo định lý Fermat nhỏ, và $1000 = 83 \cdot 12 + 4$, nên $2^{1000} \equiv 2^4 = 16 \equiv 3 \pmod{13}$. (F1, Mục 9.5.)
8. $100 = 2^2 \cdot 5^2$, nên $\varphi(100) = 100 \cdot \tfrac{1}{2} \cdot \tfrac{4}{5} = 40$. Vì $\gcd(3, 100) = 1$, định lý Euler cho $3^{40} \equiv 1 \pmod{100}$. Ngoài ra $2002 = 50 \cdot 40 + 2$, nên $3^{2002} \equiv 3^2 = 9 \pmod{100}$, và hai chữ số cuối là 09. (F1, Mục 9.5.)
9. Các số $x \equiv 2 \pmod 5$ là $2, 7, 12, 17, \dots$, và số đầu tiên trong chúng đồng dư với $1$ modulo 4 là 17, nên hai phương trình đồng dư đầu tiên nói rằng $x \equiv 17 \pmod{20}$. Ngoài ra $17 = 2 \cdot 7 + 3$, nên 17 cũng thỏa mãn phương trình đồng dư thứ ba. Theo định lý phần dư Trung Hoa, các nghiệm là các số nguyên $x \equiv 17 \pmod{140}$. (F1, Mục 9.6.)
10. $\varphi(55) = 4 \cdot 10 = 40$, và $3 \cdot 27 = 81 = 2 \cdot 40 + 1$, nên $d = 27$. Bản mã là $c = 8^3 = 512 = 9 \cdot 55 + 17$, nên $c = 17$. Để giải mã, hãy tính $17^{27}$ modulo 5 và modulo 11. Modulo 5, $17 \equiv 2$ và $2^{27} = (2^4)^6 \cdot 2^3 \equiv 8 \equiv 3$. Modulo 11, $17 \equiv 6$ và $6^{27} = (6^{10})^2 \cdot 6^7 \equiv 6^7$; từ $6^2 \equiv 3$ ta được $6^6 \equiv 27 \equiv 5$ và $6^7 \equiv 30 \equiv 8$. Số modulo 55 đồng dư với 3 modulo 5 và với 8 modulo 11 là 8, chính là thông điệp. (F1, Mục 9.6 và 9.7.)
11. Với $n = 1$ cả hai vế đều bằng 1. Giả sử $1 + 3 + \dots + (2n - 1) = n^2$. Cộng $2n + 1$ vào cả hai vế: vế trái là tổng đến $2(n + 1) - 1$, và vế phải là $n^2 + 2n + 1 = (n + 1)^2$. (F1, Mục 7.2.)
12. $k! \, (p - k)! \binom{p}{k} = p!$, và $p$ chia hết $p!$. Mỗi thừa số của $k!$ và của $(p - k)!$ đều nhỏ hơn $p$, nên $p$ không chia hết thừa số nào trong chúng, và theo bổ đề Euclid $p$ không chia hết $k! \, (p - k)!$. Dùng bổ đề Euclid một lần nữa, ta được $p$ chia hết $\binom{p}{k}$. (F1, Mục 7.6 và 9.1.)
13. Có 10 số dư có thể có khi chia cho 10, và có 11 số nguyên. Theo nguyên lý chuồng bồ câu, hai trong các số nguyên đó có cùng số dư, và hiệu của chúng chia hết cho 10. (F1, Mục 10.2.)
14. Theo định lý nhị thức với $x = y = 1$, $2n + 1$ số $\binom{2n}{k}$ với $k = 0, \dots, 2n$ có tổng bằng $2^{2n} = 4^n$. Số lớn nhất trong chúng ít nhất bằng trung bình $4^n/(2n + 1)$ của chúng, và số lớn nhất là $\binom{2n}{n}$. (F1, Mục 7.6.)
15. Theo hệ thức Vieta $r + s = 5$ và $rs = 3$, nên $r^2 + s^2 = (r + s)^2 - 2rs = 25 - 6 = 19$. Tiếp theo, $x^2 + 6x + 2 = (x + 3)^2 - 9 + 2 = (x + 3)^2 - 7$. Theo công thức de Moivre $\omega^3 = \cos 2\pi + i \sin 2\pi = 1$. Khi đó $(\omega - 1)(1 + \omega + \omega^2) = \omega^3 - 1 = 0$, và $\omega \ne 1$, nên $1 + \omega + \omega^2 = 0$. (S15, Mục 7.2 và 11.1; S23, Mục 9.1 và 10.3.)
