---
title: "Các trường CM"
source: content/T2-algebraic-number-theory/07-unit-theorem/06-unth-cm.md
source_hash: "146fd79d"
translator: agent
reviewed_by: ""
---

Các trường $\mathbb{Q}(\sqrt2)$ và $\mathbb{Q}(\sqrt2, i)$ có bậc $2$ và $4$, nhưng cả hai đều có nhóm các phần tử khả nghịch hạng $1$. Trường lớn hơn có nhiều căn của đơn vị hơn. Nó có các phần tử khả nghịch mới có cấp vô hạn không? Trong mục này, ta so sánh các phần tử khả nghịch của hai trường như vậy.

::: definition def:unth-cm (Trường CM)
Ta gọi **trường CM** là một trường số $K$ không có phép nhúng thực nào và là một mở rộng bậc $2$ của một trường [[totally-real-field|hoàn toàn thực]] $K^+$.
:::

::: lean def:unth-cm
:::

Mọi trường bậc hai ảo là một trường CM với $K^+ = \mathbb{Q}$. Hai chữ cái này viết tắt *complex multiplication*, tức là phép nhân phức, một lý thuyết bắt đầu với các đường cong eliptic, nơi các trường bậc hai ảo xuất hiện. Nếu $K^+$ có bậc $m$ thì $K$ có bậc $2m$ và ký số $(0, m)$. Vậy nhóm các phần tử khả nghịch của cả hai trường có hạng $m - 1$.

