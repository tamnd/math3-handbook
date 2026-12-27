---
title: "Bài tập"
source: content/N15-several-complex-variables/07-weierstrass-preparation/exercises.md
source_hash: "2a6f440a"
translator: agent
reviewed_by: ""
---

::: exercise exr:wprp-orders {level=1}
Trong $\mathcal{O}_2$, với mỗi mầm sau, tìm cấp theo $w$, hoặc chỉ ra rằng mầm không chính quy theo $w$. Cho biết cả cấp của mầm.

1. Mầm $\sin w - z$
2. Mầm $w^2 + zw + z^5$
3. Mầm $z e^w$
4. Mầm $\cos w - 1 + z^2$
5. Mầm $w - \sin w + zw$
:::

::: exercise exr:wprp-units {level=1}
Những mầm nào trong các mầm $1 + z$, $e^z - 1$, $\cos(zw)$, $z + w + 2$ là các phần tử khả nghịch của $\mathcal{O}_2$? Chỉ ra rằng $f \in \mathcal{O}_n$ khả nghịch khi và chỉ khi $1/f(0, z_n)$ chỉnh hình ở gần $0$.
:::

::: exercise exr:wprp-sine {level=1}
Tìm đa thức Weierstrass theo $w$ của $\sin w - z$, và đa thức Weierstrass theo $z$ của mầm này. Viết đa thức thứ nhất đến cấp $z^5$.
:::

::: exercise exr:wprp-fourth {level=1}
Chia $w^4$ cho $w^2 - z$ trong $\mathcal{O}_2$. Sau đó chia $w^4$ cho $w^2 + zw - z$.
:::

::: exercise exr:wprp-cubic-discriminant {level=1}
Tính biệt thức của $w^3 + aw + b$ từ định thức $\det(s_{i + j - 2})$ của các tổng lũy thừa. Với những $a, b \in \mathcal{O}_1$ nào thỏa mãn $a(0) = b(0) = 0$ thì các không điểm trên mỗi $z \ne 0$ nhỏ khác nhau?
:::

::: exercise exr:wprp-principal {level=2}
Chỉ ra rằng mỗi iđêan của $\mathcal{O}_1$ là $0$ hoặc $(z^m)$. Cho $I$ sinh bởi $f_1, \dots, f_s$. Tìm $m$ bằng cách nào? Lũy thừa nào của $z$ sinh ra giao của $(z^a)$ và $(z^b)$?
:::

::: exercise exr:wprp-irreducible {level=2}
Những mầm nào sau đây bất khả quy trong $\mathcal{O}_2$? Hãy phân tích các mầm còn lại thành nhân tử.

1. Mầm $w^2 - z^2 - z^4$
2. Mầm $w^3 - z^4$
3. Mầm $w^2 - 2zw + z^2 - z^3$
:::

::: exercise exr:wprp-entire {level=2}
Gọi $\mathcal{O}(\mathbb{C})$ là vành các hàm nguyên.

1. Chỉ ra rằng vành này không phải là vành Noether. Dùng các hàm bằng $0$ tại hầu hết các số nguyên.
2. Chỉ ra rằng $\sin \pi z$ không phải là một tích của hữu hạn phần tử bất khả quy, nên vành này không phải là miền phân tích duy nhất.
:::

::: exercise exr:wprp-no-isolated {level=2}
Cho $n \ge 2$ và cho $f \in \mathcal{O}_n$ với $f(0) = 0$. Chỉ ra rằng mỗi lân cận của $0$ chứa vô hạn không điểm của $f$, và $\mathcal{O}_n/(f)$ có số chiều vô hạn trên $\mathbb{C}$. Nêu hai mầm trong $\mathcal{O}_2$ mà không điểm chung duy nhất ở gần $0$ là $0$.
:::

::: exercise exr:wprp-hensel-root {level=2}
Cho $F \in \mathcal{O}_{n - 1}[w]$ là monic, và cho $\lambda$ là một không điểm đơn của $F(0, w)$.

1. Chỉ ra rằng có đúng một $a \in \mathcal{O}_{n - 1}$ với $F(z', a(z')) = 0$ và $a(0) = \lambda$.
2. Chỉ ra rằng mỗi phần tử khả nghịch của $\mathcal{O}_{n - 1}$ có đúng $m$ căn bậc $m$ trong $\mathcal{O}_{n - 1}$.
3. Tính phần tử $a \in \mathcal{O}_1$ với $a^3 - a + z = 0$ và $a(0) = 1$ đến cấp $z^2$.
:::

::: exercise exr:wprp-implicit {level=2}
Cho $f_1, \dots, f_m$ chỉnh hình ở gần $0$ trong $\mathbb{C}^{d + m}$ với các tọa độ $(x, y)$, thỏa mãn $f_j(0) = 0$ và $\det(\partial f_i/\partial y_j)(0) \ne 0$. Dùng @thm:wprp-preparation, và không dùng @thm:hsev-inverse, để chỉ ra rằng ở gần $0$, tập nghiệm của $f_1 = \dots = f_m = 0$ là đồ thị $y = h(x)$ của một ánh xạ chỉnh hình $h$.
:::

