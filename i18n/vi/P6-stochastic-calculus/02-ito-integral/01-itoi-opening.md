---
title: Ba tổng cho một tích phân
source: content/P6-stochastic-calculus/02-ito-integral/01-itoi-opening.md
source_hash: "4d441ec1"
translator: agent
reviewed_by: ""
---

Lấy một phân hoạch $0 = t_0 < \dots < t_n = t$ của $[0, t]$, viết $\Delta_k = B(t_{k+1}) - B(t_k)$, và gọi $m_k = (t_k + t_{k+1})/2$ là trung điểm thời gian của đoạn thứ $k$. Ba tổng tự nhiên cho $\int_0^t B \, dB$ lấy giá trị của $B$ ở đầu trái, ở trung điểm và ở đầu phải:
$$ L_n = \sum_{k=0}^{n-1} B(t_k) \Delta_k , \qquad M_n = \sum_{k=0}^{n-1} B(m_k) \Delta_k , \qquad R_n = \sum_{k=0}^{n-1} B(t_{k+1}) \Delta_k . $$
Với một hàm liên tục $g$ có biến phân hữu hạn, cả ba tổng đều dần tới tích phân Stieltjes $\int_0^t g \, dg = g(t)^2/2 - g(0)^2/2$ (@def:bv-rs-integral). Thật vậy, hai tổng như thế chênh nhau không quá tích của độ thay đổi lớn nhất của $g$ trên một đoạn của phân hoạch với biến phân của $g$, và cận này dần tới $0$. Với một quỹ đạo Brown, chúng có ba giới hạn khác nhau.

