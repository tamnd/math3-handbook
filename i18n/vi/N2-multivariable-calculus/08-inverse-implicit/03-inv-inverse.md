---
title: Định lý hàm ngược
source: content/N2-multivariable-calculus/08-inverse-implicit/03-inv-inverse.md
source_hash: "97c6f7fd"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể chứng minh rằng một ma trận Jacobi khả nghịch cho một ánh xạ ngược địa phương. Ý tưởng của chứng minh gói gọn trong một dòng. Để giải $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ gần $\mathbf{a}$, thay $\mathbf{f}$ bằng xấp xỉ tuyến tính của nó, giải phương trình tuyến tính, rồi sửa sai số. Với $A = D\mathbf{f}(\mathbf{a})$, phương trình $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ tương đương với
$$ \mathbf{x} = \mathbf{x} + A^{-1}\big(\mathbf{y} - \mathbf{f}(\mathbf{x})\big) , $$
vì $A^{-1}$ khả nghịch. Vậy các nghiệm là các điểm bất động của ánh xạ $\boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{x}) = \mathbf{x} + A^{-1}(\mathbf{y} - \mathbf{f}(\mathbf{x}))$. Ma trận Jacobi của nó là $I - A^{-1} D\mathbf{f}(\mathbf{x})$, bằng ma trận không tại $\mathbf{x} = \mathbf{a}$. Gần $\mathbf{a}$ nó nhỏ, và $\boldsymbol{\varphi}_{\mathbf{y}}$ là một ánh xạ co.

## Định lý

::: theorem thm:inverse-function (Định lý hàm ngược)
Cho $U \subseteq \mathbb{R}^n$ mở, cho $\mathbf{f} \colon U \to \mathbb{R}^n$ thuộc lớp $C^1$, và cho $\mathbf{a} \in U$ với $D\mathbf{f}(\mathbf{a})$ khả nghịch. Khi đó có một tập mở $V \subseteq U$ với $\mathbf{a} \in V$ và một tập mở $W$ với $\mathbf{f}(\mathbf{a}) \in W$ sao cho:

