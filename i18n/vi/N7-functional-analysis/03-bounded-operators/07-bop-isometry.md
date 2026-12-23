---
title: Phép đẳng cự và đẳng cấu
source: content/N7-functional-analysis/03-bounded-operators/07-bop-isometry.md
source_hash: "2d246b16"
translator: agent
reviewed_by: ""
---

Các không gian đối ngẫu của Mục 3.4 được tìm ra sai khác một song ánh tuyến tính bảo toàn chuẩn. Một ánh xạ như vậy làm cho hai không gian định chuẩn là như nhau đối với mọi câu hỏi về chuẩn.

::: definition def:bop-isometric-iso (Đẳng cấu đẳng cự)
Cho $X$ và $Y$ là các không gian định chuẩn. Một **đẳng cấu đẳng cự** là một song ánh tuyến tính $U \colon X \to Y$ với $\lVert U x \rVert = \lVert x \rVert$ với mọi $x \in X$. Nếu có một ánh xạ như vậy, thì $X$ và $Y$ là đẳng cự đẳng cấu, và ta viết $X \cong Y$.
:::

::: lean def:bop-isometric-iso
:::

Một đẳng cấu đẳng cự là một đẳng cấu các không gian định chuẩn với các hằng số $a = b = 1$ (@def:bsp-isomorphism). Nó cũng là một phép đẳng cự của các không gian mêtric (@def:ms-isometry), vì $\lVert U x - U x' \rVert = \lVert x - x' \rVert$. Cả $U$ và $U^{-1}$ đều có chuẩn $1$ khi $X \ne \{0\}$. Cho đến giờ ta có
$$ c_0^* \cong \ell^1 , \qquad (\ell^1)^* \cong \ell^\infty , \qquad (\ell^p)^* \cong \ell^q \ \ (1 < p < \infty) , $$
và $C(K)^*$ đẳng cự đẳng cấu với không gian các độ đo Radon có dấu trên $K$.

## $\ell^2$ và $L^2[0, 1]$

Một không gian dãy và một không gian hàm có thể là cùng một không gian Hilbert. Các hàm
$$ u_1 = 1 , \qquad u_{2k} = \sqrt2 \cos(2\pi k x) , \qquad u_{2k+1} = \sqrt2 \sin(2\pi k x) \qquad (k \ge 1) $$
tạo thành một hệ trực chuẩn trong $L^2[0, 1]$. Hệ này đầy đủ, theo tính đầy đủ của hệ lượng giác (@thm:hilb-trig-complete) sau phép đổi biến $t = 2\pi x - \pi$, vì $\cos nt$ và $\sin nt$ là các tổ hợp tuyến tính của $e^{int}$ và $e^{-int}$.

::: example ex:bop-ell2-l2 (Một đẳng cấu đẳng cự của $\ell^2$ lên $L^2[0, 1]$)
Với $a \in \ell^2$, đặt $U a = \sum_{n \ge 1} a_n u_n$. Theo đẳng thức Parseval (@thm:hilb-parseval), chuỗi này hội tụ trong $L^2[0, 1]$ và $\lVert U a \rVert = \lVert a \rVert_2$. Mỗi $f \in L^2[0, 1]$ có dạng $f = \sum_n \langle f, u_n \rangle u_n$, nên $f = U a$ với $a_n = \langle f, u_n \rangle$, và $U$ là toàn ánh. Vậy $U$ là một đẳng cấu đẳng cự, và $\ell^2 \cong L^2[0, 1]$. Với $f(x) = x$, $\langle f, u_1 \rangle = \frac12$, $\langle f, u_{2k} \rangle = 0$ và $\langle f, u_{2k+1} \rangle = -\sqrt2/(2\pi k)$. Khi đó $\lVert a \rVert_2^2 = \frac14 + \sum_k 1/(2\pi^2 k^2) = \frac14 + \frac1{12} = \frac13 = \lVert f \rVert^2$.
:::

Cùng chứng minh đó áp dụng được cho mọi không gian Hilbert khả li có số chiều vô hạn, với một dãy trực chuẩn đầy đủ bất kỳ (@thm:hilb-separable). Qua $U$, mỗi toán tử $T$ trên $L^2[0, 1]$ trở thành toán tử $U^{-1} T U$ trên $\ell^2$, một ma trận vô hạn với các phần tử $\langle T u_j, u_i \rangle$. Một cơ sở khác cho một ma trận khác. Chương 10 chỉ ra rằng các hàm $\sqrt2 \sin(n\pi x)$ cũng tạo thành một hệ trực chuẩn đầy đủ, và trong cơ sở đó $K$ là ma trận đường chéo với các phần tử $1/(n^2 \pi^2)$.

Không gian $L^2[0, 1]$ không đẳng cự đẳng cấu với $L^1[0, 1]$ hay với $C[0, 1]$. Một đẳng cấu đẳng cự bảo toàn tính lồi ngặt, mà $L^2$ có còn hai không gian kia thì không (@prop:bsp-not-strictly-convex).

## Ánh xạ bảo toàn chuẩn nhưng không toàn ánh

