---
title: "Khả nghịch modulo các toán tử compact"
source: content/N24-integral-equations/11-index-theorems/02-gkrn-atkinson.md
source_hash: "126d2ecb"
translator: agent
reviewed_by: ""
---

Để tìm chỉ số của một toán tử từ định nghĩa, ta phải biết hạt nhân và ảnh của nó. Mục này đưa ra một tiêu chuẩn không cần đến cả hai. Một toán tử là toán tử Fredholm khi và chỉ khi nó có một nghịch đảo modulo các toán tử compact.

## Định lý Atkinson

::: theorem thm:gkrn-atkinson (Định lý Atkinson) {lean="none: Mathlib có dạng với một nghịch đảo modulo các toán tử hạng hữu hạn, nhưng không có dạng với các toán tử compact"}
Cho $X$ và $Y$ là các không gian Banach và $A \in B(X, Y)$. Các khẳng định sau tương đương.

1. Toán tử $A$ là một toán tử Fredholm.
2. Có một toán tử $B \in B(Y, X)$ sao cho $I - BA$ và $I - AB$ có hạng hữu hạn.
3. Có các toán tử $B_1, B_2 \in B(Y, X)$ sao cho $I - B_1 A$ và $I - A B_2$ compact.
:::

::: proof
Hai nửa của định lý đã có trong chứng minh của @thm:fred-index-stable. Ta nhắc lại chúng.