1. ánh xạ $\mathbf{f}$ biến $V$ một đối một lên $W$;
2. ánh xạ ngược $\mathbf{g} \colon W \to V$ của $\mathbf{f}$ trên $V$ thuộc lớp $C^1$, và
$$ D\mathbf{g}(\mathbf{y}) = D\mathbf{f}\big(\mathbf{g}(\mathbf{y})\big)^{-1} \quad \text{với mọi } \mathbf{y} \in W . $$ {#eq:inv-ift-derivative}

Vậy $\mathbf{f}$ là một vi phôi địa phương tại $\mathbf{a}$ (@def:local-diffeomorphism).
:::

::: proof
Đặt $A = D\mathbf{f}(\mathbf{a})$ và $\mathbf{b} = \mathbf{f}(\mathbf{a})$. Ta chứng minh định lý qua năm bước.

*Bước 1: một hình cầu mà trên đó $D\mathbf{f}$ luôn gần $A$.* Các phần tử của $D\mathbf{f}(\mathbf{x})$ là các đạo hàm riêng của $\mathbf{f}$, và chúng liên tục. Theo @prop:operator-norm-bound, $\lVert D\mathbf{f}(\mathbf{x}) - A \rVert$ không vượt quá căn bậc hai của tổng bình phương các phần tử của $D\mathbf{f}(\mathbf{x}) - A$, và đại lượng này dần tới $0$ khi $\mathbf{x} \to \mathbf{a}$. Vì $U$ mở, ta có thể chọn $r > 0$ sao cho hình cầu đóng $\bar B = \bar B(\mathbf{a}, r)$ nằm trong $U$ và
$$ \lVert A^{-1} \rVert \, \lVert D\mathbf{f}(\mathbf{x}) - A \rVert \le \tfrac12 \quad \text{với mọi } \mathbf{x} \in \bar B . $$ {#eq:inv-ift-ball}

*Bước 2: giải bằng ánh xạ co.* Với $\mathbf{y}$ thuộc $\mathbb{R}^n$, đặt $\boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{x}) = \mathbf{x} + A^{-1}(\mathbf{y} - \mathbf{f}(\mathbf{x}))$ trên $U$. Ma trận Jacobi của nó là $I - A^{-1}D\mathbf{f}(\mathbf{x}) = A^{-1}\big(A - D\mathbf{f}(\mathbf{x})\big)$, nên theo @eq:inv-ift-ball và @prop:rn-operator-norm-rules,
$$ \lVert D\boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{x}) \rVert \le \lVert A^{-1} \rVert \, \lVert A - D\mathbf{f}(\mathbf{x}) \rVert \le \tfrac12 \quad \text{với } \mathbf{x} \in \bar B . $$
Tâm bị dời đi một đoạn $\boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{a}) - \mathbf{a} = A^{-1}(\mathbf{y} - \mathbf{b})$. Đặt
$$ W = \{ \mathbf{y} \in \mathbb{R}^n : \lVert A^{-1}(\mathbf{y} - \mathbf{b}) \rVert < r/2 \} . $$
Hàm $\mathbf{y} \mapsto \lVert A^{-1}(\mathbf{y} - \mathbf{b}) \rVert$ liên tục, nên $W$ mở (@prop:top-preimages), và $W$ chứa $\mathbf{b}$. Với $\mathbf{y}$ thuộc $W$, @prop:inv-derivative-contraction với $L = \tfrac12$ áp dụng được: ánh xạ $\boldsymbol{\varphi}_{\mathbf{y}}$ có đúng một điểm bất động $\mathbf{x}$ trong $\bar B$. Vậy với mỗi $\mathbf{y}$ thuộc $W$, phương trình $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ có đúng một nghiệm $\mathbf{x}$ trong $\bar B$. Nghiệm này nằm trong hình cầu mở $B(\mathbf{a}, r)$, vì
$$ \lVert \mathbf{x} - \mathbf{a} \rVert \le \lVert \boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{x}) - \boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{a}) \rVert + \lVert \boldsymbol{\varphi}_{\mathbf{y}}(\mathbf{a}) - \mathbf{a} \rVert \le \tfrac12 \lVert \mathbf{x} - \mathbf{a} \rVert + \lVert A^{-1}(\mathbf{y} - \mathbf{b}) \rVert , $$
nên $\lVert \mathbf{x} - \mathbf{a} \rVert \le 2 \lVert A^{-1}(\mathbf{y} - \mathbf{b}) \rVert < r$.

