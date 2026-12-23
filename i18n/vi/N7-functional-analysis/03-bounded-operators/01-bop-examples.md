---
title: Bốn toán tử
source: content/N7-functional-analysis/03-bounded-operators/01-bop-examples.md
source_hash: "54a228c4"
translator: agent
reviewed_by: ""
---

N3 định nghĩa một ánh xạ tuyến tính bị chặn $T \colon X \to Y$ giữa các không gian định chuẩn bằng một cận $\lVert T x \rVert \le C \lVert x \rVert$ (@def:nsp-bounded-operator). Ta cũng gọi nó là một toán tử bị chặn, và viết $B(X, Y)$ cho không gian các ánh xạ này và $B(X)$ cho $B(X, X)$. N3 gọi không gian này là $L(X, Y)$. Mục này định nghĩa bốn toán tử của cuốn sách, và tính chúng trên một vài hàm và dãy.

## Toán tử tích phân

Nhiều toán tử của giải tích nhân một hàm với một hàm hai biến rồi lấy tích phân.

::: definition def:bop-integral-operator (Toán tử tích phân)
Cho $I$ và $J$ là các khoảng, và cho $k$ là một hàm đo được trên $J \times I$. Giả sử với mỗi $f \in L^2(I)$ tích phân
$$ (T_k f)(x) = \int_I k(x, y) \, f(y) \, dy $$
hội tụ tuyệt đối với hầu hết $x \in J$, và $T_k$ là một toán tử bị chặn từ $L^2(I)$ vào $L^2(J)$. Khi đó $T_k$ là **toán tử tích phân** với nhân $k$.
:::

::: lean def:bop-integral-operator
:::

Từ “kernel” có hai nghĩa trong chương này. Nhân của một toán tử tích phân là hàm $k$, còn hạt nhân của một ánh xạ tuyến tính $T$ là không gian con $\ker T = \{ x : T x = 0 \}$. Mục 3.2 chỉ ra rằng mỗi $k \in L^2([0, 1]^2)$ cho một toán tử tích phân trên $L^2[0, 1]$ (@prop:bop-kernel-bound).

::: definition def:bop-volterra (Toán tử Volterra)
**Toán tử Volterra** là toán tử $V$ trên $L^2[0, 1]$ với
$$ (V f)(x) = \int_0^x f(y) \, dy . $$
Nó là toán tử tích phân với nhân $k(x, y) = 1$ khi $y < x$ và $k(x, y) = 0$ khi $y \ge x$.
:::

::: lean def:bop-volterra
:::

Theo bất đẳng thức Cauchy-Schwarz, $|V f(x)| \le \sqrt{x} \, \lVert f \rVert$, nên $V f$ là một hàm liên tục với $V f(0) = 0$. Mỗi lần tác động $V$ nâng bậc của một lũy thừa lên một:
$$ V 1 = x , \qquad V^2 1 = \frac{x^2}{2} , \qquad V^n 1 = \frac{x^n}{n!} . $$
Các hàm $V^n 1$ dần về $0$ nhanh hơn $\lambda^n$ với mọi $\lambda > 0$. Mục 3.3 chỉ ra rằng sự suy giảm này đúng cho $V^n f$ với mọi $f$, và dùng nó để nghịch đảo $I - V$.

Toán tử của sợi dây là toán tử tích phân $K$ trên $L^2[0, 1]$ với nhân
$$ k(x, y) = \min(x, y) - x y = \begin{cases} y (1 - x), & y \le x, \\ x (1 - y), & y > x . \end{cases} $$
Nhân này bằng $0$ trên các cạnh của hình vuông, đối xứng, và lớn nhất tại điểm $(\frac12, \frac12)$, nơi nó bằng $\frac14$. @fig:bop-kernel cho thấy các đường mức của nó. Mỗi đường mức gồm hai cung hyperbol, $y (1 - x) = c$ phía dưới đường chéo và $x (1 - y) = c$ phía trên đường chéo.

::: figure fig:bop-kernel {fig=n7-bop-kernel width=0.6}
Các đường mức $\min(x, y) - x y = c$ của nhân của $K$ trên hình vuông đơn vị, với $c = 0.02, 0.06, \dots, 0.22$. Nhân lớn nhất tại $(\frac12, \frac12)$, bằng $0$ trên các cạnh, và có một sống dọc theo đường chéo.
:::

Với $f$ liên tục, hàm $u = K f$ là
$$ u(x) = (1 - x) \int_0^x y \, f(y) \, dy + x \int_x^1 (1 - y) \, f(y) \, dy . $$
Khi đó $u(0) = u(1) = 0$. Lấy đạo hàm hai lần. Các số hạng sinh ra từ cận biến thiên triệt tiêu nhau trong $u'$, và $u''(x) = -x f(x) - (1 - x) f(x) = -f(x)$. Vậy $u = K f$ giải $-u'' = f$ với $u(0) = u(1) = 0$, bài toán của sợi dây. Với $f = 1$, $K 1 = x (1 - x)/2$.

