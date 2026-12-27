---
title: 'Phương trình $\bar\partial$ trong mặt phẳng'
source: content/N15-several-complex-variables/02-hartogs-extension/04-hart-pompeiu.md
source_hash: "d64e3bfc"
translator: agent
reviewed_by: ""
---

Bây giờ ta đổi công cụ. Xét phương trình $\bar\partial$ trong mặt phẳng, là $\frac{\partial u}{\partial \bar z} = f$, trong đó $f$ là một hàm cho trước và không đồng nhất bằng 0. Với $n = 1$, không có điều kiện nào đối với $f$. Nghiệm đến từ một dạng của công thức Cauchy cho các hàm không nhất thiết chỉnh hình.

## Công thức của Cauchy và Pompeiu

::: theorem thm:hart-pompeiu (Công thức Cauchy-Pompeiu) {lean="none: thư viện chỉ có các dạng của công thức này cho hình chữ nhật và cho đĩa"}
Cho $D \subset \mathbb{C}$ là một miền bị chặn có biên gồm hữu hạn đường cong đơn đóng thuộc lớp $C^1$ từng khúc, không cắt nhau, được định hướng như trong @thm:green-general. Cho $f$ thuộc lớp $C^1$ trên một tập mở chứa $\overline D$. Khi đó **công thức Cauchy-Pompeiu** đúng: với mỗi $z \in D$,
$$ f(z) = \frac{1}{2\pi i} \int_{\partial D} \frac{f(\zeta)}{\zeta - z} \, d\zeta - \frac1\pi \int_D \frac{\partial f}{\partial \bar\zeta}(\zeta) \, \frac{1}{\zeta - z} \, d\lambda(\zeta) . $$ {#eq:hart-pompeiu}
:::

::: proof
Hàm $\frac{1}{\lvert \zeta - z \rvert}$ khả tích trên các tập bị chặn, theo @prop:cvar-power-integrable, vì mặt phẳng có số chiều $2 > 1$. Hàm $\partial f / \partial \bar\zeta$ bị chặn trên $\overline D$, nên tích phân trên $D$ tồn tại.

Cho $\varepsilon > 0$ nhỏ đến mức $\overline D(z, \varepsilon) \subset D$, và đặt $D_\varepsilon = D \setminus \overline D(z, \varepsilon)$. Trên một tập mở chứa $\overline{D_\varepsilon}$, hàm $\zeta \mapsto f(\zeta) / (\zeta - z)$ thuộc lớp $C^1$. Vì $\frac{1}{\zeta - z}$ chỉnh hình trên tập đó, đạo hàm $\bar\partial$ của thương $f(\zeta) / (\zeta - z)$ là $\frac{\partial f}{\partial \bar\zeta} \frac{1}{\zeta - z}$. Đường cong biên mới chạy theo chiều kim đồng hồ, nên @prop:cint-green cho ta
$$ \int_{\partial D} \frac{f(\zeta)}{\zeta - z} \, d\zeta - \int_{\lvert \zeta - z \rvert = \varepsilon} \frac{f(\zeta)}{\zeta - z} \, d\zeta = 2i \int_{D_\varepsilon} \frac{\partial f}{\partial \bar\zeta}(\zeta) \, \frac{1}{\zeta - z} \, d\lambda(\zeta) . $$
Cho $\varepsilon \to 0$. Tích phân trên đường tròn nhỏ là $i \int_0^{2\pi} f(z + \varepsilon e^{i\theta}) \, d\theta$. Tích phân này tiến tới $2\pi i f(z)$, vì $f$ liên tục tại $z$. Vế phải tiến tới tích phân trên $D$, theo @thm:mct-dominated. Chia cho $2\pi i$ và giải ra $f(z)$.
:::

Ta chỉ dùng công thức này cho các đĩa. Khi đó, trong chứng minh ta chỉ cần định lý Green cho một đĩa bỏ đi một đĩa nhỏ hơn.

Nếu $f$ chỉnh hình, thì tích phân thứ hai bằng 0, và chỉ còn lại công thức Cauchy. Nếu $f$ có giá compact, ta lấy một đĩa $D$ chứa giá của $f$ và điểm $z$. Khi đó tích phân thứ nhất bằng 0, và
$$ f(z) = \frac1\pi \int_{\mathbb{C}} \frac{\partial f}{\partial \bar\zeta}(\zeta) \, \frac{1}{z - \zeta} \, d\lambda(\zeta) \qquad \text{với } z \in \mathbb{C} , \ f \in C^1_c(\mathbb{C}) . $$ {#eq:hart-pompeiu-compact}
Vậy ta có thể khôi phục $f$ từ đạo hàm $\bar\partial$ của $f$. Cũng tích phân này, với một hàm cho trước thay cho $\partial f / \partial \bar\zeta$, cho ta nghiệm của phương trình.

## Phép biến đổi

Cho $f$ là một hàm đo được và bị chặn trên $\mathbb{C}$ có giá compact. Khi đó **biến đổi Cauchy của hàm trên mặt phẳng**, gọi tắt là biến đổi Cauchy hay biến đổi của $f$, là hàm
$$ u(z) = \frac1\pi \int_{\mathbb{C}} \frac{f(\zeta)}{z - \zeta} \, d\lambda(\zeta) , \qquad z \in \mathbb{C} . $$ {#eq:hart-transform}

::: example ex:hart-disc (Biến đổi của một đĩa)
Cho $f = 1$ trên đĩa đơn vị và $f = 0$ ở ngoài đĩa này. Lấy @eq:hart-pompeiu cho hàm $\bar\zeta$ và $D = \Delta$. Trên đường tròn đơn vị, $\bar\zeta = \frac1\zeta$, nên với $z \in \Delta$
$$ \bar z = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = 1} \frac{d\zeta}{\zeta (\zeta - z)} + u(z) . $$
Tích phân này không thay đổi trên các đường tròn $\lvert \zeta \rvert = \rho \ge 1$, và tiến tới 0 khi $\rho \to \infty$. Vậy tích phân bằng 0, và $u(z) = \bar z$ trên $\Delta$.

Với $\lvert z \rvert > 1$, hàm $\zeta \mapsto \frac{1}{z - \zeta}$ chỉnh hình ở gần đĩa đóng. Trung bình trên mỗi đường tròn tâm 0 là giá trị $\frac1z$ của hàm này tại 0, theo @prop:cif-mean-value. Vậy $u(z) = \frac1\pi \cdot \pi \cdot \frac1z = \frac1z$.

Trên đường tròn đơn vị, ta dùng tính liên tục của $u$ trên $\mathbb{C}$. Cho $z_k \to z$ và $\lvert z_k \rvert \le S$ với mọi $k$. Phép thế $\zeta \to z_k - \zeta$ trong @eq:hart-transform cho ta
$$ u(z_k) = \frac1\pi \int_{\mathbb{C}} \frac{f(z_k - \zeta)}{\zeta} \, d\lambda(\zeta) . $$
Hàm dưới dấu tích phân có độ lớn không vượt quá $\frac{1}{\lvert \zeta \rvert}$, và bằng 0 khi $\lvert \zeta \rvert > S + 1$. Khi $k \to \infty$, các giá trị $f(z_k - \zeta)$ tiến tới $f(z - \zeta)$, có thể trừ các điểm trên đường tròn $\lvert z - \zeta \rvert = 1$, và đường tròn này có độ đo 0. Vậy $u(z_k) \to u(z)$, theo @thm:mct-dominated. Hai công thức trùng nhau trên đường tròn đơn vị, và trên đường tròn đó chúng cho ta $u$. @fig:hart-transform cho thấy $\lvert u \rvert$.
:::

::: figure fig:hart-transform {fig=n15-hart-transform width=0.65}
Giá trị tuyệt đối của biến đổi của đĩa đơn vị, như một hàm của $\lvert z \rvert$. Giá trị này tăng như $\lvert z \rvert$ cho đến mép của đĩa, và sau đó giảm như $\frac{1}{\lvert z \rvert}$. Hàm $f$ bằng 0 với $\lvert z \rvert > 1$, nhưng $u$ thì không.
:::

Ta cũng cần phép biến đổi cho các hàm phụ thuộc vào tham số. Ở đây các tham số $t$ là số thực. Một tham số phức được tính là hai tham số thực.

::: proposition prop:hart-transform (Các tính chất của phép biến đổi) {lean="none: thư viện không có mệnh đề này"}
Cho $1 \le k \le \infty$, cho $T \subseteq \mathbb{R}^m$ là một tập mở, và cho $f(\zeta, t)$ thuộc lớp $C^k$ trên $\mathbb{C} \times T$. Giả sử có một số $R$ sao cho $f(\zeta, t) = 0$ với $\lvert \zeta \rvert > R$ và mọi $t \in T$. Đặt
$$ u(z, t) = \frac1\pi \int_{\mathbb{C}} \frac{f(\zeta, t)}{z - \zeta} \, d\lambda(\zeta) . $$

1. Hàm $u$ thuộc lớp $C^k$ trên $\mathbb{C} \times T$, và $\frac{\partial u}{\partial \bar z} = f$.
2. Với mỗi tọa độ $t_j$, hàm $\frac{\partial u}{\partial t_j}$ là biến đổi của $\frac{\partial f}{\partial t_j}$. Nếu $s = t_i + i t_j$ là một tham số phức và $\frac{\partial f}{\partial \bar s} = 0$, thì $\frac{\partial u}{\partial \bar s} = 0$.
3. Với $\lvert z \rvert > R$, ta có
$$ u(z, t) = \frac1\pi \sum_{j=0}^\infty \frac{m_j(t)}{z^{j+1}} , \qquad m_j(t) = \int_{\mathbb{C}} \zeta^j f(\zeta, t) \, d\lambda(\zeta) . $$ {#eq:hart-moments}

Với $m = 0$, không có tham số nào, và đây là phép biến đổi @eq:hart-transform.
:::

::: proof
*Phần 1 và phần 2.* Phép thế $\zeta \to z - \zeta$ cho ta
$$ u(z, t) = \frac1\pi \int_{\mathbb{C}} \frac{f(z - \zeta, t)}{\zeta} \, d\lambda(\zeta) . $$ {#eq:hart-shifted}
Cho $\lvert z \rvert < S$, và cho $t$ ở trong một hình hộp compact $Q \subset T$. Hàm dưới dấu tích phân bằng 0 khi $\lvert \zeta \rvert > R + S$. Với $\lvert \zeta \rvert \le R + S$, hàm dưới dấu tích phân và các đạo hàm cấp một của hàm này theo các tọa độ thực của $z$ và $t$ bị chặn bởi $\frac{C}{\lvert \zeta \rvert}$ với cùng một hằng số $C$. Cận này khả tích. Áp dụng @thm:mct-parameter-derivative lần lượt cho từng tọa độ thực, ta thấy $u$ có các đạo hàm riêng này, và ta được phép lấy đạo hàm dưới dấu tích phân. Các đạo hàm riêng này liên tục, theo @thm:mct-parameter-continuity. Vậy $u$ thuộc lớp $C^1$. Các đạo hàm này là các tích phân @eq:hart-shifted với một đạo hàm cấp một của $f$ thay cho $f$. Nếu $k > 1$, hãy lặp lại lập luận với các đạo hàm đó. Từ đó ta được lớp $C^k$ và khẳng định thứ nhất của phần 2. Khẳng định thứ hai suy ra bằng phép cộng.

Để có phương trình, ta thế ngược lại:
$$ \frac{\partial u}{\partial \bar z}(z, t) = \frac1\pi \int_{\mathbb{C}} \frac{\partial f}{\partial \bar\zeta}(\zeta, t) \, \frac{1}{z - \zeta} \, d\lambda(\zeta) = f(z, t) $$
theo @eq:hart-pompeiu-compact.

*Phần 3.* Với $\lvert \zeta \rvert \le R < \lvert z \rvert$, ta có $\frac{1}{z - \zeta} = \sum_{j \ge 0} \zeta^j z^{-j-1}$, đều theo $\zeta$. Lấy tích phân từng số hạng.
:::

Đạo hàm phải rơi vào $f$ chứ không rơi vào nhân: đạo hàm của $\frac{1}{z - \zeta}$ có độ lớn $\lvert z - \zeta \rvert^{-2}$, và hàm này không khả tích trong mặt phẳng.

Các số $m_j$ là các *mômen* của $f$. Số hạng đầu tiên của @eq:hart-moments nói rằng $u(z)$ gần bằng $\frac{1}{\pi z} \int f \, d\lambda$ khi $\lvert z \rvert$ lớn. Trong @ex:hart-disc, số hạng này là toàn bộ $u$ với $\lvert z \rvert > 1$.

::: corollary cor:hart-moments (Nghiệm có giá compact) {lean="none: thư viện không có hệ quả này"}
Cho $f \in C^1_c(\mathbb{C})$. Phương trình $\frac{\partial v}{\partial \bar z} = f$ có một nghiệm $v \in C^1_c(\mathbb{C})$ khi và chỉ khi mọi mômen $\int \zeta^j f \, d\lambda$ với $j \ge 0$ đều bằng 0. Khi đó $v$ là biến đổi $u$ của $f$, và $v = 0$ trên thành phần không bị chặn của $\mathbb{C} \setminus \operatorname{supp} f$.
:::

::: proof
Cho $v$ là một nghiệm có giá compact. Theo @eq:hart-pompeiu-compact, $v$ là biến đổi của $f$. Theo @eq:hart-moments, $\sum_j m_j z^{-j-1} = 0$ khi $\lvert z \rvert$ lớn. Chuỗi Laurent là duy nhất (@prop:laur-uniqueness), nên mọi $m_j$ đều bằng 0.

Ngược lại, giả sử mọi $m_j$ đều bằng 0. Khi đó $u(z) = 0$ khi $\lvert z \rvert$ lớn, nên $u$ là một nghiệm có giá compact. Hàm $u$ chỉnh hình ở ngoài $\operatorname{supp} f$. Theo @thm:cif-identity, $u$ bằng 0 trên thành phần không bị chặn của phần bù.
:::

Vậy với một hàm trơn $f \ge 0$ có giá compact và không đồng nhất bằng 0, phương trình không có nghiệm nào có giá compact: mômen $m_0$ của $f$ dương. Có vô hạn điều kiện, mỗi $j$ cho ta một điều kiện.

::: check chk:hart-pompeiu
1. Viết ra @eq:hart-pompeiu cho $f(\zeta) = \lvert \zeta \rvert^2$, $D = \Delta$ và $z = 0$, rồi kiểm tra đẳng thức này.
2. Cho $u$ là biến đổi của $f \in C^1_c(\mathbb{C})$. Những hàm $v \in C^1(\mathbb{C})$ nào là nghiệm của $\frac{\partial v}{\partial \bar z} = f$?
3. Cho $\varphi \in C^\infty_c(\mathbb{C})$ và $f = \frac{\partial \varphi}{\partial \bar\zeta}$. Vì sao mọi mômen của $f$ đều bằng 0?
:::
