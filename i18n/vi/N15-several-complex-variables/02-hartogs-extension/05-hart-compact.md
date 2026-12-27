---
title: "Giá compact với hai hay nhiều biến"
source: content/N15-several-complex-variables/02-hartogs-extension/05-hart-compact.md
source_hash: "8a526964"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng, vô hạn số phải bằng 0 thì $\bar\partial u = f$ mới có một nghiệm với giá compact. Với hai biến, có hai phương trình cho một hàm, và bạn có thể nghĩ rằng còn cần nhiều điều kiện hơn nữa. Thực tế thì ngược lại.

## Hai biến

Cho $f = f_1 \, d\bar z + f_2 \, d\bar w$ là một dạng kiểu $(0, 1)$ trên $\mathbb{C}^2$ có giá compact và $\bar\partial f = 0$. Viết theo tọa độ, điều kiện này là $\frac{\partial f_2}{\partial \bar z} = \frac{\partial f_1}{\partial \bar w}$. Với $z$ cố định, ta chỉ dùng phương trình thứ hai $\frac{\partial u}{\partial \bar w} = f_2$ và lấy biến đổi
$$ u(z, w) = \frac1\pi \int_{\mathbb{C}} \frac{f_2(z, \zeta)}{w - \zeta} \, d\lambda(\zeta) . $$ {#eq:hart-two}
Xét một đường thẳng $z = \text{hằng số}$ ở xa. Đường thẳng này không cắt giá của $f$, nên $f_2(z, \cdot) = 0$ và $u(z, \cdot) = 0$ trên cả đường thẳng này. Mặt khác, $u$ chỉnh hình ở ngoài giá của $f$. Vậy $u$ bằng 0 trên một tập mở, và do đó bằng 0 trên mọi phần nối được với tập mở này ở ngoài giá. @fig:hart-support cho thấy điều này.

::: figure fig:hart-support {fig=n15-hart-support width=0.65}
Giá của $f$ trong $\mathbb{C}^2$, được vẽ với một phương thực cho $z$ và một phương thực cho $w$. Các đường thẳng đứng ở bên phải không cắt giá, nên $u = 0$ trên các đường này. Ở ngoài giá, $u$ chỉnh hình, và giá trị 0 lan ra toàn bộ vùng sáng. Trong lỗ nhỏ, $u$ có thể khác 0.
:::

Lập luận này cũng nói lên một điều về các mômen. Với mỗi $z$ cố định, hàm $u(z, \cdot)$ có giá compact. Vậy mọi mômen $\int \zeta^j f_2(z, \zeta) \, d\lambda(\zeta)$ đều bằng 0, với mỗi $z$ và mỗi $j$. Bạn cũng có thể thấy điều này một cách trực tiếp. Do $\frac{\partial f_2}{\partial \bar z} = \frac{\partial f_1}{\partial \bar w}$, mômen là một hàm nguyên của $z$, và bằng 0 khi $\lvert z \rvert$ lớn. Điều kiện $\bar\partial f = 0$ bao hàm mọi điều kiện về mômen.

## Định lý

::: theorem thm:hart-compact (Phương trình với giá compact) {lean="none: thư viện không có định lý này"}
Cho $n \ge 2$ và $1 \le k \le \infty$. Cho $f = \sum_j f_j \, d\bar z_j$ là một dạng kiểu $(0, 1)$ trên $\mathbb{C}^n$ với $f_j \in C^k_c(\mathbb{C}^n)$ và $\bar\partial f = 0$. Khi đó có đúng một hàm $u \in C^1_c(\mathbb{C}^n)$ thỏa mãn $\bar\partial u = f$. Hàm này thuộc lớp $C^k$, và bằng 0 trên thành phần không bị chặn của $\mathbb{C}^n \setminus \operatorname{supp} f$.
:::

Ở đây $\operatorname{supp} f$ là hợp của các giá của các $f_j$.

::: proof
Viết các điểm dưới dạng $(z', w)$ với $w = z_n$, và đặt
$$ u(z', w) = \frac1\pi \int_{\mathbb{C}} \frac{f_n(z', \zeta)}{w - \zeta} \, d\lambda(\zeta) . $$ {#eq:hart-compact}

*Các phương trình.* Theo @prop:hart-transform với các tham số $z' \in \mathbb{C}^{n-1}$, hàm $u$ thuộc lớp $C^k$ và $\bar\partial_n u = f_n$. Cho $j < n$. Đạo hàm $\bar\partial_j$ rơi vào $f_n$, và $\bar\partial_j f_n = \bar\partial_n f_j$ theo @eq:hsev-compatible. Vậy
$$ \bar\partial_j u(z', w) = \frac1\pi \int_{\mathbb{C}} \frac{\partial f_j}{\partial \bar\zeta}(z', \zeta) \, \frac{1}{w - \zeta} \, d\lambda(\zeta) = f_j(z', w) $$
theo @eq:hart-pompeiu-compact cho hàm $f_j(z', \cdot)$, là một hàm thuộc lớp $C^1$ có giá compact.

*Giá.* Chọn $R$ sao cho $\operatorname{supp} f \subseteq \overline{B}(0, R)$. Tập $\{ \lvert z \rvert > R \}$ liên thông và là tập con của phần bù của $\operatorname{supp} f$. Vậy tập này là tập con của một thành phần $U$. Mỗi thành phần khác là một tập con của $\overline{B}(0, R)$, nên $U$ là thành phần không bị chặn duy nhất. Vì $\bar\partial u = 0$ ở ngoài $\operatorname{supp} f$, hàm $u$ chỉnh hình trên miền $U$. Các điểm có $\lvert z' \rvert > R$ tạo thành một tập mở, khác rỗng vì $n \ge 2$, và đều thuộc $U$. Tại các điểm này, $f_n(z', \cdot) = 0$, nên $u = 0$. Theo @thm:hsev-identity, $u = 0$ trên $U$. Phần bù của $U$ là một tập đóng và là tập con của $\overline{B}(0, R)$, nên $u$ có giá compact.

*Chỉ có một nghiệm.* Hiệu của hai nghiệm thuộc lớp $C^1$ có giá compact chỉnh hình trên $\mathbb{C}^n$ và bằng 0 khi $\lvert z \rvert$ lớn. Theo @thm:hsev-identity, hiệu này bằng 0.
:::

Điều kiện $n \ge 2$ chỉ được dùng ở một chỗ, là chỗ $z'$ rời khỏi hình cầu. Với $n = 1$, không có $z'$, và biến đổi của một hàm có $m_0 \ne 0$ không bằng 0 ở gần vô cực.

Nếu đã biết $u$, thì $f_j = \bar\partial_j u$, và mỗi phép biến đổi trả lại cho ta $u$. Vậy vai trò đặc biệt của biến cuối cùng chỉ có trong chứng minh: biến đổi của $f_1$ theo $z_1$ cũng chính là hàm $u$ đó.

::: example ex:hart-shell-form (Một dạng có lỗ trong giá)
Cho $\chi \in C^\infty_c(\mathbb{C}^2)$ bằng 1 khi $\lvert (z, w) \rvert \le 1$ và bằng 0 khi $\lvert (z, w) \rvert \ge 2$, và đặt $f = \bar\partial \chi$. Giá của $f$ là tập con của vỏ cầu $1 \le \lvert (z, w) \rvert \le 2$. Nghiệm có giá compact là $\chi$, và nghiệm này bằng 1 trong lỗ. Định lý chỉ nói rằng $u = 0$ trên thành phần không bị chặn.
:::

::: check chk:hart-compact
1. Cho $\varphi \in C^\infty_c(\mathbb{C})$ và $f = \varphi(w) \, d\bar w$ trên $\mathbb{C}^2$. Có phải $\bar\partial f = 0$ không? Vì sao @thm:hart-compact không cho ta một nghiệm có giá compact?
2. Trong chứng minh, bước nào dùng $\bar\partial f = 0$, và khi không có điều kiện này thì điều gì vẫn đúng đối với $u$?
3. Giá của $u$ có thể lớn hơn giá của $f$ không?
:::
