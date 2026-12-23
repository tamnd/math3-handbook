---
title: "Một không điểm có thể đến gần đến mức nào?"
source: content/T3-analytic-number-theory/06-zero-free-regions/01-anzr-opening.md
source_hash: "1344ebbe"
translator: agent
reviewed_by: ""
---

## Cái giá của một không điểm

Cho $\rho = \beta + i\gamma$ là một không điểm của $\zeta(s)$. Theo Mục 3.3, một không điểm trên đường thẳng $\sigma = 1$ sẽ tạo ra trong $\psi(x)$ một sóng có cùng cấp với $x$. Một không điểm với $\beta < 1$ tạo ra một sóng có độ lớn $\frac{x^\beta}{|\rho|}$, và Chương 7 chứng minh điều này. So với số hạng chính $x$, độ lớn của sóng là $\frac{x^{\beta - 1}}{|\rho|}$. Bảng sau cho thừa số $x^{\beta - 1}$.

| $\beta$ | $x = 10^6$ | $x = 10^{12}$ | $x = 10^{24}$ |
|---|---|---|---|
| $\frac12$ | $0.001$ | $0.000001$ | $10^{-12}$ |
| $0.9$ | $0.2512$ | $0.0631$ | $0.00398$ |
| $0.99$ | $0.8710$ | $0.7586$ | $0.5754$ |
| $1$ | $1$ | $1$ | $1$ |

Mỗi sóng riêng lẻ với $\beta < 1$ cuối cùng cũng tắt dần. Nhưng có vô hạn không điểm. Nếu phần thực của chúng đến gần $1$ mà không có gì hạn chế, thì không có lúc nào mà từ đó trở đi mọi sóng đều nhỏ. Vì thế định lý về đường thẳng $\sigma = 1$ cho một công thức tiệm cận nhưng không cho số hạng sai số nào.

## Chỉ cần một miền

Thừa số $\frac{1}{|\rho|}$ giúp ta. Một không điểm ở độ cao lớn tạo ra một sóng nhỏ, ngay cả khi nó ở gần đường thẳng. Vì thế chỉ cần biết rằng ở các độ cao nhỏ, các không điểm ở xa đường thẳng, và ta có thể cho phép chúng đến gần hơn khi $|\gamma|$ tăng.

Cho $c > 0$, và giả sử mọi không điểm có $\beta \le 1 - \frac{c}{\log|\gamma|}$. Với các không điểm có $|\gamma| \le T$, thừa số $x^{\beta - 1}$ không vượt quá $x^{-c/\log T} = e^{-c \log x/\log T}$. Với các không điểm có $|\gamma| > T$, ta có $\frac{1}{|\rho|} < \frac1T$. Hai cận bằng nhau khi $\log T = \sqrt{c \log x}$. Khi đó cả hai bằng
$$ e^{-\sqrt{c \log x}} . $$ {#eq:anzr-error-shape}
Phép tính này coi đóng góp của cả tổng theo các không điểm như đóng góp của một không điểm duy nhất. Chương 7 làm việc này một cách cẩn thận, và dạng của cận vẫn như vậy. Bảng tiếp theo cho các giá trị với $c = \frac{1}{5.69693}$, một hằng số trong Mục 6.3.

| $x$ | $10^{10}$ | $10^{20}$ | $10^{50}$ | $10^{100}$ | $10^{1000}$ |
|---|---|---|---|---|---|
| $e^{-\sqrt{c \log x}}$ | $0.134$ | $0.0582$ | $0.0112$ | $0.00173$ | $1.86 \cdot 10^{-9}$ |
| $x^{-1/2}$ | $10^{-5}$ | $10^{-10}$ | $10^{-25}$ | $10^{-50}$ | $10^{-500}$ |

Sai số tiến tới $0$ nhanh hơn mọi lũy thừa của $\frac{1}{\log x}$, nhưng chậm hơn mọi lũy thừa của $\frac1x$. Hàng thứ hai là cỡ của sai số nếu mọi không điểm nằm trên $\sigma = \frac12$.

## Điều đã biết và điều đã chứng minh

Nhóm $100$ không điểm đầu tiên với $\gamma > 0$ lên tới $\gamma = 236.5242$, và tất cả đều có phần thực $\frac12$. Kết quả tốt nhất đã được chứng minh cho mọi độ cao là một dải mỏng có độ rộng tiến tới $0$. Ở độ cao $236.5$, dải của Kadiri có độ rộng $0.0321$, còn dải mà ta chứng minh có độ rộng $0.0000446$.

::: check chk:anzr-opening
1. Với $\beta$ nào thì $x^{\beta - 1} = \frac1{10}$ tại $x = 10^{12}$?
2. Giả sử mọi không điểm thỏa mãn $\beta \le 0.99$. Lũy thừa nào của $x$ thay cho @eq:anzr-error-shape?
3. Hằng số $c$ trong $\beta \le 1 - \frac{c}{\log|\gamma|}$ có thể lớn hơn $1.4$ không, nếu bạn biết không điểm $\frac12 + 14.1347i$?
:::
