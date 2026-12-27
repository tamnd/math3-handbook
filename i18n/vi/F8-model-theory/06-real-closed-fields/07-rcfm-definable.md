---
title: "Tập và hàm định nghĩa được"
source: content/F8-model-theory/06-real-closed-fields/07-rcfm-definable.md
source_hash: "b29144ad"
translator: agent
reviewed_by: ""
---

Định lý Tarski cho ta biết các tập định nghĩa được của một trường đóng thực có dạng như thế nào. Trên đường thẳng, các tập ấy đơn giản, và điều này có những hệ quả mạnh: các hàm định nghĩa được tăng không nhanh hơn các lũy thừa, nên hàm mũ không định nghĩa được. Mỗi mệnh đề của mục này đúng trong mọi trường đóng thực $R$, trừ những chỗ ta nêu rõ $\mathbb{R}$.

## Đường thẳng

::: corollary cor:rcfm-line (Các tập con định nghĩa được của đường thẳng)
Cho $R$ là một trường đóng thực. Mỗi tập con của $R$ định nghĩa được với tham số là một hợp hữu hạn của các điểm và các khoảng mở. Các đầu mút của những khoảng này thuộc $R$ hoặc là $\pm \infty$.
:::

::: proof
Theo @cor:rcfm-tarski-seidenberg, tập đã cho được tạo từ các tập $\{x : f(x) = 0\}$ và $\{x : f(x) > 0\}$ với $f \in R[x]$, bằng các phép hợp hữu hạn, phép giao và phép lấy phần bù. Gọi $c_1 < \dots < c_s$ là các nghiệm của tất cả các đa thức $f \neq 0$ xuất hiện ở đây. Chúng chia $R$ thành các điểm $c_l$ và các khoảng mở $(-\infty, c_1)$, $(c_l, c_{l+1})$, $(c_s, \infty)$. Theo phần 3 của @cor:rcfm-intermediate, mỗi $f$ có dấu không đổi trên mỗi mảnh này. Vậy mỗi tập nói trên là một hợp của các mảnh, và khi lấy hợp, giao và phần bù của những tập như thế, ta lại được các hợp của những mảnh.
:::

Chương 13 nghiên cứu các cấu trúc sắp thứ tự mà các tập con định nghĩa được của đường thẳng có dạng này.

## Bao đóng và phần trong

Trên $R^n$, ta dùng các hộp mở $(a_1, b_1) \times \dots \times (a_n, b_n)$ làm cơ sở của một tôpô. Khi đó bao đóng của một tập $S$ và phần trong $\operatorname{int} S$ của tập ấy được định nghĩa bởi các công thức của $\mathcal{L}_{\mathrm{or}}$, trong đó $S$ đóng vai trò tham số. Chẳng hạn, $x$ thuộc bao đóng của $S$ khi và chỉ khi
$$ \forall \varepsilon \, \bigl( \varepsilon > 0 \rightarrow \exists y \, ( y \in S \wedge \lvert x_1 - y_1 \rvert < \varepsilon \wedge \dots \wedge \lvert x_n - y_n \rvert < \varepsilon ) \bigr) . $$
Ở đây $\lvert u \rvert < \varepsilon$ là cách viết của $-\varepsilon < u \wedge u < \varepsilon$. Nếu $S$ là nửa đại số thì $y \in S$ là một công thức với tham số, và theo @cor:rcfm-tarski-seidenberg, bao đóng là nửa đại số. Phần trong là phần bù của bao đóng của phần bù, nên cũng là nửa đại số.

Ví dụ, trong mỗi trường đóng thực, công thức trên cho $x^2 + y^2 \leq 1$ là bao đóng của $x^2 + y^2 < 1$. Bao đóng của cái bóng ở phần 2 của @ex:rcfm-shadows là hình tròn đóng.

## Sự tăng

Trên $\mathbb{R}$, một đa thức tăng không nhanh hơn một lũy thừa của $x$. Mỗi hàm định nghĩa được cũng có tính chất này.

::: proposition prop:rcfm-growth (Các hàm định nghĩa được tăng không nhanh hơn các lũy thừa)
Cho $R$ là một trường đóng thực, và cho $f : (0, \infty) \to R$ là một hàm có đồ thị định nghĩa được với tham số. Khi đó có một số nguyên $N \geq 1$ và một phần tử $c \in R$ sao cho $\lvert f(x) \rvert \leq x^N$ với mọi $x > c$.
:::

