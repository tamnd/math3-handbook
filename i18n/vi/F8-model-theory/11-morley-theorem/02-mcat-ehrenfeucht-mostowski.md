---
title: "Mô hình dựng từ các dãy"
source: content/F8-model-theory/11-morley-theorem/02-mcat-ehrenfeucht-mostowski.md
source_hash: "d1fcae7d"
translator: agent
reviewed_by: ""
---

Chương 2 đã tìm được một dãy không phân biệt được trong một mở rộng sơ cấp, với mỗi thứ tự tuyến tính $I$ (@thm:cpct-indiscernibles). Mở rộng chứa dãy ấy có thể lớn và không có dạng nào mà ta biết. Trong mục này, ta thu nhỏ nó về phần do dãy sinh ra. Phần này là một mô hình chỉ khi ngôn ngữ có đủ hàm, nên trước hết ta thêm các hàm.

## Các hàm cho nhân chứng

Một hàm Skolem cho công thức $\varphi(x, y)$ chọn một nhân chứng $y$ cho mỗi $x$ có nhân chứng (@def:lsk-skolem-function). Nếu ta thêm những hàm như vậy cho mọi công thức của $\mathcal{L}$, thì có các công thức mới, và các công thức này cũng cần hàm. Vì thế ta lặp lại bước này $\omega$ lần.

::: definition def:mcat-skolem-expansion (Mở rộng Skolem)
Cho $\mathcal{L}$ là một ngôn ngữ. Đặt $\mathcal{L}_0 = \mathcal{L}$. Ngôn ngữ $\mathcal{L}_{n+1}$ là $\mathcal{L}_n$ cùng với một ký hiệu hàm $k$ ngôi mới $f_\varphi$ cho mỗi $\mathcal{L}_n$-công thức $\varphi(x_1, \dots, x_k, y)$. Với $k = 0$, ký hiệu này là một hằng mới. Gọi $\mathcal{L}^{\mathrm{Sk}}$ là hợp của các ngôn ngữ $\mathcal{L}_n$.

Một **mở rộng Skolem** (Skolem expansion) của một $\mathcal{L}$-cấu trúc $\mathfrak{M}$ là một mở rộng ngôn ngữ $\mathfrak{M}^*$ của $\mathfrak{M}$ lên $\mathcal{L}^{\mathrm{Sk}}$ thỏa mãn *tiên đề Skolem*
$$ \forall x \, \bigl( \exists y \, \varphi(x, y) \to \varphi(x, f_\varphi(x)) \bigr) $$
với mỗi $\mathcal{L}^{\mathrm{Sk}}$-công thức $\varphi(x, y)$.
:::

Mỗi công thức của $\mathcal{L}^{\mathrm{Sk}}$ có hữu hạn ký hiệu, nên nó là một công thức của một $\mathcal{L}_n$ nào đó và có hàm của nó trong $\mathcal{L}_{n+1}$. Với một tập con $X$ của một $\mathcal{L}^{\mathrm{Sk}}$-cấu trúc, ta viết $\langle X \rangle$ cho cấu trúc con sinh bởi $X$. Các phần tử của cấu trúc con này là các giá trị $t(a)$ của các $\mathcal{L}^{\mathrm{Sk}}$-hạng thức $t$ tại các bộ $a$ trong $X$. Nó không bao giờ rỗng, vì $\mathcal{L}^{\mathrm{Sk}}$ có các hằng.

::: lemma lem:mcat-skolem-hull (Các cấu trúc con được sinh ra là sơ cấp)

1. Ta có $\lvert \mathcal{L}^{\mathrm{Sk}} \rvert = \lvert \mathcal{L} \rvert$, và mỗi $\mathcal{L}$-cấu trúc có một mở rộng Skolem.
2. Giả sử $\mathfrak{M}^*$ thỏa mãn các tiên đề Skolem, và cho $X \subseteq M$. Khi đó $\langle X \rangle \preccurlyeq \mathfrak{M}^*$, và $\lvert \langle X \rangle \rvert \leq \lvert X \rvert + \lvert \mathcal{L} \rvert$.
:::

