---
title: "Liên kết: hệ số của chuỗi lũy thừa"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/10-sdpt-link-coefficients.md
source_hash: "8ba249c7"
translator: agent
reviewed_by: ""
---

Hệ số của $z^n$ trong một chuỗi lũy thừa là một tích phân trên một đường tròn. D2 ước lượng các tích phân như vậy trong tổ hợp, và các điểm yên ngựa của chương này trở lại ở đó.

## Cận điểm yên ngựa {#sec:sdpt-link-bound link=D2}

Cho $f(z) = \sum a_n z^n$ có các hệ số $a_n \ge 0$ và bán kính hội tụ $\rho > 0$. Với mỗi $r \in (0, \rho)$, tổng $f(r) = \sum a_k r^k$ không nhỏ hơn số hạng $a_n r^n$ của nó. Vậy
$$ a_n \le \inf_{0 < r < \rho} \frac{f(r)}{r^n} . $$ {#eq:sdpt-saddle-bound}
D2 gọi đây là [[saddle-point-bound|cận điểm yên ngựa]] (@thm:acf-saddle-bound). Tên này hợp với chương này. Theo công thức Cauchy, $a_n = \frac{1}{2\pi i} \oint f(z) \, z^{-n} \, \frac{dz}z$, và đạo hàm của $\ln f(z) - n \ln z$ có một không điểm trên nửa trục dương tại chỗ $\frac{r f'(r)}{f(r)} = n$. Nếu có một $r$ như vậy thì $r$ cho giá trị cực tiểu của $\frac{f(r)}{r^n}$ trên trục. Theo hướng của đường tròn, điểm này là một điểm cực đại của môđun. Vậy điểm $r$ là một điểm yên ngựa, và đường tròn tốt nhất đi qua điểm đó và vuông góc với trục. [[saddle-point-method|Phương pháp điểm yên ngựa]] của D2 (@sec:acf-saddle-point) giữ lại một lân cận của điểm này và cho cỡ tiệm cận của $a_n$.

Có một khác biệt so với @thm:sdpt-saddle. Định lý của ta có số mũ $x f$ với một hàm $f$ cố định. Đối với $a_n$ với một $f$ cố định, số mũ là $\ln f(z) - n \ln z$, và điểm yên ngựa di chuyển theo $n$. Vì vậy D2 cần thêm giả thiết về $f$, và lấy các giả thiết đó từ định lý Hayman (@thm:acf-saddle-point). Đối với các hệ số của một lũy thừa $\phi(z)^n$, số mũ của hệ số của $z^n$ là $n \, (\ln \phi(z) - \ln z)$. Khi đó hàm này cố định, và @thm:sdpt-saddle áp dụng được trực tiếp.

::: example ex:sdpt-link-central (Hai cận cho một hệ số ở giữa)
Hệ số của $z^n$ trong $(1 + z)^{2n}$ là $\binom{2n}n$. Giá trị cực tiểu của $\frac{(1 + r)^{2n}}{r^n}$ đạt tại $r = 1$, nên @eq:sdpt-saddle-bound cho $\binom{2n}n \le 4^n$. Đường tròn $z = e^{i\theta}$ đi qua điểm yên ngựa 1 cho tích phân của @ex:sdpt-binomial sau phép thế $\theta \mapsto 2\theta$, và phương pháp thêm thừa số $\frac{1}{\sqrt{\pi n}}$. Với $n = 50$, thừa số này là $0.0798$.
:::

::: check chk:sdpt-link-coefficients
1. Dùng @eq:sdpt-saddle-bound cho $f(z) = e^z$. Bạn được cận dưới nào cho $n!$?
2. So với công thức Stirling, cận này thiếu thừa số nào?
:::