Một ánh xạ tuyến tính bảo toàn chuẩn là đơn ánh, nhưng không nhất thiết là toàn ánh. N3 gọi một ánh xạ như vậy là một phép nhúng đẳng cự (@def:ms-isometry).

::: proposition prop:bop-shift-isometry (Phép dịch không là toàn ánh)
1. Cho $X$ là một không gian định chuẩn hữu hạn chiều. Mỗi ánh xạ tuyến tính $T \colon X \to X$ bảo toàn chuẩn là một đẳng cấu đẳng cự.
2. Phép dịch phải $S$ trên $\ell^2$ bảo toàn chuẩn và không là toàn ánh. Hơn nữa $S^* S = I$, và $S S^*$ là phép chiếu trực giao lên không gian con đóng $\{ x : x_1 = 0 \}$.
:::

::: proof
1. Nếu $T x = 0$, thì $\lVert x \rVert = 0$, nên $T$ là đơn ánh. Theo định lý hạng và số khuyết, $T$ là toàn ánh.
2. Mục 3.1 đã chỉ ra rằng $S$ bảo toàn chuẩn, và $e_1$ không nằm trong ảnh của nó. Ngoài ra $S^* S x = x$. Ánh xạ $P = S S^*$ thay $x_1$ bằng $0$, nên $P^2 = P$, ảnh của nó là $\{ x : x_1 = 0 \}$, và $x - P x = x_1 e_1$ trực giao với ảnh đó.
:::

::: lean prop:bop-shift-isometry
:::

Vậy bước chuyển từ hữu hạn chiều sang số chiều vô hạn phá vỡ quy tắc rằng đơn ánh nghĩa là toàn ánh, ngay cả với các ánh xạ bảo toàn chuẩn. Điều tương tự xảy ra trong $L^2[0, 1]$. Ánh xạ $(W f)(x) = \sqrt2 f(2x)$ với $x \le \frac12$, và $(W f)(x) = 0$ với $x > \frac12$, bảo toàn chuẩn, vì $\int_0^{1/2} 2 f(2x)^2 \, dx = \int_0^1 f(t)^2 \, dt$. Ảnh của nó là không gian con gồm các hàm bằng $0$ trên $(\frac12, 1]$.

## Toán tử unita

A2 gọi một toán tử $U$ trên một không gian tích trong phức hữu hạn chiều là unita khi nó bảo toàn tích trong (@def:cip-unitary). Trên một không gian Hilbert $H$, cùng từ này được dùng cho một toán tử $U \in B(H)$ là toàn ánh và bảo toàn tích trong, như trong Chương 2. Với vô hướng thực, một $U$ như vậy còn được gọi là trực giao. Theo đẳng thức phân cực (@prop:cip-polarization), và dạng thực của nó $\langle x, y \rangle = \frac14 (\lVert x + y \rVert^2 - \lVert x - y \rVert^2)$, một ánh xạ tuyến tính bảo toàn tích trong khi và chỉ khi nó bảo toàn chuẩn. Vậy một toán tử unita là một đẳng cấu đẳng cự của $H$ lên chính nó.

::: example ex:bop-unitary (Các toán tử unita trên $L^2[0, 1]$)
Phép phản xạ $(R f)(x) = f(1 - x)$ là unita, và $R^2 = I$. Toán tử $M_g$ là unita khi $|g| = 1$ hầu khắp nơi, chẳng hạn $g = 1$ trên $[0, \frac12)$ và $g = -1$ trên $[\frac12, 1]$. Phép dịch phải $S$ trên $\ell^2$ và ánh xạ $W$ ở trên không là unita, vì chúng không là toàn ánh.
:::

## Từ ma trận đến toán tử

Chương này đã gặp ba sự kiện về ma trận không còn đúng với toán tử. Một toán tử đơn ánh không nhất thiết là toàn ánh. Ảnh của một toán tử không nhất thiết đóng. Một phiếm hàm không nhất thiết bị chặn, và đối ngẫu của một không gian có thể lớn hơn chính không gian đó, như với $C[0, 1]$. Các sự kiện khác vẫn đúng với một chứng minh mới. Chuẩn của $V$ vẫn đạt tại một hàm thử, và nghịch đảo của $I - \lambda V$ vẫn là một chuỗi hình học.

Các Chương 8 đến 10 tiếp tục sự so sánh này. Chương 8 định nghĩa toán tử liên hợp và phổ, và chỉ ra rằng $V$ không có trị riêng. Chương 9 nghiên cứu các toán tử compact như $V$ và $K$, với chúng phần lớn lý thuyết ma trận vẫn đúng. Chương 10 chứng minh định lý phổ cho các toán tử compact tự liên hợp, định lý này chéo hóa $K$.

::: check chk:bop-isometry
1. Chứng minh rằng $(x_1, x_2, \ldots) \mapsto (x_2, x_1, x_4, x_3, \ldots)$ là một toán tử unita trên $\ell^2$.
2. Phép dịch trái $S^*$ có phải là một phép nhúng đẳng cự của $\ell^2$ không?
3. Tìm $\langle f, u_n \rangle$ với $f = \mathbb{1}_{[0, 1/2]}$ và $n = 1, 2, 3$, với hệ $u_n$ của @ex:bop-ell2-l2.
:::