Đặt $V = B(\mathbf{a}, r) \cap \mathbf{f}^{-1}(W)$, tập các điểm $\mathbf{x}$ của hình cầu mở mà $\mathbf{f}(\mathbf{x})$ thuộc $W$. Ánh xạ $\mathbf{f}$ liên tục, nên $V$ mở, và $\mathbf{a}$ thuộc $V$. Mỗi $\mathbf{y}$ thuộc $W$ là $\mathbf{f}(\mathbf{x})$ với một điểm $\mathbf{x}$ của $B(\mathbf{a}, r)$, và điểm này thuộc $V$. Vậy $\mathbf{f}$ biến $V$ lên $W$. Nếu $\mathbf{f}(\mathbf{x}) = \mathbf{f}(\mathbf{x}') = \mathbf{y}$ với $\mathbf{x}, \mathbf{x}'$ thuộc $V$, thì cả hai điểm đều là điểm bất động của $\boldsymbol{\varphi}_{\mathbf{y}}$ trong $\bar B$, nên $\mathbf{x} = \mathbf{x}'$. Điều này chứng minh phần 1. Gọi $\mathbf{g} \colon W \to V$ là ánh xạ ngược.

*Bước 3: ánh xạ ngược là Lipschitz.* Với $\mathbf{x}, \mathbf{x}'$ thuộc $\bar B$, chặn co của $\boldsymbol{\varphi}_{\mathbf{y}}$ (trong đó $\mathbf{y}$ bị triệt tiêu) có dạng
$$ \big\lVert \mathbf{x} - \mathbf{x}' - A^{-1}\big(\mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}')\big) \big\rVert \le \tfrac12 \lVert \mathbf{x} - \mathbf{x}' \rVert . $$
Theo bất đẳng thức tam giác, $\lVert \mathbf{x} - \mathbf{x}' \rVert \le \tfrac12 \lVert \mathbf{x} - \mathbf{x}' \rVert + \lVert A^{-1} \rVert \, \lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}') \rVert$, nên
$$ \lVert \mathbf{x} - \mathbf{x}' \rVert \le 2 \lVert A^{-1} \rVert \, \lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}') \rVert . $$ {#eq:inv-ift-lipschitz}
Với $\mathbf{x} = \mathbf{g}(\mathbf{y})$ và $\mathbf{x}' = \mathbf{g}(\mathbf{y}')$, đây là $\lVert \mathbf{g}(\mathbf{y}) - \mathbf{g}(\mathbf{y}') \rVert \le 2\lVert A^{-1} \rVert \, \lVert \mathbf{y} - \mathbf{y}' \rVert$. Vậy $\mathbf{g}$ liên tục.

*Bước 4: ánh xạ ngược khả vi.* Trước hết, $D\mathbf{f}(\mathbf{x})$ khả nghịch với mỗi $\mathbf{x}$ thuộc $\bar B$. Thật vậy, nếu $D\mathbf{f}(\mathbf{x})\mathbf{h} = \mathbf{0}$, thì $\mathbf{h} = A^{-1}\big(A - D\mathbf{f}(\mathbf{x})\big)\mathbf{h}$, và @eq:inv-ift-ball cho $\lVert \mathbf{h} \rVert \le \tfrac12 \lVert \mathbf{h} \rVert$, nên $\mathbf{h} = \mathbf{0}$. Theo @thm:invertible-matrix, ma trận này khả nghịch.

Bây giờ cố định $\mathbf{y}$ thuộc $W$, đặt $\mathbf{x} = \mathbf{g}(\mathbf{y})$ và $M = D\mathbf{f}(\mathbf{x})$. Với $\mathbf{k} \ne \mathbf{0}$ sao cho $\mathbf{y} + \mathbf{k}$ thuộc $W$, đặt $\mathbf{h} = \mathbf{g}(\mathbf{y} + \mathbf{k}) - \mathbf{x}$. Khi đó $\mathbf{h} \ne \mathbf{0}$, vì $\mathbf{g}$ là đơn ánh, và $\mathbf{f}(\mathbf{x} + \mathbf{h}) = \mathbf{y} + \mathbf{k}$. Vì $\mathbf{f}$ khả vi tại $\mathbf{x}$,
$$ \mathbf{k} = \mathbf{f}(\mathbf{x} + \mathbf{h}) - \mathbf{f}(\mathbf{x}) = M\mathbf{h} + \lVert \mathbf{h} \rVert \, \boldsymbol{\varepsilon}(\mathbf{h}) , $$
trong đó $\boldsymbol{\varepsilon}(\mathbf{h}) \to \mathbf{0}$ khi $\mathbf{h} \to \mathbf{0}$ (@def:total-derivative). Nhân với $M^{-1}$:
$$ \mathbf{g}(\mathbf{y} + \mathbf{k}) - \mathbf{g}(\mathbf{y}) - M^{-1}\mathbf{k} = \mathbf{h} - M^{-1}\mathbf{k} = -\lVert \mathbf{h} \rVert \, M^{-1}\boldsymbol{\varepsilon}(\mathbf{h}) . $$
Theo Bước 3, $\lVert \mathbf{h} \rVert \le 2\lVert A^{-1} \rVert \, \lVert \mathbf{k} \rVert$. Vậy
$$ \frac{\lVert \mathbf{g}(\mathbf{y} + \mathbf{k}) - \mathbf{g}(\mathbf{y}) - M^{-1}\mathbf{k} \rVert}{\lVert \mathbf{k} \rVert} \le 2 \lVert A^{-1} \rVert \, \lVert M^{-1} \rVert \, \lVert \boldsymbol{\varepsilon}(\mathbf{h}) \rVert . $$
Khi $\mathbf{k} \to \mathbf{0}$, theo Bước 3 cũng có $\mathbf{h} \to \mathbf{0}$, và vế phải dần tới $0$. Vậy $\mathbf{g}$ khả vi tại $\mathbf{y}$ với $D\mathbf{g}(\mathbf{y}) = M^{-1} = D\mathbf{f}(\mathbf{g}(\mathbf{y}))^{-1}$. Đây là @eq:inv-ift-derivative.

*Bước 5: ánh xạ ngược thuộc lớp $C^1$.* Theo công thức ma trận nghịch đảo bằng ma trận phụ hợp (@prop:adjugate), mỗi phần tử của $M^{-1}$ là một đa thức của các phần tử của $M$, chia cho $\det M$. Các phần tử của $D\mathbf{f}(\mathbf{g}(\mathbf{y}))$ là các hàm liên tục của $\mathbf{y}$, vì chúng là hợp của các đạo hàm riêng liên tục của $\mathbf{f}$ với ánh xạ liên tục $\mathbf{g}$. Định thức khác không trên $W$. Vậy các phần tử của $D\mathbf{g}(\mathbf{y})$, tức là các đạo hàm riêng của $\mathbf{g}$, liên tục trên $W$, và $\mathbf{g}$ thuộc lớp $C^1$ (@def:class-c1-rn).
:::

::: lean thm:inverse-function
:::

Chứng minh cho nhiều hơn những gì định lý phát biểu. Nó cho kích thước của $W$ theo số $r$ của @eq:inv-ift-ball. Nó cũng cho một phương pháp để tính $\mathbf{g}(\mathbf{y})$: lặp $\boldsymbol{\varphi}_{\mathbf{y}}$ từ $\mathbf{a}$, và mỗi bước giảm sai số ít nhất một nửa. Phương pháp này dùng một ma trận $A^{-1}$ duy nhất trong mọi bước. Phương pháp Newton trong @sec:inv-newton cập nhật ma trận ở mỗi bước và hội tụ nhanh hơn nhiều.

Điều kiện $\mathbf{f}$ thuộc lớp $C^1$ là cần thiết. Trong @exr:inv-not-c1, một hàm một biến khả vi tại mọi điểm, với $f'(0) = 1$, và nó không là đơn ánh trên bất kỳ khoảng nào quanh $0$. Đạo hàm của nó không liên tục tại $0$, nên Bước 1 không thực hiện được.

::: remark rem:inv-ck (Ánh xạ trơn hơn có ánh xạ ngược trơn hơn)
Nếu $\mathbf{f}$ thuộc lớp $C^k$ với một $k \ge 1$ nào đó, thì ánh xạ ngược địa phương $\mathbf{g}$ cũng thuộc lớp $C^k$. Với $k = 1$, đây là định lý. Giả sử điều này đúng với $k - 1 \ge 1$, và cho $\mathbf{f}$ thuộc lớp $C^k$. Khi đó $\mathbf{g}$ thuộc lớp $C^{k-1}$. Theo @eq:inv-ift-derivative, $D\mathbf{g}$ là hợp của ba ánh xạ. Ánh xạ thứ nhất là $\mathbf{g}$, thuộc lớp $C^{k-1}$. Ánh xạ thứ hai là $\mathbf{x} \mapsto D\mathbf{f}(\mathbf{x})$, có các phần tử thuộc lớp $C^{k-1}$. Ánh xạ thứ ba là phép nghịch đảo $M \mapsto M^{-1}$, có các phần tử là thương của các đa thức theo các phần tử của $M$, thuộc lớp $C^\infty$ ở chỗ $\det M \ne 0$. Theo @prop:hder-ck-rules, các phần tử của $D\mathbf{g}$ thuộc lớp $C^{k-1}$, nên $\mathbf{g}$ thuộc lớp $C^k$ (@def:class-ck-rn). Cùng lập luận đó đúng với $k = \infty$.
:::

## Ánh xạ bình phương qua các con số

::: example ex:inv-square-numbers (Căn bậc hai gần một điểm)
Lấy ánh xạ bình phương $\mathbf{f}(x, y) = (x^2 - y^2, 2xy)$ của @ex:inv-square-map tại $\mathbf{a} = (1, 0.5)$, với $\mathbf{b} = \mathbf{f}(\mathbf{a}) = (0.75, 1)$ và
$$ A = D\mathbf{f}(\mathbf{a}) = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}, \qquad \det A = 5, \qquad A^{-1} = \frac15 \begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix} . $$
Theo định lý, có một ánh xạ ngược địa phương $\mathbf{g}$ gần $\mathbf{b}$, và $D\mathbf{g}(\mathbf{b}) = A^{-1}$. Xấp xỉ tuyến tính cho nghiệm của $\mathbf{f}(\mathbf{x}) = (0.8, 1.1)$ là
$$ \mathbf{g}(0.8, 1.1) \approx \mathbf{a} + A^{-1} \begin{bmatrix} 0.05 \\ 0.1 \end{bmatrix} = (1, 0.5) + (0.04, 0.03) = (1.04, 0.53) . $$
Thật vậy $\mathbf{f}(1.04, 0.53) = (0.8007, 1.1024)$, và nghiệm đúng là $(1.0393, 0.5292)$, căn bậc hai có phần thực dương của số phức $0.8 + 1.1i$.

