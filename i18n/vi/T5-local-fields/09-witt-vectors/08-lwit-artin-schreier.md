---
title: "Các mở rộng cyclic bậc p^n"
source: content/T5-local-fields/09-witt-vectors/08-lwit-artin-schreier.md
source_hash: "40ec4838"
translator: agent
reviewed_by: ""
---

Trong mục này, $K$ là một trường bất kỳ có đặc số $p$, và $K_s$ là trường gồm các phần tử tách được trong một bao đóng đại số của $K$. Một mở rộng cyclic bậc $p$ của $K$ được sinh bởi một nghiệm của $x^p - x - a$ (@prop:kumm-artin-schreier). Còn bậc $p^2$ thì sao? Lý thuyết Kummer không cho câu trả lời, vì $1$ là nghiệm duy nhất của $x^{p^n} - 1$ trong đặc số $p$. Witt đã thay các phần tử $x$ và $a$ bằng các vectơ Witt và giữ nguyên phương trình.

Với một vành $A$ có $pA = 0$, ánh xạ $F$ nâng các thành phần lên lũy thừa bậc $p$, nên nó cũng xác định trên $W_n(A)$. Đặt
$$ \wp: W_n(A) \to W_n(A) , \qquad \wp(y) = F(y) - y . $$ {#eq:lwit-wp}
Đây là một đồng cấu giữa các nhóm cộng. Khi $n = 1$, đó là ánh xạ $y \mapsto y^p - y$. Một tự đẳng cấu $\sigma$ của trường $K_s$ tác động trên $W_n(K_s)$ theo từng thành phần, tức là như tự đẳng cấu vành $W_n(\sigma)$, và nó giao hoán với $F$, $V$ và $\wp$. Ta viết $W_n(\mathbb{F}_p) = \mathbb{Z}/p^n$ như trong @cor:lwit-unramified, và đây là một vành con của $W_n(K)$.

## Dạng cộng tính của Định lý 90 của Hilbert

::: lemma lem:lwit-hilbert90 (Định lý 90 của Hilbert cho các vectơ Witt) {lean="none: Mathlib có định lý Hilbert 90 cho nhóm nhân, nhưng không có cho vectơ Witt"}
Cho $L/K$ là một mở rộng Galois giữa các trường có đặc số $p$, với nhóm Galois cyclic cấp $m$ và phần tử sinh $\sigma$. Với $y \in W_n(L)$, đặt $\operatorname{Tr}(y) = \sum_{j = 0}^{m - 1} \sigma^j(y)$.

1. Ánh xạ $\operatorname{Tr}$ là một toàn ánh từ $W_n(L)$ lên $W_n(K)$.
2. Nếu $\operatorname{Tr}(y) = 0$ thì có $z \in W_n(L)$ sao cho $y = \sigma(z) - z$.
:::

::: proof
*Phần 1.* Vectơ $\operatorname{Tr}(y)$ được $\sigma$ giữ cố định, nên các thành phần của nó nằm trong $K$. Ta dùng quy nạp theo $n$. Khi $n = 1$, ánh xạ này là $K$-tuyến tính, và nó khác không theo @thm:ftgt-dedekind, nên nó là toàn ánh lên $K$. Cho $n \geq 2$ và $u \in W_n(K)$. Chọn $b \in L$ với $\operatorname{Tr}(b) = u_0$. Thành phần thứ nhất của $u - \operatorname{Tr}([b])$ là $0$, nên vectơ này là $V(u')$ với $u' \in W_{n - 1}(K)$. Theo giả thiết quy nạp, $u' = \operatorname{Tr}(y')$, và $u = \operatorname{Tr}([b] + V(y'))$.

*Phần 2.* Theo phần 1, có $c \in W_n(L)$ với $\operatorname{Tr}(c) = 1$. Đặt $s_j = y + \sigma(y) + \dots + \sigma^{j - 1}(y)$ với $1 \leq j \leq m$. Khi đó $s_1 = y$, $s_m = 0$ và $\sigma(s_j) = s_{j + 1} - y$ với $j < m$. Đặt $z' = \sum_{j = 1}^{m - 1} s_j\,\sigma^j(c)$. Ta được
$$ \sigma(z') = \sum_{j = 2}^{m} (s_j - y)\,\sigma^j(c) = \sum_{j = 1}^{m} (s_j - y)\,\sigma^j(c) = z' - y\operatorname{Tr}(c) = z' - y . $$
Vậy $z = -z'$ có tính chất cần tìm.
:::

## Định lý

::: theorem thm:lwit-artin-schreier (Các mở rộng cyclic bậc $p^n$) {lean="none: Mathlib không có lý thuyết Artin-Schreier-Witt"}
Cho $K$ là một trường có đặc số $p$, $n \geq 1$ và $a \in W_n(K)$.

1. Phương trình $\wp(y) = a$ có một nghiệm $y \in W_n(K_s)$. Tất cả các nghiệm là các vectơ $y + u$ với $u \in \mathbb{Z}/p^n$. Trường $K(y) = K(y_0, \dots, y_{n - 1})$ là mở rộng Galois của $K$ và không phụ thuộc vào cách chọn $y$. Ánh xạ $\sigma \mapsto \sigma(y) - y$ là một đồng cấu đơn ánh $\operatorname{Gal}(K(y)/K) \to \mathbb{Z}/p^n$. Do đó $K(y)/K$ là mở rộng cyclic có bậc là một ước của $p^n$.
2. Bậc này là $p^n$ khi và chỉ khi $a_0 \notin \wp(K)$.
3. Mỗi mở rộng cyclic của $K$ trong $K_s$ có bậc là một ước của $p^n$ đều là $K(y)$ với một $a$ nào đó.
4. Giả sử $a, a' \in W_n(K)$ lần lượt cho các mở rộng $K(y)$, $K(y')$, cả hai đều có bậc $p^n$. Khi đó $K(y) = K(y')$ khi và chỉ khi $a' = ua + \wp(b)$ với một phần tử khả nghịch $u$ của $\mathbb{Z}/p^n$ và $b \in W_n(K)$.
:::

::: proof
*Phần 1.* Phương trình là $F(y) = y + a$. Theo @ex:lwit-s-one, thành phần với chỉ số $i$ là
$$ y_i^p = y_i + a_i + Q_i(y_0, \dots, y_{i - 1}, a_0, \dots, a_{i - 1}) . $$
Ta giải lần lượt theo $y_0, y_1, \ldots$ Mỗi đa thức $x^p - x - c$ có đạo hàm $-1$, nên các nghiệm của nó nằm trong $K_s$. Nếu $\wp(y) = \wp(y')$ thì $u = y' - y$ thỏa mãn $F(u) = u$, nên $u_i^p = u_i$ và $u \in W_n(\mathbb{F}_p)$. Như vậy ta được mọi nghiệm. Các nghiệm này có các thành phần trong $K(y)$, nên $K(y)$ không phụ thuộc vào cách chọn. Với một tự đẳng cấu $\sigma$ của $K_s$ trên $K$, vectơ $\sigma(y)$ cũng là một nghiệm, và $\sigma(K(y)) = K(y)$. Do đó $K(y)/K$ là mở rộng Galois. Đặt $\sigma(y) = y + u_\sigma$. Vì $\sigma$ giữ cố định $\mathbb{Z}/p^n$, ta có $\sigma\tau(y) = y + u_\sigma + u_\tau$. Nếu $u_\sigma = 0$ thì $\sigma$ giữ cố định mọi $y_i$, nên ánh xạ $\sigma \mapsto u_\sigma$ là đơn ánh.

*Phần 2.* Ảnh của nhóm Galois là một nhóm con của $\mathbb{Z}/p^n$. Nhóm con này khác toàn bộ nhóm khi và chỉ khi nó nằm trong $p\mathbb{Z}/p^n$, tức là tập các $u$ có $u_0 = 0$. Thành phần thứ nhất của $\sigma(y) - y$ là $\sigma(y_0) - y_0$. Do đó bậc nhỏ hơn $p^n$ khi và chỉ khi $y_0 \in K$. Vì $y_0^p - y_0 = a_0$ và các nghiệm của $x^p - x - a_0$ là các phần tử $y_0 + c$ với $c \in \mathbb{F}_p$, điều này có nghĩa là $a_0 \in \wp(K)$.

*Phần 3.* Cho $L/K$ là mở rộng cyclic bậc $p^r$ với $r \leq n$ và phần tử sinh $\sigma$. Đặt $c = p^{n - r} \in \mathbb{Z}/p^n$. Khi đó $\operatorname{Tr}(c) = p^rc = 0$. Theo @lem:lwit-hilbert90, có $y \in W_n(L)$ với $\sigma(y) = y + c$. Đặt $a = \wp(y)$. Khi đó $\sigma(a) = a + \wp(c) = a$, nên $a \in W_n(K)$. Với $0 < j < p^r$, ta có $\sigma^j(y) - y = jc \neq 0$. Do đó chỉ phần tử đơn vị của $\operatorname{Gal}(L/K)$ giữ cố định $K(y)$, và $K(y) = L$ theo @thm:ftgt-fundamental.

*Phần 4.* Với $u \in \mathbb{Z}/p^n$, ta có $F(u) = u$ và $\wp(uy) = u\wp(y)$. Nếu $a' = ua + \wp(b)$ thì $uy + b$ là một nghiệm ứng với $a'$, nên $K(y') \subseteq K(y)$. Cả hai bậc đều là $p^n$, nên hai trường trùng nhau. Ngược lại, giả sử $L = K(y) = K(y')$. Các ánh xạ $\sigma \mapsto \sigma(y) - y$ và $\sigma \mapsto \sigma(y') - y'$ là các đẳng cấu $\operatorname{Gal}(L/K) \to \mathbb{Z}/p^n$. Do đó ánh xạ thứ hai bằng $u$ lần ánh xạ thứ nhất với một phần tử khả nghịch $u$. Vì vậy $b = y' - uy$ được nhóm Galois giữ cố định, nên $b \in W_n(K)$, và $a' = \wp(uy + b) = ua + \wp(b)$.
:::

::: example ex:lwit-degree-four (Một mở rộng cyclic bậc 4)
Lấy $K = \mathbb{F}_2((t))$ và $a = (t^{-1}, 0) \in W_2(K)$. Với $S_1 = X_1 + Y_1 - X_0Y_0$, phương trình $F(y) = y + a$ là
$$ y_0^2 + y_0 = t^{-1} , \qquad y_1^2 + y_1 = t^{-1}y_0 . $$ {#eq:lwit-degree-four}
Phần tử $t^{-1}$ có nằm trong $\wp(K)$ không? Nếu $c \in K$ có một cực thì $v(c^2 - c) = 2v(c)$ là số chẵn. Nếu không thì $v(c^2 - c) \geq 0$. Do đó $t^{-1} \notin \wp(K)$, và $L = K(y_0, y_1)$ là mở rộng cyclic bậc $4$.

Phần tử sinh $\sigma$ với $\sigma(y) = y + 1$ được cho bởi $y + (1, 0) = (y_0 + 1, \, y_1 + y_0)$. Do đó
$$ \sigma(y_0) = y_0 + 1 , \quad \sigma(y_1) = y_1 + y_0 , \qquad \sigma^2(y_0) = y_0 , \quad \sigma^2(y_1) = y_1 + 1 . $$
Ta thác triển định giá của $K$ lên $L$. Khi đó $v(y_0) = -\frac12$, và từ $2v(y_1) = -1 - \frac12$, ta được $v(y_1) = -\frac34$. Vậy $L/K$ phân nhánh hoàn toàn, và $ty_1$ là một phần tử đơn trị hóa với định giá $\frac14$. @fig:lwit-tower cho thấy tháp mở rộng này.
:::

::: figure fig:lwit-tower {fig=t5-lwit-tower width=0.9}
Mở rộng cyclic bậc $4$ của $K = \mathbb{F}_2((t))$ trong @ex:lwit-degree-four. Bên trái: hai bước với các phương trình của chúng. Bên phải: tác động của $\sigma$ trên các phần tử sinh và các định giá của chúng. Bước phía dưới là mở rộng Artin-Schreier ứng với $t^{-1}$. Trong bước phía trên, vế phải $t^{-1}y_0$ đến từ đa thức $S_1$.
:::

Nói chung, một mở rộng bậc hai tùy ý của $K(y_0)$ thậm chí không phải là mở rộng Galois của $K$. Đa thức $S_1$ chọn ra những phương trình của bước phía trên làm cho toàn bộ mở rộng là cyclic.

::: check chk:lwit-artin-schreier
1. Lấy $K = \mathbb{F}_p$. Với những $a \in W_n(\mathbb{F}_p)$ nào thì $K(y)$ có bậc $p^n$, và đó là trường nào?
2. Lấy $K = \mathbb{F}_2((t))$ và $a = (0, t^{-1})$. Hãy tìm $K(y)$ và bậc của nó.
3. Những trường nào nằm giữa $K$ và $L$ trong @ex:lwit-degree-four?
:::
