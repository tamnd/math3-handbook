---
title: Đáp án bài kiểm tra
source: content/A3-groups/99-back/01-a3-answers.md
source_hash: "37aa7bc8"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:a3-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của F1 hay A1 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. $(f \circ g)(x) = f(x^2) = 2x^2 + 1$ và $(g \circ f)(x) = (2x + 1)^2 = 4x^2 + 4x + 1$. Chúng không bằng nhau: tại $x = 1$ hàm thứ nhất bằng 3 và hàm thứ hai bằng 9. Hàm $f$ là một song ánh với hàm ngược $f^{-1}(y) = (y - 1)/2$, vì $f(f^{-1}(y)) = y$ và $f^{-1}(f(x)) = x$ với mọi số thực $x$ và $y$. (F1, Mục 5.3 và 5.5.)
2. Cho $f : A \to B$ và $g : B \to C$ là đơn ánh, và giả sử $g(f(a)) = g(f(a'))$. Vì $g$ là đơn ánh, $f(a) = f(a')$. Vì $f$ là đơn ánh, $a = a'$. Vậy $g \circ f$ là đơn ánh. (F1, Mục 5.4.)
3. $x - x = 0$ là một số nguyên, nên $\sim$ có tính phản xạ. Nếu $x - y$ là một số nguyên thì $y - x = -(x - y)$ cũng vậy, nên $\sim$ có tính đối xứng. Nếu $x - y$ và $y - z$ là các số nguyên thì tổng $x - z$ của chúng cũng vậy, nên $\sim$ có tính bắc cầu. Lớp của $x$ chứa $x - \lfloor x \rfloor$, số này thuộc $[0, 1)$. Hai số trong $[0, 1)$ chênh nhau ít hơn 1, nên nếu hiệu của chúng là một số nguyên thì hiệu đó bằng 0. Vậy lớp có đúng một phần tử trong $[0, 1)$. (F1, Mục 6.3.)
4. Quy tắc thứ nhất xác định tốt: nếu $a \equiv b \pmod 6$ thì 6 chia hết $a - b$, nên 6 chia hết $2a - 2b$, và $[2a] = [2b]$. Quy tắc thứ hai không xác định tốt: $[0] = [6]$ trong $\mathbb{Z}_6$, nhưng $[0] \ne [6] = [2]$ trong $\mathbb{Z}_4$. (F1, Mục 6.5.)
5. Với $n = 1$ có một song ánh, và $1! = 1$. Giả sử khẳng định đúng với $n$, và cho $X$ và $Y$ có $n + 1$ phần tử. Cố định $x$ trong $X$. Một song ánh $X \to Y$ gửi $x$ tới một trong $n + 1$ phần tử $y$ của $Y$, rồi thu hẹp thành một song ánh từ $X \setminus \{x\}$ lên $Y \setminus \{y\}$. Theo giả thiết có $n!$ song ánh như vậy cho mỗi $y$, nên tổng cộng có $(n + 1) \cdot n! = (n + 1)!$ song ánh. (F1, Mục 7.2 và 7.5.)
6. $k! \, (p - k)! \binom{p}{k} = p!$, và $p$ chia hết $p!$. Mỗi thừa số của $k!$ và của $(p - k)!$ nhỏ hơn $p$, nên $p$ không chia hết thừa số nào, và theo bổ đề Euclid, $p$ không chia hết $k! \, (p - k)!$. Bổ đề Euclid một lần nữa cho ta $p$ chia hết $\binom{p}{k}$. Ngoài ra $\binom{6}{3} = 20 \equiv 2 \pmod 3$. (F1, Mục 7.6 và 9.1.)
7. $252 = 1 \cdot 198 + 54$, $198 = 3 \cdot 54 + 36$, $54 = 1 \cdot 36 + 18$ và $36 = 2 \cdot 18$, nên $d = 18$. Thế ngược lại cho $18 = 54 - 36 = 4 \cdot 54 - 198 = 4 \cdot 252 - 5 \cdot 198$, nên $u = 4$ và $v = -5$. (F1, Mục 8.4 và 8.5.)
8. Sau $\operatorname{lcm}(4, 6, 10) = 60$ bước. (F1, Mục 8.5.)
9. $5 \cdot 7 = 35 = 2 \cdot 17 + 1$, nên nghịch đảo là 7. Một số dư $a$ có nghịch đảo modulo 12 khi và chỉ khi $\gcd(a, 12) = 1$, nên các số dư đó là 1, 5, 7 và 11. (F1, Mục 9.5.)
10. $3^6 \equiv 1 \pmod 7$ theo định lý Fermat nhỏ, và $100 = 16 \cdot 6 + 4$, nên $3^{100} \equiv 3^4 = 81 \equiv 4 \pmod 7$. Ngoài ra $36 = 2^2 \cdot 3^2$, nên $\varphi(36) = 36 \cdot \tfrac{1}{2} \cdot \tfrac{2}{3} = 12$. (F1, Mục 9.5.)
11. $x = 8$ là một nghiệm, vì $8 = 2 \cdot 3 + 2$ và $8 = 5 + 3$. Theo định lý phần dư Trung Hoa, các nghiệm là các số nguyên $x \equiv 8 \pmod{15}$. (F1, Mục 9.6.)
12. $AB = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$ và $BA = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$, nên $AB \ne BA$. $A^2 = I$, nên $A^{-1} = A$, và $B^{-1} = \begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}$. (A1, Mục 3.2 và 3.3.)
13. $\det(AB) = \det A \det B = 1 \cdot 1 = 1$. Ngoài ra $\det A \det A^{-1} = \det I = 1$, nên $\det A^{-1} = 1$. (A1, Mục 7.6.)
14. Các nghịch thế là các cặp vị trí $(1, 2)$, $(1, 5)$, $(3, 5)$ và $(4, 5)$, ở đó một phần tử lớn hơn đứng trước một phần tử nhỏ hơn. Có 4 nghịch thế, nên dấu là $(-1)^4 = 1$. Sau khi hai phần tử đổi chỗ cho nhau, dấu là $-1$. (A1, Mục 7.4.)
15. $R^{\mathsf T} R = I$, vì $\cos^2\theta + \sin^2\theta = 1$ và hai cột trực giao với nhau. Nếu $P^{\mathsf T} P = I$ và $Q^{\mathsf T} Q = I$ thì $(PQ)^{\mathsf T} PQ = Q^{\mathsf T} P^{\mathsf T} P Q = I$. Với phép quay một góc $90°$, $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, $SR = \begin{bmatrix} 0 & -1 \\ -1 & 0 \end{bmatrix}$ và $RS = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Chúng khác nhau: $SR$ là phép phản xạ qua đường thẳng $y = -x$ và $RS$ là phép phản xạ qua đường thẳng $y = x$. (A1, Mục 10.6.)
