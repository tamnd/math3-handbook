---
title: Lũy thừa dưới giả thuyết continuum suy rộng
source: content/F3-set-theory/08-cofinality-konig/06-cof-gch.md
source_hash: "8e695b9d"
translator: agent
reviewed_by: ""
---

Dưới $\mathsf{GCH}$, mỗi lũy thừa $\kappa^\lambda$ của các bản số vô hạn có một giá trị do độ đồng cuối của $\kappa$ quyết định. Trước hết ta đặt tên cho các bản số mà lũy thừa của các bản số nhỏ hơn không đi tới được.

::: definition def:cof-strong-limit (Bản số giới hạn mạnh)
Một bản số vô hạn $\kappa$ là một **bản số giới hạn mạnh** nếu $2^\lambda < \kappa$ với mỗi bản số $\lambda < \kappa$.
:::

::: lean def:cof-strong-limit
:::

Bản số $\aleph_0$ là một giới hạn mạnh, vì $2^n$ hữu hạn với mỗi $n$. Số beth $\beth_\omega$ là một giới hạn mạnh (@def:crd-beth). Mỗi $\lambda < \beth_\omega$ nằm dưới một $\beth_n$ nào đó, và khi đó $2^\lambda \le 2^{\beth_n} = \beth_{n + 1} < \beth_\omega$. Một giới hạn mạnh là một bản số giới hạn, vì $2^\lambda \ge \lambda^+$. Dưới $\mathsf{GCH}$, $2^\lambda = \lambda^+$, nên mỗi bản số giới hạn là một giới hạn mạnh.

::: proposition prop:cof-gch-powers (Lũy thừa dưới GCH)
Giả sử $\mathsf{GCH}$. Cho $\kappa$ và $\lambda$ là các bản số vô hạn.

1. Nếu $\kappa \le \lambda$ thì $\kappa^\lambda = \lambda^+$.
2. Nếu $\operatorname{cf} \kappa \le \lambda < \kappa$ thì $\kappa^\lambda = \kappa^+$.
3. Nếu $\lambda < \operatorname{cf} \kappa$ thì $\kappa^\lambda = \kappa$.
:::

::: proof
1. $2^\lambda \le \kappa^\lambda \le (2^\kappa)^\lambda = 2^{\kappa \cdot \lambda} = 2^\lambda$, và $2^\lambda = \lambda^+$.
2. Theo @thm:cof-power-cof và phần 1, $\kappa < \kappa^{\operatorname{cf} \kappa} \le \kappa^\lambda \le \kappa^\kappa = \kappa^+$.
3. Ở đây $\lambda < \kappa$. Mỗi hàm $f : \lambda \to \kappa$ có tập giá trị với lực lượng nhiều nhất là $\lambda < \operatorname{cf} \kappa$. Theo @lem:cof-bounded, tập giá trị nằm trong một $\alpha < \kappa$ nào đó. Vậy tập các hàm từ $\lambda$ vào $\kappa$ là hợp, theo $\alpha < \kappa$, của các tập hàm từ $\lambda$ vào $\alpha$. Với $\alpha < \kappa$, đặt $\mu = \max(|\alpha|, \lambda)$, một bản số vô hạn nhỏ hơn $\kappa$. Khi đó $|\alpha|^\lambda \le \mu^\mu = 2^\mu = \mu^+ \le \kappa$. Chặn của hợp cho $\kappa^\lambda \le \kappa \cdot \kappa = \kappa$, và $\kappa \le \kappa^\lambda$.
:::

::: lean prop:cof-gch-powers
:::

@fig:cof-gch-table liệt kê các lũy thừa cho năm bản số. Chỉ có bản số kỳ dị $\aleph_\omega$ có một hàng trong đó phần 2 được áp dụng.

::: figure fig:cof-gch-table {fig=f3-cof-gch-table width=0.7}
Các lũy thừa $\kappa^\lambda$ dưới $\mathsf{GCH}$, với $\kappa$ theo hàng và $\lambda$ theo cột. Trên đường chéo và phía trên nó, $\kappa^\lambda = \lambda^+$. Phía dưới đường chéo, $\kappa^\lambda = \kappa$, trừ các ô được tô bóng của hàng $\aleph_\omega$, nơi $\operatorname{cf} \aleph_\omega \le \lambda$ và $\kappa^\lambda = \aleph_{\omega + 1}$.
:::

Không có $\mathsf{GCH}$, lũy thừa của các aleph kế tiếp vẫn đưa được về các lũy thừa nhỏ hơn. Đây là công thức Hausdorff.

::: theorem thm:cof-hausdorff (Công thức Hausdorff)
Với mọi số thứ tự $\alpha$ và $\beta$,
$$\aleph_{\alpha + 1}^{\aleph_\beta} = \aleph_{\alpha + 1} \cdot \aleph_\alpha^{\aleph_\beta}.$$
:::

::: proof
Vế phải nhiều nhất bằng vế trái, vì cả hai thừa số đều nhiều nhất là $\aleph_{\alpha + 1}^{\aleph_\beta}$, và một tích các bản số vô hạn bằng bản số lớn nhất trong chúng (@prop:crd-max). Với chiều ngược lại, có hai trường hợp.

Nếu $\beta \ge \alpha + 1$ thì $2 \le \aleph_\alpha < \aleph_{\alpha + 1} \le 2^{\aleph_\beta}$. Vậy $\aleph_{\alpha + 1}^{\aleph_\beta} \le (2^{\aleph_\beta})^{\aleph_\beta} = 2^{\aleph_\beta} \le \aleph_\alpha^{\aleph_\beta}$.

Nếu $\beta \le \alpha$ thì $\aleph_\beta < \aleph_{\alpha + 1} = \operatorname{cf} \aleph_{\alpha + 1}$, theo @thm:cof-successor-regular. Như trong phần 3 của @prop:cof-gch-powers, mỗi hàm từ $\omega_\beta$ vào $\omega_{\alpha + 1}$ có tập giá trị nằm trong một $\gamma < \omega_{\alpha + 1}$ nào đó, và $|\gamma| \le \aleph_\alpha$. Chặn của hợp cho $\aleph_{\alpha + 1}^{\aleph_\beta} \le \aleph_{\alpha + 1} \cdot \aleph_\alpha^{\aleph_\beta}$.
:::

::: lean thm:cof-hausdorff
:::

Chẳng hạn, $\aleph_1^{\aleph_0} = \aleph_1 \cdot \aleph_0^{\aleph_0} = \aleph_1 \cdot 2^{\aleph_0} = 2^{\aleph_0}$. Bằng quy nạp, $\aleph_n^{\aleph_0} = \aleph_n \cdot 2^{\aleph_0}$ với mỗi $n < \omega$ (@exr:cof-hausdorff-powers).

::: check chk:cof-gch
1. Dưới $\mathsf{GCH}$, hãy tìm $\aleph_\omega^{\aleph_0}$, $\aleph_\omega^{\aleph_\omega}$, $\aleph_1^{\aleph_0}$ và $\aleph_{\omega_1}^{\aleph_0}$.
2. $\aleph_1$ có phải là một bản số giới hạn mạnh không?
3. Hãy dùng công thức Hausdorff để chỉ ra rằng $\aleph_2^{\aleph_0} = \aleph_2 \cdot 2^{\aleph_0}$.
:::
