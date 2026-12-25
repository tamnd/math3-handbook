---
title: Trường hoàn chỉnh
source: content/A5-galois-theory/04-separability-normality/03-sepn-perfect.md
source_hash: "24860c66"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{F}_p(t)$, một đa thức bất khả quy có thể có nghiệm bội. Các trường mà điều này không bao giờ xảy ra là những trường mà lý thuyết Galois vận hành không cần điều kiện tách được.

::: definition def:sepn-perfect (Trường hoàn chỉnh)
Một trường $K$ là một **trường hoàn chỉnh** khi mọi đa thức bất khả quy trong $K[x]$ đều tách được.
:::

::: lean def:sepn-perfect
:::

Theo @thm:sepn-char-zero, mọi trường đặc số 0 đều hoàn chỉnh. Trong đặc số $p$, @ex:sepn-xp-t đã dựng một đa thức không tách được từ một phần tử $t$ không có căn bậc $p$. Đó là cách duy nhất để tính hoàn chỉnh không đúng.

::: theorem thm:sepn-perfect-fields (Những trường nào là hoàn chỉnh)
1. Mọi trường đặc số 0 đều hoàn chỉnh.
2. Một trường $K$ đặc số $p > 0$ là hoàn chỉnh đúng khi ánh xạ Frobenius $\operatorname{Fr}(a) = a^p$ của $K$ là toàn ánh, tức là khi mọi phần tử của $K$ là một lũy thừa bậc $p$.
3. Mọi trường hữu hạn đều hoàn chỉnh.
:::

::: proof
1. Đây là phần 2 của @thm:sepn-char-zero.

2. Giả sử $\operatorname{Fr}$ là toàn ánh, và cho $f \in K[x]$ bất khả quy và không tách được. Theo @prop:sepn-inseparable-form, $f = \sum_k b_kx^{kp}$. Chọn $c_k \in K$ với $c_k^p = b_k$. Ánh xạ lũy thừa bậc $p$ của $K[x]$ là một đồng cấu vành (@prop:idom-frobenius-hom), nên
$$ f = \sum_k c_k^p(x^k)^p = \Bigl(\sum_k c_kx^k\Bigr)^p . $$
Khi đó $f$ là một lũy thừa bậc $p$ với $p \geq 2$, nên nó không bất khả quy, mâu thuẫn. Vậy $K$ hoàn chỉnh.

Tiếp theo, giả sử có một $a \in K$ không phải là lũy thừa bậc $p$. Lập luận của @ex:sepn-xp-t, với $a$ thay cho $t$, cho thấy $x^p - a$ bất khả quy. Một nhân tử monic bậc $k$ với $1 \leq k \leq p - 1$ sẽ đặt một nghiệm $\beta$ của $x^p - a$ vào $K$, và khi đó $a = \beta^p$. Vì $x^p - a$ có đạo hàm bằng 0, nó không tách được, và $K$ không hoàn chỉnh.

3. Một trường hữu hạn có đặc số nguyên tố $p$. Theo phần 3 của @prop:idom-frobenius-hom, ánh xạ Frobenius của nó là toàn ánh, và phần 2 áp dụng được.
:::

::: lean thm:sepn-perfect-fields
:::

Vậy $\mathbb{F}_p$, $\mathbb{F}_4$, $\mathbb{F}_9$ và mọi trường hữu hạn khác đều hoàn chỉnh, còn $\mathbb{F}_p(t)$ thì không, vì $t$ không có căn bậc $p$. A4 đã gặp cùng sự kiện này từ phía bên kia trong @pit:idom-frobenius-not-onto: ánh xạ Frobenius của $\mathbb{F}_p(t)$ bỏ sót $t$.

::: example ex:sepn-f3-cubic (Một đa thức bậc ba trên một trường hữu hạn)
Trên $\mathbb{F}_3$, đa thức $f = x^3 - x + 1$ có đạo hàm $3x^2 - 1 = -1$. Vậy $f$ tách được, dù nó có bất khả quy hay không. Thực ra nó không có nghiệm trong $\mathbb{F}_3$, vì $f(0) = f(1) = f(2) = 1$, nên nó bất khả quy. Theo @thm:sepn-perfect-fields, ta đã có thể biết các nghiệm của nó phân biệt mà không cần tính $f'$.
:::

## Tính tách được trong một tháp

Cho $K \subseteq E \subseteq L$ với $L/K$ đại số. Việc chuyển từ $K$ lên $E$ chỉ có thể giúp một phần tử trở nên tách được.

::: proposition prop:sepn-tower (Tính tách được trong một tháp)
Cho $K \subseteq E \subseteq L$ là các trường với $L/K$ đại số.

1. Nếu $\alpha \in L$ tách được trên $K$, thì $\alpha$ tách được trên $E$.
2. Nếu $L/K$ tách được, thì $L/E$ và $E/K$ tách được.
:::

::: proof
1. Đa thức tối tiểu $m_{\alpha, K}$ nằm trong $E[x]$ và có nghiệm $\alpha$, nên $m_{\alpha, E}$ chia hết nó. Các nghiệm của $m_{\alpha, E}$ trong một trường phân rã của $m_{\alpha, K}$ nằm trong số các nghiệm của $m_{\alpha, K}$. Một ước của một đa thức có các nghiệm phân biệt thì có các nghiệm phân biệt.

2. Mọi phần tử của $L$ tách được trên $K$, nên tách được trên $E$ theo phần 1. Mọi phần tử của $E$ nằm trong $L$, nên nó tách được trên $K$.
:::

::: lean prop:sepn-tower
:::

Chiều ngược lại cũng đúng: nếu $L/E$ và $E/K$ tách được, thì $L/K$ cũng vậy. Phần 1 không cho điều này, vì đa thức tối tiểu trên $K$ của một phần tử của $L$ lớn hơn đa thức tối tiểu trên $E$. @cor:sepn-separable-tower chứng minh nó trong @sec:sepn-embeddings bằng một phép đếm các phép nhúng.

::: pitfall pit:sepn-perfect-not-all (Hoàn chỉnh là một tính chất của trường cơ sở)
Việc $\mathbb{F}_p(t)$ không hoàn chỉnh không làm cho mọi mở rộng của nó đều không tách được. Mở rộng $\mathbb{F}_p(t)(\sqrt{t})$ với $p$ lẻ là tách được, vì $x^2 - t$ có đạo hàm $2x$ và nguyên tố cùng nhau với nó. Tính tách được là một tính chất của từng phần tử, và chỉ các trường hoàn chỉnh mới bảo đảm nó cho mọi mở rộng đại số.
:::

::: check chk:sepn-perfect
1. $\mathbb{F}_2(t^2)$ có hoàn chỉnh không? Tìm một đa thức bất khả quy không tách được trên nó.
2. Chứng minh rằng $x^{p^n} - x$ trên $\mathbb{F}_p$ và $x^4 + x + 1$ trên $\mathbb{F}_2$ tách được.
3. Cho $\alpha = \sqrt[3]{2}$ và $E = \mathbb{Q}(\sqrt[3]{2})$. So sánh $m_{\alpha, \mathbb{Q}}$ và $m_{\alpha, E}$.
:::
