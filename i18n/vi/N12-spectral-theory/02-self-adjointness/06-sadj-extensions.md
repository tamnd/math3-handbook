---
title: "Mở rộng tự liên hợp"
source: content/N12-spectral-theory/02-self-adjointness/06-sadj-extensions.md
source_hash: "da87b6f4"
translator: agent
reviewed_by: ""
---

Cho $A$ đóng và đối xứng. Một toán tử tự liên hợp $B$ với $A \subset B$ là một **mở rộng tự liên hợp** của $A$. Lấy toán tử liên hợp trong $A \subset B = B^*$ cho $B \subset A^*$, nên mọi mở rộng tự liên hợp nằm giữa $A$ và $A^*$, và theo công thức von Neumann, nó là thu hẹp của $A^*$ xuống $D(A)$ cộng với một không gian con của $K_+ \oplus K_-$. Mục này tìm các không gian con thích hợp.

## Dạng biên

Với $y, z \in D(A^*)$, đặt
$$ [y, z] = \langle A^* y, z \rangle - \langle y, A^* z \rangle . $$ {#eq:sadj-boundary-form}
Tên gọi này đến từ các toán tử vi phân, ở đó đây là số hạng biên của một phép tích phân từng phần. Dạng này triệt tiêu nếu $y$ hoặc $z$ nằm trong $D(A)$, theo định nghĩa của $A^*$. Vậy với $y = x + u_+ + u_-$ và $z = x' + v_+ + v_-$ như trong @eq:sadj-von-neumann-formula, chỉ các phần khuyết là đáng kể, và khai triển với $A^* u_\pm = \pm i u_\pm$ cho
$$ [y, z] = 2 i \big( \langle u_-, v_- \rangle - \langle u_+, v_+ \rangle \big) . $$ {#eq:sadj-boundary-form-deficiency}
Cho $B$ là một toán tử với $A \subset B \subset A^*$. Khi đó $B^* \subset A^*$, và một $y \in D(A^*)$ nằm trong $D(B^*)$ khi và chỉ khi $\langle y, B z \rangle = \langle A^* y, z \rangle$ với mọi $z \in D(B)$. Vì $B z = A^* z$, điều này cho
$$ D(B^*) = \{ y \in D(A^*) : [y, z] = 0 \text{ với mọi } z \in D(B) \} , \qquad B^* = A^* \text{ trên } D(B^*) . $$ {#eq:sadj-extension-adjoint}
Nói riêng, $B$ đối xứng khi và chỉ khi $[y, z] = 0$ với mọi $y, z \in D(B)$.

::: theorem thm:sadj-extensions (Định lý mở rộng von Neumann)
Cho $A$ đóng và đối xứng, với các không gian con khuyết $K_\pm$.

1. Với mọi ánh xạ unita $U$ từ $K_+$ lên $K_-$, toán tử $A_U$ với
$$ D(A_U) = \{ x + u + U u : x \in D(A), \ u \in K_+ \} , \qquad A_U(x + u + U u) = A x + i u - i U u , $$
là một mở rộng tự liên hợp của $A$.
2. Mọi mở rộng tự liên hợp của $A$ là $A_U$ với đúng một $U$.
3. $A$ có một mở rộng tự liên hợp khi và chỉ khi $n_+ = n_-$. Nếu $n_+ = n_- = n < \infty$, các mở rộng tự liên hợp của $A$ đúng là các toán tử đối xứng $B$ với $A \subset B$ và $\dim D(B) / D(A) = n$.
:::

Đây là **định lý mở rộng von Neumann**. Số chiều của $K_\pm$ là số chiều Hilbert, tức là lực lượng của một cơ sở trực chuẩn.

::: proof
Phần 1. $A_U$ là thu hẹp của $A^*$ xuống $D(A_U)$, và với $u, v \in K_+$, @eq:sadj-boundary-form-deficiency cho $[u + U u, v + U v] = 2 i (\langle U u, U v \rangle - \langle u, v \rangle) = 0$. Vậy $A_U$ đối xứng. Cho $y = x + u_+ + u_- \in D(A_U^*)$. Theo @eq:sadj-extension-adjoint, với mọi $v \in K_+$, $0 = [y, v + U v] = 2 i \big( \langle u_-, U v \rangle - \langle u_+, v \rangle \big) = 2 i \langle U^{-1} u_- - u_+, v \rangle$, vì $U^{-1} = U^*$. Vậy $u_+ = U^{-1} u_-$, tức là $u_- = U u_+$, và $y \in D(A_U)$. Do đó $A_U^* \subset A_U$, và $A_U$ là tự liên hợp.

Phần 2. Cho $B$ là một mở rộng tự liên hợp. Khi đó $A \subset B \subset A^*$, và vì $D(A) \subset D(B)$, không gian $D(B)$ là $D(A) \oplus M$ với $M = D(B) \cap (K_+ \oplus K_-)$. Với $u_+ + u_- \in M$, $[y, y] = 0$ và @eq:sadj-boundary-form-deficiency cho $\lVert u_+ \rVert = \lVert u_- \rVert$. Vậy $u_+$ xác định $u_-$, và $M$ là đồ thị $\{ u + U u : u \in D_U \}$ của một phép đẳng cự $U$ từ một không gian con $D_U \subset K_+$ vào $K_-$. Nếu $v \in K_+$ trực giao với $D_U$, thì $[v, x + u + U u] = -2 i \langle v, u \rangle = 0$ trên $D(B)$, nên $v \in D(B^*) = D(B)$, tức là $v \in D_U$ với $U v = 0$, và $v = 0$. Theo cùng cách, ảnh của $U$ trù mật trong $K_-$. Miền xác định và ảnh của $U$ đóng, vì $M$ đóng trong $D(A^*)$ và $U$ là đẳng cự. Vậy $U$ là unita từ $K_+$ lên $K_-$, và $B = A_U$. Ánh xạ $U$ được xác định bởi $D(B)$.

Phần 3. Một ánh xạ unita từ $K_+$ lên $K_-$ tồn tại khi và chỉ khi hai không gian có cùng số chiều, nên khẳng định thứ nhất suy ra từ các phần 1 và 2. Cho $n_\pm = n < \infty$. Mỗi $A_U$ có $\dim D(A_U) / D(A) = n$. Đảo lại, cho $B \supset A$ đối xứng với $\dim D(B) / D(A) = n$. Khi đó $B \subset B^* \subset A^*$, và như trong phần 2, không gian $M$ là đồ thị của một phép đẳng cự từ một không gian con $n$ chiều của $K_+$, chính là $K_+$, vào $K_-$. Một phép đẳng cự giữa các không gian có cùng số chiều hữu hạn là unita, nên $B = A_U$.
:::

Nếu $n_+ = n_- = 0$, mở rộng duy nhất là chính $A$, khi đó nó là tự liên hợp. Nếu $n_+ \ne n_-$, không có mở rộng nào. Nếu $n_+ = n_- = n \ge 1$, các mở rộng tự liên hợp lập thành một bản sao của nhóm unita $U(n)$, một đa tạp có số chiều thực $n^2$.

::: example ex:sadj-momentum-extensions (Đường tròn các động lượng)
Với $\bar A_c$ trên $(0, 1)$, $K_+ = \mathbb{C} e^{-x}$ và $K_- = \mathbb{C} e^{x}$ theo @ex:sadj-momentum-indices, và $\lVert e^{x - 1} \rVert = \lVert e^{-x} \rVert$ vì $e^{x - 1} = e^{-(1 - x)}$. Vậy các ánh xạ unita là $U e^{-x} = \alpha e^{x - 1}$ với $|\alpha| = 1$, và $D(A_U) = H^1_0(0, 1) \oplus \mathbb{C} f$ với $f(x) = e^{-x} + \alpha e^{x - 1}$. Bây giờ $f(0) = 1 + \alpha e^{-1}$ và $f(1) = e^{-1} + \alpha$, nên mọi $u \in D(A_U)$ thỏa $u(1) = \beta u(0)$ với $\beta = \frac{\alpha + e^{-1}}{1 + e^{-1} \alpha}$. Với $|\alpha| = 1$ ta có $|\alpha + e^{-1}| = |\bar\alpha(\alpha + e^{-1})| = |1 + e^{-1} \bar \alpha| = |1 + e^{-1} \alpha|$, nên $|\beta| = 1$, và $\alpha \mapsto \beta$ là một song ánh của đường tròn đơn vị (một ánh xạ Möbius giữ nguyên đường tròn). Cả $D(A_U)$ và $D(A_\theta)$ với $e^{i\theta} = \beta$ chứa $H^1_0(0, 1)$ với đối chiều $1$, và $D(A_U) \subset D(A_\theta)$, nên chúng bằng nhau. Do đó các mở rộng tự liên hợp của $A_c$ đúng là các toán tử $A_\theta$ của @sec:sadj-opening, $\theta \in [0, 2\pi)$.

Trên $(0, \infty)$, các chỉ số là $(1, 0)$, và $-i \frac{d}{dx}$ trên $C_c^\infty(0, \infty)$ hoàn toàn không có mở rộng tự liên hợp. Một hạt trên nửa đường thẳng với một bức tường tại $0$ không có đại lượng quan sát động lượng, mặc dù năng lượng $-\frac{d^2}{dx^2}$ của nó thì không gặp trở ngại gì (@exr:sadj-half-line-indices và @sec:sadj-weyl).
:::

## Đạo hàm cấp hai trên một khoảng

Cho $A = -\frac{d^2}{dx^2}$ trên $C_c^\infty(0, 1)$. Theo @lem:sadj-weak-derivative với $m = 2$ và lập luận của @ex:sadj-momentum-adjoint, $A^*$ là $-\frac{d^2}{dx^2}$ trên $H^2(0, 1)$. Mỗi phương trình $-u'' = \pm i u$ có hai nghiệm trơn độc lập, tất cả nằm trong $L^2(0, 1)$, nên các chỉ số là $(2, 2)$, và các mở rộng tự liên hợp lập thành một bản sao của $U(2)$, có số chiều thực $4$. Hai lần tích phân từng phần cho dạng biên với $y, z \in H^2(0, 1)$:
$$ [y, z] = \overline{y(1)} z'(1) - \overline{y'(1)} z(1) - \overline{y(0)} z'(0) + \overline{y'(0)} z(0) . $$ {#eq:sadj-boundary-form-interval}

Cho $\beta(u) = (u(0), u'(0), u(1), u'(1)) \in \mathbb{C}^4$. Các đa thức bậc không quá $3$ nhận mọi giá trị của $\beta$, nên $\beta$ là toàn ánh. Nếu $x \in D(\bar A)$, thì $[z, x] = 0$ với mọi $z \in H^2(0, 1)$, vì $\bar A = A^{**}$; với các đa thức $z$, điều này cho $\beta(x) = 0$. Vì $\dim H^2(0, 1) / D(\bar A) = n_+ + n_- = 4 = \dim H^2(0, 1) / \ker \beta$, ta được $D(\bar A) = \ker \beta$. Theo phần 3 của @thm:sadj-extensions, các mở rộng tự liên hợp là các thu hẹp của $A^*$ xuống $\{ u \in H^2(0, 1) : \beta(u) \in L \}$, trong đó $L \subset \mathbb{C}^4$ là một không gian con $2$ chiều mà trên đó dạng @eq:sadj-boundary-form-interval triệt tiêu. Bốn họ ví dụ:

1. Dirichlet: $u(0) = u(1) = 0$, toán tử $A_D$ của @ex:sadj-dirichlet, với các trị riêng $(k\pi)^2$, $k \ge 1$.
2. Neumann: $u'(0) = u'(1) = 0$, với các trị riêng $(k\pi)^2$, $k \ge 0$, và các hàm riêng $\cos k\pi x$.
3. Tuần hoàn: $u(0) = u(1)$ và $u'(0) = u'(1)$, với các trị riêng $(2\pi k)^2$, mỗi trị riêng có bội $2$ với $k \ge 1$.
4. Robin: $u'(0) = h u(0)$ và $u'(1) = -h u(1)$ với $h$ thực. Dạng @eq:sadj-boundary-form-interval là $-h \overline{y(1)} z(1) + h \overline{y(1)} z(1) - h \overline{y(0)} z(0) + h \overline{y(0)} z(0) = 0$.

Để tìm các trị riêng, lưu ý rằng điều kiện Robin đối xứng qua $x \mapsto 1 - x$, nên có thể lấy các hàm riêng là chẵn hoặc lẻ đối với $\frac{1}{2}$. Với $\lambda = k^2 > 0$, hàm chẵn $\cos k(x - \frac{1}{2})$ và hàm lẻ $\sin k(x - \frac{1}{2})$ thỏa điều kiện đúng khi
$$ F_e(\lambda) = k \sin \tfrac{k}{2} - h \cos \tfrac{k}{2} = 0 , \qquad F_o(\lambda) = \cos \tfrac{k}{2} + \frac{h}{k} \sin \tfrac{k}{2} = 0 . $$ {#eq:sadj-robin-equations}
Với $\lambda = -\kappa^2 < 0$, các hàm $\cosh$ và $\sinh$ cho $F_e = -\kappa \sinh \frac{\kappa}{2} - h \cosh \frac{\kappa}{2}$ và $F_o = \cosh \frac{\kappa}{2} + \frac{h}{\kappa} \sinh \frac{\kappa}{2}$, và tại $\lambda = 0$, $F_e = -h$ và $F_o = 1 + \frac{h}{2}$. Cả hai hàm liên tục theo $\lambda$.

Các trị riêng nằm ở đâu? Với $u$ trong miền xác định, tích phân từng phần cho $\langle u, -u'' \rangle = \int_0^1 |u'|^2 \, dx + h \big( |u(0)|^2 + |u(1)|^2 \big)$, nên với $h \ge 0$ mọi trị riêng đều $\ge 0$. Với $h < 0$, một nghiệm âm $\lambda = -\kappa^2$ có $\kappa = |h| \tanh \frac{\kappa}{2}$ hoặc $\kappa \tanh \frac{\kappa}{2} = |h|$, và cả hai buộc $\kappa < 2 |h| + 2$. Vậy một phép quét từ $-(2|h| + 2)^2$ tìm được mọi trị riêng.

::: algorithm alg:sadj-robin-eigenvalues (Các trị riêng Robin bằng phép chia đôi)
1. đầu vào: tham số $h$, số $n$ các trị riêng, một bước $\delta$ (ta dùng $\delta = 0.01$)
2. cho $L = -1$ nếu $h \ge 0$, và $L = -(2|h| + 2)^2 - 1$ nếu $h < 0$
3. với mỗi hàm $F_e$ và $F_o$ của @eq:sadj-robin-equations, đi qua $\lambda = L, L + \delta, L + 2\delta, \dots$, và khi $F$ đổi dấu trên $[\lambda, \lambda + \delta]$, chia đôi tới độ rộng $10^{-12}$ và giữ lại nghiệm
4. dừng khi mỗi hàm có $n$ nghiệm, và trả về $n$ nghiệm nhỏ nhất theo thứ tự tăng
:::

Hàm `RobinEigenvalues` trong `examples/N12/extensions/extensions.go` thực hiện @alg:sadj-robin-eigenvalues.

Các nghiệm chẵn và các nghiệm lẻ được tìm riêng, nên hai trị riêng gần như trùng nhau, như với $h = -10$, không bị mất. Bảng cho ba trị riêng đầu tiên; @fig:sadj-robin cho thấy chúng khi $h$ chạy trên đường thẳng.

| $h$ | $\lambda_1$ | $\lambda_2$ | $\lambda_3$ |
| --- | --- | --- | --- |
| $-10$ | $-100.0181$ | $-99.9818$ | $15.0716$ |
| $0$ | $0$ | $9.8696$ | $39.4784$ |
| $10$ | $6.9047$ | $28.1677$ | $65.0787$ |
| $100$ | $9.4865$ | $37.9473$ | $85.3867$ |

Khi $h \to \infty$, chúng tăng tới các giá trị Dirichlet $\pi^2$, $4\pi^2$ và $9\pi^2$, và khi $h \to -\infty$, hai trị riêng đầu giảm như $-h^2$ (@exr:sadj-robin-compute).

::: figure fig:sadj-robin {fig=n12-sadj-robin width=0.9}
Ba trị riêng đầu tiên của $-\frac{d^2}{dx^2}$ trên $(0, 1)$ với điều kiện Robin $u'(0) = h u(0)$, $u'(1) = -h u(1)$, vẽ theo $\arctan h$, để toàn bộ đường thẳng các tham số nằm gọn trong hình. Tại $h = 0$, chúng là các giá trị Neumann $0$, $\pi^2$, $4\pi^2$; khi $h \to \infty$, chúng dần tới các giá trị Dirichlet $\pi^2$, $4\pi^2$, $9\pi^2$ (đứt nét); khi $h \to -\infty$, hai trong số chúng giảm tới $-\infty$.
:::

## Lỗi hay gặp

1. Gọi một toán tử là tự liên hợp vì $\langle y, A x \rangle = \langle A y, x \rangle$ trên miền xác định của nó. Đây là tính đối xứng; tính tự liên hợp còn đòi hỏi $D(A^*) = D(A)$, và $A_c$ trên $(0, 1)$ cho thấy khoảng cách giữa hai điều này.
2. Kết luận từ $n_+ = n_-$ rằng mở rộng tự liên hợp là duy nhất. Các chỉ số bằng nhau cho sự tồn tại; tính duy nhất cần $n_+ = n_- = 0$.

::: check chk:sadj-extensions
1. $\alpha$ nào trong @ex:sadj-momentum-extensions cho điều kiện tuần hoàn $u(1) = u(0)$?
2. Chứng minh rằng điều kiện $u(0) = 0$, $u'(1) = 0$ cho một mở rộng tự liên hợp của $-\frac{d^2}{dx^2}$ trên $C_c^\infty(0, 1)$, và tìm các trị riêng của nó.
:::
