---
title: Tính độc lập với phép tham số hóa
source: content/N2-multivariable-calculus/14-surfaces/06-surf-reparametrization.md
source_hash: "42f9c663"
translator: agent
reviewed_by: ""
---

Một mặt có nhiều phép tham số hóa. Nửa trên của mặt cầu đơn vị là một phần của mảnh cầu của @ex:surf-sphere, và nó cũng là đồ thị của $\sqrt{1 - x^2 - y^2}$ trên hình tròn đơn vị. Ta đã định nghĩa diện tích, tích phân mặt và thông lượng bằng một mảnh, nên ta phải chứng minh rằng các số này thuộc về mặt chứ không thuộc về mảnh. Với đường cong, đó là @thm:line-integral-reparametrization. Với mặt, công cụ là định lý đổi biến của Chương 11.

## Đổi tham số

Cho $\mathbf{r}$ là một mảnh mặt chính quy trên $D$, xác định trên một tập mở $U \supseteq D$. Cho $\tilde{U}$ là một tập mở, và cho $\boldsymbol{\phi} \colon \tilde{U} \to U$ là một vi phôi (@def:diffeomorphism), tức là một song ánh thuộc lớp $C^1$ có ánh xạ ngược cũng thuộc lớp $C^1$. Ta viết $\boldsymbol{\phi}(s, t) = (u(s, t), v(s, t))$. Cho $\tilde{D} \subseteq \tilde{U}$ là một miền với $\boldsymbol{\phi}(\tilde{D}) = D$. Khi đó
$$ \tilde{\mathbf{r}} = \mathbf{r} \circ \boldsymbol{\phi} , \qquad \tilde{\mathbf{r}}(s, t) = \mathbf{r}\big( u(s, t), \ v(s, t) \big) , $$
là một mặt tham số hóa trên $\tilde{D}$ có cùng ảnh $S$. Ta gọi nó là một [phép tham số hóa lại]{.idx} của $\mathbf{r}$.

