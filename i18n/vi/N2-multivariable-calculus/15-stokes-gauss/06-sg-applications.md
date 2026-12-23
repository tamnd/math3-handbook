---
title: Định luật Gauss và các định luật bảo toàn
source: content/N2-multivariable-calculus/15-stokes-gauss/06-sg-applications.md
source_hash: "d53218a1"
translator: agent
reviewed_by: ""
---

Định lý Gauss biến một phát biểu về mỗi mặt kín thành một phát biểu về mỗi điểm. Vật lý dùng nó theo cả hai chiều. Trong mục này, ta suy ra ba định luật theo cách đó: định luật Gauss cho điện trường, phương trình liên tục cho một chất lưu, và phương trình truyền nhiệt.

Ta cần một bổ đề, nói rằng một hàm liên tục được xác định bởi các tích phân của nó trên các hình hộp nhỏ.

::: lemma lem:sg-zero-integral (Một hàm có các tích phân bằng không)
Cho $g$ liên tục trên một tập mở $U \subseteq \mathbb{R}^3$, và giả sử $\iiint_Q g \, dV = 0$ với mỗi hình hộp $Q$ trong $U$. Khi đó $g = 0$ trên $U$.
:::

::: proof
Giả sử $g(\mathbf{p}) > 0$ tại một điểm $\mathbf{p}$ của $U$. Do tính liên tục, có một hình lập phương nhỏ $Q$ trong $U$ quanh $\mathbf{p}$ mà trên đó $g > g(\mathbf{p})/2$. Khi đó $\iiint_Q g \, dV \ge \frac{1}{2} g(\mathbf{p}) \operatorname{vol}(Q) > 0$, một mâu thuẫn. Nếu $g(\mathbf{p}) < 0$, áp dụng cùng lập luận cho $-g$.
:::

::: lean lem:sg-zero-integral
:::

## Định luật Gauss

Ta dùng hệ đơn vị trong đó một điện tích điểm $q$ tại điểm $\mathbf{p}$ tạo ra điện trường
$$ \mathbf{E}(\mathbf{x}) = q \, \frac{\mathbf{x} - \mathbf{p}}{\lVert \mathbf{x} - \mathbf{p} \rVert^3} , \quad \mathbf{x} \ne \mathbf{p} . $$
Đây là định luật Coulomb. Trong hệ đơn vị SI có thêm một thừa số hằng. Trường của nhiều điện tích là tổng các trường của chúng. @fig:sg-gauss-law cho thấy một mặt kín với một điện tích ở bên trong và một điện tích ở bên ngoài.

::: figure fig:sg-gauss-law {fig=n2-gauss-law width=0.75}
Một mặt cắt qua một mặt kín $\partial W$, với một điện tích $q_1$ ở bên trong và một điện tích $q_2$ ở bên ngoài, và các đường sức của mỗi điện tích. Mỗi đường sức của $q_1$ cắt $\partial W$ theo hướng ra ngoài. Mỗi đường sức của $q_2$ gặp $\partial W$ thì đi vào $W$ rồi lại đi ra. Đường tròn nét đứt là một mặt cầu nhỏ quanh $q_1$, được dùng trong chứng minh của @prop:sg-gauss-law.
:::

