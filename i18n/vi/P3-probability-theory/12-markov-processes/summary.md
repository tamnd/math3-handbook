---
title: Tóm tắt
source: content/P3-probability-theory/12-markov-processes/summary.md
source_hash: "ae06f7fa"
translator: agent
reviewed_by: ""
---

- Một hạch Markov cho một phân phối $P(x, \cdot)$ với mỗi trạng thái $x$. Các hạch tác động lên hàm và lên phân phối, và chúng hợp thành được với nhau (@def:mkv-kernel, @prop:mkv-kernel-compose).
- Một phân phối ban đầu và một hạch xác định phân phối của xích trên các quỹ đạo (@thm:mkv-ionescu-tulcea). Khi biết $\mathcal{F}_n$, quỹ đạo từ thời điểm $n$ trở đi có phân phối $\mathbb{P}_{X_n}$ (@eq:mkv-simple-markov), và điều tương tự đúng tại các thời điểm dừng (@thm:mkv-strong-markov).
- $f(X_n)$ trừ đi tổng các độ trôi $(Pf - f)(X_k)$ của nó là một martingale, và các hàm điều hòa cho các xác suất chạm (@prop:mkv-chain-martingale, @prop:mkv-harmonic-hitting).
- Các khoảng cách có phân phối mũ cho một quá trình Poisson, với các số gia Poisson độc lập (@thm:mkv-poisson-increments). Khi biết $N_t = n$, các lần đến là các điểm đều đã được sắp thứ tự (@prop:mkv-order-statistics).
- Phép tỉa cho các quá trình Poisson độc lập, và phép gộp cộng các cường độ lại (@thm:mkv-thinning, @prop:mkv-superposition). Khoảng cách phủ một thời điểm cố định bị lệch về phía các khoảng cách dài (@prop:mkv-inspection).
- Một ma trận Q xác định một xích thời gian liên tục bằng một xích nhảy và các thời gian lưu có phân phối mũ (@def:mkv-continuous-chain). Trên một tập hữu hạn, $P(t) = e^{tQ}$, với các phương trình xuôi và ngược (@thm:mkv-matrix-exponential, @prop:mkv-forward-backward).
- Một phân phối là dừng đối với một xích sinh tử đúng khi nó thỏa mãn cân bằng chi tiết (@prop:mkv-birth-death-stationary). Hàng đợi M/M/1 với $\rho < 1$ có phân phối $(1 - \rho) \rho^k$ (@thm:mkv-mm1), và định luật Little cho $W = 1 / (\mu - \lambda)$ (@prop:mkv-little).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P(x, A)$ | một hạch Markov, xác suất đi từ $x$ vào $A$ | @sec:mkv-kernels |
| $Pf$ | hàm $x \mapsto \int f(y) \, P(x, dy)$ | @sec:mkv-kernels |
| $\mu P$ | phân phối $B \mapsto \int P(x, B) \, \mu(dx)$ | @sec:mkv-kernels |
| $PQ$ | hợp thành của hai hạch | @sec:mkv-kernels |
| $\mathcal{N}(ax, 1)$ | hạch của xích AR(1) | @sec:mkv-kernels |
| $\mathbb{P}_\mu$ | phân phối của xích chính tắc với phân phối ban đầu $\mu$ | @sec:mkv-canonical |
| $\mathbb{P}_x$ | phân phối của xích chính tắc xuất phát từ $x$ | @sec:mkv-canonical |
| $\mathbb{E}_x$ | kỳ vọng theo $\mathbb{P}_x$ | @sec:mkv-canonical |
| $\theta_n$ | phép dịch một quỹ đạo đi $n$ bước | @sec:mkv-canonical |
| $\mathcal{F}_\tau$ | σ-đại số của các biến cố trước một thời điểm dừng $\tau$ | @sec:mkv-strong-markov |
| $T_y$, $H_A$ | lần thăm đầu tiên tới $y$ sau thời điểm $0$, và thời điểm đầu tiên ở trong $A$ | @sec:mkv-strong-markov |
| $N_t$, $T_n$, $G_n$ | số đếm, các thời điểm đến và các khoảng cách của một quá trình Poisson | @sec:mkv-poisson |
| $\lambda$ | cường độ của một quá trình Poisson, hoặc cường độ đến của một hàng đợi | @sec:mkv-poisson |
| $A_t$ | tuổi tại thời điểm $t$ | @sec:mkv-poisson-operations |
| $R_t$ | thời gian còn lại tại thời điểm $t$ | @sec:mkv-poisson-operations |
| $L_t$ | khoảng cách phủ $t$ | @sec:mkv-poisson-operations |
| $Q$ | một ma trận Q | @sec:mkv-continuous-time |
| $q(x, y)$, $q(x)$ | tốc độ nhảy từ $x$ tới $y$, và tốc độ rời khỏi $x$ | @sec:mkv-continuous-time |
| $\Pi$, $Y_n$, $S_n$, $J_n$ | ma trận nhảy, xích nhảy, các thời gian lưu và các thời điểm nhảy | @sec:mkv-continuous-time |
| $e^{tQ}$ | ma trận chuyển $P(t)$ của một xích thời gian liên tục | @sec:mkv-continuous-time |
| $\pi$ | một phân phối dừng | @sec:mkv-kernels |
| $\Pi_\infty$ | ma trận có các hàng bằng một phân phối dừng $\pi$ | @sec:mkv-continuous-time |
| $\lambda_k$, $\mu_k$ | các tốc độ sinh và tốc độ chết | @sec:mkv-continuous-time |
| $\mu$, $\rho$ | tốc độ phục vụ và cường độ tải $\lambda / \mu$ của một hàng đợi | @sec:mkv-queue |
| $L$, $W$ | số khách trung bình trong hệ thống và thời gian trung bình trong hệ thống | @sec:mkv-queue |
