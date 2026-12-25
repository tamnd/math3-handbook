---
title: Tóm tắt
source: content/P4-stochastic-processes/02-countable-chains/summary.md
source_hash: "07469d08"
translator: agent
reviewed_by: ""
---

- Mưa mùa đông ở Los Angeles khớp với một xích trên $\{\text{khô}, \text{mưa}\}$ với $a = 269/2148$ và $b = \frac12$, được khớp với bản ghi. Tỉ lệ ngày mưa dừng $269/1343$ của xích gần với bản ghi là do phép khớp, còn các đợt khô của bản ghi là điển hình đối với mô hình. Bước ngẫu nhiên phản xạ trên $\mathbb{N}$ là tạm thời, hồi quy không hoặc hồi quy dương khi $p$ đi qua $\frac12$ (@sec:cmc-opening).
- Các thời điểm chạm và các thời điểm quay lại là thời điểm dừng, và tính Markov mạnh khởi động lại xích tại các thời điểm đó. Một lớp hồi quy là đóng (@def:cmc-hitting-time, @def:cmc-return-time, @prop:cmc-recurrent-closed).
- Các lần quay lại một trạng thái hồi quy cắt quỹ đạo thành các chuyến đi i.i.d., và tỉ lệ thời gian ở tại $x$ tiến đến $1/m_x$ (@prop:cmc-excursions-iid, @eq:cmc-visit-fraction).
- Số lần thăm $y$ trung bình trong một chuyến đi từ $x$ là một độ đo bất biến. Với một xích hồi quy, đó là độ đo bất biến duy nhất, sai khác một thừa số. Một xích tạm thời có thể có nhiều độ đo bất biến (@thm:cmc-invariant-measure, @prop:cmc-transient-invariant).
- Một xích tối giản có phân phối dừng khi và chỉ khi nó hồi quy dương, và khi đó $\pi(x) = 1/m_x$. Bước ngẫu nhiên đơn giản trên $\mathbb{Z}$ là hồi quy không (@thm:cmc-positive-recurrence, @eq:cmc-kac, @prop:cmc-srw-null).
- Với một xích hồi quy dương, trung bình theo thời gian của các hàm $\pi$-khả tích tiến đến $\pi(f)$ từ mọi điểm xuất phát. Trong trường hợp còn lại, mỗi trạng thái chiếm tỉ lệ thời gian $0$ (@thm:cmc-ergodic, @prop:cmc-null-fraction).
- Một xích hồi quy dương không tuần hoàn hội tụ về $\pi$ theo biến phân toàn phần, bằng ghép cặp. Một xích có chu kỳ $d$ đi vòng qua $d$ lớp, và $P^{nd+j}$ hội tụ trên mỗi lớp đó (@thm:cmc-convergence, @prop:cmc-cyclic).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S$ | một không gian trạng thái đếm được | @sec:cmc-opening |
| $P$ | ma trận chuyển của một xích trên $S$ | @sec:cmc-opening |
| $P^n(x, y)$ | xác suất chuyển $n$ bước từ $x$ đến $y$ | @sec:cmc-opening |
| $a$ | xác suất của một bước từ khô sang mưa | @sec:cmc-opening |
| $b$ | xác suất của một bước từ mưa sang khô | @sec:cmc-opening |
| $\mathbb{P}_x$ | phân phối của xích chính tắc xuất phát tại $x$ | @sec:cmc-hitting |
| $\mathbb{E}_x$ | kỳ vọng dưới $\mathbb{P}_x$ | @sec:cmc-hitting |
| $\mathbb{P}_\mu$ | phân phối của xích chính tắc với phân phối ban đầu $\mu$ | @sec:cmc-hitting |
| $\theta_n$ | phép dịch một quỹ đạo đi $n$ bước | @sec:cmc-hitting |
| $\tau_A$ | thời điểm chạm của một tập $A$ | @sec:cmc-hitting |
| $\tau_x^+$ | thời điểm quay lại đầu tiên về $x$ | @sec:cmc-hitting |
| $\tau_x^{(k)}$ | thời điểm của lần quay lại thứ $k$ về $x$ | @sec:cmc-hitting |
| $m_x$ | thời gian quay lại trung bình về $x$ | @sec:cmc-hitting |
| $E_k$ | chuyến đi thứ $k$ từ một trạng thái | @sec:cmc-excursions |
| $L_k$ | độ dài của chuyến đi thứ $k$ | @sec:cmc-excursions |
| $V_x(n)$ | số lần thăm $x$ trước thời điểm $n$ | @sec:cmc-excursions |
| $\lambda$ | một độ đo bất biến của một xích | @sec:cmc-invariant |
| $\mu_x$ | độ đo chuyến đi, số lần thăm trung bình trong một chuyến đi từ $x$ | @sec:cmc-invariant |
| $\pi$ | một phân phối dừng | @sec:cmc-positive |
| $\pi(f)$ | kỳ vọng của $f$ theo phân phối dừng | @sec:cmc-ergodic |
| $p_k$ | xác suất bước lên từ $k$ trong một xích sinh tử | @sec:cmc-positive |
| $q_k$ | xác suất bước xuống từ $k$ trong một xích sinh tử | @sec:cmc-positive |
| $w_k$ | độ đo bất biến của một xích sinh tử | @sec:cmc-positive |
| $\tilde P$ | xích tích của hai bản sao của $P$ | @sec:cmc-convergence |
| $d_{TV}(\mu, \nu)$ | khoảng cách biến phân toàn phần | @sec:cmc-convergence |
| $d$ | chu kỳ của một xích | @sec:cmc-convergence |
| $C_r$ | một lớp tuần hoàn của một xích có chu kỳ $d$ | @sec:cmc-convergence |
