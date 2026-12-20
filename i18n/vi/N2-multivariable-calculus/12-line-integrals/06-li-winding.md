---
title: Trường góc và số vòng quấn
source: content/N2-multivariable-calculus/12-line-integrals/06-li-winding.md
source_hash: "394829db"
translator: agent
reviewed_by: ""
---

Mục này nghiên cứu một trường trên mặt phẳng bỏ đi gốc tọa độ. Nó đóng nhưng không bảo toàn, nên nó cho thấy @thm:poincare-lemma cần một điều kiện về tập. Tích phân đường của nó dọc theo một đường cong đóng đếm số lần đường cong đi quanh gốc tọa độ. Số đếm này, số vòng quấn, là một số nguyên, và nó là một công cụ đầu tiên của tôpô.

## Trường góc

::: definition def:angle-field (Trường góc)
**Trường góc** là trường vectơ trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$
$$ \mathbf{A}(x, y) = \Big( \frac{-y}{x^2 + y^2}, \ \frac{x}{x^2 + y^2} \Big) . $$ {#eq:li-angle-field}
:::

::: lean def:angle-field
:::

Các mũi tên của nó đi quanh gốc tọa độ ngược chiều kim đồng hồ, và độ dài của chúng là $1/\lVert (x, y) \rVert$, nên chúng dài ở gần gốc tọa độ và ngắn ở xa (@fig:li-angle-field). Trường này thuộc lớp $C^1$, và nó đóng:
$$ \frac{\partial}{\partial x} \frac{x}{x^2 + y^2} = \frac{y^2 - x^2}{(x^2 + y^2)^2} = \frac{\partial}{\partial y} \frac{-y}{x^2 + y^2} . $$
Trên đường tròn bán kính $\rho$ quanh gốc tọa độ, $\boldsymbol{\gamma}(t) = (\rho\cos t, \rho\sin t)$ với $0 \le t \le 2\pi$, ta có $\mathbf{A}(\boldsymbol{\gamma}(t)) = \frac{1}{\rho}(-\sin t, \cos t)$ và $\boldsymbol{\gamma}'(t) = \rho(-\sin t, \cos t)$. Tích vô hướng bằng 1, nên
$$ \oint_{\boldsymbol{\gamma}} \mathbf{A} \cdot d\mathbf{r} = 2\pi , $$ {#eq:li-angle-circle}
với mọi bán kính $\rho$.

::: figure fig:li-angle-field {fig=n2-angle-field width=0.6}
Trường góc $\mathbf{A}$ trên mặt phẳng bỏ đi gốc tọa độ. Ở gần gốc tọa độ, các mũi tên được vẽ ngắn hơn độ dài thật của chúng. Đường tròn $C$ đi một vòng quanh gốc tọa độ ngược chiều kim đồng hồ, và $\oint_C \mathbf{A} \cdot d\mathbf{r} = 2\pi$. Vòng nhỏ nét đứt $L$ không đi quanh gốc tọa độ, và $\oint_L \mathbf{A} \cdot d\mathbf{r} = 0$.
:::

::: proposition prop:angle-form-not-exact (Trường góc đóng nhưng không bảo toàn)
Trường góc $\mathbf{A}$ là một trường đóng trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, nhưng nó không bảo toàn trên tập đó.
:::

::: proof
Ở trên ta đã chứng tỏ rằng $\mathbf{A}$ đóng. Nếu $\mathbf{A}$ bảo toàn, thì tích phân đường của nó dọc theo mỗi đường cong đóng sẽ bằng 0 theo @thm:gradient-theorem. Theo @eq:li-angle-circle, tích phân đường của nó dọc theo đường tròn đơn vị bằng $2\pi$.
:::

Vậy @thm:poincare-lemma không đúng trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, và lỗ tại gốc tọa độ là lý do. Trên một tập không có lỗ đó, trường có một hàm thế, và hàm thế là góc của tọa độ cực. Điều này giải thích tên gọi của trường.

::: proposition prop:li-angle-potential (Góc là một hàm thế)
Cho $U = \mathbb{R}^2 \setminus \{(x, 0) : x \le 0\}$ là mặt phẳng bỏ đi nửa âm của trục $x$ và gốc tọa độ. Mỗi điểm của $U$ có dạng $(r\cos\theta, r\sin\theta)$ với $r > 0$ và một $\theta \in (-\pi, \pi)$ duy nhất. Hàm $\theta \colon U \to (-\pi, \pi)$ thuộc lớp $C^1$, và $\nabla \theta = \mathbf{A}$ trên $U$.
:::

::: proof
Tập $U$ mở và hình sao đối với $(1, 0)$: một đoạn thẳng từ $(1, 0)$ đến một điểm của $U$ chỉ có thể gặp trục $x$ tại điểm đầu của nó, hoặc nó nằm trên nửa dương của trục $x$. Theo @thm:poincare-lemma, $\mathbf{A}$ có một hàm thế $f$ trên $U$, và ta có thể chọn $f(1, 0) = 0$. Theo @thm:conservative-iff-path-independent, ta có thể tính $f(r\cos\theta, r\sin\theta)$ dọc theo một đường cong bất kỳ trong $U$ xuất phát từ $(1, 0)$. Đi dọc theo trục $x$ từ $(1, 0)$ đến $(r, 0)$, ở đó $\mathbf{A} = (0, 1/x)$ trực giao với đường đi, nên tích phân bằng 0. Rồi đi dọc theo cung $(r\cos s, r\sin s)$ từ $s = 0$ đến $s = \theta$, cung này nằm trong $U$ vì $|\theta| < \pi$. Trên cung, hàm dưới dấu tích phân bằng 1, như trong @eq:li-angle-circle, nên tích phân này bằng $\theta$. Do đó $f = \theta$, và $\theta$ thuộc lớp $C^1$ với $\nabla \theta = \mathbf{A}$.
:::

Cùng lập luận đó dùng được trên mặt phẳng bỏ đi một nửa đường thẳng đóng bất kỳ xuất phát từ gốc tọa độ, với góc được đo trong một khoảng thích hợp có độ dài $2\pi$. Vậy gần mỗi điểm của $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, trường góc là gradient của một hàm góc. Không có hàm góc nào trên toàn bộ $\mathbb{R}^2 \setminus \{\mathbf{0}\}$: góc tăng thêm $2\pi$ dọc theo một đường tròn quanh gốc tọa độ, và nó không thể quay về giá trị ban đầu. Tích phân đường của $\mathbf{A}$ dọc theo một đường cong là tổng độ thay đổi của góc của điểm chuyển động, có tính dấu. Đây là nội dung của định lý tiếp theo.

## Số vòng quấn

Với một điểm $\mathbf{p} \in \mathbb{R}^2$, đặt $\mathbf{A}_{\mathbf{p}}(\mathbf{x}) = \mathbf{A}(\mathbf{x} - \mathbf{p})$, trường góc được dời đến tâm $\mathbf{p}$.

::: definition def:winding-number (Số vòng quấn)
Cho $\boldsymbol{\gamma}$ là một đường cong đóng trơn từng khúc trong $\mathbb{R}^2$ và cho $\mathbf{p}$ là một điểm không nằm trên vết của nó. **Số vòng quấn** của $\boldsymbol{\gamma}$ quanh $\mathbf{p}$ là
$$ w(\boldsymbol{\gamma}, \mathbf{p}) = \frac{1}{2\pi} \oint_{\boldsymbol{\gamma}} \mathbf{A}_{\mathbf{p}} \cdot d\mathbf{r} = \frac{1}{2\pi} \oint_{\boldsymbol{\gamma}} \frac{-(y - p_2) \, dx + (x - p_1) \, dy}{(x - p_1)^2 + (y - p_2)^2} . $$ {#eq:li-winding}
:::

Theo @eq:li-angle-circle, đường tròn quanh $\mathbf{p}$, đi một lần ngược chiều kim đồng hồ, có số vòng quấn quanh $\mathbf{p}$ bằng 1. Đi $n$ lần, nó có số vòng quấn $n$. Đi theo chiều kim đồng hồ, nó có số vòng quấn $-1$, theo @thm:line-integral-reparametrization. @fig:li-winding-number cho thấy một đường cong có ba số vòng quấn khác nhau.

::: figure fig:li-winding-number {fig=n2-winding-number width=0.7}
Đường ốc sên $\boldsymbol{\gamma}(t) = (r\cos t, r\sin t)$ với $r = \frac12 + \cos t$, $0 \le t \le 2\pi$. Nó đi hai vòng quanh điểm $\mathbf{p}_1$ trong vòng nhỏ bên trong, một vòng quanh điểm $\mathbf{p}_2$ nằm giữa hai vòng, và không đi quanh điểm $\mathbf{p}_3$ ở bên ngoài. Các số cạnh các điểm là các số vòng quấn $w(\boldsymbol{\gamma}, \mathbf{p}_i)$.
:::

::: theorem thm:winding-integer (Số vòng quấn là một số nguyên)
Cho $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^2$ là một đường cong đóng trơn từng khúc và cho $\mathbf{p}$ là một điểm không nằm trên vết của nó. Khi đó $w(\boldsymbol{\gamma}, \mathbf{p})$ là một số nguyên.
:::

::: proof
Sau một phép tịnh tiến, ta có thể lấy $\mathbf{p} = \mathbf{0}$. Đặt $r(t) = \lVert \boldsymbol{\gamma}(t) \rVert$, một số dương. Chọn một góc $\theta_0$ của điểm đầu, sao cho $\boldsymbol{\gamma}(a) = r(a)(\cos\theta_0, \sin\theta_0)$, và đặt
$$ \theta(t) = \theta_0 + \int_a^t \mathbf{A}(\boldsymbol{\gamma}(s)) \cdot \boldsymbol{\gamma}'(s) \, ds . $$
Khi đó $\theta$ liên tục, và trên mỗi khúc trơn $\theta' = \mathbf{A}(\boldsymbol{\gamma}) \cdot \boldsymbol{\gamma}'$. Ta chứng tỏ rằng $\theta(t)$ là một góc của $\boldsymbol{\gamma}(t)$ với mỗi $t$.

Gọi $J(x, y) = (-y, x)$ là phép quay một góc vuông, và gọi $R(\varphi)$ là phép quay góc $\varphi$. Khi đó $\frac{d}{d\varphi} R(\varphi) = R(\varphi) J$, và $R(\varphi)$ giao hoán với $J$. Viết $\boldsymbol{\gamma} = (x, y)$. Hai vectơ $\boldsymbol{\gamma}$ và $J\boldsymbol{\gamma}$ trực giao và có độ dài $r$, nên trên mỗi khúc trơn
$$ \boldsymbol{\gamma}' = \frac{\boldsymbol{\gamma}' \cdot \boldsymbol{\gamma}}{r^2} \, \boldsymbol{\gamma} + \frac{\boldsymbol{\gamma}' \cdot J\boldsymbol{\gamma}}{r^2} \, J\boldsymbol{\gamma} = \frac{r'}{r} \, \boldsymbol{\gamma} + \theta' \, J\boldsymbol{\gamma} . $$
Ở đây $\boldsymbol{\gamma}' \cdot \boldsymbol{\gamma} = r r'$, vì $r^2 = \boldsymbol{\gamma} \cdot \boldsymbol{\gamma}$, và $\boldsymbol{\gamma}' \cdot J\boldsymbol{\gamma} / r^2 = (-y x' + x y') / r^2 = \mathbf{A}(\boldsymbol{\gamma}) \cdot \boldsymbol{\gamma}' = \theta'$.

Bây giờ đặt $\mathbf{q}(t) = R(-\theta(t)) \, \boldsymbol{\gamma}(t) / r(t)$, tức là điểm $\boldsymbol{\gamma}(t)$ được quay ngược lại một góc $\theta(t)$ và co giãn về độ dài 1. Trên mỗi khúc trơn, theo quy tắc tích và quy tắc dây chuyền,
$$ \mathbf{q}' = R(-\theta) \Big( -\theta' \, \frac{J\boldsymbol{\gamma}}{r} + \frac{\boldsymbol{\gamma}'}{r} - \frac{r'}{r^2} \, \boldsymbol{\gamma} \Big) = R(-\theta) \Big( -\theta' \, \frac{J\boldsymbol{\gamma}}{r} + \frac{r'}{r^2} \, \boldsymbol{\gamma} + \theta' \, \frac{J\boldsymbol{\gamma}}{r} - \frac{r'}{r^2} \, \boldsymbol{\gamma} \Big) = \mathbf{0} . $$
Vậy $\mathbf{q}$ là hằng trên mỗi khúc, và vì nó liên tục, nó là hằng trên $[a, b]$. Giá trị của nó tại $a$ là $R(-\theta_0)(\cos\theta_0, \sin\theta_0) = (1, 0)$. Vậy $\boldsymbol{\gamma}(t) = r(t)(\cos\theta(t), \sin\theta(t))$ với mọi $t$.

