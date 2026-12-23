---
title: "Các sóng trong số nguyên tố"
source: content/T3-analytic-number-theory/07-explicit-formula/01-anxf-opening.md
source_hash: "fb3d4d6d"
translator: agent
reviewed_by: ""
---

Sau đây là các giá trị đầu tiên của hiệu $\psi(x) - x$.

| $x$ | $10$ | $20$ | $30$ | $40$ | $50$ | $60$ | $70$ | $80$ | $90$ | $100$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\psi(x) - x$ | $-2.17$ | $-0.73$ | $-1.52$ | $-3.79$ | $-0.51$ | $-2.47$ | $-3.46$ | $-0.54$ | $-0.53$ | $-5.95$ |

Ta không thấy quy luật nào. Ta cộng thêm vài sóng vào $x$, rồi sau đó mới hỏi chúng từ đâu ra.

## Một sóng

Ta lấy không điểm đầu tiên $\rho = \frac12 + i\gamma_\rho$ của $\zeta(s)$ ở phía trên trục thực, với $\gamma_\rho = 14.134725$, và số liên hợp $\bar\rho$ của nó. Với $x > 0$, hai số $\frac{x^\rho}{\rho}$ và $\frac{x^{\bar\rho}}{\bar\rho}$ liên hợp với nhau, nên tổng của chúng là số thực. Ta viết $\rho = |\rho| e^{i\alpha}$ và $x^\rho = \sqrt x \, e^{i\gamma_\rho \log x}$. Khi đó
$$ \frac{x^\rho}{\rho} + \frac{x^{\bar\rho}}{\bar\rho} = \frac{2 \sqrt x}{|\rho|} \cos( \gamma_\rho \log x - \alpha ) , \qquad \alpha = \arg \rho = \arctan 2\gamma_\rho . $$ {#eq:anxf-wave}
Đây là một sóng theo biến $\log x$. Chu kỳ của nó là $\frac{2\pi}{\gamma_\rho}$, và độ lớn của nó bằng $\frac{2}{|\rho|}$ nhân với $\sqrt x$. Góc $\alpha$ nhỏ hơn $\frac\pi2$ một chút. Vì thế sóng này gần với $\frac{2\sqrt x}{\gamma_\rho} \sin(\gamma_\rho \log x)$.

| không điểm | $\gamma_\rho$ | biên độ $\frac{2}{\lvert \rho \rvert}$ | chu kỳ theo $\log x$ |
| --- | --- | --- | --- |
| 1 | $14.134725$ | $0.1414$ | $0.4445$ |
| 2 | $21.022040$ | $0.0951$ | $0.2989$ |
| 3 | $25.010858$ | $0.0799$ | $0.2512$ |

Nếu $x$ tăng $e^{0.4445} = 1.56$ lần, thì sóng thứ nhất lên xuống đúng một lượt. @fig:anxf-waves cho thấy ba sóng và tổng của chúng.

::: figure fig:anxf-waves {fig=t3-anxf-waves width=0.95}
Phần trên: ba sóng đầu tiên của @eq:anxf-wave chia cho $\sqrt x$, theo $\log x$: sóng thứ nhất (nét liền), thứ hai (nét đứt) và thứ ba (chấm chấm). Phần dưới: số đối của tổng ba sóng (đường cong dày màu xanh lam) và $\frac{\psi(x) - x}{\sqrt x}$ (đường mảnh màu đen có các bước nhảy).
:::

::: example ex:anxf-first-wave (Mười sóng tại x = 20.5)
Ta bắt đầu với hàm trơn
$$ x - \log 2\pi - \tfrac12 \log\Big( 1 - \frac{1}{x^2} \Big) , $$ {#eq:anxf-smooth-part}
mà chương này sẽ giải thích. Tại $x = 20.5$, hàm này bằng $18.6633$. Sóng thứ nhất có biên độ $0.1414 \cdot \sqrt{20.5} = 0.6402$. Góc của nó là $14.134725 \cdot 3.0204 - 1.5354 = 41.157$, và cosin của góc này là $-0.950$. Vậy sóng bằng $-0.608$, và ta trừ nó đi.

| số sóng đã trừ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| kết quả | $18.6633$ | $19.2717$ | $18.9985$ | $18.9389$ | $19.1537$ | $19.3905$ | $19.6556$ |

Giá trị đúng là $\psi(20.5) = \log 232\,792\,560 = 19.2657$. Sóng thứ nhất sửa được gần như toàn bộ sai số. Các sóng tiếp theo nhỏ hơn, và kết quả dao động quanh giá trị đúng.
:::

## Câu hỏi

Hai đường cong trong @fig:anxf-opening là hàm @eq:anxf-smooth-part lần lượt trừ đi 10 và 50 sóng đầu tiên. Chúng bám theo mọi bước nhảy của $\psi(x)$, với một độ phân giải nhất định.

Các sóng từ đâu ra? Chương 1 cho ta chiếc cầu nối: $\sum \Lambda(n) n^{-s} = -\frac{\zeta'}{\zeta}(s)$. Mỗi không điểm $\rho$ của $\zeta(s)$ là một cực điểm của vế phải. Nếu ta viết được $\psi(x)$ thành một tích phân của $-\frac{\zeta'}{\zeta}(s)$, thì định lý thặng dư biến mỗi cực điểm thành một số hạng. Cực điểm tại $s = 1$ cho số hạng chính $x$, và các không điểm cho các sóng.

Mục 7.2 tìm tích phân đó, các Mục 7.3 và 7.4 tìm những đường đi giữa các không điểm, và Mục 7.5 dịch chuyển tích phân.

::: check chk:anxf-opening
1. Sóng của một không điểm với $\gamma_\rho = 100$ có chu kỳ theo $\log x$ và biên độ bằng bao nhiêu?
2. Sóng thứ nhất của $\frac{\psi(x) - x}{\sqrt x}$ có một cực đại gần $x = 20.05$. Cực đại tiếp theo của nó ở gần giá trị $x$ nào lớn hơn?
3. Giả sử có một không điểm với $\beta_\rho = 0.9$. Độ lớn của sóng tương ứng sẽ tăng theo $x$ như thế nào?
:::