::: exercise exr:wprp-monomials {level=2}
Cho $I = (z^aw^b, z^cw^e) \subseteq \mathcal{O}_2$ với các số mũ $\ge 0$. Khi nào $\mathcal{O}_2/I$ có số chiều hữu hạn trên $\mathbb{C}$, và số chiều này bằng bao nhiêu? Cần ít nhất bao nhiêu đơn thức để sinh ra một iđêan có đối chiều hữu hạn trong $\mathcal{O}_n$?
:::

::: exercise exr:wprp-quartic {level=2}
Cho $W = w^4 - 2z^3w^2 - 4z^5w + z^6 - z^7$. Tìm một đa thức $h(t)$ sao cho các không điểm của $W$ là $h(\zeta z^{1/4})$ với $\zeta^4 = 1$. Chỉ ra rằng $W$ bất khả quy trong $\mathcal{O}_2$.
:::

::: exercise exr:wprp-circle {level=2 compute=true}
Viết một chương trình tính các hệ số của đa thức Weierstrass của $f$ tại một điểm $z$, từ các giá trị của $f$ và $\partial_wf$ trên một đường tròn $|w| = \rho$. Thử chương trình với $f = e^w - 1 - w + z$ tại $z = 0.1$ và $\rho = 1$. Lấy 8, 16 và 32 điểm trên đường tròn. Vì sao sai số giảm nhanh như vậy?
:::

::: exercise exr:wprp-completion {level=3}
Đặt $\hat{\mathcal{O}}_n = \mathbb{C}[[z_1, \dots, z_n]]$.

1. Chỉ ra rằng $\hat{\mathcal{O}}_n$ là đầy đủ hóa của $\mathcal{O}_n$ tại $\mathfrak{m}_n$, và nó phẳng trung thành trên $\mathcal{O}_n$.
2. Cho $A$ là một ma trận trên $\mathcal{O}_n$ và $b$ là một cột trên $\mathcal{O}_n$. Chỉ ra rằng $Ax = b$ có một nghiệm trên $\mathcal{O}_n$ nếu phương trình này có một nghiệm trên $\hat{\mathcal{O}}_n$.
3. Trong @prop:wprp-formal, nghiệm hình thức chính là nghiệm hội tụ. Nêu một hệ như trong phần 2 có một nghiệm hình thức không hội tụ.
:::

::: exercise exr:wprp-closed-field {level=3}
Chỉ ra rằng các chuỗi Puiseux hội tụ theo $z$ tạo thành một trường, và trường này đóng đại số.
:::

::: exercise exr:wprp-determinacy {level=4 source=nicolaescu2013}
Cho $f \in \mathcal{O}_n$ với $f(0) = 0$, và đặt $J = (\partial_1f, \dots, \partial_nf)$. Giả sử $\mu = \dim_{\mathbb{C}} \mathcal{O}_n/J$ hữu hạn. Chỉ ra rằng có một phép đổi tọa độ chỉnh hình $\varphi$ ở gần $0$ với $\varphi(0) = 0$ sao cho $f \circ \varphi$ là một đa thức, cụ thể là đa thức Taylor bậc $2\mu$ của $f$ nếu $\mu \ge 1$. Dùng các bước sau.

1. Giải quyết trường hợp $\mu = 0$. Với $\mu \ge 1$, chỉ ra rằng $\mathfrak{m}_n^\mu \subseteq J$ và $\mathfrak{m}_n^{2\mu + 1} \subseteq \mathfrak{m}_nJ^2$.
2. Gọi $g$ là đa thức Taylor bậc $2\mu$ của $f$. Viết $g - f = \sum_{i, j} \partial_if \, \partial_jf \, H_{ij}$ với $H_{ij} \in \mathfrak{m}_n$.
3. Tìm $\varphi(z) = z + y(z)$ với $y_j = \sum_i \partial_if \, Y_{ij}$ và $f \circ \varphi = g$. Viết phương trình thành một hệ đối với $n^2$ hàm $Y_{ij}$, và giải hệ này bằng định lý hàm ẩn.
:::

::: exercise exr:wprp-lean-division {level=2 lean=true}
Cho $R$ là một vành giao hoán và $I$ là một iđêan của $R$ với $\bigcap_m I^m = 0$. Cho $W \in R[[X]]$ có hệ số 1 tại $X^k$, các hệ số thuộc $I$ tại $X^i$ với $i < k$, và hệ số $0$ tại $X^i$ với $i > k$. Chứng minh bằng Lean: nếu $WH = 0$ đúng ở mọi bậc $\ge k$, thì $H = 0$. Vậy thương của một phép chia cho $W$ là duy nhất.
:::

## Cùng trao đổi

- **Giảng cho một bạn cùng lớp.** Giải thích vì sao các không điểm của $e^w - 1 - w + z$ không chỉnh hình theo $z$, và vì sao tổng của chúng thì chỉnh hình. Dùng @fig:wprp-zeros.
- **Thảo luận.** Định lý chuẩn bị có một chứng minh bằng tích phân và một chứng minh bằng chuỗi hình thức và các ước lượng. Những kết quả nào của chương này cần đến các tích phân?
- **Dự án.** Mở rộng chương trình của chương này sang ba biến. Sau đó tính đa thức Weierstrass của $e^w - 1 - w + z_1 + z_2w$ đến cấp 3.