## Phép dịch và phép nhân

Các toán tử đơn giản nhất trên dãy di chuyển các số hạng.

::: definition def:bop-shift (Toán tử dịch)
Cho $1 \le p \le \infty$. Toán tử **dịch phải** $S$ và toán tử **dịch trái** $S^*$ trên $\ell^p$ là
$$ S (x_1, x_2, x_3, \ldots) = (0, x_1, x_2, \ldots) , \qquad S^* (x_1, x_2, x_3, \ldots) = (x_2, x_3, x_4, \ldots) . $$
Mỗi toán tử đó là một **toán tử dịch**.
:::

::: lean def:bop-shift
:::

Phép dịch phải bảo toàn chuẩn, $\lVert S x \rVert_p = \lVert x \rVert_p$, còn phép dịch trái chỉ có thể làm chuẩn nhỏ đi. Hai ánh xạ này không phải là nghịch đảo của nhau. $S^* S = I$, nhưng $S S^* x = (0, x_2, x_3, \ldots)$ thay số hạng đầu bằng $0$. Trong $\ell^2$ các tổng $\langle S x, y \rangle = \sum_k x_k y_{k+1} = \langle x, S^* y \rangle$ cho thấy $S^*$ là toán tử liên hợp của $S$, như với một ma trận trong A2 (@def:cip-adjoint). Điều này giải thích tên gọi.

::: example ex:bop-shift-geometric (Một dãy và các phép dịch của nó)
Cho $x = (1, \frac12, \frac14, \ldots)$, với $x_k = 2^{1-k}$. Khi đó $S x = (0, 1, \frac12, \ldots)$ và $S^* x = (\frac12, \frac14, \ldots) = \frac12 x$. Vậy $x$ là một vectơ riêng của $S^*$ với trị riêng $\frac12$. Trong $\ell^2$, $\lVert x \rVert_2^2 = \sum_{k \ge 0} 4^{-k} = \frac43$. @fig:bop-shift biểu diễn $x$, $S x$ và $S^* x$ bằng các cột.
:::

::: figure fig:bop-shift {fig=n7-bop-shift width=0.8}
Dãy $x_k = 2^{1-k}$ biểu diễn bằng các cột tại $k = 1, \dots, 8$, cùng phép dịch phải $S x$ và phép dịch trái $S^* x$ của nó. Phép dịch phải đặt $0$ lên đầu. Phép dịch trái bỏ số hạng đầu, và ở đây nó chia đôi dãy.
:::

::: definition def:bop-multiplication (Toán tử nhân)
Cho $g \in L^\infty[0, 1]$. **Toán tử nhân** $M_g$ trên $L^2[0, 1]$ là $(M_g f)(x) = g(x) f(x)$. Ta viết $M$ cho $M_g$ với $g(x) = x$.
:::

::: lean def:bop-multiplication
:::

Vì $|g f| \le \lVert g \rVert_\infty |f|$ hầu khắp nơi (@def:lsp-ess-sup), $\lVert M_g f \rVert \le \lVert g \rVert_\infty \lVert f \rVert$, và $M_g$ bị chặn. Một toán tử nhân là bản tương tự của một ma trận đường chéo, với các giá trị $g(x)$ thay cho các phần tử đường chéo.

## Các câu hỏi của chương này

Bốn toán tử này đặt ra năm câu hỏi, và mỗi mục trả lời một câu.

1. Chuẩn của mỗi toán tử là bao nhiêu? Mục 3.2 tìm chuẩn của $S$, $M$, $V$ và $K$, và đưa ra phép thử Schur cho các toán tử tích phân.
2. Khi nào một phương trình $T f = g$ có đúng một nghiệm, với $f$ bị chặn bởi $g$? Mục 3.3 nghịch đảo $I - \lambda V$.
3. Một phiếm hàm tuyến tính bị chặn trông như thế nào? Các Mục 3.4 và 3.5 trả lời câu hỏi này cho $\ell^p$, $c_0$ và $C[0, 1]$.
4. Ảnh của một toán tử có đóng không? Mục 3.6 chỉ ra rằng ảnh của $V$ và của $M$ không đóng.
5. Khi nào hai không gian định chuẩn là như nhau? Mục 3.7 chỉ ra rằng $\ell^2$ và $L^2[0, 1]$ là như nhau.

::: check chk:bop-examples
1. Tìm $V x^2$, $M x^2$ và $K x^2$.
2. Tìm $S^* S x$ và $S S^* x$ với $x = (1, 2, 3, 0, 0, \ldots)$.
3. Chứng minh rằng $V f$ liên tục với mỗi $f \in L^2[0, 1]$, và $|V f(x) - V f(y)| \le \sqrt{|x - y|} \, \lVert f \rVert$.
:::
