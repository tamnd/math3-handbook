---
title: "Tích theo các không điểm"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/06-anzf-product.md
source_hash: "04e1c0b2"
translator: agent
reviewed_by: ""
---

Một đa thức được xác định bởi các không điểm của nó, nếu không kể một hằng số nhân. Hàm $\zeta$ có được xác định bởi các không điểm của nó không? Định lý Hadamard viết một hàm nguyên cấp hữu hạn thành một tích theo các không điểm của nó. Trước hết ta khử cực điểm của $\zeta$ và các không điểm tầm thường.

## Hàm xi Riemann

**Hàm xi Riemann** là
$$ \xi(s) = \tfrac12 s (s - 1) \, \pi^{-s/2} \, \Gamma\Big( \frac s2 \Big) \zeta(s) = (s - 1) \, \pi^{-s/2} \, \Gamma\Big( \frac s2 + 1 \Big) \zeta(s) . $$ {#eq:anzf-xi}
Theo @thm:gz-functional-equation, hai cực điểm của $\pi^{-s/2} \Gamma(\frac s2) \zeta(s)$ là đơn và nằm tại $0$ và $1$. Vậy $\xi$ là hàm nguyên, và $\xi(s) = \xi(1 - s)$. Dạng thứ hai cho $\xi(0) = -\zeta(0) = \frac12$. Hàm này nhận giá trị thực trên trục thực, và cả trên đường tới hạn, nơi $\overline{\xi(s)} = \xi(\bar s) = \xi(1 - s) = \xi(s)$. Thừa số gamma không có không điểm, và nó khử các không điểm tầm thường. Vậy các không điểm của $\xi$ là các không điểm không tầm thường của $\zeta$, với cùng các cấp.

::: lemma lem:anzf-xi-order (Cấp của hàm xi)
Có một hằng số $C$ với $|\xi(s)| \le e^{C|s| \log|s|}$ khi $|s| \ge 2$, và $\frac{\log \xi(\sigma)}{\sigma} \to \infty$ khi $\sigma \to \infty$. Vậy $\xi$ có cấp $1$.
:::

::: proof
Vì $\xi(s) = \xi(1 - s)$, ta cho $\sigma \ge \frac12$. Khi đó @eq:anzf-zeta-first cho $|(s - 1) \zeta(s)| = O(|s|^3)$, và $|\pi^{-s/2}| \le 1$. Theo @thm:anzf-stirling, $\log|\Gamma(\frac s2 + 1)| = O(|s| \log|s|)$. Đây là khẳng định thứ nhất. Với $\sigma \ge 2$ thực ta có $\zeta(\sigma) \ge 1$, nên $\log \xi(\sigma) \ge \log \Gamma(\frac\sigma2 + 1) - \frac\sigma2 \log \pi$. Theo công thức Stirling, vế phải là $\frac\sigma2 \log \sigma + O(\sigma)$. Vậy cấp theo @def:ent-order không vượt quá $\lambda$ với mọi $\lambda > 1$, và không nhỏ hơn $1$.
:::

## Công thức tích

::: theorem thm:anzf-product (Tích theo các không điểm)
Cho $\rho$ chạy qua các không điểm không tầm thường của $\zeta$, mỗi không điểm được lặp lại theo cấp của nó. Khi đó $\sum_\rho |\rho|^{-1 - \varepsilon} < \infty$ với mỗi $\varepsilon > 0$, và
$$ \xi(s) = e^{A + Bs} \prod_\rho \Big( 1 - \frac s\rho \Big) e^{s/\rho} , $$ {#eq:anzf-product}
trong đó tích hội tụ tuyệt đối và đều địa phương. Ở đây $e^A = \frac12$, và $B$ là số thực với
$$ B = - \sum_\rho \operatorname{Re} \frac1\rho . $$ {#eq:anzf-b-sum}
Mọi số hạng $\operatorname{Re} \frac1\rho = \frac{\beta_\rho}{|\rho|^2}$ đều dương, và tổng này hội tụ tuyệt đối.
:::

::: proof
Cấp của $\xi$ là $1$ và $\xi(0) = \frac12$. Khẳng định thứ nhất là @prop:ent-zero-count, và @thm:ent-hadamard với $p = 1$ cho công thức tích, với một đa thức $A + Bs$ có bậc không vượt quá $1$. Tại $s = 0$ ta được $e^A = \frac12$. Vì $\sum |\rho|^{-2} < \infty$ và $0 < \beta_\rho < 1$, tổng trong @eq:anzf-b-sum hội tụ tuyệt đối.

Theo @eq:ent-log-derivative, ngoài các không điểm,
$$ \frac{\xi'}{\xi}(s) = B + \sum_\rho \Big( \frac{1}{s - \rho} + \frac1\rho \Big) , $$ {#eq:anzf-xi-log-derivative}
và chuỗi này hội tụ tuyệt đối. Tại $s = 0$ nó cho $\frac{\xi'}{\xi}(0) = B$, và đây là số thực, vì $\xi$ thực trên trục thực. Từ $\xi(s) = \xi(1 - s)$ ta được $\frac{\xi'}{\xi}(1) = -B$. Vậy tại $s = 1$
$$ -2B = \sum_\rho \Big( \frac{1}{1 - \rho} + \frac1\rho \Big) = \sum_\rho \operatorname{Re} \frac{1}{1 - \rho} + \sum_\rho \operatorname{Re} \frac1\rho . $$
Ánh xạ $\rho \mapsto 1 - \rho$ hoán vị các không điểm, nên hai tổng cuối bằng nhau.
:::

::: pitfall pit:anzf-sum-inverse (Tổng của 1/rho)
Chuỗi $\sum_\rho \frac1\rho$ không hội tụ tuyệt đối, theo @exr:anzf-divergent. Nó chỉ có giá trị theo một thứ tự cố định. Tổng theo $|\gamma_\rho| \le T$ chứa $\rho$ và $\bar\rho$ cùng nhau, nên nó thực, và nó tiến tới $-B$ khi $T \to \infty$. Theo thứ tự này, các thừa số $e^{s/\rho}$ của tích triệt tiêu với $e^{Bs}$:
$$ \xi(s) = \tfrac12 \lim_{T \to \infty} \prod_{|\gamma_\rho| \le T} \Big( 1 - \frac s\rho \Big) . $$ {#eq:anzf-product-pairs}
:::

::: corollary cor:anzf-infinitely-many (Vô hạn không điểm)
$\zeta$ có vô hạn không điểm không tầm thường.
:::

::: proof
Nếu chỉ có hữu hạn không điểm, thì @eq:anzf-product sẽ là một đa thức nhân với $e^{A + B's}$, trong đó $B'$ là một hằng số. Khi đó $\log \xi(\sigma) = O(\sigma)$ với $\sigma \ge 2$, trái với @lem:anzf-xi-order.
:::

Với một không điểm $\frac12 + i\gamma_\rho$ trên đường tới hạn và liên hợp của nó, tích của hai thừa số trong @eq:anzf-product-pairs tại $s = \frac12 + it$ là $\frac{\gamma_\rho^2 - t^2}{\gamma_\rho^2 + 1/4}$. @fig:anzf-product so sánh các tích như vậy với $\xi$. Tích với $100$ cặp vẫn còn quá lớn tại $t = 10$: nó cho $0.0519$, trong khi $\xi(\frac12 + 10i) = 0.0380$.

::: figure fig:anzf-product {fig=t3-anzf-product width=0.85}
$\xi(\frac12 + it)$ với $0 \le t \le 16$ (nét liền), và tích theo $5$ (chấm chấm), $20$ (gạch chấm) và $100$ (nét đứt) cặp không điểm đầu tiên. Tại $t = 0$, mọi đường cong nằm giữa $0.497$ và $0.499$, và mọi đường cong bằng $0$ tại $t = 14.1347$.
:::

## Đạo hàm lôgarit

Chương 6 và 7 được xây dựng trên công thức tiếp theo.

::: corollary cor:anzf-log-derivative (Đạo hàm lôgarit của hàm zeta)
Với $s \neq 1$ không phải là không điểm của $\zeta$,
$$ \frac{\zeta'}{\zeta}(s) = B - \frac{1}{s - 1} + \tfrac12 \log \pi - \frac12 \, \frac{\Gamma'}{\Gamma}\Big( \frac s2 + 1 \Big) + \sum_\rho \Big( \frac{1}{s - \rho} + \frac1\rho \Big) , $$ {#eq:anzf-log-derivative}
trong đó chuỗi hội tụ tuyệt đối, và
$$ B = \tfrac12 \log(4\pi) - 1 - \tfrac\gamma2 = -0.0230957\ldots $$ {#eq:anzf-b-value}
:::

::: proof
Dạng thứ hai trong @eq:anzf-xi cho $\frac{\xi'}{\xi}(s) = \frac{1}{s - 1} - \frac12 \log \pi + \frac12 \frac{\Gamma'}{\Gamma}(\frac s2 + 1) + \frac{\zeta'}{\zeta}(s)$. Kết hợp điều này với @eq:anzf-xi-log-derivative. Để tìm $B$, đặt $s = 0$, khi đó tổng theo các không điểm bằng $0$. Việc này cần giá trị $\zeta'(0) = -\frac12 \log 2\pi$ của Mục 2.8, mà chứng minh ở đó không dùng mục này. @exr:anzf-b-value có phép tính.
:::

Vậy $\sum_\rho \operatorname{Re} \frac1\rho = 0.0230957\ldots$ theo @eq:anzf-b-sum.

::: example ex:anzf-sum-pairs (Tổng được lấp đầy như thế nào)
Một cặp $\frac12 \pm i\gamma_\rho$ đóng góp $2 \operatorname{Re} \frac1\rho = \frac{1}{1/4 + \gamma_\rho^2}$ vào tổng. Các không điểm của Mục 2.9 cho các tổng riêng sau.

| số cặp | $1$ | $10$ | $100$ | $200$ | tất cả |
|---|---|---|---|---|---|
| tổng | $0.0049990$ | $0.0135352$ | $0.0199849$ | $0.0210349$ | $0.0230957$ |

Phần còn lại đến chậm, vì $200$ cặp chỉ lên tới độ cao $396$.
:::

::: check chk:anzf-product
1. $\frac{\xi'}{\xi}(\frac12)$ bằng bao nhiêu?
2. Một không điểm tầm thường của $\zeta$ có tác dụng gì trong @eq:anzf-log-derivative?
3. Giả sử ta tính $\xi(\frac12 + 5i)$ từ công thức tích với quá ít cặp. Vì sao kết quả quá lớn?
:::
