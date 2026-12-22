---
title: "Đặc trưng vô cùng bé"
source: content/A9-lie-algebras/12-weyl-character-formula/04-wchf-infinitesimal.md
source_hash: "e7ec6003"
translator: agent
reviewed_by: ""
---

Phần tử Casimir giao hoán với $\mathfrak{g}$ và tác động lên $V(m)$ như một số. Bây giờ ta xét mọi phần tử của $U(\mathfrak{g})$ giao hoán với $\mathfrak{g}$.

## Tâm tác động bằng các vô hướng

Cho $Z(\mathfrak{g})$ là tâm của vành $U(\mathfrak{g})$, tập các $z$ sao cho $zu = uz$ với mọi $u \in U(\mathfrak{g})$. Trong Chương 1 cùng chữ này chỉ tâm của một đại số Lie. Tâm của đại số Lie $\mathfrak{g}$ ở đây là $0$, nên ta không cần đến nó.

Vì $\mathfrak{g}$ sinh ra $U(\mathfrak{g})$, một phần tử giao hoán với mọi $x \in \mathfrak{g}$ thuộc $Z(\mathfrak{g})$. Chứng minh của @prop:ssla-casimir-commutes đúng trong $U(\mathfrak{g})$ với các tích $x_iy_i$ của $U(\mathfrak{g})$. Vậy phần tử Casimir của một dạng đối xứng bất biến không suy biến là một phần tử của $Z(\mathfrak{g})$.

::: proposition prop:wchf-center-scalar (Tâm trên một môđun trọng cao nhất) {lean="none: needs the center of the enveloping algebra acting on highest weight modules; Mathlib does not have it"}
Cho $\lambda \in H^*$. Có đúng một đồng cấu đại số $\chi_\lambda : Z(\mathfrak{g}) \to \mathbb{C}$ sao cho mỗi $z \in Z(\mathfrak{g})$ tác động lên mọi môđun trọng cao nhất có trọng cao nhất $\lambda$ như số $\chi_\lambda(z)$.
:::

::: proof
Cho $z \in Z(\mathfrak{g})$, và cho $v_\lambda$ là phần tử sinh của $M(\lambda)$. Với $h \in H$ ta có $hzv_\lambda = zhv_\lambda = \lambda(h)zv_\lambda$. Vậy $zv_\lambda \in M(\lambda)_\lambda = \mathbb{C}v_\lambda$ (@thm:hwm-structure), và $zv_\lambda = \chi_\lambda(z)v_\lambda$ với một số $\chi_\lambda(z)$. Với $u \in U(\mathfrak{g})$, $zuv_\lambda = uzv_\lambda = \chi_\lambda(z)uv_\lambda$. Vậy $z$ tác động lên $M(\lambda)$ như $\chi_\lambda(z)$. Một môđun trọng cao nhất có trọng cao nhất $\lambda$ đẳng cấu với một thương của $M(\lambda)$ (@prop:hwm-verma-universal), nên $z$ tác động lên nó như cùng một số. Tích $zz'$ tác động như $\chi_\lambda(z)\chi_\lambda(z')$, và các tổng và các bội cũng như vậy. Vậy $\chi_\lambda$ là một đồng cấu. Nó là duy nhất, vì $M(\lambda) \neq 0$.
:::

::: definition def:wchf-infinitesimal (Đặc trưng vô cùng bé) {lean="none: needs highest weight modules and the center of the enveloping algebra, which Mathlib does not have"}
Đồng cấu $\chi_\lambda : Z(\mathfrak{g}) \to \mathbb{C}$ của @prop:wchf-center-scalar là **đặc trưng vô cùng bé** của $M(\lambda)$, của $L(\lambda)$, và của mọi môđun trọng cao nhất khác có trọng cao nhất $\lambda$.
:::

Đối tượng này khác với đặc trưng hình thức. Nó là một hàm trên tâm, và nó không cho biết các bội.

Các đặc trưng vô cùng bé hạn chế các ánh xạ giữa các môđun. Nếu có một đồng cấu khác không $M(\mu) \to M(\lambda)$, thì $\chi_\mu = \chi_\lambda$. Thật vậy, $z$ tác động lên ảnh bằng cả hai số.

## Trường hợp $\mathfrak{sl}_2$

