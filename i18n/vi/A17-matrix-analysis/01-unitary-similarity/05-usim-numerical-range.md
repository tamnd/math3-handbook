---
title: Miền giá trị số
source: content/A17-matrix-analysis/01-unitary-similarity/05-usim-numerical-range.md
source_hash: "a3a484f9"
translator: agent
reviewed_by: ""
---

Một ma trận Hermite cho một số thực $\langle x, Ax \rangle$ với mỗi $x$, và số lớn nhất trong các số này trên mặt cầu đơn vị là $\lambda_1(A)$ (@thm:man-courant-fischer). Với một ma trận tổng quát, các số này là số phức, và chúng cùng tạo thành một tập trong mặt phẳng. Tập này chứa các trị riêng, và nó cũng nhìn thấy phần của $A$ mà các trị riêng bỏ sót.

## Định nghĩa và các tính chất đầu tiên

::: definition def:usim-numerical-range (Miền giá trị số) {lean="none: Mathlib không có miền giá trị số"}
[Miền giá trị số]{.idx} của $A \in M_n$ là tập
$$ W(A) = \{ \langle x, Ax \rangle : x \in \mathbb{C}^n, \ \lVert x \rVert = 1 \} . $$
:::

N7 nghiên cứu miền giá trị số của một toán tử trên một không gian Hilbert.

::: proposition prop:usim-range-basic (Các tính chất đầu tiên của miền giá trị số) {lean="none: Mathlib không có miền giá trị số"}
Cho $A \in M_n$. Khi đó:

1. $W(A)$ compact và chứa mọi trị riêng của $A$;
2. $W(U^*AU) = W(A)$ với mọi ma trận unita $U$, và $W(\alpha A + \beta I) = \alpha W(A) + \beta$ với $\alpha, \beta \in \mathbb{C}$;
3. $\{\operatorname{Re} z : z \in W(A)\} = W(H)$, trong đó $H = (A + A^*)/2$;
4. nếu $A$ chuẩn tắc thì $W(A)$ là bao lồi của các trị riêng của $A$.
:::

::: proof
Phần 1. Mặt cầu đơn vị của $\mathbb{C}^n$ compact, và $x \mapsto \langle x, Ax \rangle$ liên tục, nên ảnh compact. Nếu $Ax = \lambda x$ với $\lVert x \rVert = 1$ thì $\langle x, Ax \rangle = \lambda$.

Phần 2. Ánh xạ $x \mapsto Ux$ là một song ánh của mặt cầu đơn vị, và $\langle x, U^*AUx \rangle = \langle Ux, A(Ux) \rangle$. Ngoài ra $\langle x, (\alpha A + \beta I)x \rangle = \alpha\langle x, Ax \rangle + \beta$ với một vectơ đơn vị $x$.

Phần 3. Vì $\langle x, A^*x \rangle = \langle Ax, x \rangle = \overline{\langle x, Ax \rangle}$, ta được $\langle x, Hx \rangle = \operatorname{Re} \langle x, Ax \rangle$.

Phần 4. Viết $A = VDV^*$ với $V$ unita và $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Theo phần 2, $W(A) = W(D)$. Với một vectơ đơn vị $y$, $\langle y, Dy \rangle = \sum_i |y_i|^2 \lambda_i$, và các trọng số $|y_i|^2$ chạy qua mọi dãy số $t_i \ge 0$ có tổng bằng 1. Vậy $W(D)$ là tập các tổ hợp lồi của các $\lambda_i$.
:::

::: example ex:usim-triangle (Một tam giác)
Với $D = \operatorname{diag}(0, 1, i)$, phần 4 cho tam giác đóng có các đỉnh $0$, $1$ và $i$. Điểm $\tfrac{1}{3}(1 + i)$, tức là trọng tâm, đến từ $y = \tfrac{1}{\sqrt 3}(1, 1, 1)$.
:::

::: example ex:usim-nilpotent-disc (Một hình tròn)
Cho $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Với một vectơ đơn vị $x$, $\langle x, Nx \rangle = \overline{x_1}x_2$. Môđun của số này là $|x_1||x_2| \le \tfrac{1}{2}(|x_1|^2 + |x_2|^2) = \tfrac12$, với dấu bằng khi $|x_1| = |x_2|$. Acgumen của nó tùy ý, vì ta có thể nhân $x_2$ với một $e^{i\varphi}$ bất kỳ, và $|x_1||x_2|$ nhận mọi giá trị trong $[0, \tfrac12]$. Vậy $W(N)$ là hình tròn đóng có tâm $0$ và bán kính $\tfrac12$. Trị riêng duy nhất là $0$; hình tròn đến từ phần tử ở trên đường chéo.
:::

