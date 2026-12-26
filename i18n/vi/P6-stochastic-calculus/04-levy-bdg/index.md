---
title: Đặc trưng Lévy và các bất đẳng thức Burkholder-Davis-Gundy
source: content/P6-stochastic-calculus/04-levy-bdg/index.md
source_hash: "b61a6f41"
translator: agent
reviewed_by: ""
---

Quá trình $Y_t = \int_0^t \operatorname{sgn}(B_s) \, dB_s$ là một martingale liên tục, và móc của nó là $\int_0^t \operatorname{sgn}(B_s)^2 \, ds = t$, tức móc của một chuyển động Brown. Quỹ đạo của nó trông khác quỹ đạo của $B$ (@fig:bdg-sgn-integral): nó đi cùng chiều với $B$ khi $B > 0$ và ngược chiều với $B$ khi $B \le 0$. Vậy mà chương này chứng minh rằng $Y$ là một chuyển động Brown. Lý do là một định lý của Lévy: trong các martingale địa phương liên tục, chỉ riêng móc quyết định quá trình có phải là một chuyển động Brown hay không.

::: figure fig:bdg-sgn-integral {fig=p6-bdg-sgn-integral width=0.95}
(a) Quỹ đạo $B$ của @ex:itoi-three-sums trên $[0, 1]$, với $2000$ bước. (b) Các tổng trái của $\int_0^t \operatorname{sgn}(B_s) \, dB_s$ dọc theo cùng quỹ đạo đó (nét liền) và quỹ đạo $\lvert B_t \rvert$ (nét đứt). Quỹ đạo nét liền đi theo $B$ ở những chỗ $B > 0$ và là ảnh gương của nó ở những chỗ $B \le 0$, và nó kết thúc tại $-0.3581$.
:::

Định lý Lévy có hai hệ quả mạnh. Mỗi martingale địa phương liên tục là một chuyển động Brown chạy theo một đồng hồ ngẫu nhiên, đồng hồ đó là móc $\langle M \rangle$ (Mục 4.3). Với một chuyển động Brown phẳng $Z$ và một hàm giải tích $f$, quá trình $f(Z)$ lại là một chuyển động Brown phẳng với một đồng hồ mới (Mục 4.4). Từ đó ta có phân phối của điểm mà tại đó $Z$ rời một nửa mặt phẳng, và thấy rằng $Z$ quấn quanh $0$ không bao giờ dứt.

Đồng hồ này còn kiểm soát độ lớn của một martingale. Các bất đẳng thức của Burkholder, Davis và Gundy nói rằng cực đại $\sup_{t \le \tau} \lvert M_t \rvert$ và căn bậc hai $\langle M \rangle_\tau^{1/2}$ có các mômen so sánh được với nhau ở mọi bậc $p > 0$ (Mục 4.5). Mục 4.6 dùng chúng để xác định khi nào một tích phân ngẫu nhiên là một martingale khả tích đều, và tính $\mathbb{E} \sup_{s \le 1} \lvert B_s \rvert = \sqrt{\pi/2}$ từ thời điểm thoát khỏi một khoảng.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng một martingale địa phương liên tục có móc của một chuyển động Brown thì chính là một chuyển động Brown, trong $\mathbb{R}$ và trong $\mathbb{R}^d$;
- viết một martingale địa phương liên tục dưới dạng một chuyển động Brown đã đổi thời gian, và suy ra từ móc dáng điệu của nó khi thời gian lớn;
- tìm đồng hồ của $f(Z)$ với một chuyển động Brown phẳng $Z$ và một hàm giải tích $f$, và dùng nó để tính phân phối của điểm thoát;
- phát biểu và chứng minh các bất đẳng thức của Burkholder, Davis và Gundy với mọi $p > 0$: bằng công thức Itô khi $p \ge 2$ và bằng một bất đẳng thức $\lambda$ tốt với mọi $p$;
- dùng móc để xác định một martingale địa phương có phải là một martingale khả tích đều hay không;
- tính $\mathbb{E} \sup_{s \le 1} B_s$ và $\mathbb{E} \sup_{s \le 1} \lvert B_s \rvert$, và kiểm tra chúng bằng mô phỏng.

## Kiến thức cần có

Từ Chương 1: các martingale địa phương và tính chất siêu martingale (@def:qvs-local-martingale, @prop:qvs-supermartingale), phép đưa về trường hợp bị chặn bằng cách dừng (@lem:qvs-reduce), móc và biến phân bậc hai chéo (@thm:qvs-bracket, @def:qvs-covariation). Cũng từ Chương 1: một móc không tăng lên (@cor:qvs-bracket-zero) và không gian $\mathbb{H}^2$ (@def:qvs-h2, @prop:qvs-h2-bracket). Từ Chương 2: móc của một tích phân ngẫu nhiên (@prop:itoi-stopping) và @ex:itoi-sign. Từ Chương 3: công thức Itô có biến thời gian (@thm:itof-ito, @cor:itof-time), các hàm điều hòa (@prop:itof-harmonic) và phương trình của quá trình Bessel (@eq:itof-bessel). Từ P3: các hàm đặc trưng (@thm:chf-uniqueness). Từ P4: chuyển động Brown trong $\mathbb{R}^d$ (@def:bmc-brownian-rd), dừng tùy chọn (@thm:ctm-optional-stopping), các bất đẳng thức Doob (@prop:ctm-doob), nguyên lý phản xạ (@thm:ctm-reflection) và tính hồi quy (@prop:ctm-recurrence).

Bộ lọc $(\mathcal{F}_t)$ thỏa mãn các điều kiện thông thường (@def:ctm-usual-conditions). Một chuyển động Brown $B$ trong $\mathbb{R}^d$ là một chuyển động Brown đối với $(\mathcal{F}_t)$ nếu nó thích nghi và $B_t - B_s$ độc lập với $\mathcal{F}_s$ với mọi $s < t$. Các martingale địa phương đều được hiểu là liên tục. Với một quá trình $X$ và một thời điểm dừng $\tau$, ta đặt $X^*_\tau = \sup_{t \le \tau} \lvert X_t \rvert$, và $\langle M \rangle_\infty = \lim_{t \to \infty} \langle M \rangle_t \in [0, \infty]$.
