---
title: Phiếm hàm tuyến tính
source: content/A2-advanced-linear-algebra/03-duality/01-dual-functionals.md
source_hash: "84a8c697"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính vào trường vô hướng là ánh xạ tuyến tính đơn giản nhất. Nó gửi mỗi vectơ tới một số. Mục này định nghĩa các ánh xạ đó, gom lại các ví dụ chính, và chỉ cách nhìn chúng trên mặt phẳng.

## Phiếm hàm và không gian đối ngẫu

Cho $V$ là một không gian vectơ trên trường $F$. Bản thân trường $F$ là một không gian vectơ trên chính nó, có số chiều 1.

::: definition def:dual-functional (Phiếm hàm tuyến tính)
Một **phiếm hàm tuyến tính** trên $V$ là một ánh xạ tuyến tính $\varphi \colon V \to F$.
:::

::: lean def:dual-functional
:::

::: definition def:dual-space (Không gian đối ngẫu)
**Không gian đối ngẫu** của $V$ là không gian $V^{*} = \operatorname{Hom}(V, F)$ gồm các phiếm hàm tuyến tính trên $V$.
:::

::: lean def:dual-space
:::

Theo @def:fld-hom-space, $V^{*}$ là một không gian vectơ: $(\varphi + \psi)(v) = \varphi(v) + \psi(v)$ và $(c\varphi)(v) = c\,\varphi(v)$. Phần tử không của nó là phiếm hàm gửi mọi vectơ tới 0. Một phiếm hàm còn được gọi là một đối vectơ hay một dạng tuyến tính.

