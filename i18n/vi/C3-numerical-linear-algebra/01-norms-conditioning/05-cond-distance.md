---
title: Khoảng cách tới tập ma trận suy biến
source: content/C3-numerical-linear-algebra/01-norms-conditioning/05-cond-distance.md
source_hash: "a21003ab"
translator: agent
reviewed_by: ""
---

Ma trận của phần mở đầu ở gần một ma trận suy biến: thay đổi phần tử cuối của nó một lượng $10^{-10}$ thì các hàng trở nên bằng nhau. Số điều kiện lớn của nó không phải là ngẫu nhiên. Số điều kiện đo chính xác một ma trận ở gần các ma trận suy biến đến mức nào.

## Định lý Gastinel và Kahan

Với một ma trận khả nghịch $A$ và một chuẩn toán tử, **khoảng cách tới tập ma trận suy biến** của $A$ là
$$ \operatorname{dist}(A) = \min \{ \lVert \Delta A \rVert : A + \Delta A \text{ suy biến} \} , $$ {#eq:cond-distance}
và $\operatorname{dist}(A)/\lVert A \rVert$ là khoảng cách tương đối. Giá trị nhỏ nhất tồn tại, vì các ma trận suy biến tạo thành một tập đóng, và các ma trận với $\lVert \Delta A \rVert \le \lVert A \rVert$ tạo thành một tập đóng và bị chặn, tập này chứa $\Delta A = -A$.

::: theorem thm:cond-gastinel-kahan (Gastinel và Kahan) {lean="none: Mathlib không có khoảng cách tới tập các ma trận suy biến, và chứng minh dựng một ma trận suy biến gần nhất từ các vectơ đối ngẫu trong mọi chuẩn toán tử"}
Cho $A$ khả nghịch. Với mọi chuẩn toán tử
$$ \operatorname{dist}(A) = \frac{1}{\lVert A^{-1} \rVert} , \qquad \frac{\operatorname{dist}(A)}{\lVert A \rVert} = \frac{1}{\kappa(A)} . $$ {#eq:cond-gastinel-kahan}
Một ma trận suy biến gần nhất là $A + \Delta A$ với $\Delta A = -w y^* / \lVert A^{-1} \rVert$, trong đó $\lVert w \rVert = 1$, $\lVert A^{-1} w \rVert = \lVert A^{-1} \rVert$, và $y$ là một vectơ đối ngẫu của $A^{-1} w$.
:::

::: proof
Nếu $\lVert \Delta A \rVert < 1/\lVert A^{-1} \rVert$ thì $\lVert A^{-1} \rVert \, \lVert \Delta A \rVert < 1$, và $A + \Delta A$ khả nghịch theo @lem:man-near-invertible. Vậy $\operatorname{dist}(A) \ge 1/\lVert A^{-1} \rVert$.

Với bất đẳng thức còn lại, cho $w$, $x = A^{-1} w$ và $y$ như trong phát biểu, sao cho $\lVert x \rVert = \lVert A^{-1} \rVert$, $y^* x = \lVert x \rVert$ và $\lVert y \rVert_D = 1$. Vectơ $w$ tồn tại vì giá trị lớn nhất trong @eq:cond-operator-norm đạt được, và $y$ tồn tại theo @prop:cond-dual-dual. Với $\Delta A = -w y^* / \lVert x \rVert$,
$$ (A + \Delta A) x = w - w \, \frac{y^* x}{\lVert x \rVert} = 0 , $$
và $x \ne 0$, nên $A + \Delta A$ suy biến. Theo @lem:cond-rank-one, $\lVert \Delta A \rVert = \lVert w \rVert \, \lVert y \rVert_D / \lVert x \rVert = 1/\lVert A^{-1} \rVert$.
:::

Vậy một ma trận với $\kappa(A) = 10^{10}$ trở thành suy biến sau một thay đổi tương đối $10^{-10}$, và không thay đổi nào nhỏ hơn làm được điều đó. Nếu $\kappa(A) u \ge 1$ thì việc làm tròn các phần tử của $A$ tới độ chính xác kép có thể cho một ma trận suy biến. Một ma trận như vậy là suy biến ở độ chính xác làm việc, và không phương pháp nào phân biệt được nó với một ma trận suy biến.

Ví dụ: với $A$ có các hàng $(1, 2)$ và $(3, 4)$ theo chuẩn $\infty$, $\lVert A^{-1} \rVert_\infty = 3$, và như trong @sec:cond-problems ta lấy $w = (-1, 1)$, $x = (3, -2)$ và $y = (1, 0)$. Khi đó $\Delta A = -\frac13 w y^{\mathsf T}$ có các hàng $(\frac13, 0)$ và $(-\frac13, 0)$, và $A + \Delta A$ có các hàng $(\frac43, 2)$ và $(\frac83, 4)$. Định thức của nó là $\frac{16}{3} - \frac{16}{3} = 0$, và $\lVert \Delta A \rVert_\infty = \frac13$.

## Chuẩn 2

Theo chuẩn 2, $\lVert A^{-1} \rVert_2 = 1/\sigma_n$ theo @eq:svd-inverse, nên $\operatorname{dist}_2(A) = \sigma_n$. Cách dựng của chứng minh cho ma trận suy biến gần nhất của A1. Lấy $w = u_n$, vectơ kỳ dị trái cuối cùng. Khi đó $x = A^{-1} u_n = v_n / \sigma_n$, vectơ đối ngẫu của nó là $y = v_n$, và $\Delta A = -\sigma_n u_n v_n^*$. Đây là ma trận của định lý Eckart và Young (@thm:eckart-young) cho hạng $n - 1$. Bỏ số hạng cuối của phân tích giá trị kỳ dị cho ma trận suy biến gần nhất, theo chuẩn 2 và theo chuẩn Frobenius.

Với ma trận của phần mở đầu với $\delta = 10^{-10}$, các giá trị kỳ dị là $\sigma_1 \approx 2$ và $\sigma_2 \approx 5 \cdot 10^{-11}$. Vậy $\kappa_2(A) \approx 4 \cdot 10^{10}$, và ma trận suy biến gần nhất ở khoảng cách $5 \cdot 10^{-11}$ theo chuẩn 2, một khoảng cách tương đối $2.5 \cdot 10^{-11}$. Phép thử `TestDistance` của gói `norms` kiểm tra $\sigma_2 = 1/\lVert A^{-1} \rVert_2$ với ma trận này, với cả hai vế được tính bằng phương pháp Jacobi của `SingularValues`.

@fig:cond-distance minh họa định lý trong một mặt phẳng các ma trận $2 \times 2$. Mặt phẳng đi qua $A = \operatorname{diag}(2, 0.5)$, và các điểm của nó là $A + s E_1 + t E_2$, trong đó $E_1$ và $E_2$ trực chuẩn với tích trong Frobenius. Vì $\det(A + s E_1 + t E_2) = 2(0.5 + s) - t^2/2$, các ma trận suy biến của mặt phẳng tạo thành một parabol.

::: figure fig:cond-distance {fig=c3-cond-distance width=0.7}
Mặt phẳng các ma trận $A + s E_1 + t E_2$ qua $A = \operatorname{diag}(2, 0.5)$, với $E_1 = e_2 e_2^{\mathsf T}$ và $E_2 = (e_1 e_2^{\mathsf T} + e_2 e_1^{\mathsf T})/\sqrt2$. Các ma trận suy biến của mặt phẳng tạo thành parabol $s = t^2/4 - 0.5$. Hình tròn bán kính $\sigma_2 = 0.5$ tâm $A$ chỉ chạm nó tại đỉnh, ma trận $A - \sigma_2 u_2 v_2^{\mathsf T} = \operatorname{diag}(2, 0)$.
:::

Chương 6 liên hệ số điều kiện và khoảng cách theo cùng cách này cho các trị riêng: một trị riêng với số điều kiện lớn thuộc về một ma trận ở gần một ma trận có trị riêng kép.

::: check chk:cond-distance
1. Tìm khoảng cách theo chuẩn 2 từ $\operatorname{diag}(3, 0.01)$ tới các ma trận suy biến, và một ma trận suy biến gần nhất.
2. Tìm $\operatorname{dist}_\infty(A)$ với $A$ có các hàng $(1, 1)$ và $(1, 2)$.
3. Nếu $\kappa_\infty(A) = 10^{20}$, một chương trình ở độ chính xác kép có thể quyết định $A$ có suy biến hay không không? Giải thích.
:::