## Các đường thẳng tựa

Phần 3 của @prop:usim-range-basic biến một câu hỏi về $W(A)$ thành một câu hỏi về một ma trận Hermite. Trước hết ta quay. Với một số thực $\theta$, đặt
$$ H_\theta = \tfrac{1}{2}\bigl( e^{-i\theta}A + e^{i\theta}A^* \bigr) , $$ {#eq:usim-h-theta}
là phần Hermite của $e^{-i\theta}A$. Khi đó $\operatorname{Re}(e^{-i\theta}\langle x, Ax \rangle) = \langle x, H_\theta x \rangle$.

::: proposition prop:usim-support (Các đường thẳng tựa của miền giá trị số) {lean="none: Mathlib không có miền giá trị số"}
Cho $A \in M_n$ và $\theta \in \mathbb{R}$. Khi đó
$$ \max \{ \operatorname{Re}(e^{-i\theta}z) : z \in W(A) \} = \lambda_1(H_\theta) . $$
Giá trị lớn nhất đạt được tại $z = \langle x, Ax \rangle$ với mỗi vectơ riêng đơn vị $x$ của $H_\theta$ ứng với $\lambda_1(H_\theta)$, và chỉ tại các $x$ như vậy. Vậy đường thẳng $\{ z : \operatorname{Re}(e^{-i\theta}z) = \lambda_1(H_\theta) \}$ cắt $W(A)$, và $W(A)$ nằm về một phía của nó. Với $\theta = 0$, phần thực lớn nhất của $W(A)$ là $\lambda_1\bigl((A + A^*)/2\bigr)$.
:::

::: proof
Viết $H_\theta = \sum_i \mu_i u_iu_i^*$ với một cơ sở trực chuẩn gồm các vectơ riêng $u_i$ và $\mu_1 = \lambda_1(H_\theta) \ge \mu_2 \ge \dots \ge \mu_n$ (@thm:spec-complex). Với một vectơ đơn vị $x$ có các tọa độ $y_i = \langle u_i, x \rangle$,
$$ \operatorname{Re}(e^{-i\theta}\langle x, Ax \rangle) = \langle x, H_\theta x \rangle = \sum_i \mu_i |y_i|^2 \le \mu_1 \sum_i |y_i|^2 = \mu_1 . $$
Dấu bằng xảy ra khi và chỉ khi $y_i = 0$ với mỗi $i$ mà $\mu_i < \mu_1$, tức là khi $x$ là một vectơ riêng của $H_\theta$ ứng với $\mu_1$.
:::

Mỗi góc $\theta$ cho một nửa mặt phẳng chứa $W(A)$, và một điểm của $W(A)$ nằm trên bờ của nó. @fig:usim-support cho thấy tám nửa mặt phẳng như vậy. Các điểm $\langle x_\theta, Ax_\theta \rangle$ nằm trên biên của $W(A)$, và đa giác qua các điểm này với nhiều góc cho thấy hình dạng của nó. Gói `examples/A17/numrange` vẽ một miền giá trị số theo cách này, với phương pháp Jacobi để tìm vectơ riêng ứng với trị riêng lớn nhất của $H_\theta$.

::: figure fig:usim-support {fig=a17-usim-support width=0.7}
Miền giá trị số của $A = \begin{pmatrix} 1 & 2 & 0 \\ 0 & i & 1 \\ 0 & 0 & -1 \end{pmatrix}$ (tô bóng) cùng các đường thẳng tựa của nó với tám góc $\theta = k\pi/4$. Mỗi chấm là điểm $\langle x_\theta, Ax_\theta \rangle$ với vectơ riêng $x_\theta$ của $H_\theta$ ứng với trị riêng lớn nhất. Các vòng tròn nhỏ là các trị riêng $1$, $i$ và $-1$.
:::

## Các ma trận cấp hai

Với $n = 2$, miền giá trị số có một công thức tường minh. Trục nhỏ dưới đây là số $\operatorname{dep}(A)$ của @sec:usim-schur-inequality.

::: proposition prop:usim-ellipse (Định lý miền giá trị số hình elip) {lean="none: Mathlib không có miền giá trị số"}
Cho $A \in M_2$ có các trị riêng $\lambda_1, \lambda_2$, và đặt
$$ c = \bigl( \operatorname{tr} A^*A - |\lambda_1|^2 - |\lambda_2|^2 \bigr)^{1/2} . $$
Khi đó $W(A)$ là hình elip đặc đóng có các tiêu điểm $\lambda_1$ và $\lambda_2$, trục nhỏ có độ dài $c$, và trục lớn có độ dài $\bigl( |\lambda_1 - \lambda_2|^2 + c^2 \bigr)^{1/2}$. Nếu $c = 0$ thì hình elip đặc này là đoạn thẳng từ $\lambda_1$ đến $\lambda_2$, và đoạn này là một điểm khi $\lambda_1 = \lambda_2$.
:::

::: proof
Bước 1. Theo @thm:spec-schur và một phép đồng dạng unita chéo, $A$ đồng dạng unita với $\begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix}$ với $c \ge 0$, và theo @eq:usim-departure, $c$ này là số trong phát biểu. Đặt $m = (\lambda_1 + \lambda_2)/2$ và $\lambda_1 - \lambda_2 = 2re^{i\psi}$ với $r \ge 0$. Sau một phép đồng dạng unita chéo nữa, $e^{-i\psi}(A - mI)$ trở thành $B = \begin{pmatrix} r & c \\ 0 & -r \end{pmatrix}$. Theo @prop:usim-range-basic, $W(A) = m + e^{i\psi}W(B)$, và $z \mapsto m + e^{i\psi}z$ là một phép dời hình biến $\pm r$ thành $\lambda_1, \lambda_2$. Vậy chỉ cần xét $B$.

