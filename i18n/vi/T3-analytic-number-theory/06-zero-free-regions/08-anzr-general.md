---
title: "Từ độ tăng đến các miền lớn hơn"
source: content/T3-analytic-number-theory/06-zero-free-regions/08-anzr-general.md
source_hash: "9676cf87"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:anzr-zeta chỉ dùng $|\zeta(s)| \le 2.4 |t|^{7/16}$ trong một đĩa bán kính $\frac12$. Một cận tốt hơn ở gần đường thẳng $\sigma = 1$ cho một miền lớn hơn. Nhưng khi đó đĩa phải nhỏ hơn, và sai số $\frac{16M}{R}$ có $R$ ở mẫu số.

## Định lý tổng quát

::: theorem thm:anzr-general-region (Từ một cận đến một miền)
Cho $t_0 \ge 2$, và cho $\varphi$ và $\theta$ là các hàm trên $[t_0, \infty)$ với các tính chất sau: $\varphi$ không giảm và $\varphi \ge 1$, $\theta$ không tăng với $0 < \theta \le \frac12$, và $\log \frac1\theta \le \varphi$. Giả sử
$$ |\zeta(\sigma + it)| \le e^{\varphi(t)} \qquad \big( t \ge t_0 , \ \sigma \ge 1 - \theta(t) \big) . $$ {#eq:anzr-growth}
Khi đó $\zeta(\sigma + it) \neq 0$ với $t \ge \max(t_0 + 1, 14)$ và
$$ \sigma \ge 1 - \frac{1}{5600} \cdot \frac{\theta(2t + 1)}{\varphi(2t + 1)} . $$ {#eq:anzr-general-region}
:::

::: proof
Cho $\beta + i\gamma$ là một không điểm với $\gamma \ge \max(t_0 + 1, 14)$, và viết $\theta = \theta(2\gamma + 1)$ và $\varphi = \varphi(2\gamma + 1)$. Ta có thể giả sử $1 - \beta \le \frac\theta8$. Ta làm theo chứng minh của @thm:anzr-zeta với các đĩa nhỏ hơn: $R = \theta$ và các tâm $1 + \frac\theta8 + i\gamma$ và $1 + \frac\theta8 + 2i\gamma$.

*Các đĩa.* Các điểm trong hai đĩa có độ cao nằm giữa $\gamma - \frac12 \ge t_0$ và $2\gamma + \frac12$, và phần thực ít nhất là $1 - \frac78 \theta$. Vì $\theta(t)$ giảm và $\varphi(t)$ tăng, @eq:anzr-growth cho $|\zeta| \le e^\varphi$ trong cả hai đĩa. Tại một tâm, $\frac{1}{|\zeta(s_0)|} \le \zeta(1 + \frac\theta8) \le 1 + \frac8\theta \le \frac9\theta$. Vậy ta có thể lấy $M = \varphi + \log\frac9\theta \le 2\varphi + \log 9 \le 5\varphi$, và $\frac{16M}{R} \le \frac{80 \varphi}{\theta}$.

*Bất đẳng thức.* Không điểm này cách tâm thứ nhất không quá $\frac\theta4$. Vậy với $0 < \delta \le \frac{3\theta}{8}$, công thức địa phương và @eq:anzr-three-four-one cho, như trước,
$$ \frac{4}{\delta + 1 - \beta} < \frac3\delta + 5 \cdot \frac{80 \varphi}{\theta} = \frac3\delta + \frac{400 \varphi}{\theta} . $$
Đặt $\delta = \frac{u \theta}{400 \varphi}$ với $u = \sqrt{12} - 3$. Như trong @eq:anzr-choice, $1 - \beta > \frac{0.0717 \, \theta}{400 \varphi} > \frac{\theta}{5600 \varphi}$.
:::

Vậy độ rộng là một hằng số nhân với $\frac\theta\varphi$.

| cận của $\zeta$ | $\theta(t)$ | $\varphi(t)$ | độ rộng |
|---|---|---|---|
| một lũy thừa của $t$ (@cor:anzf-polynomial-growth) | $\frac12$ | $C \log t$ | $\frac{c}{\log t}$ |
| một lũy thừa của $\log t$ (Littlewood) | $\frac{(\log\log t)^2}{\log t}$ | $C \log\log t$ | $\frac{c \log\log t}{\log t}$ |
| @eq:anzr-richert (Vinogradov, Korobov) | $\big( \frac{\log\log t}{\log t} \big)^{2/3}$ | $C \log\log t$ | $\frac{c}{(\log t)^{2/3} (\log\log t)^{1/3}}$ |

Trong mỗi hàng, các giả thiết đúng với $t \ge t_0$, với một $t_0$ thích hợp: với $t$ lớn, hàm $\theta$ không vượt quá $\frac12$ và không tăng, và $\log \frac1\theta \le \varphi$. Trong hàng thứ hai, ta giả sử rằng $\zeta(s)$ không vượt quá một lũy thừa của $\log t$ với $\sigma \ge 1 - \theta(t)$. Chương 9 chứng minh điều này bằng các tổng mũ. Bước chuyển từ cận sang miền là nội dung của @exr:anzr-littlewood.

## Miền lớn nhất đã biết

Năm 1958, Vinogradov và Korobov tìm ra một phương pháp cho các tổng mũ dẫn tới
$$ |\zeta(\sigma + it)| \le A \, t^{B (1 - \sigma)^{3/2}} (\log t)^{2/3} \qquad \big( \tfrac12 \le \sigma \le 1 , \ t \ge 3 \big) . $$ {#eq:anzr-richert}
Ford chứng minh cận này với $A = 76.2$ và $B = 4.45$ [@ford2002]. Chúng tôi phát biểu kết quả này nhưng không chứng minh. Với $\sigma \ge 1$, dùng @prop:anzf-near-one. Với $0 \le 1 - \sigma \le \theta(t)$, lũy thừa của $t$ không vượt quá $e^{B \log\log t}$. Vậy ta có thể lấy $\varphi(t) = (B + 1) \log\log t + C$, và @thm:anzr-general-region cho hàng cuối của bảng. Ở đây Ford cũng cho một hằng số cụ thể: $\zeta(s) \neq 0$ với
$$ \sigma \ge 1 - \frac{1}{57.54 \, (\log|t|)^{2/3} (\log\log|t|)^{1/3}} , \qquad |t| \ge 3 $$ {#eq:anzr-vinogradov-korobov}
[@ford2002b]. Tính đến tháng 12 năm 2026, chưa có dạng tốt hơn nào có chứng minh đã được bình duyệt. Một bản thảo của OpenAI, đề ngày 30 tháng 9 năm 2026, tuyên bố rằng $\zeta(s)$ và mỗi hàm L Dirichlet không có không điểm nào với $\sigma > \frac78$ [@openai2026m]. Bản này không tuyên bố giả thuyết Riemann. Một bản thảo sau đó của OpenAI, đề ngày 11 tháng 12 năm 2026, tuyên bố giả thuyết Riemann cho $\zeta(s)$ và cho mỗi hàm L Dirichlet [@openai2026da]. Vào lúc viết sách, cả hai bản đều chưa được bình duyệt, và tập này không dùng đến chúng. @fig:anzr-regions so sánh ba độ rộng.

::: figure fig:anzr-regions {fig=t3-anzr-regions width=0.8}
Các độ rộng $\frac{1}{\log t}$ (nét liền), $\frac{\log\log t}{\log t}$ (nét đứt) và $\frac{1}{(\log t)^{2/3} (\log\log t)^{1/3}}$ (chấm chấm) theo $\log t$, với các thang lôgarit. Mọi hằng số bằng $1$. Đường cong nét đứt cao nhất cho tới điểm được đánh dấu tại $\log t = 5504$. Từ đó trở đi, đường cong chấm chấm cao hơn.
:::

Ở một độ cao cho trước, các hằng số quyết định miền nào lớn hơn. Miền @eq:anzr-vinogradov-korobov chỉ lớn hơn miền của Kadiri khi $\big( \frac{\log t}{\log\log t} \big)^{1/3} > \frac{57.54}{5.69693}$. Điều này có nghĩa là $\log t > 9429$.

::: check chk:anzr-general
1. Định lý cho điều gì nếu $|\zeta(s)| \le C \log t$ với $\sigma \ge 1 - \theta$, trong đó $\theta > 0$ là một hằng số? (Người ta chưa biết cận nào như vậy.)
2. Vì sao phải lấy $\theta$ và $\varphi$ tại $2t + 1$ mà không phải tại $t$?
:::