Viết $K = K^+(\sqrt\delta)$ với $\delta \in K^+$. Vì $K$ không có phép nhúng thực nào nên $\delta$ âm tại mọi phép nhúng của $K^+$. Cho $c$ là tự đẳng cấu của $K$ trên $K^+$ với $c(\sqrt\delta) = -\sqrt\delta$. Với mọi phép nhúng $\sigma$ của $K$, số $\sigma(\sqrt\delta)$ thuần ảo, và $\sigma(K^+) \subset \mathbb{R}$. Vậy
$$ \sigma(c(\alpha)) = \overline{\sigma(\alpha)} \qquad \text{với mọi } \alpha \in K \text{ và mọi } \sigma . $$ {#eq:unth-conjugation}
Vậy trong một trường CM, phép liên hợp phức là một tự đẳng cấu, như nhau tại mọi phép nhúng. Ta viết $\bar\alpha$ thay cho $c(\alpha)$. Trường $K^+$ là tập mọi $\alpha$ với $\bar\alpha = \alpha$, nên nó được xác định bởi $K$. Ta gọi $K^+$ là *trường con thực* của $K$.

::: proposition prop:unth-cm (Các phần tử khả nghịch của một trường CM)
Cho $K$ là một trường CM, và cho $E = \mathcal{O}_K^{\times}$ và $E^+ = \mathcal{O}_{K^+}^{\times}$.

1. Với mọi $u \in E$, thương $u/\bar u$ là một căn của đơn vị.
2. Chỉ số $[E : \mu_KE^+]$ là $1$ hoặc $2$. Nó là $2$ khi và chỉ khi $u/\bar u$ không phải là bình phương trong $\mu_K$ với một $u \in E$ nào đó.
:::

::: lean prop:unth-cm
:::

Chứng minh là @exr:unth-cm. Phần 1 là định lý Kronecker, vì $u/\bar u$ có giá trị tuyệt đối $1$ tại mọi phép nhúng. Phần 2 xét đồng cấu $u \mapsto u/\bar u$ từ $E$ tới $\mu_K$. Vậy, sai khác một nhân tử $2$, mọi phần tử khả nghịch đến từ trường con thực và từ các căn của đơn vị. Nói chung, không có điều gì như vậy đúng. Trường $\mathbb{Q}(\sqrt2, \sqrt3)$ có nhóm các phần tử khả nghịch hạng $3$, còn với $\mathbb{Q}(\sqrt2)$ hạng này là $1$.

Mệnh đề cũng so sánh các số điều chỉnh. Một phần tử khả nghịch của $K^+$ có tọa độ $\log\lvert\sigma_i(u)\rvert$ trong $\operatorname{Log}_{K^+}$, và $2\log\lvert\sigma_i(u)\rvert$ trong $\operatorname{Log}_K$. Vậy một hệ phần tử khả nghịch cơ bản của $K^+$ có định thức $2^{m-1}R_{K^+}$ trong $K$, và @eq:unth-index cho
$$ R_K = \frac{2^{m-1}}{[E : \mu_KE^+]}\,R_{K^+} . $$ {#eq:unth-cm-regulator}

::: example ex:unth-zeta-5 (Các phần tử khả nghịch của $\mathbb{Q}(\zeta_5)$)
Cho $\zeta = \zeta_5$ và $K = \mathbb{Q}(\zeta)$. Khi đó $\mathcal{O}_K = \mathbb{Z}[\zeta]$ (@ex:nrmd-cyclotomic) và $\mu_K = \{\pm\zeta^k\}$. Thật vậy, cấp của $\mu_K$ là một bội của $10$ mà tại đó hàm Euler có giá trị chia hết $4$ (@prop:nfld-roots-of-unity), và chỉ $10$ có tính chất này. Số $\zeta + \zeta^{-1} = (\sqrt5 - 1)/2$ là thực, nên $K^+ = \mathbb{Q}(\sqrt5)$.

Cho $u$ là một phần tử khả nghịch. Ta khẳng định rằng $u/\bar u$ là $\zeta^k$ chứ không phải $-\zeta^k$. Cho $\lambda = 1 - \zeta$. Chuẩn của nó là giá trị của $x^4 + x^3 + x^2 + x + 1$ tại $1$, tức là $5$. Viết $u = g(\zeta)$ với $g \in \mathbb{Z}[x]$. Modulo $\lambda$ ta có $\zeta \equiv 1$, nên $u \equiv g(1) \equiv \bar u$. Nếu $u = -\zeta^k\bar u$ thì $u \equiv -u$ và $2u \equiv 0$ modulo $\lambda$. Nhưng $u$ khả nghịch và $\mathcal{O}_K/(\lambda)$ có $5$ phần tử, nên $2u \not\equiv 0$.

Do đó $u = \zeta^k\bar u$. Chọn $j$ với $2j \equiv k \pmod 5$. Khi đó $\zeta^{-j}u$ bằng liên hợp của nó, nên nó là một phần tử khả nghịch thực. Các phần tử khả nghịch của $\mathbb{Q}(\sqrt5)$ là $\pm\varphi^l$ với tỉ số vàng $\varphi = (1 + \sqrt5)/2$. Thật vậy, một phần tử khả nghịch $(a + b\sqrt5)/2 > 1$ có $a, b \geq 1$, nên $\varphi$ là phần tử nhỏ nhất. Ta đã tìm được mọi phần tử khả nghịch của $K$, và @fig:unth-cm cho thấy một số trong chúng:
$$ u = \pm\zeta^j\varphi^l , \qquad 0 \leq j \leq 4, \quad l \in \mathbb{Z} . $$
Chỉ số là $1$, và $R_K = 2\log\varphi = 0.962\ldots$.
:::

::: figure fig:unth-cm {fig=t2-unth-cm width=0.6}
Các phần tử khả nghịch của $\mathbb{Q}(\zeta_5)$ trong mặt phẳng phức. Mỗi phần tử khả nghịch là một phần tử khả nghịch thực $\varphi^l$, vẽ trên trục dương, và một phép quay góc bội của $36^\circ$. Các đường tròn ứng với $l = -1, 0, 1, 2$, và cung là phép quay từ $\varphi$ tới $1 + \zeta_5$.
:::

Hình này dùng một phép nhúng. Phép nhúng kia đưa $\varphi$ tới $-1/\varphi$, nên nó đổi chỗ các đường tròn lớn và nhỏ. Lập luận chỉ dùng $\mathcal{O}_K = \mathbb{Z}[\zeta]$ và việc $\lambda$ có chuẩn lẻ. Vậy nó đúng cho $\mathbb{Q}(\zeta_p)$ với mọi số nguyên tố lẻ $p$: mỗi phần tử khả nghịch là một căn của đơn vị nhân một phần tử khả nghịch thực. Chương 9 dùng điều này cho phương trình Fermat.

::: example ex:unth-zeta-12 (Một trường CM có chỉ số 2)
Cho $\zeta = \zeta_{12}$ và $K = \mathbb{Q}(\zeta) = \mathbb{Q}(\sqrt3, i)$, với $K^+ = \mathbb{Q}(\sqrt3)$. Đa thức cực tiểu của $\zeta$ là $x^4 - x^2 + 1$, có giá trị $1$ tại $x = 1$. Vậy $u = 1 - \zeta$ có chuẩn $1$, và nó là một phần tử khả nghịch. Ta tính
$$ \frac u{\bar u} = \frac{1 - \zeta}{1 - \zeta^{-1}} = -\zeta = \zeta^7 . $$
Nhóm $\mu_K$ được sinh bởi $\zeta$ và có cấp $12$, bởi cùng lý do như trong @ex:unth-zeta-5, và $\zeta^7$ không phải là bình phương trong nó. Vậy chỉ số là $2$. Ta thấy lý do trong $u^2 = -\zeta\,u\bar u = -\zeta(2 - \sqrt3)$. Phần tử khả nghịch $2 - \sqrt3$ không phải là bình phương trong $K^+$, nhưng nó trở thành bình phương trong $K$ sau khi nhân với một căn của đơn vị.
:::

::: check chk:unth-cm
1. Những trường nào trong các trường $\mathbb{Q}(\sqrt{-5})$, $\mathbb{Q}(\sqrt[4]2)$, $\mathbb{Q}(\zeta_7)$ và $\mathbb{Q}(\sqrt2, \sqrt{-3})$ là trường CM? Tìm $K^+$ cho các trường đó.
2. Viết phần tử khả nghịch $1 + \zeta_5$ dưới dạng $\pm\zeta_5^j\varphi^l$.
3. Tính $R_K$ với $K = \mathbb{Q}(\zeta_{12})$.
:::
