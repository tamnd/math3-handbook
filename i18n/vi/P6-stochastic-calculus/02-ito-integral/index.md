---
title: Tích phân Itô
source: content/P6-stochastic-calculus/02-ito-integral/index.md
source_hash: "e0e6c657"
translator: agent
reviewed_by: ""
---

Một quỹ đạo Brown có biến phân vô hạn trên mỗi đoạn, nên $\int_0^t H_s \, dB_s$ không phải là một tích phân Stieltjes tính trên từng quỹ đạo. Các tổng có dạng $\sum H(s_k)(B(t_{k+1}) - B(t_k))$ vẫn hội tụ theo xác suất, nhưng giới hạn phụ thuộc vào vị trí của điểm $s_k$ trong $[t_k, t_{k+1}]$. Với $H = B$ trên một quỹ đạo, các tổng lấy đầu trái, trung điểm và đầu phải ổn định ở ba giá trị khác nhau (@fig:itoi-three-sums). Itô chọn đầu trái. Với cách chọn đó, tích phân của một quá trình bị chặn là một martingale, và mômen bậc hai của nó cho bởi một phép đẳng cự.

::: figure fig:itoi-three-sums {fig=p6-itoi-three-sums width=0.95}
(a) Quỹ đạo của @ex:itoi-three-sums trên $[0, 1]$, với $B_1 = -0.0520$. (b) Các tổng trái, tổng trung điểm và tổng phải theo số $n$ các đoạn, với $n$ là các ước của $1000$ từ $10$ trở lên, cùng ba giới hạn của @eq:itoi-three-limits vẽ bằng các đường ngang.
:::

Chương này dựng tích phân qua bốn bước. Mục 2.2 lấy tích phân các quá trình bậc thang theo một martingale của $\mathbb{H}^2$. Mục 2.3 mở rộng tích phân ra toàn bộ $L^2(M)$ nhờ tính trù mật, và đặc trưng $H \cdot M$ bằng biến phân bậc hai chéo của nó với mọi $N \in \mathbb{H}^2$. Mục 2.4 chứng minh các quy tắc tính, và Mục 2.5 dùng phép dừng để chuyển sang các hàm dưới dấu tích phân bị chặn địa phương và các semimartingale liên tục. Mục 2.6 nghiên cứu các hàm dưới dấu tích phân tất định, cho ra các quá trình Gauss, và Mục 2.7 định nghĩa tích phân Stratonovich, trong đó ta lấy trung điểm.

## Mục tiêu

Sau chương này, bạn có thể:

- tính các tổng trái, tổng trung điểm và tổng phải cho $\int B \, dB$ và tìm giới hạn của chúng;
- lấy tích phân một quá trình sơ cấp theo một martingale của $\mathbb{H}^2$ và chứng minh phép đẳng cự;
- dựng $H \cdot M$ với $H \in L^2(M)$ và đặc trưng nó bằng các biến phân bậc hai chéo của nó;
- dùng tính tuyến tính, tính kết hợp, quy tắc biến phân bậc hai chéo và phép dừng cho các tích phân ngẫu nhiên;
- lấy tích phân một quá trình bị chặn địa phương theo một semimartingale liên tục, và xấp xỉ tích phân bằng các tổng trái;
- nhận ra một tích phân Wiener là một quá trình Gauss, và viết quá trình Ornstein-Uhlenbeck bằng tích phân đó;
- chuyển đổi giữa tích phân Stratonovich và tích phân Itô.

## Kiến thức cần có

Từ Chương 1: các quá trình có biến phân hữu hạn và tích phân Stieltjes theo chúng (@def:qvs-finite-variation, @prop:qvs-stieltjes-pathwise), các quá trình đo được lũy tiến (@def:qvs-progressive), các martingale địa phương (@def:qvs-local-martingale). Cũng từ Chương 1: móc và biến phân bậc hai chéo (@thm:qvs-bracket, @def:qvs-covariation, @prop:qvs-covariation-properties) và bất đẳng thức Kunita-Watanabe (@thm:qvs-kunita-watanabe). Ngoài ra là không gian $\mathbb{H}^2$ (@def:qvs-h2, @thm:qvs-h2-complete, @prop:qvs-h2-bracket) và các semimartingale (@def:qvs-semimartingale). Từ P4: chuyển động Brown và các martingale của nó (@prop:brown-martingales), biến phân bậc hai của nó (@thm:brown-quadratic-variation) và định lý dừng tùy chọn (@thm:ctm-optional-stopping). Từ N7: định lý Riesz-Fréchet (@thm:hilb-riesz-frechet).

Bộ lọc $(\mathcal{F}_t)$ thỏa mãn các điều kiện thông thường (@def:ctm-usual-conditions), và $B$ là một chuyển động Brown đối với $(\mathcal{F}_t)$. $\mathbb{H}^2$ là không gian các martingale liên tục $M$ với $M_0 = 0$ và $\sup_t \mathbb{E} M_t^2 < \infty$ (@def:qvs-h2), với chuẩn $\lVert M \rVert = (\mathbb{E} M_\infty^2)^{1/2} = (\mathbb{E} \langle M \rangle_\infty)^{1/2}$. Một phân hoạch của $[0, t]$ là $0 = t_0 < t_1 < \dots < t_n = t$, có đường kính $\max_k (t_{k+1} - t_k)$. $\tau$ và $\sigma$ là các thời điểm dừng, và $X^\tau$ là quá trình $X_{t \wedge \tau}$.