Bước 2. Với một vectơ đơn vị $x$, đặt $u = |x_1|^2 - |x_2|^2$ và $v + iw = 2\overline{x_1}x_2$ với $u, v, w$ thực. Khi đó $u^2 + v^2 + w^2 = (|x_1|^2 + |x_2|^2)^2 = 1$, và $\langle x, Bx \rangle = ru + \tfrac{c}{2}v + i\,\tfrac{c}{2}w$. Mỗi điểm của mặt cầu đơn vị đến từ một $x$ nào đó: lấy $x = (0, 1)$ nếu $u = -1$, và trong trường hợp còn lại lấy $x_1 = \sqrt{(1 + u)/2}$ và $x_2 = (v + iw)/(2x_1)$. Vậy $W(B)$ là ảnh của mặt cầu đơn vị $S^2$ qua ánh xạ tuyến tính $L(u, v, w) = \bigl( ru + \tfrac{c}{2}v, \tfrac{c}{2}w \bigr)$ vào $\mathbb{R}^2 = \mathbb{C}$.

Bước 3. $L$ có một vectơ $k \ne 0$ trong hạt nhân. Với $p$ thuộc hình cầu đơn vị đóng, theo tính liên tục, $\lVert p + tk \rVert = 1$ với một số thực $t$ nào đó, và $L(p + tk) = L(p)$. Vậy $L(S^2)$ là ảnh của hình cầu.

Bước 4. Cho $c > 0$, $a^2 = r^2 + c^2/4$ và $b = c/2$. Với $(u, v, w)$ thuộc hình cầu, bất đẳng thức Cauchy-Schwarz cho $(ru + bv)^2/a^2 + (bw)^2/b^2 \le u^2 + v^2 + w^2 \le 1$. Ngược lại, nếu $X^2/a^2 + Y^2/b^2 \le 1$ thì $(u, v, w) = \bigl( (X/a^2)r, (X/a^2)b, Y/b \bigr)$ thuộc hình cầu và $L(u, v, w) = (X, Y)$. Vậy $W(B)$ là hình elip đặc có các bán trục $a \ge b$, các tiêu điểm $\pm(a^2 - b^2)^{1/2} = \pm r$, trục nhỏ $2b = c$ và trục lớn $2a = (|\lambda_1 - \lambda_2|^2 + c^2)^{1/2}$. Nếu $c = 0$ thì $L(u, v, w) = (ru, 0)$, và ảnh của hình cầu là đoạn $[-r, r]$.
:::

