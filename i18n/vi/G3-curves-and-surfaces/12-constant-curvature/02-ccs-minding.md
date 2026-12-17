---
title: "Định lý Minding"
source: content/G3-curves-and-surfaces/12-constant-curvature/02-ccs-minding.md
source_hash: "6f395403"
translator: agent
reviewed_by: ""
---

Một phép đẳng cự địa phương bảo toàn độ cong Gauss, theo Theorema Egregium (@thm:egr-theorema-egregium). Điều ngược lại nói chung không đúng (@prop:egr-same-k-not-isometric), nhưng nó đúng khi độ cong là hằng. Ferdinand Minding chứng minh điều này vào năm 1839 [@minding1839], và kết quả này là **định lý Minding**. Ta chứng minh nó bằng tọa độ cực trắc địa.

## Mêtric trong tọa độ cực

Cho $p \in S$, và cho $\varepsilon > 0$ đủ nhỏ để $\exp_p$ là một vi phôi từ đĩa mở $B_\varepsilon$ bán kính $\varepsilon$ trong $T_pS$ lên một tập mở của $S$ (@thm:geo-exp-diffeo). Một cơ sở trực chuẩn $\mathbf{e}_1, \mathbf{e}_2$ của $T_pS$ cho tọa độ cực trắc địa của @def:geo-polar-coordinates,
$$ \mathbf{x}(\rho, \theta) = \exp_p(\rho\cos\theta\,\mathbf{e}_1 + \rho\sin\theta\,\mathbf{e}_2) , \qquad 0 < \rho < \varepsilon . $$
Trong tọa độ này $E = 1$ và $F = 0$, và theo @thm:geo-jacobi-polar hàm $g = \sqrt{G}$ thỏa mãn
$$ g_{\rho\rho} + K g = 0 , \qquad g \to 0 \ \text{ và } \ g_\rho \to 1 \ \text{ khi } \rho \to 0 . $$ {#eq:ccs-jacobi}
Khi $K$ là hằng, @eq:ccs-jacobi là một phương trình tuyến tính với hệ số hằng với mỗi $\theta$ cố định. Các nghiệm của nó trên $(0, \varepsilon)$ là $A\,c(\rho) + B\,s(\rho)$, trong đó $c$ và $s$ là các nghiệm với $c(0) = 1$, $c'(0) = 0$ và $s(0) = 0$, $s'(0) = 1$. Hai giới hạn cho $A = 0$ và $B = 1$. Vậy
$$ \sqrt{G} = \begin{cases} \sin(\sqrt{K}\rho)/\sqrt{K} , & K > 0 , \\ \rho , & K = 0 , \\ \sinh(\sqrt{-K}\rho)/\sqrt{-K} , & K < 0 . \end{cases} $$ {#eq:ccs-polar-metric}
Mêtric là như nhau với mọi mặt có cùng độ cong hằng. Với $K = -1$ nó là $d\rho^2 + \sinh^2\rho\,d\theta^2$.

## Định lý

::: theorem thm:ccs-minding (Minding)
Cho $S$ và $\bar S$ là các mặt chính quy có cùng độ cong Gauss hằng $K$. Cho $p \in S$, $\bar p \in \bar S$, và cho $L \colon T_pS \to T_{\bar p}\bar S$ là một phép đẳng cự tuyến tính. Khi đó có các lân cận $V$ của $p$ và $\bar V$ của $\bar p$ và một phép đẳng cự $\psi \colon V \to \bar V$ với $\psi(p) = \bar p$ và $d\psi_p = L$.
:::

::: proof
Chọn $\varepsilon > 0$ sao cho $\exp_p$ và $\exp_{\bar p}$ là các vi phôi trên các đĩa $B_\varepsilon$ của $T_pS$ và của $T_{\bar p}\bar S$. Đặt $V = \exp_p(B_\varepsilon)$, $\bar V = \exp_{\bar p}(B_\varepsilon)$ và
$$ \psi = \exp_{\bar p} \circ L \circ \exp_p^{-1} \colon V \to \bar V . $$
Ánh xạ $L$ biến $B_\varepsilon$ lên $B_\varepsilon$, nên $\psi$ là một vi phôi từ $V$ lên $\bar V$ với $\psi(p) = \bar p$. Vi phân của $\exp_p$ tại $\mathbf{0}$ là ánh xạ đồng nhất, và vi phân của $\exp_{\bar p}$ cũng vậy. Vậy $d\psi_p = L$, ánh xạ này bảo toàn tích trong.

Cho $\mathbf{e}_1, \mathbf{e}_2$ là một cơ sở trực chuẩn của $T_pS$, và đặt $\bar{\mathbf{e}}_i = L\mathbf{e}_i$, một cơ sở trực chuẩn của $T_{\bar p}\bar S$. Cho $\mathbf{x}$ và $\bar{\mathbf{x}}$ là các tọa độ cực ứng với các cơ sở này. Vì $L$ tuyến tính, nó biến $\rho\cos\theta\,\mathbf{e}_1 + \rho\sin\theta\,\mathbf{e}_2$ thành $\rho\cos\theta\,\bar{\mathbf{e}}_1 + \rho\sin\theta\,\bar{\mathbf{e}}_2$. Vậy $\psi \circ \mathbf{x} = \bar{\mathbf{x}}$. Cả hai bản đồ có $E = 1$, $F = 0$ và cùng $G$, được cho bởi @eq:ccs-polar-metric. Trên mỗi tập $0 < \theta - \theta_0 < 2\pi$ các tọa độ cực là các bản đồ, nên theo @thm:ffm-isometry-criterion $\psi$ bảo toàn dạng cơ bản thứ nhất tại mỗi điểm của $V \setminus \{p\}$. Tại $p$ nó cũng bảo toàn, vì $d\psi_p = L$. Vậy $\psi$ là một phép đẳng cự.
:::

Lấy $\bar S = S$ và $\bar p = p$. Khi đó $L$ có thể là một phép quay bất kỳ của $T_pS$, và định lý cho một phép đẳng cự của một lân cận của $p$ quay nó quanh $p$. Lấy $\bar p \ne p$, và định lý di chuyển một mảnh nhỏ của $S$ tới một điểm bất kỳ khác. Vậy trên một mặt có độ cong hằng, một hình nhỏ có thể di chuyển và quay mà không thay đổi độ dài hay góc nào của nó. Hermann von Helmholtz gọi tính chất này là *tính di động tự do*, và đó là lý do các trường hợp bằng nhau của tam giác vẫn đúng trên các mặt này như trong mặt phẳng. Điều ngược lại cũng đúng. Nếu hai điểm bất kỳ của một mặt liên thông có các lân cận đẳng cự, thì $K$ có cùng giá trị tại hai điểm bất kỳ, theo Theorema Egregium, nên $K$ là hằng.

Định lý mang tính địa phương. Mặt trụ và mặt phẳng có $K = 0$, nhưng mặt trụ chứa các đường trắc địa đóng còn mặt phẳng thì không, nên chúng không đẳng cự. Định lý cho các phép đẳng cự của các mảnh nhỏ, và ví dụ tiếp theo viết ra một vài phép đẳng cự như vậy.

::: example ex:ccs-spindle (Mặt hình con suốt và mặt phình là các mảnh của mặt cầu)
Mặt hình con suốt và mặt phình của @sec:ccs-revolution có bản đồ @eq:ccs-chart với $E = 1$, $F = 0$ và $G = C^2\cos^2 s$. Cho $\boldsymbol{\sigma}(s, \lambda) = (\cos s\cos\lambda, \ \cos s\sin\lambda, \ \sin s)$ là mặt cầu đơn vị theo vĩ độ $s$ và kinh độ $\lambda$, với $E = 1$, $F = 0$ và $G = \cos^2 s$. Ánh xạ $(s, \theta) \mapsto \boldsymbol{\sigma}(s, C\theta)$ có $d\lambda = C\,d\theta$, nên nó chuyển mêtric $ds^2 + \cos^2 s\,d\lambda^2$ của mặt cầu thành $ds^2 + C^2\cos^2 s\,d\theta^2$. Vậy ánh xạ từ mặt tròn xoay tới mặt cầu biến $\mathbf{x}(s, \theta)$ thành $\boldsymbol{\sigma}(s, C\theta)$, với $\theta$ trong một khoảng có độ dài nhỏ hơn $2\pi$, là một phép đẳng cự địa phương. Một mặt hình con suốt với $C < 1$ là một múi cầu có góc $2\pi C$, được uốn sao cho hai cạnh của nó gặp nhau. Một mặt phình với $C > 1$ đến từ phần của dải $\lvert \sin s \rvert \le 1/C$ trên một khoảng kinh độ có độ dài $2\pi C$, khoảng này đi quanh mặt cầu nhiều hơn một vòng.
:::

Cùng ý tưởng đó cho mặt nón từ một hình quạt của mặt phẳng, và @exr:ccs-minding-explicit viết các mặt có $K = -1$ thành các mảnh của mặt phẳng hyperbolic của mục tiếp theo.

::: check chk:ccs-minding
1. Viết mêtric của mặt cầu đơn vị trong tọa độ cực trắc địa tại cực bắc, và kiểm tra @eq:ccs-polar-metric.
2. Vì sao không có mảnh nào của mặt cầu bán kính $2$ có một phép đẳng cự lên một mảnh của mặt cầu đơn vị?
3. Cho $S$ có $K = -1$. Độ dài của đường tròn trắc địa bán kính $\rho$ quanh $p$ là bao nhiêu, với $\rho$ nhỏ?
:::
