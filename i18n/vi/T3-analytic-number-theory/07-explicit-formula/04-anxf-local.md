---
title: "Giữa các không điểm"
source: content/T3-analytic-number-theory/07-explicit-formula/04-anxf-local.md
source_hash: "9968708f"
translator: agent
reviewed_by: ""
---

Ta muốn lấy tích phân của $\frac{\zeta'}{\zeta}(s)$ dọc theo các đoạn ngang cắt qua dải tới hạn. Một đoạn như vậy không được đến quá gần một không điểm. Trong số 649 độ cao không vượt quá $1000$, không có khoảng nào có độ dài $1$ chứa nhiều hơn hai độ cao. Khoảng cách lớn nhất, $6.89$, là khoảng cách giữa hai độ cao đầu tiên, và các khoảng cách sau đó nhỏ hơn. Nói chung, một khoảng có độ dài $1$ chỉ chứa ít không điểm.

::: lemma lem:anxf-unit-interval (Các không điểm trong một khoảng có độ dài một)
Với $T \ge 2$, trong đó tổng chạy trên mọi không điểm không tầm thường của $\zeta(s)$,
$$ \sum_\rho \frac{1}{1 + (T - \gamma_\rho)^2} = O(\log T) . $$ {#eq:anxf-unit-interval}
Vậy có $O(\log T)$ không điểm thỏa mãn $|\gamma_\rho - T| \le 1$, và nói riêng $N(T + 1) - N(T) = O(\log T)$.
:::

::: proof
Ta lấy phần thực của @eq:anzf-log-derivative tại $s = 2 + iT$. Các số hạng $B$ và $\sum_\rho \operatorname{Re} \frac1\rho$ triệt tiêu nhau theo @eq:anzf-b-sum. Vế trái bị chặn, vì $|\frac{\zeta'}{\zeta}(s)| \le -\frac{\zeta'}{\zeta}(2)$. Số hạng chứa $\Gamma$ là $-\frac12 \log T + O(1)$ theo @eq:anzf-digamma. Do đó
$$ \sum_\rho \operatorname{Re} \frac{1}{2 + iT - \rho} = \tfrac12 \log T + O(1) . $$
Mỗi số hạng là $\frac{2 - \beta_\rho}{(2 - \beta_\rho)^2 + (T - \gamma_\rho)^2} \ge \frac{1}{4 + (T - \gamma_\rho)^2} \ge \frac14 \cdot \frac{1}{1 + (T - \gamma_\rho)^2}$. Một không điểm với $|\gamma_\rho - T| \le 1$ thêm ít nhất là $\frac12$ vào tổng @eq:anxf-unit-interval.
:::

::: proposition prop:anxf-local-sum (Tổng địa phương)
Cho $-1 \le \sigma \le 2$ và $|t| \ge 2$, và giả sử $s = \sigma + it$ không phải là một không điểm của $\zeta$. Khi đó, với một hằng số tuyệt đối,
$$ \frac{\zeta'}{\zeta}(s) = \sum_{|t - \gamma_\rho| \le 1} \frac{1}{s - \rho} + O(\log|t|) . $$ {#eq:anxf-local-sum}
:::

::: proof
Nhờ phép liên hợp, ta có thể lấy $t > 0$. Đặt $s_0 = 2 + it$, và lấy @eq:anzf-log-derivative tại $s$ trừ đi cùng công thức đó tại $s_0$. Giá trị $\frac{\zeta'}{\zeta}(s_0)$ bị chặn. Hai số $\frac s2 + 1$ và $\frac{s_0}{2} + 1$ có phần thực ít nhất là $\frac12$, nên hai số hạng chứa $\Gamma$ là $O(\log t)$. Các số hạng ứng với cực điểm bị chặn. Phần còn lại là
$$ \sum_\rho \Big( \frac{1}{s - \rho} - \frac{1}{s_0 - \rho} \Big) . $$
Nếu $|t - \gamma_\rho| > 1$, thì số hạng là $\frac{s_0 - s}{(s - \rho)(s_0 - \rho)}$. Độ lớn của nó không vượt quá $\frac{3}{(t - \gamma_\rho)^2} \le \frac{6}{1 + (t - \gamma_\rho)^2}$. Theo @lem:anxf-unit-interval, tổng của các số hạng này là $O(\log t)$. Có $O(\log t)$ không điểm với $|t - \gamma_\rho| \le 1$, và với chúng $|\frac{1}{s_0 - \rho}| \le 1$. Vậy ta cũng có thể bỏ các phân số này.
:::

::: lemma lem:anxf-good-heights (Các độ cao tốt)
1. Mỗi đoạn $[T, T + 1]$ với $T \ge 2$ chứa một số $T_1$ sao cho
$$ \frac{\zeta'}{\zeta}(\sigma + it) = O(\log^2 T) \qquad \text{với } t = \pm T_1 \text{ và } \sigma \ge -1 . $$ {#eq:anxf-good-heights}
2. Cho $\sigma \le -1$, và giả sử $|s + 2k| \ge \frac12$ với mọi số nguyên $k \ge 1$. Khi đó $\frac{\zeta'}{\zeta}(s) = O(\log 2|s|)$.

Mọi hằng số đều là hằng số tuyệt đối.
:::

::: proof
*Phần 1.* Theo @lem:anxf-unit-interval, đoạn này chứa nhiều nhất $m$ độ cao với $m = O(\log T)$. Ta chia nó thành $m + 1$ phần bằng nhau. Có một phần mà bên trong không chứa độ cao nào, và ta lấy tâm của nó làm $T_1$. Khi đó $|T_1 - \gamma_\rho| \ge \frac{1}{2(m + 1)}$ với mọi không điểm. Với $-1 \le \sigma \le 2$, tổng trong @eq:anxf-local-sum có $O(\log T)$ số hạng, mỗi số hạng không vượt quá $2(m + 1)$. Với $\sigma \ge 2$, hàm này bị chặn, và với $t = -T_1$, ta dùng phép liên hợp.

*Phần 2.* Phương trình hàm @eq:anzf-factor cho
$$ \frac{\zeta'}{\zeta}(s) = \log 2\pi + \frac\pi2 \cot \frac{\pi s}{2} - \frac{\Gamma'}{\Gamma}(1 - s) - \frac{\zeta'}{\zeta}(1 - s) . $$ {#eq:anxf-left}
Ở đây $\operatorname{Re}(1 - s) \ge 2$, nên số hạng cuối bị chặn, và số hạng chứa $\Gamma$ là $O(\log 2|s|)$. Hàm cotang bị chặn, vì $s$ cách mọi số nguyên chẵn ít nhất là $\frac12$.
:::

Mục tiếp theo cho thấy rằng việc chuyển từ một độ cao tốt $T_1$ trở về $T$ chỉ làm sai số tăng ít. Với các đặc trưng, ta có các kết quả tương tự với các hằng số không phụ thuộc vào $q$.

::: remark rem:anxf-local-l (Kết quả tương tự cho các đặc trưng)
Cho $\chi$ là một đặc trưng nguyên thủy modulo $q > 1$ có tính chẵn lẻ $a$, và đặt $\mathcal{L} = \log(q(|t| + 2))$ như trong @eq:anch-script-l. Với các không điểm không tầm thường của $L(s, \chi)$ và mọi số thực $t$,
$$ \sum_\rho \frac{1}{1 + (t - \gamma_\rho)^2} = O(\mathcal{L}) . $$ {#eq:anxf-unit-interval-l}
Với $-\frac12 \le \sigma \le 2$ và mọi $t$, nếu $s$ không phải là một không điểm và $s \neq 0$, thì
$$ \frac{L'}{L}(s, \chi) = \frac{1 - a}{s} + \sum_{|t - \gamma_\rho| \le 1} \frac{1}{s - \rho} + O(\mathcal{L}) . $$ {#eq:anxf-local-sum-l}
Các chứng minh vẫn như vậy, với @cor:anch-log-derivative thay cho @eq:anzf-log-derivative. Bây giờ $t$ cũng có thể nhỏ, vì không có cực điểm tại $1$. Nhưng khi $a = 0$, số hạng chứa $\Gamma(\frac s2)$ có một cực điểm tại $s = 0$: $\frac{\Gamma'}{\Gamma}(\frac s2) = \frac{\Gamma'}{\Gamma}(\frac s2 + 1) - \frac2s$. Từ đó ta có phân số $\frac{1 - a}{s}$.
:::

::: check chk:anxf-local
1. Suy ra $N(T + 1) - N(T) = O(\log T)$ từ @prop:anxf-s-bound.
2. Trong @prop:anxf-local-sum, vì sao ta không thể lấy tổng theo mọi không điểm mà không có phân số thứ hai?
3. Chứng minh của phần 2 của @lem:anxf-good-heights không còn đúng ở chỗ nào khi $s = -4$?
:::
