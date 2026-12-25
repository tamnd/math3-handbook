---
title: Tóm tắt
source: content/P4-stochastic-processes/06-chains-queues/summary.md
source_hash: "4d170740"
translator: agent
reviewed_by: ""
---

- Một xích thời gian liên tục trên một tập đếm được được xây dựng từ xích nhảy của nó và các đồng hồ mũ. Xích tối tiểu dừng lại tại thời điểm bùng nổ $\zeta$, nên các ma trận chuyển của nó có thể có tổng hàng nhỏ hơn $1$ (@def:ctq-explosion-time, @def:ctq-minimal-chain, @lem:ctq-markov).
- Xích bùng nổ khi và chỉ khi các thời gian lưu trung bình dọc theo xích nhảy có tổng hữu hạn. Các tốc độ bị chặn, một xích nhảy hồi quy hoặc một điều kiện độ trôi loại trừ điều này (@thm:ctq-explosion, @prop:ctq-nonexplosion, @exr:ctq-explosion-drift).
- Các ma trận $P_t$ là nghiệm không âm nhỏ nhất của phương trình lùi, qua bước nhảy đầu tiên, và của phương trình tiến, qua bước nhảy cuối cùng. Khi không có bùng nổ, chúng là nghiệm duy nhất có các tổng hàng không vượt quá $1$ (@thm:ctq-backward, @prop:ctq-forward, @prop:ctq-uniqueness).
- Với các tốc độ bị chặn, $P_t$ là một hỗn hợp Poisson của các lũy thừa của một ma trận ngẫu nhiên (@prop:ctq-uniformization).
- Tính hồi quy chỉ phụ thuộc vào xích nhảy. Một xích tối giản không bùng nổ hồi quy dương khi và chỉ khi $\pi Q = 0$ có một nghiệm là một phân phối, và khi đó $\pi(x) = 1/(q(x) m_x)$. Với một xích bùng nổ, một phân phối như vậy không chứng minh được gì (@prop:ctq-recurrence, @thm:ctq-invariant, @ex:ctq-false-law).
- Với một xích hồi quy dương, các tỉ lệ thời gian tiến tới $\pi(x)$ và phân phối tại $t$ tiến tới $\pi$, mà không cần điều kiện không tuần hoàn (@thm:ctq-ergodic).
- Hàng đợi M/M/c có phân phối dừng khi $\rho < 1$. Công thức Erlang cho tỉ lệ khách hàng phải chờ (@prop:ctq-mmc, @prop:ctq-erlang-c).
- Xích dừng đảo thời gian là một xích với các tốc độ $\pi(y) q(y, x) / \pi(x)$. Vậy các lần rời đi của một hàng đợi M/M/c dừng tạo thành một quá trình Poisson (@prop:ctq-reversal, @thm:ctq-burke).
- Trong một mạng Jackson mở mà mỗi trạm đều phục vụ kịp lưu lượng của nó, phân phối dừng là tích của các phân phối của các hàng đợi M/M/c (@prop:ctq-jackson).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $q(x, y)$, $q(x)$ | tốc độ nhảy từ $x$ đến $y$, và tốc độ rời khỏi $x$ | @sec:ctq-construction |
| $\Pi$, $Y_n$ | ma trận nhảy và xích nhảy | @sec:ctq-construction |
| $S_n$, $J_n$ | các thời gian lưu và các thời điểm nhảy | @sec:ctq-construction |
| $\zeta$ | thời điểm bùng nổ | @sec:ctq-explosion-time |
| $\partial$ | điểm nằm ngoài $S$ mà xích tối tiểu ở tại đó sau $\zeta$ | @sec:ctq-explosion-time |
| $P_t$ | ma trận chuyển của xích tối tiểu tại thời điểm $t$ | @sec:ctq-explosion-time |
| $R$ | tổng các thời gian lưu trung bình dọc theo xích nhảy; trong Mục 6.8 là ma trận định tuyến | @sec:ctq-explosion |
| $N_t$ | quá trình Yule | @sec:ctq-markov |
| $\theta$, $K$ | một cận trên của các tốc độ, và ma trận $I + Q/\theta$ | @sec:ctq-uniformization |
| $H_x$, $m_x$ | thời điểm quay lại đầu tiên về $x$ và trung bình của nó | @sec:ctq-return |
| $\lambda_x$ | thời gian trung bình ở tại mỗi trạng thái trước lần quay lại $x$ | @sec:ctq-return |
| $\lambda$, $\mu$, $c$ | cường độ đến, tốc độ phục vụ và số người phục vụ | @sec:ctq-mmc |
| $a$, $\rho$ | tải đưa đến $\lambda/\mu$ và cường độ tải $a/c$ của một người phục vụ | @sec:ctq-mmc |
| $C(c, a)$ | xác suất phải chờ của Erlang | @sec:ctq-erlang |
| $\hat Q$, $\hat X$ | ma trận Q đảo thời gian và xích đảo thời gian | @sec:ctq-reversal |
| $\alpha_i$, $\lambda_i$, $r_{ij}$ | cường độ từ bên ngoài, cường độ tổng và các xác suất định tuyến của một mạng | @sec:ctq-jackson |
