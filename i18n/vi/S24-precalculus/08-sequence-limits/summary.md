---
title: Tóm tắt
source: content/S24-precalculus/08-sequence-limits/summary.md
source_hash: "8be86b8c"
translator: agent
reviewed_by: ""
---

1. Ở đầu chương, nút cÃ´sin của máy tính, bấm hết lần này đến lần khác, dừng lại ở $0.739\,085$. Một dãy số có thể được hình dung như các chấm $(n, a_n)$, và một công thức truy hồi $x_{n+1} = g(x_n)$ như một hình mạng nhện giữa đồ thị của $g$ và đường thẳng $y = x$.
2. Công thức Heron $x_{n+1} = \frac12\left(x_n + \frac{2}{x_n}\right)$ cho $\sqrt2$. Sai số của nó tuân theo $x_{n+1} - \sqrt2 = \frac{(x_n - \sqrt2)^2}{2x_n}$, nên số chữ số đúng tăng gần gấp đôi sau mỗi bước.
3. Một số $L$ là giới hạn của $a_n$ nếu với mọi $\varepsilon > 0$ có một $N$ sao cho $|a_n - L| < \varepsilon$ với mọi $n \ge N$. Ta viết $a_n \to L$ hoặc $\lim_{n \to \infty} a_n = L$. Chỉ tiến gần hơn thì chưa đủ, và các số hạng không cần tiến lại gần từng bước một.
4. Một dãy có nhiều nhất một giới hạn, và một dãy hội tụ thì bị chặn. Dãy $(-1)^n$ bị chặn nhưng không có giới hạn.
5. Nếu $a_n \to A$ và $b_n \to B$, thì tổng, hiệu, tích và thương (với $B \ne 0$) dần tới tổng, hiệu, tích và thương của các giới hạn. Các quy tắc đòi hỏi cả hai giới hạn đều tồn tại. Để tìm giới hạn của thương hai đa thức theo $n$, chia cho lũy thừa cao nhất của $n$ ở mẫu số.
6. Định lý kẹp: nếu $a_n \le c_n \le b_n$ và $a_n$ và $b_n$ dần tới $L$, thì $c_n$ cũng vậy. Nhờ nó, $\frac{\sin n}{n} \to 0$, $r^n \to 0$ với $|r| < 1$ và $b^{1/n} \to 1$ với $b > 0$. Giới hạn đi được vào bên trong $\cos$, $\sin$ và $\sqrt{\phantom{x}}$, nên giới hạn của $x_{n+1} = g(x_n)$ thỏa mãn $g(L) = L$, nếu giới hạn đó tồn tại.
7. Một dãy dần tới vô cực nếu với mọi mức $M$, mọi số hạng từ một chỉ số nào đó trở đi đều nằm trên $M$. Không bị chặn thì không giống như vậy. Với các số hạng dương, $a_n \to \infty$ đúng khi $\frac{1}{a_n} \to 0$.
8. Nếu $\frac{a_{n+1}}{a_n} \to \rho < 1$ với các số hạng dương, thì $a_n \to 0$. Điều này sắp thứ tự bậc thang tăng trưởng $\log_2 n$, $n^k$, $b^n$ (với $b > 1$), $n!$, $n^n$, mỗi dãy tăng nhanh hơn dãy đứng trước. Một bảng các số hạng đầu có thể gây hiểu lầm.
9. Một dãy tăng và bị chặn trên thì có giới hạn, và một dãy giảm và bị chặn dưới cũng vậy. Chứng minh chia đôi các đoạn và dùng tính đầy đủ của tập số thực. Định lý chứng minh rằng nút cÃ´sin dần tới nghiệm duy nhất của $\cos L = L$ từ mọi điểm xuất phát.
10. $\left(1 + \frac1n\right)^n \to e$ với sai số xấp xỉ $\frac{e}{2n}$, và $\left(1 - \frac1n\right)^n \to \frac1e$. Các tổng $s_n = \sum_{k=0}^{n} \frac{1}{k!}$ dần tới $e$ nhanh hơn nhiều, với sai số không vượt quá $\frac{1}{n! \cdot n}$, và sai số nhỏ này chứng minh rằng $e$ là số vô tỉ.
11. Các nửa chu vi $n\sin\frac{\pi}{n}$ của các đa giác đều nội tiếp đường tròn đơn vị dần tới $\pi$, với sai số không vượt quá $\frac{\pi^3}{2n^2}$.

## Ký hiệu

$\lim_{n \to \infty} a_n = L$ và $a_n \to L$ nói rằng dãy $a_n$ có giới hạn $L$. $a_n \to \infty$ nói rằng dãy dần tới vô cực, và $\infty$ không phải là một số. Chữ cái Hy Lạp $\varepsilon$ là một dung sai, và $N$ là một chỉ số mà từ đó các số hạng nằm trong dung sai ấy. Hình mạng nhện của một công thức được vẽ với đồ thị của $g$ và đường thẳng $y = x$. $\lfloor x \rfloor$ là số nguyên lớn nhất không vượt quá $x$. $p_n = n\sin\frac{\pi}{n}$ là nửa chu vi của đa giác đều $n$ cạnh nội tiếp đường tròn đơn vị.