*Từ 1 đến 2.* Cho $A$ là một toán tử Fredholm. Ảnh của nó là đóng theo @lem:fred-closed-range. Hạt nhân có một phần bù đóng $X_1$, và ảnh có một phần bù hữu hạn chiều $Y_1$. Khi đó $A$ ánh xạ $X_1$ song ánh lên $\operatorname{ran} A$. Nghịch đảo của ánh xạ này bị chặn (@thm:omap-bounded-inverse). Gọi $Q$ là phép chiếu bị chặn từ $Y$ lên $\operatorname{ran} A$ dọc theo $Y_1$, và đặt $B = (A|_{X_1})^{-1} Q$. Khi đó
$$ BA = I - P_1 , \qquad AB = I - P_2 , $$ {#eq:gkrn-generalized-inverse}
trong đó $P_1$ là phép chiếu lên $\ker A$ dọc theo $X_1$, và $P_2 = I - Q$ là phép chiếu lên $Y_1$ dọc theo $\operatorname{ran} A$. Cả hai đều có hạng hữu hạn, lần lượt là $\dim \ker A$ và $\operatorname{codim} \operatorname{ran} A$.

*Từ 2 đến 3.* Các toán tử hạng hữu hạn là compact.

*Từ 3 đến 1.* Đặt $K_1 = I - B_1 A$ và $K_2 = I - A B_2$. Nếu $Ax = 0$, thì $K_1 x = x$. Vậy $\ker A \subseteq \ker(I - K_1)$, và không gian này hữu hạn chiều theo @thm:fred-riesz. Với ảnh, ta có $\operatorname{ran} A \supseteq \operatorname{ran} (A B_2) = \operatorname{ran} (I - K_2)$, và ảnh sau cùng này có đối chiều hữu hạn theo @prop:fred-solvability.
:::

Sự tương đương này là **định lý Atkinson**. Trong phần 3, hai toán tử $B_1$ và $B_2$ có thể khác nhau, nhưng chúng chỉ sai khác một toán tử compact (@exr:gkrn-two-inverses). Vậy $B_1$ thỏa mãn cả hai điều kiện, và $B_2$ cũng vậy. Trong @sec:siec-regularizer, một toán tử $B$ có tính chất này được gọi là [[regularizer|toán tử chính quy hóa]]. Ở đó ta chỉ cần một nửa của định lý, từ một toán tử chính quy hóa suy ra tính chất Fredholm. Bây giờ ta có chiều ngược lại, và chiều này cho các điều kiện cần. Nếu $A$ là một toán tử Fredholm, thì *có* một $B$ với $BA = I + \text{một toán tử compact}$, và ta có thể thử phương trình này bằng các hàm do ta chọn.

::: corollary cor:gkrn-adjoint (Toán tử liên hợp) {lean="none: dựa trên thm:gkrn-atkinson"}
Cho $H$ là một không gian Hilbert và $A \in B(H)$. Khi đó $A$ là một toán tử Fredholm khi và chỉ khi $A^*$ là một toán tử Fredholm. Trong trường hợp này $\operatorname{codim} \operatorname{ran} A = \dim \ker A^*$ và $\operatorname{ind} A^* = -\operatorname{ind} A$.
:::

::: proof
Nếu $I - BA$ và $I - AB$ compact, thì các toán tử liên hợp $I - A^* B^*$ và $I - B^* A^*$ của chúng cũng compact (@thm:fred-schauder). Vậy $A^*$ là một toán tử Fredholm, và chiều ngược lại suy ra từ $A^{**} = A$. Ảnh của $A$ là đóng, và phần bù trực giao của ảnh là $\ker A^*$. Vậy đối chiều là $\dim \ker A^*$. Điều này cũng đúng khi ta đổi chỗ $A$ và $A^*$. Từ đó ta có dấu trong công thức.
:::

## Đại số Calkin

Cho $H$ là một không gian Hilbert vô hạn chiều, và gọi $\mathcal{K}$ là tập các toán tử compact trên $H$. Đây là một iđêan hai phía đóng của $B(H)$ (@prop:fred-ideal). Vậy ta có thể tính toán với các toán tử và bỏ qua các hiệu compact, giống như ta tính toán với các số nguyên modulo $n$.

::: definition def:gkrn-calkin (Đại số Calkin) {lean="none: Mathlib có thương của một vành định chuẩn theo một iđêan đóng, nhưng không có tên cho đại số này"}
**Đại số Calkin** của $H$ là thương $B(H) / \mathcal{K}$. Ta viết $[A] = A + \mathcal{K}$ cho lớp của $A$. Các phép toán là $[A] + [B] = [A + B]$, $[A][B] = [AB]$ và $[A]^* = [A^*]$, còn chuẩn là chuẩn thương (@def:bsp-quotient-norm)
$$ \lVert [A] \rVert = \inf_{K \in \mathcal{K}} \lVert A + K \rVert . $$ {#eq:gkrn-calkin-norm}
:::

Tích không phụ thuộc vào cách chọn các toán tử, vì $(A + K)(B + L) - AB = AL + KB + KL$ compact. Cũng công thức ấy cho $\lVert [A][B] \rVert \le \lVert A + K \rVert \, \lVert B + L \rVert$ với mọi toán tử compact $K$ và $L$. Vậy $\lVert [A][B] \rVert \le \lVert [A] \rVert \, \lVert [B] \rVert$. Thương là đầy đủ theo @thm:bsp-quotient-banach. Đó là một [[banach-algebra|đại số Banach]] với đơn vị $[I]$. Đơn vị này khác 0, vì $I$ không compact khi số chiều là vô hạn.

::: corollary cor:gkrn-calkin (Toán tử Fredholm và lớp khả nghịch) {lean="none: dựa trên thm:gkrn-atkinson"}
Cho $A \in B(H)$.

1. Toán tử $A$ là một toán tử Fredholm khi và chỉ khi $[A]$ khả nghịch trong đại số Calkin.
2. Chỉ số của một toán tử Fredholm chỉ phụ thuộc vào lớp của nó. Nếu $[A]$ và $[B]$ khả nghịch, thì $\operatorname{ind}(AB) = \operatorname{ind} A + \operatorname{ind} B$.
3. Nếu $s \mapsto A_s$ là một ánh xạ liên tục từ $[0, 1]$ vào $B(H)$ và mỗi $A_s$ là một toán tử Fredholm, thì $\operatorname{ind} A_s$ không phụ thuộc vào $s$.
:::

::: proof
Điều kiện 3 của @thm:gkrn-atkinson nói rằng $[A]$ có một nghịch đảo trái $[B_1]$ và một nghịch đảo phải $[B_2]$. Trong một đại số, khi đó hai nghịch đảo này bằng nhau, và $[A]$ khả nghịch. Đây là phần 1. Phần 2 là @thm:fred-index-stable kết hợp với @prop:fred-index-product. Với phần 3, $\operatorname{ind} A_s$ là hằng địa phương theo @prop:fred-open, và $[0, 1]$ liên thông.
:::

Phần 3 là công cụ của chương này. Để tìm một chỉ số, ta nối toán tử với một toán tử đơn giản bằng một đường gồm các toán tử Fredholm. @fig:gkrn-quotient cho thấy vì sao cách này có thể thành công: chỉ số không đổi trên mỗi dải, và các dải không gặp nhau.

::: figure fig:gkrn-quotient {fig=n24-gkrn-quotient width=0.85}
Phía trên: các toán tử bị chặn, trong một hình mà hai toán tử trên cùng một đường thẳng đứng sai khác nhau một toán tử compact. Các dải màu là các toán tử Fredholm có chỉ số $-1$, 0 và 1. Các dải của những chỉ số khác không được vẽ, và phần màu trắng chứa các toán tử không phải là toán tử Fredholm. Phía dưới: đại số Calkin, trong đó mỗi đường thẳng đứng là một điểm. Các toán tử khả nghịch nằm bên trong dải có chỉ số 0, và chúng không lấp đầy dải này.
:::

::: example ex:gkrn-quotient (Lớp của toán tử dịch)
Với toán tử dịch phải $T(z)$, ta có $T(z^{-1}) T(z) = I$, và $E_0 = I - T(z) T(z^{-1})$ là phép chiếu lên không gian các hàm hằng. Phép chiếu này có hạng 1. Vậy $[T(z)]$ khả nghịch trong đại số Calkin, với nghịch đảo $[T(z^{-1})]$. Chỉ số là $-1$ (@prop:fred-shift-index). Giả sử $T(z) + K$ khả nghịch với một toán tử compact $K$ nào đó. Khi đó chỉ số của nó là 0, trái với phần 2 của hệ quả. Vậy không có thay đổi compact nào làm cho toán tử dịch trở thành khả nghịch, mặc dù lớp của nó khả nghịch.

Toán tử $D$ với $D z^k = \frac{1}{k+1} z^k$ là đơn ánh, và ảnh của nó trù mật. Nhưng $D$ compact, và $[D] = 0$. Vậy $D$ không phải là toán tử Fredholm. Ảnh của $D$ không đóng.
:::

::: pitfall pit:gkrn-index-zero (Chỉ số 0 không có nghĩa là khả nghịch)
Toán tử $I - E_0$ có chỉ số 0, nhưng hạt nhân của nó chứa hàm 1. Nói chung, một toán tử có chỉ số 0 là tổng của một toán tử khả nghịch và một toán tử hạng hữu hạn. Để thấy điều này, ta cộng thêm một toán tử ánh xạ $\ker A$ song ánh lên một phần bù của $\operatorname{ran} A$ và bằng 0 trên một phần bù của $\ker A$. Chỉ số chỉ cho *hiệu* của hai số chiều. Để tìm được chính các số chiều, ta cần thêm thông tin. Với các toán tử Toeplitz, bổ đề Coburn trong @sec:gkrn-spectrum cho ta thông tin đó.
:::

## Phổ cốt yếu

Phổ của một toán tử $A$ là tập mọi $\lambda$ mà $A - \lambda$ không khả nghịch (@def:sptr-spectrum). Tương tự, ta có thể hỏi với những $\lambda$ nào thì lớp $[A] - \lambda$ không khả nghịch. Trong chương này, *phổ cốt yếu* của $A \in B(H)$ là tập đó:
$$ \sigma_{\mathrm{ess}}(A) = \{ \lambda \in \mathbb{C} : [A - \lambda] \text{ không khả nghịch} \} = \{ \lambda \in \mathbb{C} : A - \lambda \text{ không phải là toán tử Fredholm} \} . $$ {#eq:gkrn-essential}
Phổ cốt yếu là tập con của $\sigma(A)$. Nó đóng theo @prop:fred-open, và nó không thay đổi nếu ta cộng một toán tử compact vào $A$. Cuốn N12 nghiên cứu phổ cốt yếu của các toán tử tự liên hợp.

::: remark rem:gkrn-essential (Nhiều nghĩa của một tên gọi)
Trong các tài liệu, tên gọi này được dùng cho nhiều tập khác nhau. Một số tác giả đưa vào tập này cả những $\lambda$ mà $A - \lambda$ là một toán tử Fredholm có chỉ số khác 0. Với các toán tử tự liên hợp, không còn sự khác biệt này nữa. Nếu $A$ tự liên hợp và $A - \lambda$ là một toán tử Fredholm, thì chỉ số của $A - \lambda$ bằng 0. Với $\lambda$ thực, điều này suy ra từ @cor:gkrn-adjoint, còn với các $\lambda$ khác thì toán tử khả nghịch. Với toán tử dịch, hai tập khác nhau. Toán tử $T(z) - \lambda$ là một toán tử Fredholm với mỗi $|\lambda| < 1$, nhưng chỉ số của nó là $-1$ (@exr:gkrn-shift-spectrum).
:::

::: check chk:gkrn-atkinson
1. Cho $P$ là phép chiếu trực giao lên một không gian con đóng $M$ của $H$. Khi nào $P$ là một toán tử Fredholm, và chỉ số của nó là bao nhiêu? Khi đó lớp $[P]$ là gì?
2. Cho $A^2$ là một toán tử Fredholm. Toán tử $A$ có phải là toán tử Fredholm không?
3. Cho $A \in B(H)$, và giả sử $\lVert I - A - K \rVert < 1$ với một toán tử compact $K$. Chỉ ra rằng $A$ là một toán tử Fredholm có chỉ số 0.
:::
