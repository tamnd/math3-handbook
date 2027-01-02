---
title: "Những trọng cao nhất nào có thể xuất hiện"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/03-wkch-linkage.md
source_hash: "ce735a1f"
translator: agent
reviewed_by: ""
---

Toán tử Casimir tác động lên một môđun trọng cao nhất bằng một vô hướng. Vậy các nhân tử $L(\mu)$ của môđun nằm trên một mặt cầu tâm $-\rho$, và đặc trưng trở thành một tổng trên mặt cầu đó.

Trong mục này $A$ đối xứng hóa được, với một dạng bất biến chuẩn (@def:ivbf-standard), và $|\lambda|^2 = (\lambda \mid \lambda)$ là bình phương độ dài trên $\mathfrak{h}^*$; nó có thể bằng $0$ hoặc âm. Với $\Lambda \in \mathfrak{h}^*$, đặt
$$ S(\Lambda) = \{\lambda \in \mathfrak{h}^* : \lambda \le \Lambda, \ |\lambda + \rho|^2 = |\Lambda + \rho|^2\} . $$
Nếu $\nu \in S(\Lambda)$ thì $S(\nu) \subseteq S(\Lambda)$.

## Các nhân tử nằm trên mặt cầu

::: lemma lem:wkch-factors (Các nhân tử của một môđun trọng cao nhất) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $V$ là một thương của $M(\Lambda)$. Nếu $[V : L(\mu)] \ne 0$ thì $\mu \in S(\Lambda)$. Ngoài ra $[V : L(\Lambda)] = 1$.
:::

::: proof
Vì $[V : L(\mu)] \ne 0$, $\mu$ là một trọng của $V$, nên $\mu \le \Lambda$. Lấy một bộ lọc $0 = V_0 \subseteq \dots \subseteq V_t = V$ như trong @lem:ihwm-local-series cho trọng $\mu$. Một nhân tử $V_j / V_{j-1}$ nào đó đẳng cấu với $L(\mu)$.

Môđun $V$ có dạng như trong @eq:ivbf-top, nên theo @cor:ivbf-value, toán tử Casimir $\Omega$ tác động lên nó như vô hướng $|\Lambda + \rho|^2 - |\rho|^2$. Toán tử $\Omega$ của một môđun được cho bởi một công thức theo tác động (@eq:ivbf-casimir). Vậy trên các môđun con $V_j$, $V_{j-1}$ và trên thương $V_j / V_{j-1}$, nó tác động bằng cùng một vô hướng. Trên $L(\mu)$, lại theo @cor:ivbf-value, nó tác động như $|\mu + \rho|^2 - |\rho|^2$. Vì $L(\mu) \ne 0$, hai vô hướng này bằng nhau.

Với khẳng định cuối, phần 3 của @lem:ihwm-local-series với $\nu = \Lambda$ cho $1 = \dim V_\Lambda = \sum_\mu [V : L(\mu)] \dim L(\mu)_\Lambda$. Chỉ có $\mu = \Lambda$ thỏa $L(\mu)_\Lambda \ne 0$, vì mọi trọng của $V$ đều $\le \Lambda$.
:::

Chứng minh chỉ cần giá trị của $\Omega$, không cần cấu trúc của $L(\mu)$. Trong kiểu hữu hạn, cùng lập luận đó dựa trên @prop:wchf-casimir-value.

## Từ các nhân tử đến các môđun Verma

