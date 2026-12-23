---
title: "Bài toán hai vật"
source: content/C8-classical-mechanics/01-newton-two-body/05-nwtn-two-body.md
source_hash: "ab851b01"
translator: agent
reviewed_by: ""
---

Mặt trời không phải là một tâm cố định: mỗi hành tinh kéo nó như nó kéo hành tinh. Mục này tách chuyển động của hai vật thành một chuyển động đều của khối tâm và chuyển động của một vật trong một trường xuyên tâm cố định [@arnold1989, §10], [@landau1976, §13].

Ta gọi **bài toán hai vật** là chuyển động của hai điểm có khối lượng $m_1, m_2 > 0$ với một thế năng $U(r)$ thuộc lớp $C^2$, trong đó $r = \lvert \mathbf{x}_1 - \mathbf{x}_2 \rvert > 0$:
$$ m_1 \mathbf{x}_1'' = -U'(r) \frac{\mathbf{x}_1 - \mathbf{x}_2}{r} , \qquad m_2 \mathbf{x}_2'' = -U'(r) \frac{\mathbf{x}_2 - \mathbf{x}_1}{r} . $$ {#eq:nwtn-two-body}
Các lực bằng nhau về độ lớn và ngược chiều, như định luật thứ ba của Newton nói.

::: definition def:nwtn-reduced-mass (Khối lượng rút gọn)
Với hai điểm có các khối lượng $m_1$ và $m_2$, ta gọi $\mu = m_1 m_2/(m_1 + m_2)$ là **khối lượng rút gọn** của chúng, sao cho $1/\mu = 1/m_1 + 1/m_2$.
:::

::: lean def:nwtn-reduced-mass
:::

Khối lượng rút gọn nhỏ hơn cả hai khối lượng. Với một hành tinh và mặt trời, $\mu$ gần bằng khối lượng của hành tinh.

::: theorem thm:nwtn-two-body (Rút gọn bài toán hai vật)
Cho $m = m_1 + m_2$, và cho $\mathbf{X} = (m_1\mathbf{x}_1 + m_2\mathbf{x}_2)/m$ và $\mathbf{x} = \mathbf{x}_1 - \mathbf{x}_2$. Khi đó $(\mathbf{x}_1, \mathbf{x}_2)$ là nghiệm của @eq:nwtn-two-body đúng khi
$$ \mathbf{X}'' = \mathbf{0} \qquad \text{và} \qquad \mu \, \mathbf{x}'' = -U'(\lvert \mathbf{x} \rvert) \frac{\mathbf{x}}{\lvert \mathbf{x} \rvert} . $$ {#eq:nwtn-relative}
Vậy khối tâm chuyển động đều, và $\mathbf{x}$ chuyển động như một điểm khối lượng $\mu$ trong trường xuyên tâm có thế năng $U$. Các vật ở
$$ \mathbf{x}_1 = \mathbf{X} + \frac{m_2}{m} \mathbf{x} , \qquad \mathbf{x}_2 = \mathbf{X} - \frac{m_1}{m} \mathbf{x} , $$ {#eq:nwtn-bodies}
và năng lượng là $E = \frac12 m \lvert \mathbf{X}' \rvert^2 + \frac12 \mu \lvert \mathbf{x}' \rvert^2 + U(\lvert \mathbf{x} \rvert)$.
:::

::: proof
Một phép tính trực tiếp kiểm tra @eq:nwtn-bodies. Đặt $\mathbf{G} = -U'(r)\mathbf{x}/r$, sao cho @eq:nwtn-two-body nói rằng $m_1\mathbf{x}_1'' = \mathbf{G}$ và $m_2\mathbf{x}_2'' = -\mathbf{G}$. Nếu các đẳng thức này đúng, thì $m\mathbf{X}'' = \mathbf{G} - \mathbf{G} = \mathbf{0}$ và $\mathbf{x}'' = \mathbf{G}/m_1 + \mathbf{G}/m_2 = \mathbf{G}/\mu$. Ngược lại, nếu @eq:nwtn-relative đúng, thì theo @eq:nwtn-bodies, $m_1\mathbf{x}_1'' = (m_1 m_2/m) \mathbf{x}'' = \mathbf{G}$ và $m_2\mathbf{x}_2'' = -\mu\mathbf{x}'' = -\mathbf{G}$.

Với năng lượng, hãy thay @eq:nwtn-bodies vào $\frac12 m_1\lvert\mathbf{x}_1'\rvert^2 + \frac12 m_2\lvert\mathbf{x}_2'\rvert^2$. Các số hạng chéo $\pm (m_1 m_2/m) \mathbf{X}' \cdot \mathbf{x}'$ triệt tiêu nhau, và $(m_1 m_2^2 + m_2 m_1^2)/m^2 = \mu$.
:::

::: lean thm:nwtn-two-body
:::

Trong hệ quy chiếu của khối tâm, $\mathbf{X} = \mathbf{0}$, và hai vật chạy trên các bản sao của quỹ đạo tương đối, co giãn theo $m_2/m$ và theo $-m_1/m$. Vậy các kết quả của @sec:nwtn-central đúng cho $\mathbf{x}$, với $\mu$ thay cho $m$.

Với lực hấp dẫn, $U = -G m_1 m_2/r$, và @eq:nwtn-relative trở thành
$$ \mathbf{x}'' = -G(m_1 + m_2) \frac{\mathbf{x}}{\lvert \mathbf{x} \rvert^3} . $$ {#eq:nwtn-relative-gravity}
Vị trí tương đối chuyển động như một vật trong trường của một tâm cố định có khối lượng $m_1 + m_2$. Đây là bài toán Kepler của @sec:nwtn-kepler.

::: example ex:nwtn-two-body (Hai vật có tỉ số khối lượng 3)
Cho $G = 1$, $m_1 = 3/4$ và $m_2 = 1/4$. Khi đó $\mu = 3/16$ và $G(m_1 + m_2) = 1$, nên $\mathbf{x}$ thỏa mãn phương trình của quỹ đạo xuyên suốt. Xuất phát với $\mathbf{x} = (1, 0)$, $\mathbf{x}' = (0, 1.2)$ và khối tâm đứng yên tại $\mathbf{0}$. Khi đó $\mathbf{x}$ chạy trên đường elip xuyên suốt, và $\mathbf{x}_1 = \frac14 \mathbf{x}$, $\mathbf{x}_2 = -\frac34 \mathbf{x}$. Vật nặng chạy trên một đường elip có kích thước bằng một phần ba đường elip của vật nhẹ, ở phía bên kia. Cả hai có một tiêu điểm tại khối tâm, như @fig:nwtn-two-body cho thấy.
:::

::: figure fig:nwtn-two-body {fig=c8-nwtn-two-body width=0.85}
Hai vật với $m_1 = 3/4$ và $m_2 = 1/4$ quanh khối tâm của chúng (dấu chữ thập). Các đoạn thẳng nối hai vật tại năm thời điểm cách đều và đi qua khối tâm. Trong một lần chạy Runge-Kutta, khối tâm ở lại tại $\mathbf{0}$ với sai số $10^{-12}$, và $\mathbf{x}_1 - \mathbf{x}_2$ ở lại trên đường elip xuyên suốt với sai số $10^{-6}$.
:::

::: pitfall pit:nwtn-two-body-sun (Hai vật, không nhiều hơn)
Phép rút gọn chỉ chính xác cho hai vật. Trong hệ mặt trời, các hành tinh cũng kéo lẫn nhau, và mặt trời chuyển động quanh khối tâm của cả hệ. Quỹ đạo hai vật là số hạng chính, và các hành tinh khác thêm vào một hiệu chỉnh nhỏ.
:::

::: check chk:nwtn-two-body
1. Hãy tìm khối lượng rút gọn của hai khối lượng đơn vị, và các vị trí của chúng theo $\mathbf{x}$ khi $\mathbf{X} = \mathbf{0}$.
2. Trong @ex:nwtn-two-body, khoảng cách lớn nhất của vật nhẹ đến khối tâm là bao nhiêu?
3. Hai khối lượng đơn vị hút nhau với $U = -1/r$. Hãy viết phương trình cho $\mathbf{x}$. Nó thay đổi thế nào khi $m_1$ được gấp đôi và $U$ giữ nguyên?
:::
