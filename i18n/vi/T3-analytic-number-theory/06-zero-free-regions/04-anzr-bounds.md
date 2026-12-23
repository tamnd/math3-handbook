---
title: "Các cận trong miền"
source: content/T3-analytic-number-theory/06-zero-free-regions/04-anzr-bounds.md
source_hash: "208eb38e"
translator: agent
reviewed_by: ""
---

Một miền không chứa không điểm chỉ có ích khi ta có các cận của $\frac{\zeta'}{\zeta}$ và $\frac1\zeta$ trong đó. Chương 7 lấy tích phân của $\frac{\zeta'}{\zeta}$ dọc theo một đường trong miền này. Trên đường thẳng $\sigma = 1$, các độ lớn này nhỏ. Bảng sau cho các giá trị lớn nhất với $2 \le t \le T$ trên một lưới có bước $0.02$.

| $T$ | $10$ | $100$ | $1000$ |
|---|---|---|---|
| $\lvert \frac{\zeta'}{\zeta}(1 + it) \rvert$ | $0.471$ | $1.626$ | $1.889$ |
| $\lvert \zeta(1 + it) \rvert^{-1}$ | $1.568$ | $3.067$ | $3.205$ |
| $\log(T + 2)$ | $2.485$ | $4.625$ | $6.910$ |

Các số này đều nhỏ hơn $\log T$. Ta chứng minh các cận cấp $\log|t|$, không chỉ trên đường thẳng mà cả ở bên trái đường thẳng một chút. Để làm vậy, ta chỉ đi một nửa quãng đường tới mép của miền, vì $\frac{\zeta'}{\zeta}$ không bị chặn gần một không điểm.

::: proposition prop:anzr-bounds (Các cận trong miền cổ điển)
Cho $0 < c \le \frac1{16}$ là một hằng số sao cho @thm:anzr-zeta đúng với $c$ này. Với $|t| \ge 2$ và $\sigma \ge 1 - \frac{c}{2 \log(|t| + 2)}$,
$$ \frac{\zeta'}{\zeta}(s) = O(\log|t|) , \qquad \frac{1}{\zeta(s)} = O(\log|t|) . $$ {#eq:anzr-bounds}
Các hằng số chỉ phụ thuộc vào $c$.
:::

::: proof
Ý tưởng là so sánh $s$ với một điểm $s'$ ở cùng độ cao và ở bên phải $\sigma = 1$. Ở đó tích Euler cho các cận. Đặt $\ell = \log(|t| + 2)$, $\eta = \frac c\ell$ và $s' = 1 + \eta + it$. Vì $\ell \ge \log 4$, ta có $\eta < \frac{1}{16}$.

*Bên phải $s'$.* Giả sử $\sigma \ge 1 + \eta$. Theo @eq:anzr-pole, $\big| \frac{\zeta'}{\zeta}(s) \big| \le -\frac{\zeta'}{\zeta}(\sigma) \le \frac1\eta$ với $\sigma \le 2$, và với $\sigma$ lớn hơn thì giá trị tại $2$ là một cận. Ngoài ra $\frac{1}{|\zeta(s)|} \le \zeta(\sigma) \le 1 + \frac1\eta$. Cả hai đều là $O(\ell)$.

*Các không điểm gần.* Bây giờ giả sử $1 - \frac\eta2 \le \sigma \le 1 + \eta$. Dùng @lem:anzr-local với lựa chọn @eq:anzr-center. Đĩa không chứa cực điểm, vì các độ cao trong đĩa có giá trị tuyệt đối ít nhất là $\frac32$. Theo @cor:anzf-polynomial-growth, $M = O(\ell)$. Cho $\rho$ là một không điểm với $|\rho - s_0| \le \frac14$. Độ cao của nó có giá trị tuyệt đối không vượt quá $|t| + \frac14$, và $\log(|t| + \frac94) < \frac{\ell}{0.9}$. Vậy $\beta \le 1 - 0.9 \eta$ theo @thm:anzr-zeta. Từ đó ta được $\sigma - \beta \ge 0.4 \eta$, trong khi $|s' - s| \le 1.5 \eta$. Do đó $|s' - \rho| \le |s - \rho| + 1.5 \eta \le 5 |s - \rho|$, và
$$ \Big| \frac{1}{s - \rho} - \frac{1}{s' - \rho} \Big| = \frac{|s' - s|}{|s - \rho| |s' - \rho|} \le \frac{7.5 \, \eta}{|s' - \rho|^2} \le 7.5 \operatorname{Re} \frac{1}{s' - \rho} , $$ {#eq:anzr-compare}
vì phần thực của $s' - \rho$ ít nhất là $\eta$.

*Đạo hàm lôgarit.* Công thức địa phương tại $s'$ chặn tổng của các số hạng ở vế phải: $\sum_\rho \operatorname{Re} \frac{1}{s' - \rho} \le \big| \frac{\zeta'}{\zeta}(s') \big| + 32M = O(\ell)$. Trừ hai công thức địa phương tại $s$ và $s'$ cho nhau và dùng @eq:anzr-compare:
$$ \Big| \frac{\zeta'}{\zeta}(s) \Big| \le \Big| \frac{\zeta'}{\zeta}(s') \Big| + 7.5 \sum_\rho \operatorname{Re} \frac{1}{s' - \rho} + 64 M = O(\ell) . $$

*Nghịch đảo.* Đoạn thẳng từ $s$ đến $s'$ nằm trong miền, và độ dài của nó không vượt quá $1.5 \eta$. Vậy
$$ \log \frac{1}{|\zeta(s)|} = \log \frac{1}{|\zeta(s')|} + \int_\sigma^{1 + \eta} \operatorname{Re} \frac{\zeta'}{\zeta}(x + it) \, dx \le \log \Big( 1 + \frac1\eta \Big) + 1.5 \, \eta \cdot O(\ell) . $$
Số hạng cuối là $O(1)$, và $\frac{1}{|\zeta(s)|} = O(\ell)$. Cuối cùng $\ell \le 2 \log|t|$ với $|t| \ge 2$.
:::

Cực điểm tại $1$ là lý do của điều kiện $|t| \ge 2$. Với $|t| \le 2$, các hàm $\frac{\zeta'}{\zeta}(s) + \frac{1}{s - 1}$ và $\frac{1}{\zeta(s)}$ bị chặn trong cùng miền đó: chúng liên tục trên phần compact với $\sigma \le 3$, và ở bên phải phần này các chuỗi Dirichlet cho các cận. Tương tự, $\log \zeta(s) = O(\log\log(|t| + 2))$ (@exr:anzr-log-zeta).

::: check chk:anzr-bounds
1. Chứng minh không còn đúng ở chỗ nào nếu ta đi tới mép $\sigma = 1 - \eta$ của miền?
2. Vì sao tích phân trên $[\sigma, 1 + \eta]$ bị chặn, dù $\frac{\zeta'}{\zeta}$ có thể lớn cỡ $\log|t|$?
:::
