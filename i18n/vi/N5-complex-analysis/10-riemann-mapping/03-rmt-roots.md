---
title: Căn bậc hai và giới hạn của các ánh xạ đơn ánh
source: content/N5-complex-analysis/10-riemann-mapping/03-rmt-roots.md
source_hash: "c396e8e3"
translator: agent
reviewed_by: ""
---

Chứng minh định lý ánh xạ dùng hai công cụ ngoài định lý Montel. Công cụ thứ nhất là căn bậc hai của một hàm không có không điểm, nó biến một ánh xạ đơn ánh thành một ánh xạ có ảnh tránh một đĩa. Công cụ thứ hai kiểm soát giới hạn của các ánh xạ đơn ánh vào đĩa.

## Căn bậc hai

::: proposition prop:rmt-square-root (Căn bậc hai của các ánh xạ đơn ánh)
Cho $U$ là một miền đơn liên, và cho $f$ chỉnh hình trên $U$ và không có không điểm. Khi đó có một hàm chỉnh hình $h$ trên $U$ với $h^2 = f$. Nếu $f$ đơn ánh thì $h$ đơn ánh, và các tập $h(U)$ và $-h(U)$ không giao nhau.
:::

::: proof
Căn $h$ tồn tại theo @cor:cint-log-simply-connected với $m = 2$. Cho $f$ đơn ánh. Nếu $h(z_1) = h(z_2)$ hoặc $h(z_1) = -h(z_2)$ thì $f(z_1) = h(z_1)^2 = h(z_2)^2 = f(z_2)$, nên $z_1 = z_2$. Trong trường hợp thứ hai điều này cho $h(z_1) = -h(z_1)$, nên $h(z_1) = 0$ và $f(z_1) = 0$, điều này bị loại trừ. Vậy $h$ đơn ánh, và không có giá trị nào của $h$ bằng đối của một giá trị khác.
:::

::: lean prop:rmt-square-root
:::

Khẳng định thứ hai là khẳng định hữu ích. Tập $h(U)$ mở theo định lý ánh xạ mở (@thm:argp-open-mapping), nên nó chứa một đĩa $D(h(a), \rho)$ với mỗi $a \in U$. Khi đó $-h(U)$ chứa $D(-h(a), \rho)$, và $h(U)$ tránh đĩa này. @fig:rmt-square-root cho thấy bức tranh với một miền có hình chữ C.

::: figure fig:rmt-square-root {fig=n5-rmt-square-root width=1}
(a) Miền $U = \{ \frac12 < |z| < 2 , \ |\arg z| < \frac{5\pi}{6} \}$, miền này không chứa $0$, và điểm $b = 1$. (b) Ảnh $V$ của $U$ qua căn bậc hai chính, và $-V$. Chúng không giao nhau, nên $V$ tránh đĩa tâm $-1$ bán kính $\rho = 1 - \frac{1}{\sqrt 2}$, vẽ bằng nét đứt.
:::

## Giới hạn của các ánh xạ đơn ánh

Với một miền $U$ và một điểm $a \in U$, đặt
$$ \mathcal{S}_a = \{ g \in H(U) : g \text{ đơn ánh}, \ g(U) \subseteq \mathbb{D}, \ g(a) = 0 \} . $$ {#eq:rmt-family}
Đây là họ mà trong đó chứng minh định lý ánh xạ tìm ánh xạ của nó. Các phần tử của họ bị chặn bởi $1$, nên họ chuẩn tắc theo định lý Montel. Định lý tiếp theo tìm các giới hạn của họ.

::: theorem thm:rmt-injective-limit (Các giới hạn trong họ) {lean="none: rests on cor:argp-univalent-limits"}
Cho $U$ là một miền, $a \in U$, và cho $g_n \in \mathcal{S}_a$ hội tụ đều địa phương tới $g$. Khi đó hoặc $g \in \mathcal{S}_a$ hoặc $g$ là hằng số $0$. Vậy bao đóng của $\mathcal{S}_a$ trong $H(U)$ là $\mathcal{S}_a \cup \{ 0 \}$.
:::

::: proof
Giới hạn $g$ chỉnh hình, với $g(a) = \lim g_n(a) = 0$ và $|g| \le 1$ trên $U$. Theo @cor:argp-univalent-limits, hệ quả của định lý Hurwitz, $g$ đơn ánh hoặc là hằng. Nếu nó là hằng thì nó là hằng số $g(a) = 0$. Nếu nó đơn ánh thì nó không là hằng, nên theo nguyên lý môđun cực đại (@thm:cif-maximum-modulus) $|g|$ không có giá trị lớn nhất trong $U$. Một điểm với $|g(z)| = 1$ sẽ cho một giá trị như vậy, nên $|g| < 1$ trên $U$ và $g \in \mathcal{S}_a$.
:::

Hằng số $0$ là một khả năng thực sự: $g_n(z) = z/n$ thuộc $\mathcal{S}_0$ với $U = \mathbb{D}$, và $g_n \to 0$. Để giữ giới hạn tránh xa $0$, chứng minh sẽ dùng đạo hàm tại $a$. Nếu $|g_n'(a)| \ge c > 0$ với mọi $n$ thì $|g'(a)| \ge c$ theo định lý Weierstrass, nên $g$ không là hằng và $g \in \mathcal{S}_a$.

::: check chk:rmt-roots
Cho $U = \mathbb{C} \setminus (-\infty, 0]$ và $f(z) = z$. Hãy chỉ ra một căn bậc hai $h$ của $f$ trên $U$, mô tả $h(U)$ và $-h(U)$, và cho đĩa lớn nhất tâm $-1$ mà $h(U)$ tránh.
:::