::: proof
1. Ngôn ngữ $\mathcal{L}_{n+1}$ có một ký hiệu mới cho mỗi $\mathcal{L}_n$-công thức, nên $\lvert \mathcal{L}_{n+1} \rvert = \lvert \mathcal{L}_n \rvert$. Hợp của một họ đếm được các ngôn ngữ có cỡ $\lvert \mathcal{L} \rvert \geq \aleph_0$ có cỡ $\lvert \mathcal{L} \rvert$. Cho trước $\mathfrak{M}$. Nếu các ký hiệu của $\mathcal{L}_n$ đã được diễn giải, thì với mỗi $\mathcal{L}_n$-công thức $\varphi(x, y)$ và mỗi $a$, ta chọn $f_\varphi(a)$ là một nhân chứng, nếu có nhân chứng, và là một phần tử tùy ý của $M$ trong trường hợp còn lại. Như vậy các ký hiệu của $\mathcal{L}_{n+1}$ được diễn giải.
2. Ta dùng tiêu chuẩn Tarski-Vaught (@thm:lsk-tarski-vaught). Cho $a$ là một bộ trong $\langle X \rangle$ với $\mathfrak{M}^* \models \exists y \, \varphi(a, y)$. Khi đó $f_\varphi(a)$ là một nhân chứng, theo tiên đề Skolem, và nó thuộc $\langle X \rangle$. Về cỡ, có $\lvert \mathcal{L} \rvert$ hạng thức và nhiều nhất $\lvert X \rvert + \aleph_0$ bộ hữu hạn trong $X$.
:::

Các hàm mới được chọn, chứ không được định nghĩa. Chúng có thể làm cho những tập mới trở thành định nghĩa được (@exr:mcat-skolem-rationals), nên một mở rộng Skolem có thể đánh mất các tính chất tốt của $\mathfrak{M}$. Ta chỉ dùng nó như một công cụ. Nếu hai bộ có cùng $\mathcal{L}^{\mathrm{Sk}}$-kiểu trên một tập, thì chúng có cùng $\mathcal{L}$-kiểu trên tập ấy. Vậy một cận trên cho số các $\mathcal{L}^{\mathrm{Sk}}$-kiểu cũng là một cận trên cho số các $\mathcal{L}$-kiểu.

## Mô hình trên một thứ tự

::: definition def:mcat-em-model (Mô hình Ehrenfeucht-Mostowski)
Cho $I$ là một thứ tự tuyến tính, và cho $\mathfrak{N}^*$ là một $\mathcal{L}^{\mathrm{Sk}}$-cấu trúc thỏa mãn các tiên đề Skolem. Ta gọi $\mathfrak{N}^*$ là một **mô hình Ehrenfeucht-Mostowski** *trên $I$* nếu $N = \langle a_i : i \in I \rangle$ với một dãy $(a_i)_{i \in I}$ gồm các phần tử khác nhau và không phân biệt được trong $\mathfrak{N}^*$ đối với ngôn ngữ $\mathcal{L}^{\mathrm{Sk}}$. Ta dùng cùng tên gọi ấy cho thu hẹp $\mathfrak{N}$ của nó về $\mathcal{L}$.
:::

::: theorem thm:mcat-ehrenfeucht-mostowski (Ehrenfeucht và Mostowski)
Cho $T$ là một tập các $\mathcal{L}$-câu có một mô hình vô hạn, và cho $I$ là một thứ tự tuyến tính.

1. Có một mô hình Ehrenfeucht-Mostowski $\mathfrak{N}^*$ trên $I$ với $\mathfrak{N}^* \models T$.
2. Ta có $\lvert N \rvert \leq \lvert I \rvert + \lvert \mathcal{L} \rvert$. Nếu $\lvert I \rvert \geq \lvert \mathcal{L} \rvert$, thì $\lvert N \rvert = \lvert I \rvert$.
3. Mỗi tự đẳng cấu $\sigma$ của thứ tự $I$ mở rộng được thành đúng một tự đẳng cấu của $\mathfrak{N}^*$ đưa $a_i$ tới $a_{\sigma(i)}$ với mỗi $i \in I$.
:::