::: proposition prop:sg-gauss-law (Định luật Gauss) {lean="none: chứng minh cần định lý Gauss tổng quát, mà thư viện này chưa phát biểu"}
Cho $W$ là một khối như trong @thm:gauss-general, cho $\mathbf{p}_1, \dots, \mathbf{p}_k$ là các điểm không nằm trên $\partial W$, với các điện tích $q_1, \dots, q_k$, và cho $\mathbf{E}$ là trường của chúng. Khi đó
$$ \iint_{\partial W} \mathbf{E} \cdot \mathbf{n} \, dS = 4\pi \sum_{\mathbf{p}_i \in W} q_i . $$ {#eq:sg-gauss-law}
:::

::: proof
Cả hai vế là tổng theo các điện tích, nên chỉ cần chứng minh công thức cho một điện tích $q$ tại một điểm $\mathbf{p}$. Theo @ex:sg-radial, dời đến điểm $\mathbf{p}$, trường có độ phân kỳ 0 tại mỗi điểm $\mathbf{x} \ne \mathbf{p}$.

Nếu $\mathbf{p}$ không thuộc $W$, trường thuộc lớp $C^1$ trên một tập mở chứa $W$, và @thm:gauss-general cho thông lượng 0. Nếu $\mathbf{p}$ thuộc $W$, nó nằm bên trong $W$, vì nó không nằm trên $\partial W$. Chọn $\varepsilon > 0$ đủ nhỏ để hình cầu đóng $B$ bán kính $\varepsilon$ quanh $\mathbf{p}$ nằm bên trong $W$. Cho $W'$ là $W$ bỏ đi phần trong của $B$. Biên của nó là $\partial W$ cùng với mặt cầu $\partial B$, và trên $\partial B$, pháp tuyến hướng ra ngoài của $W'$ hướng về phía $\mathbf{p}$. Trường thuộc lớp $C^1$ gần $W'$, nên thông lượng ra khỏi $W'$ bằng 0:
$$ \iint_{\partial W} \mathbf{E} \cdot \mathbf{n} \, dS - \iint_{\partial B} \mathbf{E} \cdot \frac{\mathbf{x} - \mathbf{p}}{\varepsilon} \, dS = 0 . $$
Tích phân thứ hai là thông lượng ra khỏi một mặt cầu quanh điện tích, bằng $4\pi q$ theo @ex:surf-inverse-square.
:::

Phát biểu này là **định luật Gauss**. Thông lượng chỉ phụ thuộc vào các điện tích bên trong, chứ không phụ thuộc vào hình dạng của mặt hay vị trí của các điện tích. Một điện tích bên ngoài không đóng góp gì, vì mỗi đường sức đi vào khối cũng đi ra khỏi nó.

Cho điện tích được phân bố với một mật độ liên tục $\rho$, tính theo điện tích trên một đơn vị thể tích. Định luật Gauss khi đó có dạng $\iint_{\partial W} \mathbf{E} \cdot \mathbf{n} \, dS = 4\pi \iiint_W \rho \, dV$. Nếu $\mathbf{E}$ thuộc lớp $C^1$, định lý Gauss biến vế trái thành $\iiint_W \operatorname{div} \mathbf{E} \, dV$. Điều này đúng với mỗi hình hộp $W$, nên @lem:sg-zero-integral cho
$$ \operatorname{div} \mathbf{E} = 4\pi \rho . $$ {#eq:sg-gauss-law-local}
Đây là dạng của định luật tại một điểm, phương trình thứ nhất trong các phương trình Maxwell. Điều tương tự đúng với lực hấp dẫn, với mật độ khối lượng thay cho $\rho$ và với một dấu trừ, vì các khối lượng hút nhau.

## Phương trình liên tục

Cho một chất lưu có mật độ $\rho(\mathbf{x}, t)$ và trường vận tốc $\mathbf{u}(\mathbf{x}, t)$ tại điểm $\mathbf{x}$ và thời điểm $t$. Vectơ $\rho \mathbf{u}$ là [thông lượng khối lượng]{.idx}: theo @sec:surf-flux, khối lượng đi qua một mặt nhỏ trong một đơn vị thời gian là $\rho \mathbf{u} \cdot \mathbf{n} \, dS$. @fig:sg-continuity-equation cho thấy sự cân bằng với một hình hộp nhỏ.

::: figure fig:sg-continuity-equation {fig=n2-continuity-equation width=0.7}
Sự cân bằng khối lượng với một hình hộp nhỏ có các cạnh $\Delta x$, $\Delta y$ và $\Delta z$, nhìn từ trên xuống. Chất lưu đi vào qua mặt bên trái với thông lượng khối lượng $\rho u_1$ tại $x$, và đi ra qua mặt bên phải với thông lượng khối lượng $\rho u_1$ tại $x + \Delta x$. Hiệu số, nhân với diện tích của mặt, xấp xỉ $\partial(\rho u_1)/\partial x \, \Delta x \, \Delta y \, \Delta z$. Hai cặp mặt còn lại cho hai số hạng còn lại của độ phân kỳ.
:::

Cố định một hình hộp $Q$. Khối lượng của chất lưu trong $Q$ tại thời điểm $t$ là $M(t) = \iiint_Q \rho \, dV$. Khối lượng không tự sinh ra cũng không tự mất đi, nên $M$ giảm với tốc độ mà khối lượng đi ra qua $\partial Q$:
$$ M'(t) = -\iint_{\partial Q} \rho \mathbf{u} \cdot \mathbf{n} \, dS = -\iiint_Q \operatorname{div}(\rho \mathbf{u}) \, dV , $$
theo @thm:gauss-box. Cho $\rho$ và $\mathbf{u}$ thuộc lớp $C^2$. Khi đó ta có thể lấy đạo hàm dưới dấu tích phân: $M'(t) = \iiint_Q \partial \rho / \partial t \, dV$, theo chứng minh của @lem:tech-differentiate-under, chứng minh này đúng cho tích phân bội ba mà không cần thay đổi. Vậy $\iiint_Q \big( \partial \rho / \partial t + \operatorname{div}(\rho \mathbf{u}) \big) dV = 0$ với mỗi hình hộp $Q$, và @lem:sg-zero-integral cho **phương trình liên tục**
$$ \frac{\partial \rho}{\partial t} + \operatorname{div}(\rho \mathbf{u}) = 0 . $$ {#eq:sg-continuity}
Nếu chất lưu không thể bị nén, như nước gần như không thể bị nén, thì $\rho$ là hằng số, và phương trình nói rằng $\operatorname{div} \mathbf{u} = 0$. Trường vận tốc của một chất lưu như vậy không phân kỳ, và thông lượng của $\mathbf{u}$ qua mỗi mặt kín bằng 0: lượng nước đi vào mỗi miền bằng lượng nước đi ra.

Cùng lập luận đó áp dụng cho mỗi đại lượng được bảo toàn: khối lượng, điện tích, năng lượng. Nếu $c$ là mật độ của nó và $\mathbf{J}$ là thông lượng của nó, thì $\partial c / \partial t + \operatorname{div} \mathbf{J} = 0$. Một phương trình như vậy là một [định luật bảo toàn]{.idx}.

## Phương trình truyền nhiệt

Cho $T(\mathbf{x}, t)$ là nhiệt độ trong một vật rắn. Nhiệt năng trên một đơn vị thể tích là $\kappa T$, trong đó hằng số $\kappa > 0$ là nhiệt dung của vật liệu trên một đơn vị thể tích. Nhiệt truyền từ nóng sang lạnh, và định luật Fourier nói rằng thông lượng của nó là $\mathbf{J} = -k \nabla T$, với một hằng số $k > 0$, độ dẫn nhiệt. Định luật bảo toàn $\kappa \, \partial T / \partial t + \operatorname{div} \mathbf{J} = 0$ trở thành
$$ \kappa \frac{\partial T}{\partial t} = k \operatorname{div} \nabla T = k \, \Delta T , $$ {#eq:sg-heat}
vì $\operatorname{div} \nabla T = T_{xx} + T_{yy} + T_{zz}$ là toán tử Laplace của @def:harmonic. Đây là **phương trình truyền nhiệt**. Một nhiệt độ không đổi theo thời gian có $\Delta T = 0$: nó là một hàm điều hòa. Ostrogradsky tìm ra dạng định lý Gauss của ông khi ông nghiên cứu phương trình này, như phần ghi chú của chương này kể lại.

::: check chk:sg-applications
1. Một điện tích $q$ nằm tại tâm của hình lập phương $[-1, 1]^3$. Dùng tính đối xứng và định luật Gauss để tìm thông lượng của trường của nó qua một mặt của hình lập phương.
2. Một chất lưu có vận tốc $\mathbf{u} = (x, y, -2z)$. Dòng chảy này có phù hợp với một mật độ không đổi không?
:::