Từ $B(t_{k+1})^2 - B(t_k)^2 = 2 B(t_k) \Delta_k + \Delta_k^2$ và $R_n = L_n + \sum_k \Delta_k^2$, ta có
$$ L_n = \frac{B_t^2 - \sum_k \Delta_k^2}{2} , \qquad R_n = \frac{B_t^2 + \sum_k \Delta_k^2}{2} . $$ {#eq:itoi-left-identity}
Theo @thm:brown-quadratic-variation, $\sum_k \Delta_k^2 \to t$ trong $L^2$ khi đường kính dần tới $0$. Vậy $L_n \to (B_t^2 - t)/2$ và $R_n \to (B_t^2 + t)/2$ trong $L^2$. Hiệu của chúng là biến phân bậc hai, bằng $0$ với một hàm có biến phân hữu hạn và bằng $t$ ở đây. Điều này cho một chứng minh nữa rằng quỹ đạo có biến phân vô hạn (@prop:bpth-infinite-variation).

Với tổng trung điểm, ta chia mỗi đoạn tại $m_k$:
$$ B(m_k) \Delta_k = B(t_k)(B(m_k) - B(t_k)) + B(m_k)(B(t_{k+1}) - B(m_k)) + (B(m_k) - B(t_k))^2 . $$
Hai số hạng đầu lập thành tổng trái trên phân hoạch được làm mịn bằng các trung điểm, và tổng này dần tới $(B_t^2 - t)/2$. Các bình phương có trung bình $\sum_k (t_{k+1} - t_k)/2 = t/2$ và phương sai $\sum_k (t_{k+1} - t_k)^2/2$, dần tới $0$. Vậy $M_n \to B_t^2/2$ trong $L^2$:
$$ L_n \to \frac{B_t^2 - t}{2} , \qquad M_n \to \frac{B_t^2}{2} , \qquad R_n \to \frac{B_t^2 + t}{2} . $$ {#eq:itoi-three-limits}

Giới hạn nào nên là tích phân? Giới hạn của các tổng trái là một martingale (@prop:brown-martingales) có trung bình $0$. Ta thấy lý do ngay trong tổng: $B(t_k)$ đã biết tại thời điểm $t_k$, và số gia $\Delta_k$ tiếp theo độc lập với $\mathcal{F}_{t_k}$, có trung bình $0$. Vì thế mỗi số hạng của $L_n$ có trung bình có điều kiện $0$ khi biết $\mathcal{F}_{t_k}$, và $L_n$ là một phép biến đổi martingale. Trong một trò chơi, $B(t_k)$ là tiền cược đặt trước khi thấy số gia tiếp theo; còn với tổng phải, tiền cược được đặt sau đó. Giới hạn $B_t^2/2$ của các tổng trung điểm có trung bình $t/2$ và không phải là một martingale, nhưng nó tuân theo các quy tắc của phép tính vi tích phân thông thường. Tích phân Itô lấy đầu trái, và Mục 2.7 lại lấy trung điểm, và ta được tích phân Stratonovich.

Cũng cách chọn ấy xuất hiện trong giao dịch. Giả sử $B$ mô hình hóa giá của một cổ phiếu, và một nhà giao dịch giữ $\xi_k$ cổ phiếu trong khoảng $(t_k, t_{k+1}]$. Khoản lãi trong khoảng đó là $\xi_k \Delta_k$, và tổng lãi là $\sum_k \xi_k \Delta_k$. Nhà giao dịch chọn $\xi_k$ với thông tin có tại thời điểm $t_k$, nên $\xi_k$ là $\mathcal{F}_{t_k}$-đo được. Một quy tắc dùng $B(t_{k+1})$ sẽ là giao dịch dựa trên tương lai. Vậy các khoản lãi là các tổng trái, và khi các lượt giao dịch ngày càng dày, giới hạn của chúng là các tích phân Itô. Với $\xi_k = B(t_k)$, nhà giao dịch giữ nhiều cổ phiếu hơn khi giá cao, và @eq:itoi-left-identity tách khoản lãi $L_n$ thành hai phần. Phần thứ nhất là một nửa bình phương của giá cuối, và phần thứ hai, được trừ đi, là một nửa tổng bình phương các số gia. Phần thứ hai không mất đi khi các lượt giao dịch ngày càng dày. Nó dần tới $t/2$, và nó là chi phí của một quy tắc mua sau mỗi lần giá tăng và bán sau mỗi lần giá giảm. Một nhà giao dịch thấy trước được giá ở đầu phải sẽ lãi $R_n$, và phần lợi thế $R_n - L_n$ dần tới $t$. Chương 11 dùng mô hình khoản lãi này, với giá của một cổ phiếu thay cho $B$.

::: example ex:itoi-three-sums (Ba tổng trên một quỹ đạo)
Chương trình `examples/P6/itointegral` lấy mẫu một quỹ đạo trên $2000$ bước bằng nhau của $[0, 1]$ và tính ba tổng với $n = 10$, $100$ và $1000$ đoạn bằng nhau. Trên quỹ đạo này $B_1 = -0.0520$, và các giới hạn @eq:itoi-three-limits là $-0.4986$, $0.0014$ và $0.5014$.

| $n$ | $L_n$ | $M_n$ | $R_n$ |
| --- | --- | --- | --- |
| $10$ | $-0.2737$ | $-0.0719$ | $0.2764$ |
| $100$ | $-0.3900$ | $-0.0779$ | $0.3927$ |
| $1000$ | $-0.4802$ | $0.0216$ | $0.4829$ |

Khoảng cách $R_n - L_n = \sum_k \Delta_k^2$ tiến gần tới $1$, còn $M_n$ tiến gần tới $B_1^2/2$ (@fig:itoi-three-sums). Lấy trung bình trên nhiều quỹ đạo, các tổng có trung bình $0$, $1/2$ và $1$ với mọi $n$, và @exr:itoi-three-sums-mc tìm độ phân tán của chúng.
:::

Vòng lặp tính ba tổng đọc quỹ đạo ở đầu trái, trung điểm và đầu phải của mỗi đoạn:

```go file=examples/P6/itointegral/itointegral.go region=sums
for k := 0; k < n; k++ {
    lo, hi := b[k*m], b[(k+1)*m]
    d := hi - lo          // the increment B(t_{k+1}) - B(t_k)
    left += lo * d        // read at the left end t_k
    mid += b[k*m+m/2] * d // read at the time midpoint
    right += hi * d       // read at the right end t_{k+1}
}
```

::: check chk:itoi-opening
1. Tìm $\mathbb{E} R_n$ với một phân hoạch của $[0, t]$.
2. Trên một quỹ đạo với $B(0) = 0$, $B(1/2) = 1$ và $B(1) = 2$, hãy tính ba tổng với $n = 1$ trên $[0, 1]$.
:::
