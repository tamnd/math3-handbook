---
title: Tóm tắt
source: content/P4-stochastic-processes/03-harmonic-drift/summary.md
source_hash: "5b6731e0"
translator: agent
reviewed_by: ""
---

- Một hàng đợi với một người phục vụ biến đổi theo $X_{n+1} = \max(X_n - 1, 0) + A_{n+1}$. Luật mạnh chỉ giải quyết được trường hợp cường độ tải $\rho > 1$ (@eq:drift-queue, @eq:drift-queue-below).
- Các xác suất chạm và các thời gian chạm trung bình là các nghiệm không âm nhỏ nhất của các hệ tuyến tính. Một hàm chỉ thỏa mãn các bất đẳng thức là một cận trên (@thm:drift-minimal-solution). Một hệ bị cắt cụt cho một cận dưới và một cận trên (@eq:drift-truncation).
- Một hàm siêu điều hòa không âm cho một martingale trên dọc theo quỹ đạo, và martingale trên này hội tụ. Vì vậy một xích tối giản hồi quy khi và chỉ khi các hàm siêu điều hòa không âm của nó đều là hằng (@lem:drift-supermartingale, @thm:drift-recurrence-superharmonic). Khi đó các hàm điều hòa bị chặn của nó cũng là hằng (@prop:drift-liouville).
- Một hàm bị chặn, siêu điều hòa ngoài một tập hữu hạn $F$ và tại một điểm nào đó nhỏ hơn trên $F$, chứng minh tính tạm thời. Hàm $|x|^{-\alpha}$ với $0 < \alpha < d - 2$ làm được điều này cho bước ngẫu nhiên đơn giản trong $d \ge 3$ chiều (@prop:drift-transience-criterion, @prop:drift-zd).
- Một hàm tiến ra vô cùng, với độ trôi không vượt quá $0$ ngoài một tập hữu hạn, chứng minh tính hồi quy. Bước ngẫu nhiên với xác suất bước lên $\frac12 + \frac{c}{x}$ ở xa là hồi quy khi và chỉ khi $c \le \frac14$ (@prop:drift-recurrence-criterion, @prop:drift-birth-death).
- Một độ trôi không vượt quá $-\varepsilon$ ngoài một tập hữu hạn $F$ cho $\mathbb{E}_x[\tau_F] \le V(x)/\varepsilon$, và với một xích tối giản thì cho tính hồi quy dương. Mỗi xích hồi quy dương đều có một hàm như vậy (@thm:drift-foster, @prop:drift-foster-converse).
- Hàng đợi hồi quy dương khi $\rho < 1$, hồi quy không khi $\rho = 1$ và tạm thời khi $\rho > 1$. Với $\rho < 1$, từ $x$ hàng chờ trống sau trung bình $x/(1 - \rho)$ bước (@cor:drift-queue).
- Bất đẳng thức $PV \le V - g + s$ chặn trung bình dừng của $g$ bởi trung bình dừng của $s$, và một độ trôi hình học cho đuôi mũ và tốc độ hội tụ hình học (@thm:drift-comparison, @eq:drift-exponential-moment, @prop:drift-geometric).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A_n$ | số khách đến trong bước thứ $n$ | @sec:drift-opening |
| $\rho$ | cường độ tải của hàng đợi, số khách đến trung bình trong một bước | @sec:drift-opening |
| $Pf$ | trung bình của $f$ sau một bước của xích | @sec:drift-harmonic |
| $c$ | chi phí của một bước, và trong Mục 3.5 là độ lớn của lực đẩy ra ngoài | @sec:drift-harmonic |
| $\varphi$ | chi phí của việc đến một tập | @sec:drift-harmonic |
| $u$ | tổng chi phí trung bình, nghiệm không âm nhỏ nhất | @sec:drift-harmonic |
| $h$ | một xác suất chạm như một hàm của điểm xuất phát | @sec:drift-harmonic |
| $r$ | tỉ số $(1 - p)/p$ của một bước ngẫu nhiên | @sec:drift-harmonic |
| $h_N$ | xác suất chạm trên không gian trạng thái bị cắt tại $N$ | @sec:drift-harmonic |
| $V$ | một hàm không âm trên các trạng thái, siêu điều hòa hoặc có độ trôi bị chặn ngoài một tập $F$ | @sec:drift-superharmonic |
| $F$ | một tập các trạng thái, hữu hạn trong các tiêu chuẩn, mà bên ngoài nó một điều kiện độ trôi được thỏa mãn | @sec:drift-superharmonic |
| $\alpha$ | số mũ của một hàm thử | @sec:drift-transience |
| $e_i$ | vectơ đơn vị thứ $i$ của lưới | @sec:drift-transience |
| $\varepsilon$ | độ lớn nhỏ nhất của một độ trôi âm | @sec:drift-foster |
| $g$ | hàm có trung bình dừng được chặn | @sec:drift-comparison |
| $s$ | số hạng bị chặn của một điều kiện độ trôi | @sec:drift-comparison |
| $\lambda$ | thừa số của một độ trôi hình học | @sec:drift-comparison |