::: example ex:wchf-sl2-infinitesimal (Hai trọng có cùng một đặc trưng vô cùng bé)
Cho $\mathfrak{g} = \mathfrak{sl}_2$, và viết $\lambda$ cho số $\lambda(h)$. Theo @prop:pbw-center-sl2, $Z(\mathfrak{g}) = \mathbb{C}[c]$ với $c = ef + fe + \tfrac12h^2$. Trên vectơ $v_\lambda$ ta được $fev_\lambda = 0$ và $efv_\lambda = \lambda v_\lambda$. Vậy
$$ \chi_\lambda(c) = \lambda + \tfrac12\lambda^2 = \tfrac12\lambda(\lambda + 2) = \tfrac12\bigl((\lambda + 1)^2 - 1\bigr) . $$ {#eq:wchf-sl2-scalar}
Vì $\mathbb{C}[c]$ sinh bởi $c$, $\chi_\lambda = \chi_\mu$ khi và chỉ khi $(\lambda + 1)^2 = (\mu + 1)^2$. Vậy các trọng $\lambda$ và $-\lambda - 2$ có cùng đặc trưng vô cùng bé, và không trọng nào khác có nó.

Ở đây $\rho = 1$. Hai trọng được đổi chỗ bởi $\lambda \mapsto s(\lambda + \rho) - \rho$, trong đó $s$ là phép phản xạ. Với một số nguyên $m \geq 0$ môđun $M(-m - 2)$ là môđun con của $M(m)$ mà ta chia ra để được $V(m)$.
:::

Phần tử $c$ là phần tử Casimir của dạng $\operatorname{tr}(xy)$ của $\mathbb{C}^2$. Dạng Killing của $\mathfrak{sl}_2$ là $4\operatorname{tr}(xy)$, nên phần tử Casimir của nó là $\tfrac14c$, với giá trị $\tfrac18\lambda(\lambda + 2)$ (@ex:ssla-casimir-sl2). Trong mục tiếp theo ta dùng dạng Killing.

## Định lý Harish-Chandra

::: theorem thm:wchf-harish-chandra (Định lý Harish-Chandra, không chứng minh) {lean="none: Mathlib has no theorem of Harish Chandra, and the book gives no proof"}
Cho $\mathfrak{g}$ là một đại số Lie nửa đơn hữu hạn chiều trên $\mathbb{C}$, và cho $\lambda, \mu \in H^*$. Khi đó $\chi_\lambda = \chi_\mu$ khi và chỉ khi
$$ \mu + \rho = w(\lambda + \rho) \quad \text{với một } w \in W . $$
:::

Đây là **định lý Harish-Chandra** [@harishchandra1951]. Một chứng minh có trong [@etingof2024, Theorem 14.1]. Nó cho nhiều hơn thế: với mỗi $z \in Z(\mathfrak{g})$ có một hàm đa thức $f_z$ trên $H^*$ mà $W$ cố định, thỏa mãn $\chi_\lambda(z) = f_z(\lambda + \rho)$ với mọi $\lambda$. Ánh xạ $z \mapsto f_z$ là một đẳng cấu từ $Z(\mathfrak{g})$ lên vành các hàm đa thức mà $W$ cố định. Với $\mathfrak{sl}_2$ các hàm $\lambda \mapsto \chi_\lambda(z)$ là các đa thức theo $(\lambda + 1)^2$.

Ta không dùng định lý này trong chứng minh nào. Với công thức đặc trưng một phần tử của $Z(\mathfrak{g})$ là đủ, đó là phần tử Casimir. Nó cho một điều kiện yếu hơn định lý, như ví dụ tiếp theo cho thấy. @exr:wchf-linked chứng minh một chiều của định lý.

::: example ex:wchf-casimir-weaker (Phần tử Casimir không tách được mọi trọng)
Cho $\mathfrak{g} = \mathfrak{sl}_3$. Các môđun $\mathbb{C}^3 = L(1, 0)$ và $(\mathbb{C}^3)^* = L(0, 1)$ đối ngẫu với nhau, và phần tử Casimir có cùng giá trị trên cả hai. Thật vậy, trên $V^*$ nó tác động như chuyển vị của tác động của nó trên $V$ (xem thêm @eq:wchf-casimir-sl3). Nhưng $(1, 0) + \rho = (2, 1)$ và $(0, 1) + \rho = (1, 2)$ là hai điểm khác nhau của buồng cơ bản. Vậy chúng không thuộc cùng một $W$-quỹ đạo (@prop:wgrp-fundamental-domain). Theo định lý Harish-Chandra một phần tử nào đó của $Z(\mathfrak{sl}_3)$ tác động lên hai môđun bằng các số khác nhau.
:::

::: check chk:wchf-infinitesimal
1. Với $\lambda \in \mathbb{C}$ nào thì $\lambda$ không có chung đặc trưng vô cùng bé với trọng nào khác của $\mathfrak{sl}_2$?
2. Cho $\mathfrak{g} = \mathfrak{sl}_3$ và $\lambda = 0$. Có bao nhiêu trọng $\mu$ có $\chi_\mu = \chi_0$? So sánh với @ex:hwm-six.
:::
