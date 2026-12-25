---
title: "Ánh xạ đan xen"
source: content/A8-representations-of-finite-groups/01-representations-modules/03-rgal-intertwiners.md
source_hash: "9f60d392"
translator: agent
reviewed_by: ""
---

Để so sánh hai biểu diễn, ta cần các ánh xạ tuyến tính tôn trọng tác động của nhóm.

::: definition def:rgal-intertwining (Ánh xạ đan xen)
Cho $(V, \rho)$ và $(W, \sigma)$ là các biểu diễn của $G$ trên $k$. Một **ánh xạ đan xen** là một ánh xạ tuyến tính $f: V \to W$ với $f\rho(g) = \sigma(g)f$ cho mọi $g \in G$. Chúng tạo thành một không gian con $\operatorname{Hom}_G(V, W)$ của $\operatorname{Hom}(V, W)$. Nếu một ánh xạ đan xen là song ánh, thì $V$ và $W$ là **các biểu diễn tương đương**, và ta viết $V \cong W$.
:::

::: lean def:rgal-intertwining
:::

Trong các cơ sở, hai biểu diễn ma trận $\rho$ và $\sigma$ bậc $n$ là tương đương khi có cùng một ma trận khả nghịch $P$ với $\sigma(g) = P\rho(g)P^{-1}$ cho mọi $g$. Vậy hai dạng ma trận của tam giác trong @sec:rgal-opening là tương đương. Hai biểu diễn bậc $1$ chỉ tương đương khi chúng bằng nhau, vì các ma trận $1 \times 1$ giao hoán với nhau. Chẳng hạn, các biểu diễn $g \mapsto \omega$ và $g \mapsto \omega^2$ của $C_3$, với $\omega = e^{2\pi i/3}$, không tương đương.

::: definition def:rgal-subrepresentation (Biểu diễn con)
Một **biểu diễn con** của $(V, \rho)$ là một không gian con $U$ với $\rho(g)U \subseteq U$ cho mọi $g \in G$.
:::

::: lean def:rgal-subrepresentation
:::

Các ánh xạ $\rho(g)$ thu hẹp về $U$ và cho một biểu diễn của $G$ trên $U$. Trong $k^n$ với tác động hoán vị của $S_n$, đường thẳng sinh bởi $(1, \dots, 1)$ và không gian con $V_0$ của @sec:rgal-examples là các biểu diễn con.

::: proposition prop:rgal-kernel-image (Hạt nhân và ảnh)
Cho $f: V \to W$ là một ánh xạ đan xen. Khi đó $\ker f$ là một biểu diễn con của $V$ và $\operatorname{im} f$ là một biểu diễn con của $W$. Nếu $f$ là song ánh, thì $f^{-1}$ là một ánh xạ đan xen.
:::

::: proof
Nếu $f(v) = 0$, thì $f(\rho(g)v) = \sigma(g)f(v) = 0$, nên $\rho(g)v \in \ker f$. Nếu $w = f(v)$, thì $\sigma(g)w = f(\rho(g)v)$ nằm trong $\operatorname{im} f$. Nếu $f$ là song ánh, thì $f^{-1}\sigma(g) = f^{-1}\sigma(g)ff^{-1} = f^{-1}f\rho(g)f^{-1} = \rho(g)f^{-1}$.
:::

::: lean prop:rgal-kernel-image
:::

## Biểu diễn bất khả quy

::: definition def:rgal-irreducible (Biểu diễn bất khả quy)
Một biểu diễn $V$ là một **biểu diễn bất khả quy** nếu $V \ne 0$ và các biểu diễn con duy nhất của nó là $0$ và $V$.
:::

::: lean def:rgal-irreducible
:::

Mọi biểu diễn bậc $1$ đều bất khả quy. Biểu diễn hoán vị $k^n$ với $n \ge 2$ thì không, vì nó chứa đường thẳng của $(1, \dots, 1)$. Mặt phẳng của tam giác là trường hợp đầu tiên cần một lập luận.

::: proposition prop:rgal-s3-irreducible (Tam giác là bất khả quy) {lean="none: phát biểu là một phép tính với biểu diễn của S3 trên mặt phẳng của tam giác, được để lại cho một lượt sau"}
Biểu diễn của $S_3$ trên mặt phẳng của tam giác là bất khả quy, trên $\mathbb{R}$ và trên $\mathbb{C}$.
:::

::: proof
Một biểu diễn con khác $0$ và khác mặt phẳng là một đường thẳng $L$ với $\rho(g)L \subseteq L$ cho mọi $g$, nên nó được sinh bởi một vectơ riêng của mọi $\rho(g)$. Ma trận $s_1 = \operatorname{diag}(-1, 1)$ có hai trị riêng $-1$ và $1$, nên các đường thẳng riêng duy nhất của nó là các đường thẳng của $e_1$ và $e_2$, trên $\mathbb{R}$ và trên $\mathbb{C}$. Nhưng $re_1 = (-\tfrac{1}{2}, \tfrac{\sqrt{3}}{2})$ không là bội của $e_1$, và $re_2 = (-\tfrac{\sqrt{3}}{2}, -\tfrac{1}{2})$ không là bội của $e_2$. Vậy không có đường thẳng nào được cả $S_3$ giữ nguyên.
:::

::: pitfall
Tính bất khả quy phụ thuộc vào trường. Phép quay $r$ một góc $90^\circ$ cho một biểu diễn của $C_4 = \langle r \rangle$ trên $\mathbb{R}^2$. Nó bất khả quy trên $\mathbb{R}$, vì một phép quay một góc $90^\circ$ không có vectơ riêng thực. Trên $\mathbb{C}$, cùng ma trận ấy có các vectơ riêng $(1, -i)$ và $(1, i)$, với các trị riêng $i$ và $-i$, và $\mathbb{C}^2$ là tổng của hai đường thẳng.
:::

## Biểu diễn trung thành

Hạt nhân của $\rho: G \to \mathrm{GL}(V)$ là một nhóm con chuẩn tắc của $G$, gồm các phần tử tác động như ánh xạ đồng nhất. Một **biểu diễn trung thành** là một biểu diễn với $\ker \rho = \{1\}$, để $G$ là một nhóm ma trận. Mặt phẳng của tam giác là trung thành, biểu diễn chính quy là trung thành, và biểu diễn dấu của $S_n$ không trung thành với $n \ge 3$. Biểu diễn $g^j \mapsto \zeta^{mj}$ của $C_6$ có hạt nhân $\{g^j : 6 \mid mj\}$. Nó trung thành khi và chỉ khi $\zeta^{m}$ có cấp $6$, tức là với $m = 1$ và $m = 5$ (@fig:rgal-cyclic).

::: check chk:rgal-intertwiners
1. Chứng minh rằng $f(x) = x_1 + \dots + x_n$ là một ánh xạ đan xen từ biểu diễn hoán vị $k^n$ của $S_n$ vào biểu diễn tầm thường, và tìm hạt nhân của nó.
2. Tìm hạt nhân của biểu diễn $g^j \mapsto \zeta^{2j}$ của $C_6$.
3. Biểu diễn của $D_4$ trên mặt phẳng của hình vuông có bất khả quy trên $\mathbb{R}$ không?
:::