Đường cong đóng, nên $\boldsymbol{\gamma}(b) = \boldsymbol{\gamma}(a)$ và $(\cos\theta(b), \sin\theta(b)) = (\cos\theta_0, \sin\theta_0)$. Hai góc có cùng côsin và cùng sin thì sai khác nhau một bội nguyên của $2\pi$, nên $\theta(b) - \theta_0 = 2\pi k$ với $k \in \mathbb{Z}$. Nhưng $\theta(b) - \theta_0 = \oint_{\boldsymbol{\gamma}} \mathbf{A} \cdot d\mathbf{r}$, nên $w(\boldsymbol{\gamma}, \mathbf{0}) = k$.
:::

Hàm $\theta$ trong chứng minh là một góc liên tục dọc theo đường cong. Số vòng quấn là tổng độ thay đổi của nó chia cho $2\pi$. Với đường ốc sên của @fig:li-winding-number, nhìn từ $\mathbf{p}_1$, điểm chuyển động quay hai vòng quanh $\mathbf{p}_1$ trước khi trở lại.

::: proposition prop:li-winding-rules (Các quy tắc cho số vòng quấn)
Cho $\boldsymbol{\gamma}$ là một đường cong đóng trơn từng khúc trong $\mathbb{R}^2$ và cho $\mathbf{p}$ là một điểm không nằm trên vết của nó.