::: proof
1. Cho $\mathfrak{M}$ là một mô hình vô hạn của $T$ với một mở rộng Skolem $\mathfrak{M}^*$, và cho $b_0, b_1, b_2, \dots$ là các phần tử khác nhau của $M$. Theo @thm:cpct-indiscernibles, áp dụng cho ngôn ngữ $\mathcal{L}^{\mathrm{Sk}}$ và tập tham số rỗng, có một mở rộng sơ cấp $\mathfrak{N}_1^*$ của $\mathfrak{M}^*$ và một dãy không phân biệt được $(a_i)_{i \in I}$ trong đó. Công thức $x_1 \neq x_2$ đúng với $(b_m, b_n)$ với mọi $m < n$, nên nó đúng với $(a_i, a_j)$ với mọi $i < j$. Vậy các $a_i$ đôi một khác nhau. Đặt $N = \langle a_i : i \in I \rangle$. Theo @lem:mcat-skolem-hull, ta có $\mathfrak{N}^* \preccurlyeq \mathfrak{N}_1^*$. Vậy $\mathfrak{N}^*$ thỏa mãn $T$ và các tiên đề Skolem, và dãy là không phân biệt được trong $\mathfrak{N}^*$.
2. Cận thứ nhất là phần 2 của bổ đề. Các $a_i$ đôi một khác nhau, nên $\lvert N \rvert \geq \lvert I \rvert$.
3. Mỗi phần tử của $N$ có dạng $t(a_{i_1}, \dots, a_{i_n})$ với $i_1 < \dots < i_n$. Ta đưa nó tới $t(a_{\sigma(i_1)}, \dots, a_{\sigma(i_n)})$. Cho $\psi$ là một công thức và lấy các hạng thức có hữu hạn chỉ số. Sau khi thêm các biến giả (dummy variables), mọi hạng thức dùng cùng một bộ tăng $i_1 < \dots < i_n$. Khi đó $\sigma(i_1) < \dots < \sigma(i_n)$, và tính không phân biệt được nói rằng $\psi$ đúng với các giá trị tại các $a_{i_k}$ khi và chỉ khi nó đúng với các giá trị tại các $a_{\sigma(i_k)}$. Với công thức $y_1 = y_2$, điều này cho thấy ánh xạ được xác định tốt và là đơn ánh. Với các công thức khác, nó cho thấy ánh xạ giữ nguyên chân trị của mọi công thức. Ánh xạ này là toàn ánh, vì $\sigma$ là toàn ánh. Một tự đẳng cấu có các giá trị cho trước tại các $a_i$ thì được xác định tại mọi giá trị của các hạng thức.
:::

::: example ex:mcat-dense-terms (Các hạng thức trên một dãy trong một thứ tự trù mật)
Trong $(\mathbb{Q}, <)$, lấy công thức $\varphi(x_1, x_2, y) = (x_1 < y \wedge y < x_2)$. Với $x_1 < x_2$, lấy hàm Skolem là trung điểm $f(x_1, x_2) = (x_1 + x_2)/2$. Mọi phép chọn khác là tùy ý. Bắt đầu với dãy $b_n = 3^n$. Với $m < k < n$, ta có
$$ 3^k \leq 3^{n-1} < \tfrac{1}{2} \cdot 3^n < \tfrac{1}{2} (3^m + 3^n) < 3^n \quad\text{và}\quad \tfrac{1}{2} (3^m + 3^n) < \tfrac{1}{2} (3^k + 3^n) . $$
Vậy các công thức $x_2 < f(x_1, x_3) < x_3$ và $f(x_1, x_3) < f(x_2, x_3)$ đúng với $(b_m, b_k, b_n)$ với mọi $m < k < n$. Theo @thm:cpct-indiscernibles, chúng đúng với $(a_i, a_k, a_j)$ với mọi $i < k < j$ trong $I$. Vậy các điểm mới $f(a_i, a_j)$ với $i < j$ nằm ngay trước $a_j$, ở trên mọi $a_k$ với $k < j$, và theo thứ tự của các chỉ số $i$. @fig:mcat-skolem cho thấy bốn phần tử của dãy. Với $I = \mathbb{Z}$, phép tịnh tiến $i \mapsto i + 1$ mở rộng được thành một tự đẳng cấu, và tự đẳng cấu này đưa $f(a_i, a_j)$ tới $f(a_{i+1}, a_{j+1})$.
:::

::: figure fig:mcat-skolem {fig=f8-mcat-skolem width=0.95}
Bốn phần tử của dãy trong ví dụ và sáu giá trị của $f$ tại các cặp lấy từ chúng. Vị trí trên đường thẳng cho thấy thứ tự của mười điểm, chứ không cho thấy khoảng cách giữa chúng. Mỗi hạng thức được nối với hai đối số của nó. Các hạng thức khác của $\mathcal{L}^{\mathrm{Sk}}$ không được vẽ.
:::

## Ít kiểu trên một thứ tự tốt

Bây giờ cho thứ tự là một thứ tự tốt. Khi đó số các lát cắt của một phần đếm được của nó cũng chỉ là đếm được, và điều này cho ta một cận của số các kiểu.

::: theorem thm:mcat-few-types (Ít kiểu)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được, $W$ là một thứ tự tốt, và $\mathfrak{N}$ là một mô hình Ehrenfeucht-Mostowski trên $W$. Cho $A \subseteq N$ là một tập đếm được và $n \geq 1$. Khi đó số các kiểu khác nhau trên $A$ của các bộ trong $N^n$ chỉ là đếm được, trong $\mathcal{L}^{\mathrm{Sk}}$ và do đó cả trong $\mathcal{L}$.
:::

