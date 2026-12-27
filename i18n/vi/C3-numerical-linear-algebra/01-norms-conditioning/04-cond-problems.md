---
title: Tính điều kiện của một bài toán
source: content/C3-numerical-linear-algebra/01-norms-conditioning/04-cond-problems.md
source_hash: "22671be6"
translator: agent
reviewed_by: ""
---

C1 đã định nghĩa [[relative-condition-number|số điều kiện tương đối]] $\kappa_f(x)$ của một bài toán $f$ tại dữ liệu $x$ (@def:flp-condition-number). Đó là hệ số lớn nhất mà một thay đổi tương đối nhỏ của dữ liệu có thể được phóng đại trong kết quả, trong giới hạn của các thay đổi nhỏ. Với dữ liệu và kết quả là vectơ hoặc ma trận, ta đo các thay đổi bằng chuẩn. Mục này tìm số điều kiện của ba bài toán cơ bản của đại số tuyến tính: tích $Ax$, nghiệm của $Ax = b$, và nghịch đảo.

Trong suốt mục này, $A$ là một ma trận vuông khả nghịch cấp $n$, chuẩn trên $F^n$ được cố định, và chuẩn trên ma trận là chuẩn toán tử của nó. Số điều kiện của $A$ là
$$ \kappa(A) = \lVert A \rVert \, \lVert A^{-1} \rVert , $$ {#eq:cond-kappa}
như trong A1 (@def:condition-number) và A2. Ta viết $\kappa_p(A)$ với chuẩn $p$. Luôn có $\kappa(A) \ge \lVert A A^{-1} \rVert = 1$, và $\kappa(cA) = \kappa(A)$ với $c \ne 0$. Ví dụ: với $A$ có các hàng $(1, 2)$ và $(3, 4)$, $A^{-1}$ có các hàng $(-2, 1)$ và $(1.5, -0.5)$. Vậy $\lVert A \rVert_\infty = 7$, $\lVert A^{-1} \rVert_\infty = 3$ và $\kappa_\infty(A) = 21$. Phép thử `TestInverse` của gói `mat` kiểm tra điều này bằng `mat.Inverse`, hàm giải bằng các nhân tử LU của phép chọn trụ một phần.

## Tích và nghiệm

::: proposition prop:cond-matvec (Tính điều kiện của một tích và của một nghiệm)
Cho $A$ khả nghịch.

1. Số điều kiện của $x \mapsto Ax$ tại $x \ne 0$ là $\lVert A \rVert \, \lVert x \rVert / \lVert Ax \rVert$, và nó không quá $\kappa(A)$.
2. Số điều kiện của $b \mapsto A^{-1} b$ tại $b \ne 0$ là $\lVert A^{-1} \rVert \, \lVert b \rVert / \lVert A^{-1} b \rVert$, và nó không quá $\kappa(A)$.

Trong cả hai trường hợp, cận $\kappa(A)$ đạt được với một dữ liệu nào đó.
:::

::: proof
Ánh xạ $f(x) = Ax$ là tuyến tính, nên $f(x + \Delta x) - f(x) = A \Delta x$, và thương trong @eq:flp-kappa là
$$ \frac{\lVert A \Delta x \rVert / \lVert Ax \rVert}{\lVert \Delta x \rVert / \lVert x \rVert} . $$
Cận trên đúng của nó trên $\Delta x \ne 0$ là $\lVert A \rVert \, \lVert x \rVert / \lVert Ax \rVert$, với các thay đổi ở mọi độ lớn, nên giới hạn trong @eq:flp-kappa là giá trị này. Vì $\lVert x \rVert = \lVert A^{-1} A x \rVert \le \lVert A^{-1} \rVert \, \lVert Ax \rVert$, nó không quá $\kappa(A)$. Đẳng thức xảy ra khi $\lVert A^{-1} w \rVert = \lVert A^{-1} \rVert \, \lVert w \rVert$ với $w = Ax$, và một $w \ne 0$ như vậy tồn tại vì giá trị lớn nhất trong @eq:cond-operator-norm đạt được. Phần 2 là phần 1 cho ma trận $A^{-1}$, vì $\kappa(A^{-1}) = \kappa(A)$.
:::

::: lean prop:cond-matvec
:::

Vậy cùng một số $\kappa(A)$ chặn tính điều kiện của tích và của nghiệm, nhưng với một $x$ hay $b$ cho trước, bài toán có thể có điều kiện tốt hơn nhiều. Với ma trận của @fig:cond-opening và $b = (1, 1)$, nghiệm là $x = (1, 0)$, và số điều kiện của phần 2 là $\lVert A^{-1} \rVert_\infty = (2 + \delta)/\delta$, một nửa của $\kappa_\infty(A)$, như ta đã thấy ở đó.

## Nghịch đảo

Ánh xạ $A \mapsto A^{-1}$ không tuyến tính, nhưng nó có cùng số điều kiện.

::: proposition prop:cond-inverse-condition (Tính điều kiện của nghịch đảo) {lean="none: Mathlib không có số điều kiện tương đối của một ánh xạ, và chuẩn của đạo hàm của phép lấy nghịch đảo cần các ánh xạ hạng một của bài trong mọi chuẩn toán tử"}
Số điều kiện tương đối của $A \mapsto A^{-1}$, với các thay đổi của $A$ và của $A^{-1}$ được đo bằng chuẩn toán tử, là $\kappa(A)$.
:::

::: proof
Cho $E$ là một ma trận với $\lVert A^{-1} \rVert \, \lVert E \rVert < 1$. Theo @lem:man-near-invertible, $A + E$ khả nghịch, và từ $(A + E)^{-1} - A^{-1} = -(A + E)^{-1} E A^{-1}$,
$$ \lVert (A + E)^{-1} - A^{-1} \rVert \le \frac{\lVert A^{-1} \rVert^2 \, \lVert E \rVert}{1 - \lVert A^{-1} \rVert \, \lVert E \rVert} . $$
Chia cho $\lVert A^{-1} \rVert$ và cho $\lVert E \rVert / \lVert A \rVert$. Thương của các thay đổi tương đối không quá $\kappa(A) / (1 - \lVert A^{-1} \rVert \, \lVert E \rVert)$, đại lượng dần tới $\kappa(A)$ khi $E \to 0$.

Với cận dưới, chọn các vectơ đơn vị $v$ và $w$ với $\lVert A^{-1} v \rVert = \lVert A^{-1} w \rVert = \lVert A^{-1} \rVert$, và cho $z$ là một vectơ đối ngẫu của $A^{-1} v$ (@prop:cond-dual-dual), sao cho $z^* A^{-1} v = \lVert A^{-1} \rVert$ và $\lVert z \rVert_D = 1$. Đặt $E = t \, w z^*$ với $t > 0$. Theo @lem:cond-rank-one, $\lVert E \rVert = t$. Bây giờ
$$ A^{-1} E A^{-1} v = t \, A^{-1} w \, (z^* A^{-1} v) = t \lVert A^{-1} \rVert \, A^{-1} w , $$
có chuẩn $t \lVert A^{-1} \rVert^2$. Vì $(A + E)^{-1} E A^{-1} = A^{-1} E A^{-1} - (A + E)^{-1} E A^{-1} E A^{-1}$, và số hạng cuối có chuẩn cỡ $t^2$, nên $\lVert (A + E)^{-1} - A^{-1} \rVert \ge t \lVert A^{-1} \rVert^2 - O(t^2)$. Vậy thương của các thay đổi tương đối dần tới ít nhất $\kappa(A)$ khi $t \to 0$.
:::

## Định lý nhiễu

Một nghiệm tính được của $Ax = b$ cùng lắm là nghiệm đúng của một hệ với $A$ và $b$ đã thay đổi. Định lý nhiễu của A2 (@thm:man-perturbation) chặn sai số của nó. Ta chứng minh lại định lý ở một dạng với một tham số $\varepsilon$ cho độ lớn của cả hai thay đổi, và chỉ ra rằng không thể cải thiện nó.

::: theorem thm:cond-perturbation (Nhiễu của một hệ tuyến tính)
Cho $A$ khả nghịch, $Ax = b$ với $b \ne 0$, và
$$ (A + \Delta A)(x + \Delta x) = b + \Delta b , \qquad \lVert \Delta A \rVert \le \varepsilon \lVert A \rVert , \qquad \lVert \Delta b \rVert \le \varepsilon \lVert b \rVert , $$
với $\varepsilon \kappa(A) < 1$. Khi đó
$$ \frac{\lVert \Delta x \rVert}{\lVert x \rVert} \le \frac{\varepsilon}{1 - \varepsilon \kappa(A)} \Big( \kappa(A) + \frac{\lVert A^{-1} \rVert \, \lVert b \rVert}{\lVert x \rVert} \Big) \le \frac{2 \varepsilon \kappa(A)}{1 - \varepsilon \kappa(A)} . $$ {#eq:cond-perturbation}
Với mọi $A$ và $\varepsilon$ với $\varepsilon \kappa(A) < 1$, có $b$, $\Delta A$ và $\Delta b$ sao cho bất đẳng thức thứ nhất là một đẳng thức.
:::

::: proof
Vì $\lVert A^{-1} \rVert \, \lVert \Delta A \rVert \le \varepsilon \kappa(A) < 1$, ma trận $A + \Delta A$ khả nghịch theo @lem:man-near-invertible, và $\Delta x$ được xác định. Trừ $Ax = b$ khỏi hệ đã thay đổi: $A \Delta x = \Delta b - \Delta A \, x - \Delta A \, \Delta x$. Nhân với $A^{-1}$ và lấy chuẩn:
$$ \lVert \Delta x \rVert \le \lVert A^{-1} \rVert \big( \varepsilon \lVert b \rVert + \varepsilon \lVert A \rVert \, \lVert x \rVert + \varepsilon \lVert A \rVert \, \lVert \Delta x \rVert \big) . $$
Chuyển số hạng cuối sang vế trái: $(1 - \varepsilon \kappa(A)) \lVert \Delta x \rVert \le \varepsilon ( \lVert A^{-1} \rVert \, \lVert b \rVert + \kappa(A) \lVert x \rVert )$. Chia cho $\lVert x \rVert$ và cho $1 - \varepsilon \kappa(A)$. Bất đẳng thức thứ hai đúng vì $\lVert b \rVert = \lVert Ax \rVert \le \lVert A \rVert \, \lVert x \rVert$.

Với đẳng thức, chọn $w$ với $\lVert w \rVert = 1$ và $\lVert A^{-1} w \rVert = \lVert A^{-1} \rVert$, và đặt $b = w$ và $x = A^{-1} w$. Cho $y$ là một vectơ đối ngẫu của $x$, sao cho $y^* x = \lVert x \rVert = \lVert A^{-1} \rVert$ và $\lVert y \rVert_D = 1$. Đặt
$$ \Delta A = -\varepsilon \lVert A \rVert \, w y^* , \qquad \Delta b = \varepsilon w . $$
Theo @lem:cond-rank-one, $\lVert \Delta A \rVert = \varepsilon \lVert A \rVert$, và $\lVert \Delta b \rVert = \varepsilon \lVert b \rVert$. Với một số $c$,
$$ (A + \Delta A)(cx) = c \big( w - \varepsilon \lVert A \rVert \, w \, y^* x \big) = c \big( 1 - \varepsilon \kappa(A) \big) w . $$
Biểu thức này bằng $b + \Delta b = (1 + \varepsilon) w$ với $c = (1 + \varepsilon)/(1 - \varepsilon \kappa(A))$. Vậy $\Delta x = (c - 1) x$, và
$$ \frac{\lVert \Delta x \rVert}{\lVert x \rVert} = c - 1 = \frac{\varepsilon (\kappa(A) + 1)}{1 - \varepsilon \kappa(A)} . $$
Ở đây $\lVert A^{-1} \rVert \, \lVert b \rVert / \lVert x \rVert = 1$, nên đây là cận thứ nhất của @eq:cond-perturbation.
:::

::: lean thm:cond-perturbation
:::

Cận thứ hai là cận của A2 với $\lVert E \rVert / \lVert A \rVert$ và $\lVert e \rVert / \lVert b \rVert$ đều không quá $\varepsilon$. Cận thứ nhất sắc hơn. Hai số hạng của nó tách hai nguồn sai số: $\kappa(A)$ đến từ thay đổi của $A$, còn $\lVert A^{-1} \rVert \, \lVert b \rVert / \lVert x \rVert$, số điều kiện của phần 2 của @prop:cond-matvec, đến từ thay đổi của $b$. Khi chỉ có $b$ thay đổi, số hạng thứ nhất không có mặt.

Hàm `WorstPerturbation` của gói `norms` dựng các thay đổi của chứng minh cho chuẩn $\infty$. Ở đó $w$ là vectơ các dấu của hàng của $A^{-1}$ có chuẩn 1 lớn nhất, và $y$ là vectơ đối ngẫu của $x$ với chuẩn $\infty$. Với $A$ có các hàng $(1, 2)$ và $(3, 4)$, hàng thứ nhất của $A^{-1}$ có chuẩn 1 lớn nhất, nên $w = (-1, 1)$, $x = A^{-1} w = (3, -2)$ và $y = (1, 0)$. Với $\varepsilon = 10^{-3}$, thay đổi tương đối của $x$ là $0.022/0.979 \approx 0.02247$. Phép thử `TestWorstPerturbation` kiểm tra đẳng thức tới sáu chữ số với mười ma trận ngẫu nhiên cấp 4.

@fig:cond-perturbation so sánh cận với các thay đổi ngẫu nhiên, với sai số thường nằm khá dưới cận. Nhưng cận là ước đoán an toàn duy nhất, và độ lớn của nó do $\kappa(A)$ quyết định.

::: figure fig:cond-perturbation {fig=c3-cond-perturbation width=0.8}
Các ma trận cấp 8 với $\kappa_2(A) = 1, 10, \dots, 10^7$ và các vế phải ngẫu nhiên, bị thay đổi một lượng $\varepsilon = 10^{-8}$ theo chuẩn $\infty$. Đồ thị cho thấy $\lVert \Delta x \rVert_\infty / (\varepsilon \lVert x \rVert_\infty)$ theo $\kappa_\infty(A)$. Các thay đổi của chứng minh của @thm:cond-perturbation (chấm) nằm trên đường liền $\kappa$, vì cận của chúng là $\kappa + 1$. 20 thay đổi ngẫu nhiên cho mỗi ma trận (vòng tròn) nằm dưới nó, phần lớn với một hệ số từ 3 đến 100. Đường nét đứt là $2\kappa$, cận thứ hai của @eq:cond-perturbation.
:::

::: check chk:cond-problems
1. Tìm $\kappa_1(A)$ với $A$ có các hàng $(1, 2)$ và $(3, 4)$.
2. Cho $A = \operatorname{diag}(1, 10^{-6})$. Tìm số điều kiện của $b \mapsto A^{-1} b$ tại $b = (1, 0)$ và tại $b = (0, 1)$ theo chuẩn $\infty$.
3. Với $\kappa(A) = 10^4$ và $\varepsilon = 10^{-8}$, @eq:cond-perturbation cho gì về $\lVert \Delta x \rVert / \lVert x \rVert$?
:::
