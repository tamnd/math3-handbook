---
title: Tóm tắt
source: content/P6-stochastic-calculus/01-quadratic-variation/summary.md
source_hash: "b63279d6"
translator: agent
reviewed_by: ""
---

- Một quá trình có biến phân hữu hạn là quá trình liên tục, thích nghi và có biến phân bị chặn trên mỗi đoạn $[0, t]$ (@def:qvs-finite-variation). Ta lấy tích phân theo nó trên từng quỹ đạo, và các quỹ đạo của $\int H \, dA$ liên tục và có biến phân bị chặn (@prop:qvs-stieltjes-pathwise). Các quá trình thích nghi liên tục là đo được lũy tiến theo nghĩa của @def:qvs-progressive, và với một $H$ đo được lũy tiến, tích phân lại là một quá trình có biến phân hữu hạn (@prop:qvs-continuous-progressive).
- Một martingale địa phương liên tục trở thành một martingale khi dừng theo một dãy địa phương hóa (@def:qvs-local-martingale). Các martingale địa phương bị chặn là martingale, và các martingale địa phương bị chặn dưới là martingale trên (@prop:qvs-supermartingale). Một martingale địa phương liên tục có biến phân hữu hạn thì không đổi theo thời gian (@thm:qvs-fv-constant).
- Với một chuyển động Brown trong $\mathbb{R}^3$ xuất phát ở khoảng cách $1$ đến $0$, $1 / \lvert B_t \rvert$ là một martingale địa phương ngặt, với trung bình $2\Phi(1/\sqrt t) - 1$ (@def:qvs-strict, @ex:qvs-inverse-norm).
- Mỗi martingale địa phương liên tục $M$ có một quá trình tăng, thích nghi, liên tục duy nhất $\langle M \rangle$ với $\langle M \rangle_0 = 0$ và $M^2 - \langle M \rangle$ là một martingale địa phương liên tục. Dọc theo các phân hoạch có đường kính dần tới $0$, các tổng bình phương số gia dần tới $\langle M \rangle$ theo xác suất, đều trên các tập thời gian compact (@thm:qvs-bracket). Với chuyển động Brown, $\langle B \rangle_t = t$. Nếu $\langle M \rangle = 0$ thì $M$ không đổi theo thời gian (@cor:qvs-bracket-zero).
- Biến phân bậc hai chéo $\langle M, N \rangle$ nhận được từ móc bằng đẳng thức phân cực, và $MN - \langle M, N \rangle$ là một martingale địa phương liên tục (@def:qvs-covariation). Bất đẳng thức Kunita-Watanabe cho một cận của các tích phân theo $\langle M, N \rangle$ bằng các tích phân theo $\langle M \rangle$ và $\langle N \rangle$ (@thm:qvs-kunita-watanabe).
- Các martingale liên tục bị chặn trong $L^2$ có giá trị ban đầu $0$ lập thành một không gian Hilbert $\mathbb{H}^2$ với chuẩn $(\mathbb{E}[M_\infty^2])^{1/2}$ (@thm:qvs-h2-complete). Một martingale địa phương liên tục $M$ với $M_0 = 0$ thuộc $\mathbb{H}^2$ khi và chỉ khi $\mathbb{E}[\langle M \rangle_\infty] < \infty$, và khi đó $\mathbb{E}[M_\infty^2] = \mathbb{E}[\langle M \rangle_\infty]$ (@prop:qvs-h2-bracket).
- Một semimartingale liên tục là $X = X_0 + M + A$ với $M$ là một martingale địa phương liên tục và $A$ có biến phân hữu hạn, cả hai bằng $0$ tại thời điểm $0$ (@def:qvs-semimartingale). Hai phần này là duy nhất (@prop:qvs-unique-decomposition), và $\langle X \rangle = \langle M \rangle$ là giới hạn của các tổng bình phương của $X$ (@thm:qvs-semimartingale-bracket).
- Với quá trình Poisson bù $M_t = N_t - \lambda t$, cả $M_t^2 - \lambda t$ và $M_t^2 - N_t$ đều là martingale, và các tổng bình phương dần tới $N_t$, không phải tới $\lambda t$ (@prop:qvs-poisson-brackets). Khi có bước nhảy, móc nhận từ các tổng và móc liên tục khác nhau.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Q(x, \pi)$ | tổng bình phương các số gia của $x$ dọc theo phân hoạch $\pi$ | @sec:qvs-opening |
| $V(x, \pi)$ | tổng giá trị tuyệt đối các số gia của $x$ dọc theo phân hoạch $\pi$ | @sec:qvs-opening |
| $\lvert \pi \rvert$ | đường kính của phân hoạch $\pi$, tức là độ dài của đoạn dài nhất | @sec:qvs-opening |
| $A_t$ | một quá trình có biến phân hữu hạn, và trong @sec:qvs-semimartingales là phần có biến phân hữu hạn của $X$ | @sec:qvs-finite-variation |
| $V_t$ | biến phân của quỹ đạo của $A$ trên $[0, t]$ | @sec:qvs-finite-variation |
| $H_s$ | một quá trình đo được lũy tiến, hàm dưới dấu tích phân | @sec:qvs-finite-variation |
| $M_t$ | một martingale địa phương liên tục, và trong @sec:qvs-poisson là quá trình Poisson bù | @sec:qvs-local-martingales |
| $M^T$ | quá trình $M$ dừng tại thời điểm $T$, có giá trị $M_{T \wedge t}$ tại thời điểm $t$ | @sec:qvs-local-martingales |
| $T_n$ | thời điểm thứ $n$ của một dãy địa phương hóa | @sec:qvs-local-martingales |
| $\Phi$ | hàm phân phối của phân phối chuẩn tắc | @sec:qvs-local-martingales |
| $\langle M \rangle_t$ | quá trình biến phân bậc hai của $M$, tức là móc của nó | @sec:qvs-bracket |
| $Q_s(M, \pi)$ | tổng bình phương các số gia của $M$ dọc theo $\pi$, dừng tại thời điểm $s$ | @sec:qvs-bracket |
| $\langle M, N \rangle_t$ | biến phân bậc hai chéo của $M$ và $N$ | @sec:qvs-covariation |
| $\mathbb{H}^2$ | không gian các martingale liên tục có giá trị ban đầu $0$ và bị chặn trong $L^2$ | @sec:qvs-h2 |
| $M_\infty$ | giới hạn hầu chắc chắn của $M_t$ khi $t \to \infty$ | @sec:qvs-h2 |
| $X_t$ | một semimartingale liên tục | @sec:qvs-semimartingales |
| $N_t$ | một martingale địa phương liên tục thứ hai, và trong @sec:qvs-poisson là một quá trình Poisson cường độ $\lambda$ | @sec:qvs-covariation |
| $\lambda$ | cường độ của quá trình Poisson $N$ | @sec:qvs-poisson |
