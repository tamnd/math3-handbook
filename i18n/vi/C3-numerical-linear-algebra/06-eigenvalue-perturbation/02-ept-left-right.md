---
title: Vectơ riêng trái và phải
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/02-ept-left-right.md
source_hash: "a53cf043"
translator: agent
reviewed_by: ""
---

Trong chương này, $A$ là một ma trận phức $n \times n$, $x^{*}$ là chuyển vị liên hợp, và $\lVert \cdot \rVert$ là chuẩn 2.

## Vectơ riêng trái

::: definition def:ept-left-eigenvector (Vectơ riêng trái)
Một **vectơ riêng trái** của $A$ ứng với trị riêng $\lambda$ là một $y \in \mathbb{C}^n$ khác không với $y^{*} A = \lambda y^{*}$. Một cách tương đương, $A^{*} y = \bar{\lambda} y$.
:::

::: lean def:ept-left-eigenvector
:::

Khi đó một vectơ riêng thông thường được gọi là một vectơ riêng phải. Mọi trị riêng đều có vectơ riêng trái, vì $A^{*}$ có các trị riêng liên hợp.

Một vectơ riêng trái và một vectơ riêng phải của hai trị riêng khác nhau thì trực giao: nếu $y^{*} A = \lambda y^{*}$ và $A x = \mu x$ thì $\lambda y^{*} x = y^{*} A x = \mu y^{*} x$. Với $A = V \Lambda V^{-1}$, các hàng của $V^{-1}$ là các vectơ riêng trái với $y_i^{*} x_i = 1$.