::: example ex:dual-rows (Các phiếm hàm trên F^n là các hàng)
Trên $F^n$, cố định các vô hướng $a_1, \dots, a_n$ và đặt
$$ \varphi(x) = a_1 x_1 + a_2 x_2 + \dots + a_n x_n . $$ {#eq:dual-row}
Ánh xạ này tuyến tính, nên nó là một phiếm hàm. Mọi phiếm hàm trên $F^n$ đều có dạng này. Cho $e_1, \dots, e_n$ là [[standard-basis|cơ sở chính tắc]] và đặt $a_j = \varphi(e_j)$. Khi đó $\varphi(x) = \varphi(\sum_j x_j e_j) = \sum_j a_j x_j$. Vậy một phiếm hàm trên $F^n$ là một hàng $(a_1, \dots, a_n)$, và $\varphi(x)$ là tích của hàng đó với cột $x$. Nói riêng, các hàm tọa độ $x \mapsto x_j$ là các phiếm hàm.
:::

Sự tương ứng giữa phiếm hàm và hàng cho ta một cách nhìn thứ hai về hệ tuyến tính. Phương trình $a_1 x_1 + \dots + a_n x_n = b$ nói rằng $\varphi(x) = b$ với một phiếm hàm $\varphi$. Một hệ $m$ phương trình là $m$ phiếm hàm với các giá trị cho trước.

::: example ex:dual-evaluation (Lấy giá trị tại một điểm)
Cho $V = F[x]$ là không gian các đa thức, và cố định $t$ trong $F$. Ánh xạ $\operatorname{ev}_t(p) = p(t)$ là một phiếm hàm, vì $(p + q)(t) = p(t) + q(t)$ và $(cp)(t) = c\,p(t)$. Ánh xạ $p \mapsto p'(t)$ đọc đạo hàm tại $t$ cũng là một phiếm hàm.
:::

::: example ex:dual-integral (Tích phân)
Cho $V = C[0, 1]$ là không gian vectơ thực gồm các hàm liên tục trên $[0, 1]$. Tích phân
$$ I(f) = \int_0^1 f(x) \, dx $$
là một phiếm hàm, vì tích phân là tuyến tính. Với mỗi hàm liên tục $g$ cố định, ánh xạ $f \mapsto \int_0^1 g(x) f(x) \, dx$ cũng vậy. Ở đây $V$ vô hạn chiều, và các phiếm hàm của nó không phải là các hàng.
:::

::: example ex:dual-trace (Vết)
Trên không gian $F^{n \times n}$ các ma trận vuông, [[trace|vết]] $\operatorname{tr} X = x_{11} + x_{22} + \dots + x_{nn}$ là một phiếm hàm. Với mỗi cặp $i, j$ cố định, $X \mapsto x_{ij}$ cũng vậy, và với mỗi ma trận $A$ cố định, $X \mapsto \operatorname{tr}(AX)$ cũng vậy.
:::

Lưu ý rằng một ánh xạ như $p \mapsto p(0)^2$ hay $X \mapsto \det X$ không phải là phiếm hàm khi $n \geq 2$: nó không tuyến tính. Một phiếm hàm phải tôn trọng phép cộng và phép nhân với vô hướng.

## Đường mức

Một phiếm hàm khác không trên $\mathbb{R}^2$ có dạng $\varphi(x, y) = ax + by$ với $(a, b) \neq (0, 0)$. Với mỗi số $k$, tập $\varphi = k$ là một đường thẳng, và các đường này song song. Đường $\varphi = 0$ là hạt nhân, và đường $\varphi = k$ là một lớp kề của hạt nhân theo nghĩa của Chương 2. @fig:dual-opening vẽ chúng với các số nguyên $k$. Các đường cách đều nhau, vì $\varphi(v + w) = \varphi(v) + \varphi(w)$: dịch chuyển theo một vectơ cố định làm $\varphi$ tăng một lượng cố định.

Vậy một phiếm hàm trên mặt phẳng là một chồng các đường song song, một vectơ là một mũi tên, và $\varphi(v)$ đếm số đường mà $v$ cắt qua, có tính dấu. Các đường càng sát nhau thì phiếm hàm càng lớn. Nhân đôi $\varphi$ làm khoảng cách giữa các đường của nó giảm một nửa.

Tổng của các phiếm hàm cũng có hình vẽ. Trong @fig:dual-functional-sum, các đường thẳng đứng là các đường mức của $\varphi(x, y) = x$ và các đường nằm ngang là các đường mức của $\psi(x, y) = y$. Tại điểm mà đường $\varphi = i$ gặp đường $\psi = j$, $\varphi + \psi$ nhận giá trị $i + j$. Vậy đường mức $\varphi + \psi = k$ đi qua mọi giao điểm có $i + j = k$, và nó là một đường chéo của lưới.

::: figure fig:dual-functional-sum {fig=a2-dual-functional-sum width=0.6}
Tổng của các phiếm hàm $\varphi(x, y) = x$ và $\psi(x, y) = y$. Các đường mức của $\varphi + \psi$ là các đường chéo đi qua các giao điểm của lưới. Đường được đánh dấu $\varphi + \psi = 1$ đi qua $(0, 1)$, $(1, 0)$ và $(2, -1)$.
:::

## Hạt nhân của một phiếm hàm

Một phiếm hàm khác không $\varphi$ nhận một giá trị khác không nào đó $\varphi(v) = c$. Khi đó $\varphi(a c^{-1} v) = a$ với mọi vô hướng $a$, nên $\varphi$ là toàn ánh lên $F$. Theo định lý đẳng cấu thứ nhất (@thm:quo-first-isomorphism), $V / \ker \varphi \cong F$. Vậy hạt nhân của một phiếm hàm khác không có [[codimension|đối chiều]] 1. Trong $\mathbb{R}^3$ nó là một mặt phẳng qua gốc tọa độ, và trong $\mathbb{R}^n$ nó là một không gian con có số chiều $n - 1$. @sec:dual-interpolation biến điều này thành một mô tả của mọi không gian con có đối chiều 1.

::: pitfall pit:dual-not-vectors (Một phiếm hàm không phải là một vectơ của không gian)
Trên $\mathbb{R}^n$, phiếm hàm $\varphi(x) = a \cdot x$ và vectơ $a$ có cùng các thành phần, nên dễ muốn nói rằng chúng là một. Không phải vậy. Một vectơ là một mũi tên, còn một phiếm hàm là một chồng các tập mức. Sự tương ứng $a \mapsto (x \mapsto a \cdot x)$ dùng tích vô hướng, và một phép đổi cơ sở không giữ tích vô hướng sẽ phá vỡ nó. Trên một không gian không có tích trong, như $F[x]$ hay $\mathbb{F}_5^3$, hoàn toàn không có sự tương ứng ưu tiên nào. Chương 8 chỉ ra rằng một tích trong cho ta một sự tương ứng như vậy, và chỉ khi đó mới có.
:::

::: check chk:dual-functionals
1. Ánh xạ nào sau đây trên $\mathbb{R}^3$ là phiếm hàm: $x_1 - 2x_3$, $x_1 x_2$, $x_2 + 1$, $0$?
2. Trên $\mathbb{R}^2$, phiếm hàm $\varphi$ có $\varphi(1, 0) = 3$ và $\varphi(0, 1) = -1$. Tìm $\varphi(2, 5)$ và hạt nhân của $\varphi$.
3. Viết phiếm hàm $p \mapsto p(1) + p'(0)$ trên các đa thức bậc không quá 2 thành một hàng trong cơ sở $1, x, x^2$.
:::