::: example ex:usim-ellipse-numbers (Một hình elip có các trục nguyên)
Cho $A = \begin{pmatrix} 1 + i & 2 \\ 0 & 2 - i \end{pmatrix}$. Ở đây $\operatorname{tr} A^*A = 2 + 4 + 5 = 11$ và $|\lambda_1|^2 + |\lambda_2|^2 = 2 + 5 = 7$, nên $c = 2$. Các tiêu điểm là $1 + i$ và $2 - i$, cách nhau một khoảng $|{-1} + 2i| = \sqrt 5$. Trục lớn là $\sqrt{5 + 4} = 3$, và trục nhỏ là $2$ (@fig:usim-ellipse). Với ma trận $A$ của @sec:usim-opening, các tiêu điểm là $1$ và $2$, $c = 1$, và trục lớn là $\sqrt 2$.
:::

::: figure fig:usim-ellipse {fig=a17-usim-ellipse width=0.6}
Miền giá trị số của $A = \begin{pmatrix} 1 + i & 2 \\ 0 & 2 - i \end{pmatrix}$, một hình elip đặc có các trị riêng $\lambda_1 = 1 + i$ và $\lambda_2 = 2 - i$ là tiêu điểm. Các đoạn nét đứt là các trục, có độ dài $3$ và $2$. Các chấm xám là $\langle x, Ax \rangle$ với 200 vectơ đơn vị ngẫu nhiên $x$.
:::

## Tính lồi

Tam giác và các hình tròn ở trên đều lồi. Điều này đúng với mọi ma trận.

::: theorem thm:usim-toeplitz-hausdorff (Định lý Toeplitz-Hausdorff) {lean="none: Mathlib không có miền giá trị số"}
Với mọi $A \in M_n$, miền giá trị số $W(A)$ lồi.
:::

**Định lý Toeplitz-Hausdorff** không suy ra ngay từ định nghĩa: mặt cầu đơn vị không lồi, và $x \mapsto \langle x, Ax \rangle$ không tuyến tính. Chứng minh đưa nó về hai chiều, nơi @prop:usim-ellipse đã làm xong công việc.

::: proof
Đặt $p = \langle x, Ax \rangle$ và $q = \langle y, Ay \rangle$ với các vectơ đơn vị $x$ và $y$. Ta chỉ ra rằng đoạn thẳng từ $p$ đến $q$ nằm trong $W(A)$. Nếu $y = e^{i\varphi}x$ với một $\varphi$ nào đó thì $q = p$. Trong trường hợp còn lại, $x$ và $y$ sinh ra một mặt phẳng $S$. Gọi $Q$ là một ma trận cỡ $n \times 2$ có các cột là một cơ sở trực chuẩn của $S$ (@alg:cip-gram-schmidt), và đặt $B = Q^*AQ \in M_2$. Các vectơ đơn vị của $S$ là các vectơ $Q\xi$ với $\lVert \xi \rVert = 1$, và $\langle Q\xi, AQ\xi \rangle = \langle \xi, B\xi \rangle$. Vậy $W(B)$ là tập các giá trị $\langle z, Az \rangle$ với các vectơ đơn vị $z$ của $S$. Do đó $W(B) \subseteq W(A)$, và $p, q \in W(B)$. Theo @prop:usim-ellipse, $W(B)$ là một hình elip đặc hoặc một đoạn thẳng, và cả hai đều lồi. Vậy đoạn thẳng từ $p$ đến $q$ nằm trong $W(B)$, nên nằm trong $W(A)$ (@fig:usim-hausdorff).
:::

::: figure fig:usim-hausdorff {fig=a17-usim-hausdorff width=0.65}
Chứng minh của định lý Toeplitz-Hausdorff cho một ma trận cỡ $3 \times 3$. Hai vectơ đơn vị $x$ và $y$ cho các điểm $p$ và $q$ của $W(A)$ (màu nhạt). Các vectơ đơn vị trong không gian con sinh bởi chúng cho hình elip đặc $W(B)$ (màu đậm), và hình này chứa $p$, $q$ và đoạn thẳng nối chúng.
:::

Ma trận $B = Q^*AQ$ trong chứng minh là [ma trận nén]{.idx} của $A$ lên mặt phẳng $S$. Cùng lập luận đó chỉ ra rằng $W(Q^*AQ) \subseteq W(A)$ với mọi ma trận $Q$ có các cột trực chuẩn.

::: check chk:usim-numerical-range
1. Tìm $W(A)$ với $A = \begin{pmatrix} 2 & 0 \\ 0 & -2 \end{pmatrix}$ và với $A = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$.
2. Tìm phần thực lớn nhất của $W(A)$ với $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$, bằng @prop:usim-support và bằng @prop:usim-ellipse.
3. Cho $A$ có vết bằng $0$. Chỉ ra rằng $0 \in W(A)$.
:::