::: proof
Với một đa thức $a \neq 0$ có bậc $e$ và hệ số cao nhất $\lambda$, ta dùng ước lượng sau: với mọi $x$ đủ lớn,
$$ \tfrac{1}{2} \lvert \lambda \rvert \, x^e \leq \lvert a(x) \rvert \leq x^{e+1} . \tag{*} $$
Thật vậy, nếu $s$ là tổng các giá trị tuyệt đối của các hệ số còn lại và $x \geq 1$ thì $\lvert a(x) - \lambda x^e \rvert \leq s x^{e-1}$. Vế phải này không quá $\tfrac{1}{2} \lvert \lambda \rvert x^e$ khi $x \geq 2s / \lvert \lambda \rvert$, và $\lvert a(x) \rvert \leq (\lvert \lambda \rvert + s) x^e \leq x^{e+1}$ khi $x \geq \lvert \lambda \rvert + s$.

Theo @cor:rcfm-tarski-seidenberg, đồ thị $\Gamma$ của $f$ là một hợp hữu hạn của các tập $\{(x, y) : F(x, y) = 0, \, G_1(x, y) > 0, \dots, G_m(x, y) > 0\}$, và ta bỏ các tập rỗng. Trong mỗi tập còn lại, $F$ không phải là đa thức không. Giả sử ngược lại, và lấy một điểm $(x_0, y_0)$ của tập ấy. Các đa thức $G_j(x_0, y)$ theo $y$ là $> 0$ tại $y_0$, nên theo phần 3 của @cor:rcfm-intermediate, chúng là $> 0$ trên một khoảng quanh $y_0$. Khi đó $\Gamma$ chứa nhiều hơn một điểm phía trên $x_0$, vô lý.

Vậy với mỗi $x > 0$, giá trị $y = f(x)$ là nghiệm của một trong hữu hạn đa thức $F_i(x, y) = \sum_{k=0}^{d_i} a_{ik}(x) \, y^k$ với $a_{i d_i} \neq 0$. Nếu $d_i = 0$ thì không có nghiệm nào khi $x$ đủ lớn. Khi $x$ lớn hơn mọi nghiệm của các $a_{i d_i}$, nghiệm $y$ thỏa mãn $\lvert y \rvert < 1 + \sum_{k < d_i} \lvert a_{ik}(x) / a_{i d_i}(x) \rvert$, theo @lem:rcfm-root-bound. Gọi $E$ là bậc lớn nhất của các đa thức $a_{ik}$. Theo $(*)$, với $x$ đủ lớn ta có $\lvert a_{ik}(x) \rvert \leq x^{E+1}$ và $1 / \lvert a_{i d_i}(x) \rvert \leq 2 / \lvert \lambda \rvert \leq x$, với $\lambda$ là hệ số cao nhất của $a_{i d_i}$. Vậy mỗi thương có giá trị tuyệt đối không quá $x^{E+2}$. Gọi $E'$ là số lớn nhất trong các $d_i$. Khi đó $\lvert y \rvert < 1 + E' x^{E+2} \leq x^{E+3}$ khi $x \geq 1 + E'$. Lấy $N = E + 3$ và lấy $c$ lớn hơn mọi cận đã dùng.
:::

Chứng minh này không hề dùng đạo hàm. Chứng minh chỉ dùng hình dạng của đồ thị.

::: example ex:rcfm-not-definable (Các hàm không định nghĩa được)
Các mệnh đề sau nói về trường sắp thứ tự $\mathbb{R}$.

1. Hàm $\exp$ không định nghĩa được với tham số. Với mỗi $N$ và mỗi $x > 0$, ta có $\exp(x) \geq x^{N+1} / (N+1)!$, nên $\exp(x) > x^N$ với mọi $x > (N+1)!$. Điều này mâu thuẫn với @prop:rcfm-growth.
2. Hàm $\log$ trên $(0, \infty)$ không định nghĩa được. Nếu $\log$ định nghĩa được thì $\exp$ cũng định nghĩa được, vì đồ thị của $\exp$ là đồ thị của $\log$ với hai tọa độ đổi chỗ cho nhau.
3. Hàm $\sin$ không định nghĩa được. Nếu $\sin$ định nghĩa được thì tập $\{x : \sin x = 0\} = \pi \mathbb{Z}$ cũng định nghĩa được, mà đây là một tập vô hạn không chứa khoảng nào, trái với @cor:rcfm-line.
:::

Vậy mỗi hàm định nghĩa được là nghiệm của một phương trình đa thức trên từng mảnh, và các hàm của giải tích cần một ngôn ngữ lớn hơn.

::: check chk:rcfm-definable

1. Viết tập $\{x \in R : \exists y \, (y^2 = x^3 - x)\}$ dưới dạng hợp của các điểm và các khoảng.
2. Tìm $N$ và $c$ của @prop:rcfm-growth đối với hàm $f(x) = \sqrt{x^3 + 1}$ trên $(0, \infty)$.
3. Hàm $x \mapsto x^x$ trên $(0, \infty)$ có định nghĩa được trong trường sắp thứ tự $\mathbb{R}$ không?
:::