Tập $W$ trong chứng minh lớn đến mức nào? Ma trận $A$ bằng $\sqrt5$ lần một phép quay, nên $\lVert A\mathbf{h} \rVert = \sqrt5 \lVert \mathbf{h} \rVert$ và $\lVert A^{-1} \rVert = 1/\sqrt5$. Với $(s, t) = \mathbf{x} - \mathbf{a}$, ma trận $D\mathbf{f}(\mathbf{x}) - A$ là $\begin{bmatrix} 2s & -2t \\ 2t & 2s \end{bmatrix}$, bằng $2\lVert (s, t) \rVert$ lần một phép quay. Vậy @eq:inv-ift-ball đòi hỏi $2\lVert \mathbf{x} - \mathbf{a} \rVert/\sqrt5 \le \tfrac12$, và $r = \sqrt5/4 \approx 0.559$ thỏa mãn. Khi đó $W$ là tập các $\mathbf{y}$ với $\lVert \mathbf{y} - \mathbf{b} \rVert/\sqrt5 < r/2$, tức là hình tròn bán kính $5/8$ quanh $\mathbf{b}$. Bán kính $r$ bằng một nửa khoảng cách $\lVert \mathbf{a} \rVert \approx 1.118$ từ $\mathbf{a}$ tới gốc tọa độ, nơi $\det D\mathbf{f} = 0$.
:::

::: check chk:inv-inverse
1. Chứng tỏ rằng $\mathbf{f}(x, y) = (x + y^2, \ y + x^2)$ có một ánh xạ ngược địa phương $\mathbf{g}$ gần $\mathbf{f}(0, 0) = (0, 0)$, và tìm $D\mathbf{g}(0, 0)$. Dùng nó để ước lượng nghiệm của $\mathbf{f}(x, y) = (0.01, 0.02)$ gần gốc tọa độ.
2. Trong Bước 2 của chứng minh, vì sao ta cần nghiệm $\mathbf{x}$ nằm trong hình cầu mở $B(\mathbf{a}, r)$, chứ không chỉ trong hình cầu đóng?
:::
