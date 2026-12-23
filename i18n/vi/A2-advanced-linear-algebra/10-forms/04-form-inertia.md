---
title: Luật quán tính Sylvester
source: content/A2-advanced-linear-algebra/10-forms/04-form-inertia.md
source_hash: "02477c71"
translator: agent
reviewed_by: ""
---

## Ký số

Trên $\mathbb{R}$, @thm:form-orthogonal-basis cho mọi dạng đối xứng một ma trận chéo $\operatorname{diag}(d_1, \dots, d_n)$. Chia $v_k$ cho $\sqrt{|d_k|}$ với mỗi $d_k \neq 0$ làm cho mọi phần tử bằng $1$, $-1$ hoặc $0$. Các cơ sở trực giao khác nhau cho các số $d_k$ khác nhau, như @fig:form-congruence đã cho thấy. Luật Sylvester nói rằng số lượng của mỗi dấu là như nhau trong mọi cơ sở trực giao.

::: definition def:form-signature (Ký số)
Cho $B$ là một dạng song tuyến tính đối xứng trên một không gian thực có số chiều $n$, với một ma trận chéo $\operatorname{diag}(d_1, \dots, d_n)$ trong một cơ sở trực giao nào đó. Cho $n_+$, $n_-$ và $n_0$ đếm các số $d_k$ dương, âm và bằng không. Cặp $(n_+, n_-)$ là **ký số** của $B$, và của dạng toàn phương của nó và ma trận của nó.
:::

::: lean def:form-signature
:::

Định nghĩa này chỉ có nghĩa sau định lý tiếp theo.

::: theorem thm:form-sylvester (Luật quán tính Sylvester)
Cho $Q$ là một dạng toàn phương trên một không gian thực $V$ có số chiều $n$, và cho $v_1, \dots, v_n$ là một cơ sở trực giao với $Q(v_k) = d_k$. Khi đó $n_+$ là số chiều lớn nhất của một không gian con $U$ với $Q(u) > 0$ với mọi $u \neq 0$ trong $U$. Tương tự, $n_-$ là số chiều lớn nhất của một không gian con trên đó $Q$ xác định âm, và $n_0 = \dim \operatorname{rad} B$. Vậy ba số này không phụ thuộc vào cơ sở trực giao.
:::

::: proof
Sắp xếp cơ sở sao cho $d_1, \dots, d_p > 0$ và $d_{p+1}, \dots, d_n \le 0$. Với $u = \sum_k x_kv_k$ ta có $Q(u) = \sum_k d_kx_k^2$. Trên $U = \operatorname{span}(v_1, \dots, v_p)$ số này dương với $u \neq 0$, nên số chiều lớn nhất ít nhất là $p$. Bây giờ cho $W$ là một không gian con trên đó $Q$ xác định dương, và cho $N = \operatorname{span}(v_{p+1}, \dots, v_n)$. Mỗi $u$ trong $N$ có $Q(u) = \sum_{k > p} d_kx_k^2 \le 0$. Vậy $W \cap N = 0$, và
$$ \dim W \le n - \dim N = p . $$
Điều này chứng minh khẳng định cho $n_+$. Áp dụng nó cho $-Q$ để được $n_-$. Trong một cơ sở trực giao, căn được sinh bởi các $v_k$ với $d_k = 0$, nên $n_0 = \dim \operatorname{rad} B$.
:::

::: lean thm:form-sylvester
:::

@fig:form-sylvester vẽ hai cơ sở trực giao cho $x^2 - y^2$. Mỗi cơ sở có một vectơ với $Q > 0$ và một vectơ với $Q < 0$.

::: figure fig:form-sylvester {fig=a2-form-sylvester width=0.6}
Các miền $Q > 0$ (tô màu) và $Q < 0$ (màu xám) của $Q(x, y) = x^2 - y^2$, được chia bởi các đường thẳng đẳng hướng $y = \pm x$. Màu đen: cơ sở chuẩn. Tô màu: cơ sở $w_1 = (2, 1)$, $w_2 = (1, 2)$, trực giao đối với $B$, với $Q(w_1) = 3$ và $Q(w_2) = -3$. Hai vectơ là ảnh gương của nhau qua đường thẳng $y = x$. Mọi cơ sở trực giao đều có một vectơ trong mỗi miền.
:::

::: theorem thm:form-real-classification (Ma trận đối xứng thực sai khác một phép tương đẳng) {lean="none: Mathlib có sự tương đương của một dạng toàn phương thực với một tổng bình phương có trọng số 1, trừ 1 và 0, nhưng không có dạng ma trận sai khác một phép tương đẳng"}
Mọi ma trận đối xứng thực $A$ đều tương đẳng với đúng một ma trận có dạng
$$ \begin{pmatrix} I_{n_+} & & \\ & -I_{n_-} & \\ & & 0 \end{pmatrix} . $$
Vậy hai ma trận đối xứng thực $n \times n$ tương đẳng đúng khi chúng có cùng ký số. Hạng là $n_+ + n_-$.
:::