::: lemma lem:surf-normal-reparametrization (Pháp tuyến khi đổi tham số)
Trong tình huống này,
$$ \tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t = \det D\boldsymbol{\phi}(s, t) \; \big( \mathbf{r}_u \times \mathbf{r}_v \big)\big( \boldsymbol{\phi}(s, t) \big) . $$ {#eq:surf-normal-reparametrization}
:::

::: proof
Theo quy tắc dây chuyền (@thm:chain-rule-rn), với $\mathbf{r}_u$ và $\mathbf{r}_v$ được tính tại $\boldsymbol{\phi}(s, t)$,
$$ \tilde{\mathbf{r}}_s = u_s \, \mathbf{r}_u + v_s \, \mathbf{r}_v , \qquad \tilde{\mathbf{r}}_t = u_t \, \mathbf{r}_u + v_t \, \mathbf{r}_v . $$
Tích có hướng tuyến tính theo mỗi thừa số (@prop:cross-rules), nên
$$ \tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t = u_s u_t \, \mathbf{r}_u \times \mathbf{r}_u + u_s v_t \, \mathbf{r}_u \times \mathbf{r}_v + v_s u_t \, \mathbf{r}_v \times \mathbf{r}_u + v_s v_t \, \mathbf{r}_v \times \mathbf{r}_v . $$
Số hạng đầu và số hạng cuối bằng $\mathbf{0}$, và $\mathbf{r}_v \times \mathbf{r}_u = -\mathbf{r}_u \times \mathbf{r}_v$. Phần còn lại là $(u_s v_t - v_s u_t) \, \mathbf{r}_u \times \mathbf{r}_v$, và $u_s v_t - v_s u_t$ là định thức của ma trận Jacobi của $\boldsymbol{\phi}$.
:::

::: lean lem:surf-normal-reparametrization
:::

Một vi phôi có $\det D\boldsymbol{\phi} \ne 0$ tại mỗi điểm, vì theo quy tắc dây chuyền, $D\boldsymbol{\phi}$ có nghịch đảo $D(\boldsymbol{\phi}^{-1})$. Vậy bổ đề cho thấy $\tilde{\mathbf{r}}$ cũng là một mảnh mặt chính quy, và các pháp tuyến của hai mảnh nằm trên cùng một đường thẳng. Chúng cùng hướng tại nơi $\det D\boldsymbol{\phi} > 0$ và ngược hướng tại nơi $\det D\boldsymbol{\phi} < 0$.

## Diện tích và tích phân mặt

::: theorem thm:surface-area-reparametrization (Diện tích không phụ thuộc vào phép tham số hóa)
Trong tình huống của bổ đề, cho $f$ là một hàm liên tục trên $S$. Khi đó
$$ \iint_{\tilde{D}} f\big( \tilde{\mathbf{r}}(s, t) \big) \, \lVert \tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t \rVert \, dA = \iint_D f\big( \mathbf{r}(u, v) \big) \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, dA . $$
Nói riêng, với $f = 1$, hai mảnh cho cùng một diện tích.
:::

::: proof
Đặt $g(u, v) = f(\mathbf{r}(u, v)) \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert$, một hàm liên tục trên $D$. Theo @eq:surf-normal-reparametrization, hàm dưới dấu tích phân ở vế trái là
$$ f\big( \mathbf{r}(\boldsymbol{\phi}(s, t)) \big) \, \big| \det D\boldsymbol{\phi}(s, t) \big| \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \big( \boldsymbol{\phi}(s, t) \big) = g\big( \boldsymbol{\phi}(s, t) \big) \, \big| \det D\boldsymbol{\phi}(s, t) \big| . $$
Theo định lý đổi biến (@thm:change-of-variables), tích phân của nó trên $\tilde{D}$ bằng tích phân của $g$ trên $\boldsymbol{\phi}(\tilde{D}) = D$.
:::

::: lean thm:surface-area-reparametrization
:::

Phần tử diện tích biến đổi theo $d\tilde{S} = dS$: thừa số $|\det D\boldsymbol{\phi}|$ của bổ đề chính là thừa số mà $\boldsymbol{\phi}$ dùng để kéo giãn diện tích của miền tham số, và định lý đổi biến loại bỏ nó.

## Thông lượng

Với thông lượng, dấu của định thức vẫn còn, vì hàm dưới dấu tích phân chứa chính $\tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t$ chứ không phải độ dài của nó.

::: theorem thm:flux-reparametrization (Thông lượng không phụ thuộc vào phép tham số hóa)
Trong tình huống của bổ đề, cho $\mathbf{F}$ là một trường vectơ liên tục trên một tập mở chứa $S$. Giả sử $\tilde{D}$ liên thông đường. Khi đó $\det D\boldsymbol{\phi}$ có cùng dấu tại mọi điểm của $\tilde{D}$, và
$$ \iint_{\tilde{D}} \mathbf{F}(\tilde{\mathbf{r}}) \cdot \big( \tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t \big) \, dA = \pm \iint_D \mathbf{F}(\mathbf{r}) \cdot \big( \mathbf{r}_u \times \mathbf{r}_v \big) \, dA , $$
với dấu $+$ nếu $\det D\boldsymbol{\phi} > 0$ và dấu $-$ nếu $\det D\boldsymbol{\phi} < 0$.
:::

::: proof
Hàm $\det D\boldsymbol{\phi}$ liên tục và không bao giờ bằng 0 trên tập liên thông đường $\tilde{D}$, nên theo định lý giá trị trung gian (@prop:path-connected-ivt), nó có một dấu duy nhất. Cho $\varepsilon = \pm 1$ là dấu này, sao cho $\det D\boldsymbol{\phi} = \varepsilon \, |\det D\boldsymbol{\phi}|$. Đặt $g(u, v) = \mathbf{F}(\mathbf{r}(u, v)) \cdot (\mathbf{r}_u \times \mathbf{r}_v)$. Theo bổ đề, hàm dưới dấu tích phân ở vế trái là
$$ \det D\boldsymbol{\phi}(s, t) \; g\big( \boldsymbol{\phi}(s, t) \big) = \varepsilon \, g\big( \boldsymbol{\phi}(s, t) \big) \, \big| \det D\boldsymbol{\phi}(s, t) \big| , $$
và định lý đổi biến biến tích phân của nó thành $\varepsilon \iint_D g \, dA$.
:::

::: lean thm:flux-reparametrization
:::

Vậy thông lượng chỉ phụ thuộc vào mặt và định hướng của nó. Hai mảnh cảm sinh cùng một định hướng, với $\det D\boldsymbol{\phi} > 0$, cho cùng một thông lượng. Hai mảnh có định hướng ngược nhau cho các thông lượng trái dấu.

::: example ex:surf-swap-parameters (Hoán đổi các tham số)
Cho $\tilde{\mathbf{r}}(s, t) = \mathbf{r}(t, s)$, sao cho $\boldsymbol{\phi}(s, t) = (t, s)$ và $\det D\boldsymbol{\phi} = -1$. Khi đó $\tilde{\mathbf{r}}_s \times \tilde{\mathbf{r}}_t = \mathbf{r}_v \times \mathbf{r}_u = -\mathbf{r}_u \times \mathbf{r}_v$. Thứ tự của các tham số xác định định hướng. Mặt cầu với các tham số $(\theta, \varphi)$ thay cho $(\varphi, \theta)$ có pháp tuyến hướng vào trong, và nó cho thông lượng $-4\pi a^3$ trong @ex:surf-radial-flux.
:::

## Hai mảnh có điểm xấu

Các định lý cần một vi phôi trên một tập mở, và hai mảnh của nửa mặt cầu không liên hệ với nhau theo cách này. Phép đổi tham số $(\varphi, \theta) \mapsto (\sin\varphi \cos\theta, \sin\varphi \sin\theta)$ từ mảnh cầu sang đồ thị là tọa độ cực với bán kính $\sin\varphi$. Nó không phải là đơn ánh trên cạnh $\varphi = 0$, và định thức $\sin\varphi \cos\varphi$ của nó bằng 0 trên các cạnh $\varphi = 0$ và $\varphi = \pi/2$. Định lý đổi biến của Chương 11 cho phép các điểm xấu như vậy trên một tập có thể tích không, và hai định lý ở trên cũng vậy, với cùng chứng minh. Ở đây mảnh đồ thị còn có một vấn đề thứ hai.

::: example ex:surf-hemisphere-graph (Nửa mặt cầu như một đồ thị)
Nửa trên của mặt cầu bán kính $a$ là đồ thị của $f(x, y) = \sqrt{a^2 - x^2 - y^2}$ trên hình tròn bán kính $a$. Khi đó $f_x = -x/f$ và $f_y = -y/f$, nên
$$ \sqrt{1 + f_x^2 + f_y^2} = \sqrt{\frac{f^2 + x^2 + y^2}{f^2}} = \frac{a}{\sqrt{a^2 - x^2 - y^2}} . $$
Hàm này không bị chặn gần đường tròn $x^2 + y^2 = a^2$, nơi $f$ không có đạo hàm, nên đồ thị không phải là một mảnh trên hình tròn đóng. Trên hình tròn nhỏ hơn bán kính $b < a$, tọa độ cực cho
$$ \int_0^{2\pi} \int_0^b \frac{a \, r}{\sqrt{a^2 - r^2}} \, dr \, d\theta = 2\pi a \big( a - \sqrt{a^2 - b^2} \big) . $$
Khi $b \to a$, giá trị này tiến đến $2\pi a^2$, diện tích của nửa mặt cầu theo @prop:sphere-area. Đồ thị cho đúng diện tích dưới dạng một giới hạn, một tích phân suy rộng.
:::

## Mặt phẳng tiếp xúc của một mặt

Bây giờ ta có thể hoàn tất một lập luận của @sec:surf-normal. Cho $\mathbf{p}$ là một điểm trơn của một mặt $S$, và cho $\mathbf{r}$ và $\tilde{\mathbf{r}}$ là hai mảnh chính quy, mỗi mảnh là đơn ánh trên miền của nó, phủ mọi điểm của $S$ gần $\mathbf{p}$. Gần $\mathbf{p}$, ánh xạ $\boldsymbol{\phi} = \mathbf{r}^{-1} \circ \tilde{\mathbf{r}}$ biến các tham số của một mảnh thành các tham số của mảnh kia. Định lý hàm ngược của Chương 8 (@thm:inverse-function) cho thấy $\boldsymbol{\phi}$ là một vi phôi giữa các tập mở quanh các tham số của $\mathbf{p}$; ta không trình bày chi tiết. Khi đó @lem:surf-normal-reparametrization cho thấy hai pháp tuyến tại $\mathbf{p}$ là bội của nhau. Vậy hai mảnh cho cùng một mặt phẳng tiếp xúc tại $\mathbf{p}$, và cùng một cặp $\pm \mathbf{n}$ các vectơ pháp tuyến đơn vị.

::: check chk:surf-reparametrization
1. Cho $\mathbf{r}$ là mảnh đồ thị $(x, y, x^2 + y^2)$ trên hình tròn đơn vị, và cho $\tilde{\mathbf{r}}(r, \theta) = \mathbf{r}(r\cos\theta, r\sin\theta)$ trên $[0, 1] \times [0, 2\pi]$. Tính $\tilde{\mathbf{r}}_r \times \tilde{\mathbf{r}}_\theta$, và kiểm tra @lem:surf-normal-reparametrization với $\det D\boldsymbol{\phi} = r$.
2. $\tilde{\mathbf{r}}$ cảm sinh định hướng lên trên hay định hướng xuống dưới của paraboloid?
:::
