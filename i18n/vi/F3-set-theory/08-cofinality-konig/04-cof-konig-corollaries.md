---
title: Các hệ quả của định lý König
source: content/F3-set-theory/08-cofinality-konig/04-cof-konig-corollaries.md
source_hash: "e9b7e790"
translator: agent
reviewed_by: ""
---

Một bản số kỳ dị là hợp của ít mảnh hơn lực lượng của nó, mỗi mảnh nhỏ hơn toàn thể. Định lý König biến điều này thành một bất đẳng thức cho các lũy thừa. @fig:cof-konig-pieces cho thấy các mảnh của $\aleph_\omega$.

::: figure fig:cof-konig-pieces {fig=f3-cof-konig-pieces width=0.75}
Bản số $\aleph_\omega$ như hợp của các mảnh $A_n = \omega_n$ với $n < \omega$. Có $\omega$ mảnh, và mỗi mảnh có lực lượng $\aleph_n < \aleph_\omega$. Độ rộng chỉ cho thấy thứ tự của các mảnh, chứ không cho thấy lực lượng của chúng.
:::

::: theorem thm:cof-power-cof (Một bản số nhỏ hơn lũy thừa của nó với số mũ là độ đồng cuối)
Với mỗi bản số vô hạn $\kappa$, $\kappa < \kappa^{\operatorname{cf} \kappa}$.
:::

::: proof
Đặt $\theta = \operatorname{cf} \kappa$, và cho $f : \theta \to \kappa$ đồng cuối. Số thứ tự $\kappa$ là một số thứ tự giới hạn, nên mỗi $\beta < \kappa$ nằm dưới một $f(\xi)$ nào đó, và $\kappa = \bigcup_{\xi < \theta} f(\xi)$. Gửi mỗi $\beta < \kappa$ tới cặp $(\xi, \beta)$, trong đó $\xi$ là chỉ số nhỏ nhất với $\beta < f(\xi)$. Đây là một đơn ánh từ $\kappa$ vào hợp rời của các tập $f(\xi)$. Vậy
$$\kappa \le \sum_{\xi < \theta} |f(\xi)| < \prod_{\xi < \theta} \kappa = \kappa^\theta.$$
Bất đẳng thức ngặt là định lý König, vì $|f(\xi)| < \kappa$ với mỗi $\xi$.
:::

::: lean thm:cof-power-cof
:::

Với $\kappa$ chính quy, định lý nói rằng $\kappa < \kappa^\kappa = 2^\kappa$, đó là định lý Cantor. Với $\kappa$ kỳ dị thì đây là điều mới: chẳng hạn $\aleph_\omega < \aleph_\omega^{\aleph_0}$.

::: corollary cor:cof-cof-power (Độ đồng cuối của một lũy thừa)
Cho $\kappa$ là một bản số vô hạn và cho $\lambda \ge 2$. Khi đó $\operatorname{cf} \lambda^\kappa > \kappa$. Đặc biệt $\operatorname{cf} 2^\kappa > \kappa$.
:::

::: proof
Đặt $\mu = \lambda^\kappa$. Khi đó $\mu \ge 2^\kappa > \kappa$, nên $\mu$ vô hạn. Giả sử $\operatorname{cf} \mu \le \kappa$. Khi đó @thm:cof-power-cof, @prop:crd-power-laws và @thm:crd-hessenberg cho
$$\mu < \mu^{\operatorname{cf} \mu} \le \mu^\kappa = (\lambda^\kappa)^\kappa = \lambda^{\kappa \cdot \kappa} = \lambda^\kappa = \mu.$$
Điều này sai, nên $\operatorname{cf} \mu > \kappa$.
:::

::: lean cor:cof-cof-power
:::

::: corollary cor:cof-continuum-not-aleph-omega (Continuum không phải là aleph omega)
$2^{\aleph_0} \ne \aleph_\omega$.
:::

::: proof
Theo @cor:cof-cof-power, $\operatorname{cf} 2^{\aleph_0} > \aleph_0$. Theo @prop:cof-aleph-omega, $\operatorname{cf} \aleph_\omega = \aleph_0$.
:::

::: lean cor:cof-continuum-not-aleph-omega
:::

Cùng chứng minh đó cho thấy $2^{\aleph_0}$ không phải là $\aleph_\alpha$ với bất kỳ số thứ tự giới hạn $\alpha$ nào có độ đồng cuối $\omega$, chẳng hạn $\omega \cdot 2$ hay $\omega^2$ (@exr:cof-continuum-values). Định lý Cantor loại trừ $\aleph_0$. Mục 8.5 nói rằng ZFC không loại trừ aleph nào khác.

::: check chk:cof-corollaries
1. Hãy chỉ ra rằng $2^{\aleph_1} \ne \aleph_{\omega_1}$.
2. Định lý König có loại trừ $2^{\aleph_0} = \aleph_{\omega_1}$ không?
3. Kết quả nào cho $\aleph_\omega < \aleph_\omega^{\aleph_0}$?
:::