::: proof
@thm:form-orthogonal-basis và phép co giãn ở trên cho một ma trận như vậy. Hai ma trận như vậy với các ký số khác nhau không tương đẳng theo @thm:form-sylvester. Tương đẳng là một quan hệ tương đương, nên hai ma trận có cùng ký số tương đẳng với cùng một dạng chuẩn, và do đó tương đẳng với nhau.
:::

Vậy các ma trận đối xứng thực $n \times n$ chia thành $(n + 1)(n + 2)/2$ lớp, mỗi lớp ứng với một cặp $(n_+, n_-)$ với $n_+ + n_- \le n$. @fig:form-signature-table vẽ 10 lớp với $n = 3$.

::: figure fig:form-signature-table {fig=a2-form-signature-table width=0.7}
Các lớp dạng toàn phương thực theo ba biến, mỗi ký số là một chấm tại điểm $(n_+, n_-)$. Các chấm trên cùng một đường chéo có cùng hạng $n_+ + n_-$. Tô màu: bốn lớp không suy biến, có hạng 3. Nhãn của mỗi chấm là một dạng thuộc lớp đó, như $x^2 + y^2 - z^2$ với $(2, 1)$.
:::

## Ba cách tính ký số

Định lý phổ cho cách thứ nhất. Một ma trận đối xứng thực $A$ có dạng $A = ODO^{\mathsf T}$ với $O$ trực giao và $D$ là ma trận chéo của các trị riêng (@thm:spectral-real). Vì $O^{\mathsf T} = O^{-1}$, đây cũng là một phép tương đẳng. Vậy $n_+$ và $n_-$ đếm các trị riêng dương và âm, mỗi trị riêng được đếm số lần bằng bội của nó. Ma trận của @ex:form-elimination có các trị riêng $-0.516$, $0.171$ và $11.34$, nên ký số của nó là $(2, 1)$. Các phần tử trụ $1$, $-3$ và $\frac13$ cho cùng câu trả lời, với ít công sức hơn nhiều. Đây là cách thứ hai, và nó không cần căn bậc hai cũng không cần lặp. Số học chính xác trên $\mathbb{Q}$ cho ký số chính xác của một ma trận có các phần tử hữu tỉ.

Hàm Go `Inertia` chạy @alg:form-inertia trên $\mathbb{Q}$ và đếm dấu của các phần tử trụ. Các bài kiểm thử so sánh các số đếm này với dấu của các trị riêng tính bằng phương pháp Jacobi của Chương 9, với các ma trận nguyên ngẫu nhiên cấp tới 12.

Cách thứ ba dùng các định thức con chính góc $D_k = \det A_k$ của các khối $k \times k$ ở góc trên bên trái. Nếu mọi $D_k \neq 0$, không cần sửa, các phần tử trụ là $d_k = D_k/D_{k-1}$ với $D_0 = 1$, và $n_-$ là số lần đổi dấu trong dãy $1, D_1, \dots, D_n$ (@exr:form-jacobi-minors). Khi mọi $D_k > 0$, đây là phép kiểm tra ma trận xác định dương của A1 (@thm:positive-definite-tests). Với $A = \begin{pmatrix} a & 1 \\ 1 & c \end{pmatrix}$ các định thức con là $a$ và $ac - 1$, và @fig:form-signature-regions vẽ ba miền mà chúng cho.

::: figure fig:form-signature-regions {fig=a2-form-signature-regions width=0.6}
Ký số của $ax^2 + 2xy + cy^2$, với ma trận $\begin{pmatrix} a & 1 \\ 1 & c \end{pmatrix}$, như một hàm của $a$ và $c$. Tô màu: $(2, 0)$, xác định dương. Màu xám đậm: $(0, 2)$, xác định âm. Màu trắng: $(1, 1)$. Trên hypebol $ac = 1$ (màu đen) dạng suy biến, với ký số $(1, 0)$ trên nhánh phải và $(0, 1)$ trên nhánh trái.
:::

@fig:form-signature-regions cho thấy ký số không đổi trên các miền ma trận và chỉ thay đổi ở nơi định thức bằng không. Những thay đổi nhỏ ở các phần tử của một dạng không suy biến không làm thay đổi ký số của nó (@exr:form-signature-stable).

::: check chk:form-inertia
Tìm ký số của $Q(x) = x_1^2 + 4x_1x_2 + x_2^2 + 2x_3^2$ bằng phép khử đối xứng, và kiểm tra nó bằng các trị riêng.
:::