Với một trị riêng đơn, $y^{*} x \ne 0$. Để thấy điều này, lấy một vectơ riêng phải đơn vị $x$ và một ma trận unita $Q = [x, Q_2]$. Khi đó
$$ Q^{*} A Q = \begin{pmatrix} \lambda & w^{*} \\ 0 & B \end{pmatrix} , \qquad w^{*} = x^{*} A Q_2 , \quad B = Q_2^{*} A Q_2 . $$ {#eq:ept-block}
Khi $\lambda$ đơn, $\lambda I - B$ khả nghịch, và $(1, w^{*} (\lambda I - B)^{-1})$ là một vectơ riêng trái của ma trận khối. Trở về cơ sở ban đầu,
$$ y = x + Q_2 (\lambda I - B)^{-*} w , \qquad y^{*} x = 1 . $$ {#eq:ept-left-formula}
Ngược lại, với một trị riêng bội chỉ có một khối Jordan, $y^{*} x = 0$ (@exr:ept-kappa-2x2).

## Số điều kiện của một trị riêng đơn

C1 đã định nghĩa [[eigenvalue-condition-number|số điều kiện]] của một trị riêng đơn là $\kappa(\lambda) = \lVert y \rVert \lVert x \rVert / \lvert y^{*} x \rvert$ (@def:evc-eigenvalue-condition). Nó đã chứng minh rằng $A + tE$ có một trị riêng $\lambda(t)$ với $\lambda'(0) = y^{*} E x / y^{*} x$ (@prop:evc-condition-first-order). Lấy đạo hàm $(A + t E) x(t) = \lambda(t) x(t)$, một hàm trơn với một nghiệm đơn, ta được
$$ E x + A x'(0) = \lambda'(0) x + \lambda x'(0) . $$
Nhân với $y^{*}$ triệt tiêu các số hạng chứa $x'(0)$ và còn lại $y^{*} E x = \lambda'(0) \, y^{*} x$.

Cận $\lvert \lambda'(0) \rvert \le \kappa(\lambda) \lVert E \rVert$ đạt được với $E = y x^{*} / (\lVert y \rVert \lVert x \rVert)$. Giá trị nhỏ nhất 1 của nó đạt được khi $y$ là một bội của $x$, như với mọi trị riêng của một ma trận chuẩn tắc.

Với ma trận có các hàng $(1, c)$ và $(0, 2)$, trị riêng 1 có $x = e_1$ và $y = (1, -c)$, nên
$$ \kappa(1) = \sqrt{1 + c^{2}} . $$ {#eq:ept-kappa-2x2}
Trị riêng 2 có cùng số điều kiện.

Trong @fig:ept-random-perturbations, các trị riêng của ma trận tam giác trên $T$ ở hình (b) có các số điều kiện 15.8, 76.7, 177.8, 195.9 và 79.8. Chúng dịch chuyển tới $0.105$, khoảng một nửa ước lượng bậc nhất $195.9 \cdot 10^{-3}$.

::: figure fig:ept-random-perturbations {fig=c3-ept-random-perturbations width=0.9}
Các trị riêng của $A + E$ với 100 ma trận phức ngẫu nhiên $E$ có $\lVert E \rVert = 10^{-3}$ (màu xám) và của $A$ (màu đen). (a) $A = \operatorname{diag}(1, 2, 3, 4, 5)$: các đám điểm có bán kính nhiều nhất $10^{-3}$. (b) $A = T$, tam giác trên với cùng đường chéo và mọi phần tử phía trên đường chéo bằng 5. Các đám điểm lớn dần theo $\kappa(\lambda_i)$, và độ dịch chuyển lớn nhất là $0.105$.
:::

Nếu $V$ có các cột đơn vị $x_i$, các hàng $y_i^{*}$ của $V^{-1}$ cho $\kappa(\lambda_i) = \lVert y_i \rVert \le \kappa(V)$. Vậy $\kappa(V)$ chặn mọi số điều kiện của trị riêng cùng một lúc.

## Số điều kiện lớn nghĩa là có một trị riêng kép ở gần

Một $\kappa(\lambda)$ lớn có nghĩa là $A$ gần một ma trận có trị riêng bội. Wilkinson đã chứng minh [@wilkinson1972]: nếu $\kappa(\lambda) > 1$ thì có một $E$ với
$$ \lVert E \rVert \le \frac{\lVert A \rVert}{\sqrt{\kappa(\lambda)^{2} - 1}} $$ {#eq:ept-wilkinson}
sao cho $A + E$ có một trị riêng bội. Với ma trận của @eq:ept-kappa-2x2 và $c$ lớn, cận này xấp xỉ $\lVert A \rVert / c \approx 1$, nhưng phần tử góc $-1 / (4 c)$ là đủ (@exr:ept-wilkinson).

## Điều kiện của một vectơ riêng

Một vectơ riêng nhạy khi có các trị riêng khác ở gần. Trong cơ sở của @eq:ept-block, viết $Q^{*} E Q$ với các khối $e_{11}$, $e_{12}^{*}$, $e_{21}$ và $E_{22}$. Vectơ riêng bị nhiễu có dạng $Q (1, p(t))$ với $p(0) = 0$. Hàng khối thứ hai của phương trình trị riêng đọc là
$$ t e_{21} + (B + t E_{22}) p(t) = \lambda(t) p(t) . $$
Lấy đạo hàm tại $t = 0$ cho $(\lambda I - B) p'(0) = e_{21}$, nên
$$ \lVert p'(0) \rVert \le \frac{\lVert E \rVert}{\sigma_{\min}(B - \lambda I)} . $$ {#eq:ept-eigenvector-condition}
Tang của góc giữa $x$ và vectơ riêng bị nhiễu là $\lVert p(t) \rVert$. Với $A$ Hermite, $\sigma_{\min}(B - \lambda I)$ là khoảng cách từ $\lambda$ tới các trị riêng còn lại. Hai trị riêng gần nhau làm cả hai vectơ riêng trở nên nhạy, nhưng mặt phẳng mà chúng căng thì không (@sec:ept-subspaces).

`EigenCondition` trong `examples/C3/pspec/` tính $\kappa(\lambda)$ tại một trị riêng tính được $\mu$.

::: algorithm alg:ept-eigencondition (Số điều kiện của một trị riêng)
1. phân tích $A - \mu I = P L U$ với chọn trụ một phần, thay mỗi phần tử trụ nhỏ hơn $\varepsilon_{\mathrm{mach}} \lVert A \rVert_F$ bằng giá trị đó
2. $x \leftarrow$ một vectơ xuất phát đơn vị; lặp ba lần: giải $(A - \mu I) z = x$, $x \leftarrow z / \lVert z \rVert$
3. phân tích $A^{*} - \bar{\mu} I$ theo cùng cách, và tìm một $y$ đơn vị bằng ba bước của cùng phép lặp
4. trả về $\kappa = 1 / \lvert y^{*} x \rvert$ cùng các vectơ $x$ và $y$
:::

Các phép thử kiểm tra @eq:ept-kappa-2x2, và tìm được các số điều kiện từ 16 tới $1.5 \cdot 10^{4}$ với ma trận Grcar của @sec:ept-pseudospectra.

::: check chk:ept-left-right
1. Tìm một vectơ riêng trái ứng với trị riêng 2 của ma trận có các hàng $(1, c)$ và $(0, 2)$, và kiểm tra rằng số điều kiện của nó là $\sqrt{1 + c^{2}}$.
2. Vì sao $\kappa(\lambda) = 1$ với mọi trị riêng của một ma trận Hermite?
3. Với một ma trận Hermite có các trị riêng 1, 1.001 và 5, góc bậc nhất của vectơ riêng ứng với 1 có thể lớn tới đâu khi $\lVert E \rVert = 10^{-6}$?
:::
