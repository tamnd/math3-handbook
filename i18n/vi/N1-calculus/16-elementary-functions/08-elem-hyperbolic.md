---
title: Các hàm hyperbolic
source: content/N1-calculus/16-elementary-functions/08-elem-hyperbolic.md
source_hash: "81ba9bd5"
translator: agent
reviewed_by: ""
---

Chuỗi của sin và côsin là phần lẻ và phần chẵn của chuỗi của exp, với dấu đổi xen kẽ. Nếu ta giữ nguyên dấu, ta được thêm hai hàm.

::: definition def:sinh (Sin hyperbolic)
**Hàm sin hyperbolic** là hàm $\sinh : \mathbb{R} \to \mathbb{R}$ với
$$ \sinh x = \frac{e^x - e^{-x}}{2} = \sum_{k=0}^\infty \frac{x^{2k+1}}{(2k+1)!} = x + \frac{x^3}{6} + \frac{x^5}{120} + \cdots . $$ {#eq:elem-sinh}
:::

::: lean def:sinh
:::

::: definition def:cosh (Côsin hyperbolic)
**Hàm côsin hyperbolic** là hàm $\cosh : \mathbb{R} \to \mathbb{R}$ với
$$ \cosh x = \frac{e^x + e^{-x}}{2} = \sum_{k=0}^\infty \frac{x^{2k}}{(2k)!} = 1 + \frac{x^2}{2} + \frac{x^4}{24} + \cdots . $$ {#eq:elem-cosh}
:::

::: lean def:cosh
:::

Các chuỗi suy ra từ @eq:elem-exp-series: trong $e^x + e^{-x}$, các lũy thừa bậc lẻ triệt tiêu và các lũy thừa bậc chẵn được nhân đôi, còn trong $e^x - e^{-x}$ thì ngược lại. Vậy $\cosh$ là hàm chẵn và $\sinh$ là hàm lẻ, $\cosh 0 = 1$ và $\sinh 0 = 0$. Ngoài ra $\cosh x + \sinh x = e^x$.

::: proposition prop:elem-hyperbolic
Với mọi số thực $x$ và $y$:

1. $\sinh' = \cosh$ và $\cosh' = \sinh$.
2. $\cosh^2 x - \sinh^2 x = 1$.
3. $\sinh(x + y) = \sinh x \cosh y + \cosh x \sinh y$ và $\cosh(x + y) = \cosh x \cosh y + \sinh x \sinh y$.
4. $\cosh x \ge 1$, và $\sinh$ là một song ánh tăng ngặt từ $\mathbb{R}$ lên $\mathbb{R}$.
:::

::: proof
Phần 1 suy ra từ $\exp' = \exp$ và quy tắc dây chuyền: $(e^{-x})' = -e^{-x}$. Với phần 2, $(\cosh x - \sinh x)(\cosh x + \sinh x) = e^{-x} e^x = 1$. Với phần 3, khai triển vế phải theo định nghĩa; với công thức thứ nhất,
$$ \tfrac14 \big[(e^x - e^{-x})(e^y + e^{-y}) + (e^x + e^{-x})(e^y - e^{-y})\big] = \tfrac14 \big[2 e^{x+y} - 2 e^{-x-y}\big] = \sinh(x + y) , $$
và công thức thứ hai được tính tương tự. Với phần 4, $\cosh x = 1 + x^2/2 + \dots \ge 1$ vì mọi số hạng đều không âm, nên $\sinh' = \cosh > 0$. Ngoài ra $\sinh x \ge x$ với $x \ge 0$, và $\sinh$ là hàm lẻ, nên $\sinh x \to \pm\infty$ khi $x \to \pm\infty$, và @thm:intermediate-value cho mọi giá trị thực.
:::

::: lean prop:elem-hyperbolic
:::

Hãy so sánh phần 2 với @prop:sin-sq-add-cos-sq. Điểm $(\cos t, \sin t)$ nằm trên đường tròn $x^2 + y^2 = 1$; điểm $(\cosh t, \sinh t)$ nằm trên hypebol $x^2 - y^2 = 1$, trên nhánh phải của nó vì $\cosh t \ge 1$. Đây là nguồn gốc của tên gọi; @fig:elem-sinh-cosh cho thấy cả hai hình. Khi $t$ chạy trên $\mathbb{R}$, điểm này chạy qua toàn bộ nhánh phải đúng một lần, theo phần 4 của mệnh đề.

::: figure fig:elem-sinh-cosh {fig=n1-sinh-cosh width=1}
(a) Hàm côsin hyperbolic (hình chữ U) và hàm sin hyperbolic trên $[-2.2, 2.2]$. Khi $x$ lớn, cả hai đều nằm gần $e^x/2$ (chấm chấm), vì chúng khác nó một lượng $\pm e^{-x}/2$. (b) Điểm $(\cosh t, \sinh t)$ chạy dọc nhánh phải của hypebol $x^2 - y^2 = 1$; điểm ứng với $t = 1$ là $(1.5431, 1.1752)$. Các tiệm cận $y = \pm x$ được vẽ nét đứt.
:::

Một vài giá trị: $\cosh 1 = 1.5430806$, $\sinh 1 = 1.1752012$, $\cosh 2 = 3.7621957$. Một sợi xích treo có dạng đồ thị của $\cosh$, sau một phép co giãn; các hàm hyperbolic cũng trở lại ở Chương 17, như các nghiệm của $y'' = y$, bên cạnh các nghiệm $\sin$ và $\cos$ của $y'' = -y$.

Hàm ngược của $\sinh$ có dạng tường minh. Để giải $\sinh x = y$, đặt $u = e^x > 0$. Khi đó $u - 1/u = 2y$, nên $u^2 - 2yu - 1 = 0$, và nghiệm dương là $u = y + \sqrt{y^2 + 1}$. Vậy
$$ \operatorname{arsinh} y = \ln\big(y + \sqrt{y^2 + 1}\big) , $$ {#eq:elem-arsinh}
chẳng hạn $\operatorname{arsinh} 1 = \ln(1 + \sqrt 2) = 0.8813736$. Hàm ngược của hàm sin không có công thức như vậy theo $\exp$ và $\ln$ trên tập số thực.

::: check chk:elem-hyperbolic
1. Chứng minh rằng $\tanh x = \sinh x / \cosh x$ thỏa mãn $\tanh' = 1 - \tanh^2$, và tìm các giới hạn của nó tại $\pm\infty$.
2. Tính chính xác $\cosh(\ln 2)$ và $\sinh(\ln 2)$.
3. Tìm đạo hàm của $\operatorname{arsinh} y$ từ @eq:elem-arsinh, và đối chiếu với @thm:inverse-derivative.
:::
