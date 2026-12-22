---
title: Công thức tích phân
source: content/N5-complex-analysis/04-integral-formula/01-cif-formula.md
source_hash: "1c2da256"
translator: agent
reviewed_by: ""
---

Định lý Cauchy của Chương 3 nói rằng tích phân của một hàm chỉnh hình theo một đường cong đóng trong một đĩa bằng $0$. Cùng định lý đó, áp dụng cho một thương, cho nhiều hơn hẳn: các giá trị của hàm bên trong một đường tròn được xác định bởi các giá trị của nó trên đường tròn. Mọi kết quả của chương này đều đến từ công thức đó.

## Công thức trên một đĩa

Bước đầu tiên là một sự kiện về tập mở. Nếu $U$ mở và đĩa đóng $\bar D(a, r)$ nằm trong $U$, thì một đĩa mở lớn hơn một chút $D(a, R)$ với $R > r$ cũng nằm trong $U$. Đĩa đóng là compact, phần bù của $U$ là đóng, và khoảng cách giữa một tập compact và một tập đóng rời nó là dương (@cor:mcont-nearest-point). Nếu khoảng cách đó là $\delta$, thì mọi $R < r + \delta$ đều dùng được.

::: theorem thm:cif-integral-formula (Công thức tích phân Cauchy)
Cho $U$ mở, cho $f$ chỉnh hình trên $U$, và cho $\bar D(a, r) \subseteq U$. Khi đó với mỗi $z$ với $|z - a| < r$,
$$ f(z) = \frac{1}{2\pi i} \oint_{C(a, r)} \frac{f(\zeta)}{\zeta - z} \, d\zeta . $$ {#eq:cif-formula}
:::

::: proof
Chọn $R > r$ với $D(a, R) \subseteq U$, và cố định $z$ với $|z - a| < r$. Định nghĩa $g$ trên $D(a, R)$ bởi
$$ g(\zeta) = \frac{f(\zeta) - f(z)}{\zeta - z} \quad (\zeta \neq z), \qquad g(z) = f'(z) . $$
Hàm $g$ chỉnh hình trên $D(a, R) \setminus \{z\}$ theo @prop:hol-rules, và liên tục tại $z$ vì $f$ khả vi phức tại đó. Theo @thm:cint-cauchy-disc, áp dụng với một điểm ngoại lệ $p = z$, tích phân của $g$ theo $C(a, r)$ bằng $0$. Vậy
$$ \oint_{C(a, r)} \frac{f(\zeta)}{\zeta - z} \, d\zeta = f(z) \oint_{C(a, r)} \frac{d\zeta}{\zeta - z} = 2\pi i \, n\big(C(a, r), z\big) f(z) . $$
Chỉ số $n(C(a, r), z)$ là hằng trên đĩa $D(a, r)$, vì đĩa này liên thông và không gặp đường tròn (@thm:cint-index-integer). Tại tâm nó bằng $1$ theo @prop:cint-circle-powers. Vậy nó bằng $1$ tại $z$, và công thức được chứng minh.
:::

::: lean thm:cif-integral-formula
:::

Công thức @eq:cif-formula là **công thức tích phân Cauchy**. Đây là một phát biểu không có tương tự cho hàm thực. Một hàm khả vi trên một khoảng không được xác định bởi các giá trị của nó tại hai đầu mút, nhưng một hàm chỉnh hình trên một đĩa được xác định bởi các giá trị của nó trên đường tròn biên. Các trọng số mà công thức gán cho các giá trị trên đường tròn là các môđun $1/|\zeta - z|$ của @fig:cif-opening.

Với một điểm $z$ nằm ngoài đĩa đóng, cùng tích phân đó bằng $0$. Khi đó $\zeta \mapsto f(\zeta)/(\zeta - z)$ chỉnh hình trên đĩa $D(a, R')$ với $R' = \min(R, |z - a|) > r$, và @thm:cint-cauchy-disc áp dụng được. Trên chính đường tròn, nói chung tích phân không tồn tại.

::: example ex:cif-integrals (Tính tích phân bằng công thức)
Công thức biến tích phân thành giá trị. Với đường tròn $|\zeta| = 2$ và điểm $1$,
$$ \oint_{|\zeta| = 2} \frac{e^\zeta}{\zeta - 1} \, d\zeta = 2\pi i \, e . $$
Với $\oint_{|\zeta| = 2} \frac{d\zeta}{\zeta^2 + 1}$, viết $\frac{1}{\zeta^2 + 1} = \frac{1}{2i} \big( \frac{1}{\zeta - i} - \frac{1}{\zeta + i} \big)$. Công thức với $f = 1$ cho $2\pi i$ với mỗi số hạng, nên tích phân bằng $0$. Với đường tròn $|\zeta| = 1$, thừa số $\frac{1}{\zeta + i}$ không gây trở ngại nhưng $\frac{1}{\zeta - i}$ có cực điểm nằm trên đường tròn, và tích phân không tồn tại.
:::

::: pitfall
Công thức cần đĩa đóng nằm trong $U$, không chỉ đĩa mở. Hàm $f(z) = 1/(1 - z)$ chỉnh hình trên $\mathbb{D}$, nhưng trên đường tròn $C(0, 1)$ nó thậm chí không xác định tại $1$. Hãy lấy một đường tròn $C(0, r)$ với $r < 1$, và chỉ cho $r$ tăng lên sau khi đã áp dụng công thức.
:::

## Giá trị trung bình

Tại tâm, $z = a$, phép tham số hóa $\zeta = a + re^{it}$ cho $d\zeta = i r e^{it} \, dt = i(\zeta - a) \, dt$. Thừa số $\zeta - a$ triệt tiêu, và công thức trở thành một giá trị trung bình.

::: proposition prop:cif-mean-value (Tính chất giá trị trung bình)
Cho $f$ chỉnh hình trên một tập mở chứa $\bar D(a, r)$. Khi đó
$$ f(a) = \frac{1}{2\pi} \int_0^{2\pi} f(a + re^{it}) \, dt . $$ {#eq:cif-mean-value}
Điều tương tự đúng cho phần thực $u$ và phần ảo $v$ của $f$.
:::

::: proof
Đặt $z = a$ trong @eq:cif-formula và dùng $d\zeta = i(\zeta - a) \, dt$. Phần thực và phần ảo của một tích phân là tích phân của phần thực và phần ảo.
:::

::: lean prop:cif-mean-value
:::

Vậy giá trị tại tâm của một đường tròn là trung bình của các giá trị trên đường tròn. @fig:cif-mean-value vẽ mười hai giá trị của $e^z$ trên đường tròn đơn vị. Trung bình của chúng là một tổng hình thang cho @eq:cif-mean-value, và nó trùng với $e^0 = 1$ tới tám chữ số. @sec:cif-computing giải thích vì sao chỉ cần ít điểm như vậy mà được nhiều chữ số đến thế.

::: figure fig:cif-mean-value {fig=n5-cif-mean-value width=1}
(a) Mười hai điểm cách đều $z_k = e^{2\pi i k/12}$ trên đường tròn đơn vị. (b) Ảnh của đường tròn qua $e^z$ và mười hai giá trị $e^{z_k}$. Trung bình của chúng là $1 + 1/12! + 1/24! + \dots$, khác $e^0 = 1$ khoảng $2 \cdot 10^{-9}$.
:::

Với phần thực, @eq:cif-mean-value nói rằng $u(a)$ là trung bình của $u$ trên mỗi đường tròn tâm $a$ nằm trong miền xác định. Chương 8 nghiên cứu tính chất này cho mọi hàm điều hòa. Ở đây nó có một hệ quả đầu tiên. Một phần thực không thể có cực đại ngặt tại một điểm của $U$, vì khi đó trung bình trên một đường tròn nhỏ sẽ nhỏ hơn giá trị tại tâm.

::: check chk:cif-formula
1. Tính $\oint_{|\zeta| = 3} \frac{\cos \zeta}{\zeta - \pi} \, d\zeta$ và $\oint_{|\zeta| = 3} \frac{\zeta^2}{\zeta - 4} \, d\zeta$.
2. Cho $f$ là hàm nguyên với $f(e^{it}) = e^{2it}$ với mọi $t$. Tìm $f(0)$ và $f(1/2)$.
3. Chứng tỏ rằng $\frac{1}{2\pi} \int_0^{2\pi} \cos(\cos t) \cosh(\sin t) \, dt = 1$. Dùng $f(z) = \cos z$.
:::