1. $w(-\boldsymbol{\gamma}, \mathbf{p}) = -w(\boldsymbol{\gamma}, \mathbf{p})$.
2. Nếu vết của $\boldsymbol{\gamma}$ nằm trong một nửa mặt phẳng mở không chứa $\mathbf{p}$, thì $w(\boldsymbol{\gamma}, \mathbf{p}) = 0$.
3. Nếu vết của $\boldsymbol{\gamma}$ nằm trong một hình tròn $B(\mathbf{c}, \rho)$ và $\lVert \mathbf{p} - \mathbf{c} \rVert \ge \rho$, thì $w(\boldsymbol{\gamma}, \mathbf{p}) = 0$.
:::

::: proof
Phần 1 là @thm:line-integral-reparametrization. Với phần 2, trường $\mathbf{A}_{\mathbf{p}}$ đóng trên nửa mặt phẳng $H$, vì $\mathbf{p} \notin H$, và $H$ lồi. Theo @thm:poincare-lemma, nó bảo toàn trên $H$, và theo @thm:gradient-theorem, tích phân đường của nó dọc theo đường cong đóng $\boldsymbol{\gamma}$ bằng 0. Với phần 3, đặt $\mathbf{u} = (\mathbf{p} - \mathbf{c}) / \lVert \mathbf{p} - \mathbf{c} \rVert$. Nửa mặt phẳng $\{\mathbf{x} : (\mathbf{x} - \mathbf{c}) \cdot \mathbf{u} < \rho\}$ chứa hình tròn, theo bất đẳng thức Cauchy-Schwarz, và không chứa $\mathbf{p}$, vì $(\mathbf{p} - \mathbf{c}) \cdot \mathbf{u} = \lVert \mathbf{p} - \mathbf{c} \rVert \ge \rho$. Bây giờ dùng phần 2.
:::