::: proof
Mỗi phần tử của $A$ là giá trị của một hạng thức tại hữu hạn $a_w$. Vậy có một tập đếm được $X \subseteq W$ với $A \subseteq B = \langle a_x : x \in X \rangle$. Chỉ cần đếm các kiểu trên $B$.

Mỗi $c \in N^n$ có dạng $c = (t_1(a_j), \dots, t_n(a_j))$ với các hạng thức $t_1, \dots, t_n$ và $a_j = (a_{j_1}, \dots, a_{j_m})$, trong đó $j_1 < \dots < j_m$ là các phần tử nào đó của $W$. Ta mô tả vị trí của $j_k$ đối với $X$ bằng dữ liệu sau. Nếu có một $x \in X$ thỏa mãn $x \geq j_k$, ta ghi $x$ nhỏ nhất như vậy, và ta nói rõ $x = j_k$ hay $x > j_k$. Nếu không có $x$ nào như vậy, ta viết $\infty$. Phần tử nhỏ nhất tồn tại, vì $W$ là một thứ tự tốt.

*Dữ liệu xác định kiểu.* Cho $j' = (j'_1 < \dots < j'_m)$ có cùng dữ liệu với $j$. Cho $x \in X$. Dữ liệu quyết định $j_k < x$, $j_k = x$ hay $j_k > x$. Vậy giữa $j'_k$ và $x$ có cùng quan hệ ấy. Cho $e$ là một bộ hữu hạn trong $B$. Bộ này gồm các giá trị của các hạng thức tại $a_{x_1}, \dots, a_{x_r}$ với $x_1, \dots, x_r \in X$. Các chỉ số $j, x_1, \dots, x_r$ và các chỉ số $j', x_1, \dots, x_r$ được sắp theo cùng một mẫu thứ tự. Theo tính không phân biệt được, một công thức đúng với $(a_j, a_{x_1}, \dots, a_{x_r})$ khi và chỉ khi nó đúng với $(a_{j'}, a_{x_1}, \dots, a_{x_r})$. Vậy $c$ và $c' = (t_1(a_{j'}), \dots, t_n(a_{j'}))$ thỏa mãn cùng các công thức có tham số $e$. Do đó chúng có cùng kiểu trên $B$.

*Số các dữ liệu là đếm được.* Ngôn ngữ $\mathcal{L}^{\mathrm{Sk}}$ đếm được, nên số các danh sách hữu hạn gồm các hạng thức là đếm được, và số các giá trị của $m$ cũng vậy. Mỗi $j_k$ có nhiều nhất $2 \lvert X \rvert + 1$ vị trí có thể, và số này đếm được. Vậy số các kiểu trên $B$ là đếm được.
:::

@fig:mcat-few-types cho thấy hai bộ có cùng dữ liệu.

::: figure fig:mcat-few-types {fig=f8-mcat-few-types width=0.95}
Mười bốn phần tử liên tiếp của một thứ tự tốt, trong đó có ba phần tử của $X$. Hai bộ $j$ và $j'$ có cùng các vị trí đối với $X$: thành phần thứ nhất ở dưới $x_1$ và ở trên $x_0$, thành phần thứ hai bằng $x_1$, và thành phần thứ ba ở trên mọi phần tử của $X$. Hình vẽ bỏ qua phần còn lại của thứ tự.
:::

Phần tử $x_1$ cho khoảng trống ngay dưới nó một cái tên. Trong một thứ tự không phải là thứ tự tốt, một khoảng trống có thể không có cái tên nào thuộc loại này. Tập đếm được $\mathbb{Q}$ có $2^{\aleph_0}$ lát cắt trong $\mathbb{R}$, và khi đó có thể có $2^{\aleph_0}$ kiểu (@exr:mcat-continuum-types).

::: check chk:mcat-ehrenfeucht-mostowski

1. Giả sử ta chỉ thêm các hàm Skolem cho các công thức của $\mathcal{L}$, và dừng lại sau bước này. Với những công thức nào thì $\langle X \rangle$ vẫn là một cấu trúc con sơ cấp, và điều đó có thể sai ở đâu?
2. Một mô hình Ehrenfeucht-Mostowski trên số thứ tự $\omega_1$ có cỡ bao nhiêu nếu $\mathcal{L}$ đếm được?
3. Cho $W = \omega_1$ và $X = \{0, 1, 2, \dots\}$, tập các số thứ tự hữu hạn. Một phần tử của $W$ có thể có bao nhiêu vị trí đối với $X$?
4. Chứng minh của @thm:mcat-few-types dùng ở chỗ nào việc $W$ là một thứ tự tốt?
:::