::: proposition prop:wkch-linkage (Đặc trưng trên mặt cầu) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $A$ đối xứng hóa được, $\Lambda \in \mathfrak{h}^*$, và $V$ là một thương của $M(\Lambda)$. Có các số nguyên $c_\lambda$, $\lambda \in S(\Lambda)$, sao cho $c_\Lambda = 1$ và
$$ e^\rho R \operatorname{ch} V = \sum_{\lambda \in S(\Lambda)} c_\lambda\, e^{\lambda + \rho} . $$ {#eq:wkch-linkage}
:::

::: proof
*Kế hoạch.* Ta viết mỗi $\operatorname{ch} L(\mu)$ với $\mu \in S(\Lambda)$ thành một tổ hợp nguyên của các $\operatorname{ch} M(\nu)$ với $\nu \in S(\mu)$. Rồi ta thay điều này vào $\operatorname{ch} V = \sum_\mu [V : L(\mu)] \operatorname{ch} L(\mu)$. Cuối cùng ta nhân với $e^\rho R$ và dùng @eq:wkch-verma.

*Hệ tam giác.* Với $\nu \in S(\Lambda)$, áp dụng @lem:wkch-factors cho $M(\nu)$ và phần 3 của @lem:ihwm-local-series:
$$ \operatorname{ch} M(\nu) = \sum_{\nu' \in S(\nu)} a_{\nu\nu'} \operatorname{ch} L(\nu'), \qquad a_{\nu\nu'} = [M(\nu) : L(\nu')], \qquad a_{\nu\nu} = 1 . $$
Cố định $\mu \in S(\Lambda)$. Với $\nu \in S(\mu)$, định nghĩa các số nguyên $b_{\mu\nu}$ bằng quy nạp theo chiều cao của $\mu - \nu$:
$$ b_{\mu\mu} = 1, \qquad b_{\mu\nu} = -\sum_{\nu < \nu' \le \mu,\ \nu' \in S(\mu)} b_{\mu\nu'}\, a_{\nu'\nu} . $$
Tổng này hữu hạn, vì chỉ có hữu hạn $\nu'$ thỏa $\nu \le \nu' \le \mu$. Vậy với $\nu'' \in S(\mu)$,
$$ \sum_{\nu'' \le \nu \le \mu} b_{\mu\nu}\, a_{\nu\nu''} = \begin{cases} 1, & \nu'' = \mu, \\ 0, & \nu'' \ne \mu . \end{cases} $$ {#eq:wkch-inverse}

*Nghịch đảo.* Xét họ các phần tử $b_{\mu\nu} a_{\nu\nu''} \operatorname{ch} L(\nu'')$ với $\nu'' \le \nu \le \mu$. Mọi giá đều nằm trong $D(\mu)$. Một trọng $\kappa$ chỉ xuất hiện trong các số hạng với $\kappa \le \nu'' \le \nu \le \mu$, và có hữu hạn số hạng như vậy. Vậy họ này hữu hạn địa phương, và ta có thể lấy tổng của nó theo thứ tự bất kỳ. Lấy tổng trước theo $\nu''$ rồi theo $\nu$, và sau đó theo thứ tự ngược lại với @eq:wkch-inverse, ta được
$$ \sum_{\nu \in S(\mu)} b_{\mu\nu} \operatorname{ch} M(\nu) = \operatorname{ch} L(\mu) . $$

*Đặc trưng của $V$.* Theo phần 3 của @lem:ihwm-local-series và @lem:wkch-factors, $\operatorname{ch} V = \sum_{\mu \in S(\Lambda)} [V : L(\mu)] \operatorname{ch} L(\mu)$. Thay công thức vừa rồi vào. Theo cùng cách đếm các số hạng, họ nhận được là hữu hạn địa phương, và
$$ \operatorname{ch} V = \sum_{\nu \in S(\Lambda)} c_\nu \operatorname{ch} M(\nu), \qquad c_\nu = \sum_{\nu \le \mu \le \Lambda} [V : L(\mu)]\, b_{\mu\nu} \in \mathbb{Z} . $$
Ở đây $c_\Lambda = [V : L(\Lambda)] = 1$ theo @lem:wkch-factors. Nhân với $e^\rho R$. Theo @eq:wkch-distributive và @eq:wkch-verma, mỗi $\operatorname{ch} M(\nu)$ trở thành $e^{\nu + \rho}$.
:::

Mệnh đề không nói những $c_\lambda$ nào bằng $0$. Nó chỉ nói rằng giá nằm trên một mặt cầu. Trong kiểu hữu hạn, nó là @lem:wchf-verma-expansion nhân với mẫu thức.

## Các điểm trên mặt cầu

Với $\widehat{\mathfrak{sl}}_2$ và $\Lambda = \Lambda_0$, đặt $\lambda = \Lambda_0 - (a, b)$. Ở đây $(\alpha_i \mid \alpha_i) = 2$ và $(\alpha_0 \mid \alpha_1) = -2$, nên $|(a, b)|^2 = 2(a - b)^2$. Ngoài ra $(\Lambda_0 + \rho \mid \alpha_0) = 2$ và $(\Lambda_0 + \rho \mid \alpha_1) = 1$, nên
$$ |\lambda + \rho|^2 - |\Lambda_0 + \rho|^2 = 2(a - b)^2 - 2(2a + b) . $$
Mặt cầu là parabol $(a - b)^2 = 2a + b$. Các điểm của nó với $a, b \ge 0$ nguyên bắt đầu bằng $(0, 0)$, $(0, 1)$, $(2, 0)$, $(4, 1)$, $(2, 5)$. Ta gặp lại chúng trong @fig:wkch-orbit.

Trong kiểu hữu hạn, mặt cầu là một mặt cầu thật sự, và nó có thể chứa nhiều điểm hơn số điểm mà công thức của @sec:wkch-formula dùng. Với $\mathfrak{sl}_3$, viết $(x, y)$ thay cho $x\omega_1 + y\omega_2$; khi đó $|(x, y)|^2 = \frac{2}{3}(x^2 + xy + y^2)$. Lấy $\Lambda + \rho = (7, 7)$. Khi đó $\lambda + \rho = (-11, 13)$ nằm trên mặt cầu, và $(7, 7) - (-11, 13) = 10\alpha_1 + 2\alpha_2$. Vậy $\lambda \in S(\Lambda)$, nhưng $\lambda + \rho$ không thuộc quỹ đạo $W(\Lambda + \rho)$ (@fig:wkch-sphere).

::: figure fig:wkch-sphere {fig=a20-wkch-sphere width=0.7}
Các trọng $\lambda + \rho$ của $\mathfrak{sl}_3$ trên đường tròn $x^2 + xy + y^2 = 147$, với $\Lambda + \rho = (7, 7)$. Hai tia giới hạn nón $\Lambda + \rho - Q_+$. Chấm đen: quỹ đạo $W(\Lambda + \rho)$. Chấm rỗng: tám điểm còn lại của $\rho + S(\Lambda)$. Chấm xám: các điểm của đường tròn không nằm dưới $\Lambda + \rho$.
:::

::: check chk:wkch-linkage

1. Kiểm tra rằng $\Lambda_0 - (4, 1)$ thuộc $S(\Lambda_0)$ với $\widehat{\mathfrak{sl}}_2$.
2. Vì sao $[V : L(\Lambda)] = 1$, nhưng nói chung $[M(\nu) : L(\mu)]$ có thể lớn hơn $1$?
:::