Trong @exr:li-winding-constant, bạn chứng tỏ rằng $w(\boldsymbol{\gamma}, \mathbf{p})$ không thay đổi khi $\mathbf{p}$ di chuyển mà không cắt qua vết. Cùng với phần 3, điều này chứng minh rằng số vòng quấn bằng 0 với mọi điểm ở xa đường cong. Trong @exr:li-fta, số vòng quấn cho một chứng minh của định lý cơ bản của đại số. Chương 13 tính số vòng quấn bằng định lý Green.

Máy tính tìm số vòng quấn từ một danh sách điểm trên đường cong, bằng công thức @eq:li-polyline của @sec:li-integrals áp dụng cho $\mathbf{A}_{\mathbf{p}}$. Giá trị ước lượng không đúng là một số nguyên, nhưng sai số nhỏ, và làm tròn cho số vòng quấn. Với đường ốc sên và 2000 điểm, các giá trị ước lượng là $2.000007$, $1.000002$ và $0.000000$ với $\mathbf{p}_1$, $\mathbf{p}_2$ và $\mathbf{p}_3$ (@exr:li-compute).

::: remark rem:li-wire (Một trường trong không gian có một lỗ)
Trường $\mathbf{B}(x, y, z) = \frac{1}{x^2 + y^2}(-y, x, 0)$ trên $\mathbb{R}^3$ bỏ đi trục $z$ là đóng, theo phép tính cho $\mathbf{A}$ và vì các thành phần của nó không phụ thuộc vào $z$. Tích phân đường của nó quanh một đường tròn bao quanh trục $z$ bằng $2\pi$, nên nó không bảo toàn. Sai khác một hằng số nhân, nó là từ trường quanh một dây dẫn dài thẳng mang dòng điện. Định luật Ampère nói rằng tích phân đường của từ trường quanh một đường cong đóng tỉ lệ với dòng điện đi qua đường cong.
:::

::: pitfall pit:li-winding-on-curve
Số vòng quấn $w(\boldsymbol{\gamma}, \mathbf{p})$ chỉ được định nghĩa với các điểm $\mathbf{p}$ không nằm trên vết. Với một điểm trên vết, hàm dưới dấu tích phân của @eq:li-winding có mẫu số bằng không, và tích phân không nhất thiết tồn tại. Một máy tính với một danh sách điểm vẫn trả về một con số, nhưng con số đó không có ý nghĩa gì.
:::

::: check chk:li-winding
1. Số vòng quấn của $(\cos 3t, -\sin 3t)$, $0 \le t \le 2\pi$, quanh gốc tọa độ bằng bao nhiêu?
2. Cho $\boldsymbol{\gamma}$ là biên của hình vuông $[1, 2] \times [1, 2]$. $w(\boldsymbol{\gamma}, \mathbf{0})$ bằng bao nhiêu, và phần nào của @prop:li-winding-rules cho kết quả đó?
3. $\mathbf{A}$ có bảo toàn trên nửa mặt phẳng phải $\{x > 0\}$ không? Nếu có, hãy cho một hàm thế.
:::
