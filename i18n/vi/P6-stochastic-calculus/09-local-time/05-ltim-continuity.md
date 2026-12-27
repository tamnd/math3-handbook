---
title: "Tính liên tục theo mức"
source: content/P6-stochastic-calculus/09-local-time/05-ltim-continuity.md
source_hash: "ca87adc2"
translator: agent
reviewed_by: ""
---

Với chuyển động Brown, có thể chọn các thời gian địa phương liên tục theo cả hai biến. Khi đó các ước lượng bằng dải hội tụ tại mọi mức và mọi thời điểm cùng một lúc.

::: theorem thm:ltim-trotter (Định lý Trotter)
Cho $B$ là một chuyển động Brown đối với $(\mathcal{F}_t)$ xuất phát từ $0$. Tồn tại một phiên bản của $(L^a_t)$ sao cho $(a, t) \mapsto L^a_t$ liên tục trên $\mathbb{R} \times [0, \infty)$ và, với mọi $T > 0$, $n$ và $\gamma < \frac12$, liên tục Hölder bậc $\gamma$ theo $a \in [-n, n]$, đều theo $t \le T$. Với phiên bản này, hầu chắc chắn, với mọi $a$ và $t$,
$$ L^a_t = \lim_{\varepsilon \to 0} \frac{1}{2 \varepsilon} \int_0^t \mathbf{1}\{\lvert B_s - a \rvert < \varepsilon\} \, ds . $$ {#eq:ltim-band-limit}
:::

::: proof
Theo @eq:ltim-tanaka, $L^a_t = \lvert B_t - a \rvert - \lvert a \rvert - I^a_t$, trong đó $I^a_t = \int_0^t \operatorname{sgn}(B_s - a) \, dB_s$. Hai số hạng đầu liên tục theo $(a, t)$, nên chỉ cần tìm một phiên bản liên tục của $(a, t) \mapsto I^a_t$. Cố định $T$ và một số nguyên $m \ge 2$.

*Bước 1: một cận mômen.* Với $a < b$, $\operatorname{sgn}(x - a) - \operatorname{sgn}(x - b) = 2 \cdot \mathbf{1}\{a < x \le b\}$, nên $I^a - I^b = 2 \int \mathbf{1}\{a < B_s \le b\} \, dB_s$. Đây là một martingale liên tục có móc $4 \int_0^t \mathbf{1}\{a < B_s \le b\} \, ds$. Bất đẳng thức Burkholder-Davis-Gundy (@thm:bdg-bdg) khi $p = 2m$ và công thức thời gian lưu trú cho
$$ \mathbb{E} \sup_{t \le T} \lvert I^a_t - I^b_t \rvert^{2m} \le C_{2m} 4^m \, \mathbb{E} \Big( \int_0^T \mathbf{1}\{a < B_s \le b\} \, ds \Big)^m = C_{2m} 4^m \, \mathbb{E} \Big( \int_a^b L^c_T \, dc \Big)^m . $$
Theo bất đẳng thức Jensen cho trung bình trên $[a, b]$, $(\int_a^b L^c_T \, dc)^m \le (b - a)^{m-1} \int_a^b (L^c_T)^m \, dc$. Theo công thức Tanaka, $L^c_T \le \lvert B_T \rvert + \lvert I^c_T \rvert$, vì $\lvert B_T - c \rvert - \lvert c \rvert \le \lvert B_T \rvert$. Quá trình $I^c$ là một martingale địa phương liên tục có móc $t$, nên nó là một chuyển động Brown theo @thm:bdg-levy, như trong @ex:bdg-sgn-bm. Vậy $\mathbb{E} (L^c_T)^m \le 2^{m-1} (\mathbb{E} \lvert B_T \rvert^m + \mathbb{E} \lvert I^c_T \rvert^m) = 2^m T^{m/2} \, \mathbb{E} \lvert Z \rvert^m$, trong đó $Z$ có phân phối chuẩn tắc. Theo định lý Fubini,
$$ \mathbb{E} \sup_{t \le T} \lvert I^a_t - I^b_t \rvert^{2m} \le C \, \lvert b - a \rvert^m , \qquad C = C_{2m} 8^m T^{m/2} \, \mathbb{E} \lvert Z \rvert^m . $$ {#eq:ltim-moment}

*Bước 2: một phiên bản liên tục.* Xem $a \mapsto Y_a = (I^a_t)_{t \le T}$ như một quá trình có chỉ số $a \in [-n, n]$ và nhận giá trị trong không gian $C[0, T]$ có chuẩn $\lVert y \rVert = \sup_{t \le T} \lvert y(t) \rvert$. Khi đó @eq:ltim-moment trở thành $\mathbb{E} \lVert Y_a - Y_b \rVert^{2m} \le C \lvert a - b \rvert^{1 + (m - 1)}$. Chứng minh của @thm:bmc-kolmogorov-chentsov chỉ dùng bất đẳng thức tam giác và tính đầy đủ của không gian các giá trị, nên nó áp dụng được cho các quá trình nhận giá trị trong không gian Banach $C[0, T]$. Trong Bước 1 của chứng minh đó, $\lvert \cdot \rvert$ trở thành chuẩn $\lVert \cdot \rVert$, và Bước 2 là bất đẳng thức tam giác. Trong Bước 3, việc mở rộng từ các điểm nhị phân dùng tính đầy đủ của $C[0, T]$. Chuẩn $\lVert Y_a - Y_b \rVert$ đo được vì nó là một supremum trên các $t$ hữu tỉ. Tập chỉ số $[-n, n]$ được chuyển thành $[0, 2n]$ bằng $a \mapsto a + n$. Định lý cho một phiên bản $\tilde Y$ liên tục Hölder theo $a$ với mọi bậc $\gamma < (m - 1)/(2m)$, đối với chuẩn của $C[0, T]$. Vì $m$ tùy ý, mọi $\gamma < \frac12$ đều đạt được. Mỗi $\tilde Y_a$ là một hàm liên tục của $t$, và $a \mapsto \tilde Y_a$ liên tục theo chuẩn supremum, nên $(a, t) \mapsto \tilde Y_a(t)$ liên tục trên $[-n, n] \times [0, T]$. Các phiên bản ứng với các $n$ và $T$ khác nhau trùng nhau hầu chắc chắn tại các $a$ hữu tỉ, do đó tại mọi điểm nhờ tính liên tục, và chúng cùng cho một phiên bản liên tục $\tilde I$ trên $\mathbb{R} \times [0, \infty)$. Đặt $\tilde L^a_t = \lvert B_t - a \rvert - \lvert a \rvert - \tilde I^a_t$. Với mỗi $a$, $\tilde L^a$ và $L^a$ không phân biệt được.

*Bước 3: giới hạn theo dải.* Với mỗi $t$, $\tilde L^a_t$ và phiên bản của @lem:ltim-measurable trùng nhau hầu chắc chắn với mỗi $a$, nên theo định lý Fubini, hầu chắc chắn chúng trùng nhau với hầu hết mọi $a$. Vậy công thức thời gian lưu trú đúng cho $\tilde L$ tại mọi $t$ hữu tỉ. Với $g \ge 0$, cả hai vế của nó tăng theo $t$ và vế trái liên tục, nên nó đúng với mọi $t$. Khi đó @eq:ltim-band-average đúng cho $\tilde L$, với mọi $a$, $t$ và $\varepsilon$. Vế phải của nó dần tới $\tilde L^a_t$ khi $\varepsilon \to 0$ nhờ tính liên tục theo mức.
:::

Từ đây trở đi, với chuyển động Brown, ta dùng ký hiệu $L^a_t$ cho phiên bản liên tục này. @fig:ltim-surface cho thấy các biên dạng $a \mapsto L^a_t$ của một quỹ đạo tại bốn thời điểm. Mỗi biên dạng liên tục, như định lý khẳng định, và chúng tăng theo $t$.

Với một semimartingale liên tục tổng quát, thời gian địa phương không nhất thiết liên tục theo mức. Có một phiên bản liên tục theo $t$, còn theo $a$ thì liên tục phải và có giới hạn trái, với các bước nhảy
$$ L^a_t - L^{a-}_t = 2 \int_0^t \mathbf{1}\{X_s = a\} \, dA_s ; $$
ta phát biểu điều này mà không chứng minh [@revuzyor1999, Chapter VI]. Chẳng hạn, $X = \lvert B \rvert$ có phân tích $X = W + L^0(B)$ theo @eq:ltim-tanaka, trong đó $W = \int \operatorname{sgn}(B) \, dB$. Các thời gian địa phương của nó tại các mức $a < 0$ bằng $0$, vì $X \ge 0$, và thời gian địa phương của nó tại $0$ là $2 \int_0^t \mathbf{1}\{\lvert B_s \rvert = 0\} \, dL^0_s(B) = 2 L^0_t(B)$. @exr:ltim-abs-local-time chứng minh trực tiếp điều này.

::: check chk:ltim-continuity
1. Cận @eq:ltim-moment cũng đúng khi $m = 1$. Vì sao như vậy vẫn chưa đủ cho @thm:bmc-kolmogorov-chentsov?
2. Chứng tỏ rằng $L^a_1 = 0$ với mọi $a \ge \max_{s \le 1} B_s$, đối với phiên bản liên tục.
:::
