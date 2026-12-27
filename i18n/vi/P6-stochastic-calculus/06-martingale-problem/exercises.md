---
title: Bài tập
source: content/P6-stochastic-calculus/06-martingale-problem/exercises.md
source_hash: "33534156"
translator: agent
reviewed_by: ""
---

::: exercise exr:wsol-sgn-start {level=1}
Cho $X$ là một chuyển động Brown xuất phát từ $x \ne 0$ và $B = \int \operatorname{sgn}(X) \, dX$. Chứng tỏ rằng $(X, B)$ giải $dX_t = \operatorname{sgn}(X_t) \, dB_t$ xuất phát từ $x$, và rằng mọi nghiệm xuất phát từ $x$ đều có phân phối của $x + W$ với $W$ là một chuyển động Brown xuất phát từ $0$.
:::

::: exercise exr:wsol-reflect-later {level=1}
Giả sử $(X, B)$ giải @eq:wsol-tanaka, và đặt $\tau = \inf \{ t \ge 1 : X_t = 0 \}$. Chứng tỏ rằng quá trình cho bởi $Y_t = X_t$ với $t \le \tau$ và $Y_t = -X_t$ với $t > \tau$ lại là một nghiệm với cùng một $B$. Vậy có vô hạn nghiệm trên cùng một không gian.
:::

::: exercise exr:wsol-drift-bm {level=1}
Cho $\mu \in \mathbb{R}$. Chứng tỏ rằng phân phối của $x + \mu t + B_t$ giải bài toán martingale với $a = 1$ và $b = \mu$. Sau đó cho $\mathbb{P}$ là một nghiệm bất kỳ, và dùng $f(y) = y$ và $f(y) = y^2$ trên $\{\lvert y \rvert \le R\}$ cùng với @thm:wsol-equivalence để tìm trung bình và phương sai của $X_t$ dưới $\mathbb{P}$.
:::

::: exercise exr:wsol-ou-generator {level=1}
Với $dX_t = -\theta X_t \, dt + \sigma \, dB_t$, hãy viết $\mathcal{L}$ và tính $\mathcal{L} f$ với $f(y) = y^2$ và với $f(y) = e^{i u y}$. Dùng martingale $M^f$ với $f(y) = y^2$, sau một lập luận dừng, để chứng tỏ rằng $v(t) = \mathbb{E} X_t^2$ thỏa mãn $v' = -2 \theta v + \sigma^2$, và so sánh với @prop:ssde-ou.
:::

::: exercise exr:wsol-lipschitz-law {level=2}
Cho $b$ và $\sigma$ là các hàm Lipschitz. Chứng minh trực tiếp tính duy nhất theo phân phối, không dùng @thm:wsol-yamada-watanabe. Chứng tỏ rằng các phần tử lặp Picard của @thm:ssde-existence là $X^{(n)} = F_n(B)$ với các ánh xạ Borel $F_n \colon C^m \to C^d$ không phụ thuộc vào không gian, rằng giới hạn $F$ tồn tại $\mathbb{W}$-hầu chắc chắn, và rằng mọi nghiệm yếu đều là $F(B)$.
:::

::: exercise exr:wsol-drift-bracket {level=2}
Cho $d = 1$ và giả sử $\mathbb{P}$ giải bài toán martingale cho $(a, b)$. Không dùng @thm:wsol-equivalence, hãy chứng tỏ từ $f(y) = y$ và $f(y) = y^2$, được cắt ở ngoài $[-R, R]$, rằng $M = X - x - \int b(X) \, ds$ và $M^2 - \int a(X) \, ds$ là các martingale địa phương. Suy ra $\langle M \rangle = \int a(X) \, ds$.
:::

