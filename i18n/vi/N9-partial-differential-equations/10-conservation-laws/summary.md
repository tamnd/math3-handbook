---
title: "Tóm tắt"
source: content/N9-partial-differential-equations/10-conservation-laws/summary.md
source_hash: "5aad1203"
translator: agent
reviewed_by: ""
---

- Một luật bảo toàn $u_t + f(u)_x = 0$ nói rằng lượng trong một khoảng chỉ thay đổi do thông lượng qua hai đầu mút của nó. Các nghiệm trơn có thể kết thúc sau một thời gian hữu hạn.
- Trong một nghiệm tích phân, một bước nhảy phải có tốc độ $s = \frac{[f(u)]}{[u]}$ (@thm:pcs-rankine-hugoniot).
- Các nghiệm tích phân không duy nhất. Với $f$ lồi ngặt, một bước nhảy phải đi xuống, và với $f$ lõm ngặt thì phải đi lên. Dữ kiện nhảy theo chiều ngược lại cho một quạt (@prop:pcs-fan).
- Một nghiệm entropy thỏa mãn các bất đẳng thức @eq:pcs-entropy với mọi hằng số $k$ và nhận dữ kiện theo trung bình. Tại một bước nhảy, đây là một điều kiện về dây cung của $f$ (@prop:pcs-entropy-jump).
- Hai nghiệm entropy không bao giờ rời xa nhau theo trung bình, nên có nhiều nhất một nghiệm (@thm:pcs-kruzkov).
- Với $f$ lồi đều, nghiệm entropy là $u = (f')^{-1}(\frac{x - y}{t})$, trong đó $y$ làm cực tiểu $tL(\frac{x - y}{t}) + G(y)$ (@thm:pcs-lax-oleinik).
- Bài toán Riemann có nghiệm là một sóng xung kích hoặc một quạt (@thm:pcs-riemann). Với $f$ lồi đều và dữ kiện bị chặn, khả tích, nghiệm giảm ít nhất nhanh như $\frac{1}{\sqrt t}$ (@prop:pcs-decay).
- Phép biến đổi Cole-Hopf dẫn tới phương trình nhiệt. Khi $\varepsilon \to 0$, các nghiệm có độ nhớt dần tới nghiệm entropy tại hầu hết mọi điểm (@thm:pcs-vanishing).
- Một lược đồ bảo toàn cho các sóng xung kích với tốc độ đúng. Lược đồ Godunov đơn điệu và không làm tăng biến phân toàn phần (@prop:pcs-godunov).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f$ | thông lượng của một luật bảo toàn, một hàm của giá trị $u$ | @sec:pcs-opening |
| $u_-$ | giới hạn bên trái của $u$ tại một bước nhảy | @sec:pcs-integral |
| $u_+$ | giới hạn bên phải của $u$ tại một bước nhảy | @sec:pcs-integral |
| $[q]$ | bước nhảy của $q$ qua một đường cong, giới hạn bên phải trừ giới hạn bên trái | @sec:pcs-integral |
| $Q(u, k)$ | thông lượng của entropy Kruzkov với hằng số $k$ | @sec:pcs-entropy |
| $A(y; x, t)$ | hàm mà cực tiểu của nó theo $y$ cho nghiệm tại $(x, t)$ | @sec:pcs-lax-oleinik |
| $N_t$ | tập đếm được các điểm $x$ có nhiều hơn một điểm cực tiểu tại thời điểm $t$ | @sec:pcs-lax-oleinik |
| $u^\varepsilon$ | nghiệm với độ nhớt $\varepsilon$ | @sec:pcs-burgers |
| $F(a, b)$ | thông lượng giữa hai ô có giá trị $a$ và $b$ | @sec:pcs-godunov |
| $U_j^k$ | trung bình tính được trên ô số $j$ tại thời điểm $k \tau$ | @sec:pcs-godunov |
