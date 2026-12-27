---
title: Hợp thành các nghiệm
source: content/T1-elementary-number-theory/08-pell/02-pell-composition.md
source_hash: "fc7af9dd"
translator: agent
reviewed_by: ""
---

Phát hiện của Brahmagupta là một đẳng thức. Nhân khai triển cả hai vế sẽ kiểm tra được nó.

::: proposition prop:pell-composition (Phép hợp thành của Brahmagupta)
Với mọi $x, y, u, v$ và $d$,
$$
(x^2 - d y^2)(u^2 - d v^2) = (xu + dyv)^2 - d(xv + yu)^2 .
$$
Vậy nếu $(x, y)$ là nghiệm của $x^2 - d y^2 = k$ và $(u, v)$ là nghiệm của $u^2 - d v^2 = k'$, thì $(xu + dyv, xv + yu)$ là nghiệm của phương trình có vế phải $kk'$.
:::

::: lean prop:pell-composition
:::

Với $d = -1$, đây là đẳng thức về tổng của hai bình phương của @prop:sqs-brahmagupta. Hợp thành nghiệm $(3, 2)$ của $x^2 - 2y^2 = 1$ với chính nó cho $(9 + 8, 6 + 6) = (17, 12)$, và hợp thành thêm một lần cho $(99, 70)$. Vậy một nghiệm cho vô hạn nghiệm.

## Các số dạng $x + y\sqrt d$

Đẳng thức rõ ràng hơn trong vành $\mathbb{Z}[\sqrt d]$ gồm các số $x + y\sqrt d$ với $x$ và $y$ nguyên. Vì $\sqrt d$ vô tỉ, $x$ và $y$ được xác định bởi số đó. Số liên hợp của $\alpha = x + y\sqrt d$ là $\alpha' = x - y\sqrt d$, và chuẩn của nó là
$$
N(\alpha) = \alpha \alpha' = x^2 - d y^2 .
$$
Phép liên hợp bảo toàn tổng và tích, nên $(\alpha\beta)' = \alpha'\beta'$. Khi đó $N(\alpha\beta) = \alpha\beta\alpha'\beta' = N(\alpha) N(\beta)$, và đây lại là @prop:pell-composition: $(x + y\sqrt d)(u + v\sqrt d) = (xu + dyv) + (xv + yu)\sqrt d$.

Vậy một nghiệm của phương trình Pell là một số $\alpha \in \mathbb{Z}[\sqrt d]$ với $N(\alpha) = 1$. Nghịch đảo của nó là $\alpha^{-1} = \alpha'$, cũng nằm trong $\mathbb{Z}[\sqrt d]$. Tích của hai nghiệm là một nghiệm, và $1 = 1 + 0\sqrt d$ là một nghiệm. Vậy các nghiệm tạo thành một nhóm với phép nhân: các số có chuẩn 1 trong $\mathbb{Z}[\sqrt d]$.

Với $d = 2$, nghiệm $3 + 2\sqrt 2$ tác động lên mặt phẳng bởi
$$
(x, y) \mapsto (3x + 4y, 2x + 3y),
$$
ma trận của phép nhân với $3 + 2\sqrt 2$. Nó giữ nguyên $x^2 - 2y^2$, nên nó di chuyển các điểm nguyên của hypebol $x^2 - 2y^2 = 1$ dọc theo hypebol. @fig:pell-composition cho thấy quỹ đạo của $(1, 0)$. Ánh xạ ngược $(x, y) \mapsto (3x - 4y, -2x + 3y)$ chạy quỹ đạo theo chiều ngược lại.

::: figure fig:pell-composition {fig=t1-pell-composition width=0.7}
Phép nhân với $3 + 2\sqrt 2$ di chuyển mỗi điểm nguyên của $x^2 - 2y^2 = 1$ đến điểm kế tiếp phía trên trên nhánh phải: $(17, -12) \to (3, -2) \to (1, 0) \to (3, 2) \to (17, 12)$.
:::

## Dấu và độ lớn

Bốn số $\pm x \pm y\sqrt d$ là $\alpha$, $\alpha'$, $-\alpha$ và $-\alpha'$, và chúng có cùng chuẩn. Với $N(\alpha) = 1$ ta có $\alpha' = 1/\alpha$. Vậy với $\alpha \ne \pm 1$ có đúng một trong bốn số lớn hơn hoặc bằng 1. Dấu của $(x, y)$ suy ra từ độ lớn của $\alpha$.

::: lemma lem:pell-sizes (Độ lớn và dấu)
Cho $\alpha = x + y\sqrt d$ với $N(\alpha) = 1$. Khi đó $\alpha > 1$ khi và chỉ khi $x > 0$ và $y > 0$.
:::

::: proof
Nếu $x, y > 0$, thì $\alpha > x \geq 1$. Ngược lại, cho $\alpha > 1$. Khi đó $0 < \alpha' = 1/\alpha < 1$. Vậy $x = (\alpha + \alpha')/2 > 0$ và $y = (\alpha - \alpha')/(2\sqrt d) > 0$.
:::

Trong các nghiệm dương, $x = \sqrt{1 + d y^2}$ tăng theo $y$. Vậy $\alpha = x + y\sqrt d$ cũng tăng theo $y$, và thứ tự theo độ lớn của $\alpha$ chính là thứ tự theo $y$.

::: check chk:pell-composition
1. Hợp thành $(2, 1)$ với chính nó với $d = 3$, và kiểm tra kết quả.
2. Tìm $(3 + 2\sqrt 2)^{-1}$ và $(3 + 2\sqrt 2)^3$.
3. Hợp thành nghiệm $(1, 1)$ của $x^2 - 2y^2 = -1$ với chính nó. Kết quả là nghiệm của phương trình nào?
:::