::: exercise exr:wsol-time-change {level=2}
Cho $d = m = 1$ và cho $\sigma$ là một hàm Borel với $c \le \sigma \le C$, trong đó hai cận là hằng số và $c > 0$. Giả sử $X$ giải $dX_t = \sigma(X_t) \, dB_t$ xuất phát từ $x$, và cho $W$ là chuyển động Brown của @thm:bdg-dds ứng với $X - x$. Chứng tỏ rằng đồng hồ @eq:bdg-clock của $X - x$ là $T_u = \int_0^u \sigma(x + W_r)^{-2} \, dr$ và $X_t = x + W_{A_t}$ với $A = T^{-1}$. Suy ra có tính duy nhất theo phân phối.
:::

::: exercise exr:wsol-kolmogorov-tightness {level=2}
Cho $b$ và $\sigma$ là các hàm Borel bị chặn, và cho $X^h$ là lược đồ liên tục xuất phát từ $x$. Chứng minh @eq:wsol-moment cho các hệ số này, với một hằng số không phụ thuộc vào $h$. Từ đó, dùng chứng minh của @thm:bmc-kolmogorov-chentsov và @thm:dnsk-tightness, suy ra rằng các phân phối của $X^h$ trên $C[0, 1]$ lập thành một họ chặt.
:::

::: exercise exr:wsol-ou-laws {level=2}
Với quá trình của @ex:wsol-ou-backward xuất phát từ $x$, dùng @eq:wsol-conditional để chứng tỏ rằng $(X_s, X_t)$ có phân phối Gauss với $s < t$, và tính hiệp phương sai của nó. Chứng tỏ rằng các phân phối hữu hạn chiều là các phân phối hữu hạn chiều của quá trình trong @prop:ssde-ou.
:::

::: exercise exr:wsol-indicator-family {level=2}
Với $s \ge 0$, đặt $X_t = B_t - B_{t \wedge s}$. Chứng tỏ rằng $X$ giải phương trình của @ex:wsol-indicator. Tìm phân phối của $X_1$, và suy ra rằng các nghiệm xuất phát từ $0$ của phương trình có vô hạn phân phối khác nhau.
:::

::: exercise exr:wsol-gbm-markov {level=2}
Cho $\mu \in \mathbb{R}$, $\nu > 0$, $a(y) = \nu^2 y^2$ và $b(y) = \mu y$ trên $\mathbb{R}$. Chứng tỏ rằng bài toán martingale cho $(a, b)$ là đặt chỉnh và $x \mapsto \mathbb{P}_x(A)$ là hàm Borel. Gọi $\tau$ là thời điểm đầu tiên đạt mức $2$ khi xuất phát từ $x = 1$. Dùng @thm:wsol-strong-markov để chứng tỏ rằng $\mathbb{P}(\tau < \infty, X_{\tau + 1} > 4 \mid \mathcal{C}_\tau)$ là một hằng số trên $\{\tau < \infty\}$, và tính hằng số đó.
:::

::: exercise exr:wsol-bounded-drift {level=2}
Cho $d = m = 1$, $\sigma = 1$, và cho $b$ bị chặn và liên tục. Đi theo chứng minh của @thm:wsol-existence cho lược đồ của @def:ssde-euler-maruyama, và chứng tỏ rằng Bước 4 rút về việc $X_t - x - \int_0^t b(X_s) \, ds$ là một chuyển động Brown. Bước nào hỏng nếu $b$ chỉ là hàm Borel?
:::

::: exercise exr:wsol-c2 {level=3}
Cho $a$ và $b$ bị chặn và giả sử $\mathbb{P}$ giải bài toán martingale. Chứng tỏ rằng $M^f$ là một martingale với mọi $f \in C^2(\mathbb{R}^d)$ có các đạo hàm cấp một và cấp hai bị chặn. Hãy xấp xỉ $f$ bởi $f \varphi_R$ với các hàm cắt $\varphi_R$, và kiểm soát $\mathbb{E} \sup_{s \le t} \lvert X_s \rvert^2$.
:::

