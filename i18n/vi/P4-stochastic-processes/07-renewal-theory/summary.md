---
title: Tóm tắt
source: content/P4-stochastic-processes/07-renewal-theory/summary.md
source_hash: "91bab58c"
translator: agent
reviewed_by: ""
---

- Một quá trình đổi mới có các khoảng cách dương i.i.d. với trung bình $\mu$. Số đếm của nó thỏa $N_t / t \to 1/\mu$ hầu chắc chắn, và hàm đổi mới $U(t) = \mathbb{E}[N_t]$ hữu hạn (@def:renw-process, @prop:renw-finite).
- Đẳng thức Wald tại lần đổi mới đầu tiên sau $t$ liên hệ số đếm trung bình với thời gian chờ trung bình: $U(t) = \frac t\mu - 1 + \frac{\mathbb{E}[R_t]}{\mu}$ (@eq:renw-count-residual). Nó cho $U(t)/t \to 1/\mu$ (@thm:renw-elementary).
- Lấy điều kiện theo khoảng cách đầu tiên cho một phương trình đổi mới. Nghiệm bị chặn địa phương duy nhất của nó là $Z(t) = \mathbb{E}[\sum_{n \le N_t} z(t - S_n)]$ (@prop:renw-equation).
- Với các phân phối không có dạng lưới, ở xa thời điểm bắt đầu, một cửa sổ độ dài $h$ chứa trung bình $h/\mu$ lần đổi mới (@thm:renw-blackwell).
- Nếu phân phối không có dạng lưới và $z$ khả tích Riemann trực tiếp thì nghiệm tiến tới $\frac1\mu \int_0^\infty z(s) \, ds$ (@thm:renw-key).
- Với một phân phối không có dạng lưới, trong giới hạn, khoảng cách phủ một thời điểm muộn $t$ có phân phối thiên lệch theo kích thước, và $t$ nằm đều trong nó. Thời gian còn lại trung bình tiến tới $\mathbb{E}[X^2]/(2\mu)$ (@prop:renw-age-limit).
- Phần thưởng về lâu dài trên một đơn vị thời gian bằng phần thưởng trung bình của một chu kỳ chia cho độ dài trung bình của một chu kỳ (@thm:renw-reward, @prop:renw-regenerative).
- Trong một hàng đợi trống đi trống lại nhiều lần, $L = \lambda W$ với mọi thứ tự phục vụ (@thm:renw-little). Trong hàng đợi M/G/1, $L = \rho + \frac{\lambda^2 \mathbb{E}[B^2]}{2(1 - \rho)}$, nên các lần phục vụ thất thường làm hàng chờ dài hơn (@prop:renw-pollaczek-khinchine).
- Với một xích, các tổng trên các chuyến đi là i.i.d., và điều này cho một định lý giới hạn trung tâm. Phương sai của nó là bình phương trung bình của một tổng khối chia cho thời gian quay lại trung bình (@thm:renw-chain-clt). Với hai trạng thái, phương sai là $\pi_0 \pi_1 \frac{1 + \lambda}{1 - \lambda}$ (@eq:renw-two-state-variance).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu$ | khoảng cách trung bình | @sec:renw-process |
| $S_n$ | các thời điểm đổi mới | @sec:renw-process |
| $N_t$ | số lần đổi mới tới $t$ | @sec:renw-process |
| $U(t)$ | hàm đổi mới $\mathbb{E}[N_t]$ | @sec:renw-process |
| $u_n$ | xác suất để $n$ là một thời điểm đổi mới | @sec:renw-key |
| $A_t, R_t$ | tuổi và thời gian còn lại tại thời điểm $t$ | @sec:renw-age |
| $L_t$ | độ dài của khoảng cách phủ $t$ | @sec:renw-age |
| $Q_t$ | một quá trình tái sinh, hoặc số khách trong một hệ thống | @sec:renw-reward |
| $L, W$ | số khách trung bình trong một hệ thống, và thời gian trung bình ở trong đó | @sec:renw-queues |
| $\lambda, \rho$ | cường độ đến và cường độ tải của một hàng đợi | @sec:renw-queues |