::: exercise exr:wsol-power {level=3}
Cho $0 < \alpha < \frac12$ và $\sigma(y) = \lvert y \rvert^\alpha$. Chứng tỏ rằng $X = 0$ giải $dX_t = \sigma(X_t) \, dB_t$ xuất phát từ $0$. Với một chuyển động Brown $W$ xuất phát từ $0$, đặt $T_u = \int_0^u \lvert W_r \rvert^{-2\alpha} \, dr$. Chứng tỏ rằng $\mathbb{E} T_u < \infty$, rằng $T$ tăng ngặt, và rằng $X_t = W_{A_t}$ với $A = T^{-1}$ là một nghiệm thứ hai. Vậy không có tính duy nhất theo phân phối.
:::

::: exercise exr:wsol-cir-law {level=3}
Với phương trình của @ex:ssde-cir, chứng tỏ rằng có tính duy nhất theo phân phối nhờ @thm:ssde-yamada và @thm:wsol-yamada-watanabe. Sau đó dùng bài toán martingale với $f(y) = y$, sau một lập luận dừng, để chứng tỏ $\mathbb{E} X_t = \theta + (x - \theta) e^{-\kappa t}$ với mọi nghiệm.
:::

::: exercise exr:wsol-engelbert-schmidt {level=4}
Cho $d = m = 1$ và cho $\sigma$ là một hàm Borel với $\sigma \ne 0$ và $\sigma^{-2}$ khả tích địa phương. Với một chuyển động Brown $W$ xuất phát từ $0$, đặt $T_u = \int_0^u \sigma(x + W_r)^{-2} \, dr$. Chứng tỏ rằng $T_u < \infty$ với mọi $u$ và $T_u \to \infty$, và rằng $X_t = x + W_{A_t}$ với $A = T^{-1}$ là một nghiệm yếu của $dX_t = \sigma(X_t) \, dB_t$ với $B = \int \sigma(X)^{-1} \, dX$ [@engelbertschmidt1985].
:::

::: exercise exr:wsol-compute {level=2 compute=true}
Chạy lược đồ cho $dX_t = \sin(X_t) \, dt + (2 + \cos X_t) \, dB_t$ xuất phát từ $x = 1$ với $100000$ quỹ đạo và $h = 2^{-2}, \dots, 2^{-8}$. Ước lượng $\mathbb{E} X_1$, $\mathbb{E} X_1^2$ và $\mathbb{P}(X_1 \le 1)$ cùng với các sai số chuẩn. Từ bước nào thì các thay đổi nhỏ hơn hai lần sai số chuẩn? Định lý nào nói rằng phân phối giới hạn tồn tại và duy nhất?
:::

::: exercise exr:wsol-peano-lean {level=2 lean=true}
Chứng minh trong Lean với Mathlib rằng $x(t) = 0$ và $x(t) = t^2/4$ đều thỏa mãn $x'(t) = \sqrt{\lvert x(t) \rvert}$ với $t \ge 0$, và $x(0) = 0$. Vì sao `ODE_solution_unique` không áp dụng được?
:::

## Cùng trao đổi

- Một nghiệm viết được thành hàm của $B$ là một công thức biến nhiễu thành một quỹ đạo. Một nghiệm yếu chỉ là một phân phối. Những câu hỏi nào về một mô hình, chẳng hạn giá quyền chọn hay trung bình dài hạn, chỉ cần đến phân phối?
- Phương trình Tanaka có đúng một phân phối, nhưng không nghiệm nào thích nghi với bộ lọc đầy đủ hóa của $B$. Điều này nói gì về việc mô phỏng phương trình bằng lược đồ từ một quỹ đạo cho trước của $B$?
- Bài toán martingale thay phương trình bằng một họ martingale. Những quá trình nào khác, chẳng hạn xích Markov hay quá trình có bước nhảy, có thể được mô tả theo cùng cách đó?
- Dự án: trong `examples/P6/weaksolutions`, đổi `Euler` để chạy $dX_t = -\operatorname{sgn}(X_t) \, dt + dB_t$, và so sánh phân phối của $X_1$, khi dùng vài bước khác nhau, với mật độ dừng $e^{-2 \lvert y \rvert}$.
