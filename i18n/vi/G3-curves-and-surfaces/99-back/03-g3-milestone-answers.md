---
title: "Đáp án bài kiểm tra cột mốc"
source: content/G3-curves-and-surfaces/99-back/03-g3-milestone-answers.md
source_hash: "e78a3d60"
translator: agent
reviewed_by: ""
---

Đây là đáp án của @sec:g3-milestone-check. Sau mỗi đáp án, phần trong ngoặc nêu tên các mục cần đọc lại. Một chứng minh đúng khác cũng đúng. Dấu của độ cong pháp tuyến và độ cong chính phụ thuộc vào cách chọn pháp tuyến đơn vị, nên một đáp án với dấu ngược lại cũng đúng nếu nó nói rõ dùng pháp tuyến nào.

## Đường cong

1. Ở đây $\boldsymbol{\gamma}'(1) = (1, 2, 3)$, $\boldsymbol{\gamma}''(1) = (0, 2, 6)$ và $\boldsymbol{\gamma}'''(1) = (0, 0, 6)$. Khi đó $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (6, -6, 2)$, có độ dài $\sqrt{76} = 2\sqrt{19}$, và $\lVert\boldsymbol{\gamma}'\rVert = \sqrt{14}$. Vậy $\kappa = 2\sqrt{19}/14^{3/2} \approx 0.166$. Định thức của ba đạo hàm là $(6, -6, 2) \cdot (0, 0, 6) = 12$, nên $\tau = 12/76 = 3/19$. (@sec:scv-any-parameter.)
2. Với $x = 3\cos t$ và $y = \sin t$ ta được $x'y'' - y'x'' = 3$ và $x'^2 + y'^2 = 9\sin^2 t + \cos^2 t$. Vậy $\kappa_s = 3/(9\sin^2 t + \cos^2 t)^{3/2}$. Giá trị lớn nhất là $3$, tại $(\pm 3, 0)$, và giá trị nhỏ nhất là $1/9$, tại $(0, \pm 1)$. Bốn điểm này là các đỉnh, như định lý bốn đỉnh đòi hỏi. Tích phân bằng $2\pi$, theo định lý quay tiếp tuyến, vì đường elip là đường đơn và đi ngược chiều kim đồng hồ. (@sec:gpc-signed, @sec:gpc-turning-tangents, @sec:gpc-four-vertex.)
3. Không. Bất đẳng thức đẳng chu $L^2 \ge 4\pi A$ sẽ cho $36 \ge 12\pi \approx 37.7$, điều này sai. (@sec:gpc-isoperimetric.)

## Mặt và các dạng của nó

4. Ở đây $\mathbf{x}_u = (-v\sin u, v\cos u, 1)$ và $\mathbf{x}_v = (\cos u, \sin u, 0)$. Vậy $E = 1 + v^2$, $F = 0$ và $G = 1$. Diện tích là $\int_0^{2\pi}\int_0^1 \sqrt{1 + v^2}\,dv\,du = \pi\bigl(\sqrt2 + \ln(1 + \sqrt2)\bigr) \approx 7.21$. (@sec:ffm-definition, @sec:ffm-area.)
5. Tại gốc tọa độ, gradient của $xy$ bằng $0$, nên $E = G = 1$, $F = 0$, và dạng cơ bản thứ hai là ma trận Hesse: $e = 0$, $f = 1$, $g = 0$ với pháp tuyến hướng lên trên. Toán tử hình dạng có ma trận $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Các giá trị riêng của nó là các độ cong chính $1$ và $-1$, theo các phương $(1, 1)/\sqrt2$ và $(1, -1)/\sqrt2$. Vậy $K = -1$ và $H = 0$. Độ cong pháp tuyến $\cos^2\theta\,\kappa_1 + \sin^2\theta\,\kappa_2$ bằng $0$ theo các phương $(1, 0)$ và $(0, 1)$, dọc theo hai đường thẳng nằm trong mặt. (@sec:gmap-shape-operator, @sec:gmap-principal, @sec:gcv-graphs.)
6. Với $A = 2$ và $R = 1$ trong @eq:gcv-torus, $K = \cos v/(2 + \cos v)$. Nó dương trên nửa ngoài $\cos v > 0$, âm trên nửa trong $\cos v < 0$, và bằng $0$ trên các đường tròn trên cùng và dưới cùng $v = \pm\pi/2$. Hàm $c \mapsto c/(2 + c)$ tăng, nên giá trị lớn nhất là $1/3$, trên xích đạo ngoài, và giá trị nhỏ nhất là $-1$, trên xích đạo trong. Trên xích đạo ngoài, các độ cong chính là $1$, dọc theo đường tròn kinh tuyến bán kính $1$, và $1/3$, dọc theo vĩ tuyến bán kính $3$. Tích của chúng là $K = 1/3$. (@sec:gcv-definitions, @sec:gcv-revolution.)

## Hình học nội tại

7. Vì $E = 1$ và $F = 0$, @thm:egr-orthogonal cho $K = -(\sqrt G)_{uu}/\sqrt G = -\cosh u/\cosh u = -1$. Một mảnh của mặt phẳng có $K = 0$, và một phép đẳng cự giữ nguyên $K$ theo Theorema Egregium, nên không mảnh nào của mặt này đẳng cự với một mảnh của mặt phẳng. Theo định lý Minding, nó đẳng cự địa phương với mặt giả cầu và với $\mathbb{H}$. (@sec:egr-theorem, @sec:ccs-minding.)
8. Trên mặt cầu đơn vị, một vĩ tuyến tại vĩ độ $\phi$ có bán kính $r = \cos\phi$. Hệ thức Clairaut nói rằng $r\cos\theta$ không đổi dọc theo đường trắc địa, với $\theta$ là góc với vĩ tuyến. Lúc xuất phát $r = 1$ và $\theta = 30^\circ$, nên hằng số là $\cos 30^\circ$. Tại điểm cao nhất, đường trắc địa tiếp xúc với một vĩ tuyến, nên $\theta = 0$ và $\cos\phi = \cos 30^\circ$. Vĩ độ cao nhất là $30^\circ$. Đường trắc địa là một đường tròn lớn có mặt phẳng tạo góc $30^\circ$ với mặt phẳng xích đạo, và đường tròn đó cũng đạt tới vĩ độ $30^\circ$. (@sec:geo-clairaut.)
9. Đường tròn trắc địa bán kính $\rho$ quanh cực là vĩ tuyến tại góc cực $\rho$. Vậy $C(\rho) = 2\pi\sin\rho$ và $A(\rho) = 2\pi(1 - \cos\rho)$. Vì $\sin\rho = \rho - \rho^3/6 + O(\rho^5)$, ta được $2\pi\rho - C(\rho) = \pi\rho^3/3 + O(\rho^5)$. Vậy $3(2\pi\rho - C)/(\pi\rho^3) \to 1 = K$. Tương tự $12(\pi\rho^2 - A)/(\pi\rho^4) \to 1$. (@sec:geo-polar-curvature.)
10. Mặt cầu bán kính $2$ có $K = 1/4$. Số dư góc là $\pi/2 + 2\pi/3 - \pi = \pi/6$. Theo định lý Gauss-Bonnet địa phương, số dư bằng $\iint K\,dA = A/4$, nên diện tích là $2\pi/3$. (@sec:lgb-triangles.)

## Các mặt đặc biệt

11. Ở đây $\mathbf{x}_u = (-\cosh v\sin u, \cosh v\cos u, 0)$ và $\mathbf{x}_v = (\sinh v\cos u, \sinh v\sin u, 1)$. Vậy $E = G = \cosh^2 v$ và $F = 0$. Tích có hướng là $\cosh v\,(\cos u, \sin u, -\sinh v)$, nên $N = (\cos u, \sin u, -\sinh v)/\cosh v$. Khi đó $e = -1$, $f = 0$ và $g = 1$. Vậy $H = (eG + gE)/(2EG) = 0$ và $K = -1/\cosh^4 v$. Độ cong toàn phần là $\int_0^{2\pi}\int_{-\infty}^{\infty} -\cosh^{-2} v\,dv\,du = -4\pi$. Thành phần thứ ba của $N$ là $-\tanh v$, nhận mỗi giá trị trong $(-1, 1)$ đúng một lần. Vậy ánh xạ Gauss phủ mặt cầu bỏ đi hai cực đúng một lần, và diện tích $4\pi$ của phần đó là giá trị tuyệt đối của độ cong toàn phần. (@sec:msf-examples, @sec:msf-gauss-map.)
12. Trên trục $v$, độ dài cung là $dv/v$, nên độ dài là $\int_1^2 dv/v = \ln 2$. Một tam giác trắc địa trong $\mathbb{H}$ có diện tích bằng $\pi$ trừ tổng các góc của nó, vì $K = -1$. Diện tích là $\pi - (\pi/2 + \pi/4 + \pi/6) = \pi/12$. (@sec:ccs-hyperbolic-plane, @sec:lgb-triangles.)

## Cột mốc

13. Ellipsoid vi phôi với mặt cầu, nên $\chi = 2$, và định lý Gauss-Bonnet cho $\iint K\,dA = 4\pi$. Một mặt vi phôi với mặt xuyến có $\chi = 0$, nên $\iint_S K\,dA = 0$. Tại một điểm của $S$ xa gốc tọa độ nhất, $K > 0$, theo @thm:gcv-compact-elliptic. Nếu $K \ge 0$ khắp nơi thì tích phân sẽ dương, vì $K$ liên tục và dương gần điểm đó. Vậy $K < 0$ tại một điểm nào đó. (@sec:ggb-theorem, @sec:gcv-compact.)
14. Đếm các cặp gồm một đỉnh và một tam giác tại đỉnh đó: $3F = 6V$, nên $F = 2V$. Mỗi cạnh nằm trong hai tam giác, nên $2E = 3F$ và $E = 3V$. Vậy $\chi = V - E + F = 0$. Mặt là một mặt xuyến, có giống $1$, và $\iint_S K\,dA = 0$. Mặt xuyến bảy đỉnh của @sec:ggb-triangulations là một ví dụ. Với năm tam giác tại mỗi đỉnh, $F = 5V/3$ và $E = 5V/2$, nên $\chi = V/6 > 0$. Một mặt compact liên thông đã định hướng với $\chi > 0$ là một mặt cầu, nên $\chi = 2$, $V = 12$ và $\iint_S K\,dA = 4\pi$. Khối hai mươi mặt là một ví dụ. (@sec:ggb-euler-characteristic, @sec:ggb-genus.)
15. Giống $2$ cho $\chi = 2 - 2g = -2$, nên $\iint_S K\,dA = -4\pi$. Theo định lý Poincaré-Hopf, tổng các chỉ số của các không điểm của một trường vectơ bằng $\chi = -2$. Một trường không có không điểm nào sẽ cho tổng bằng $0$, nên mọi trường vectơ trên $S$ đều có không điểm. Nếu mỗi không điểm có chỉ số $-1$ thì có đúng $2$ không điểm. Theo định lý Gauss-Bonnet rời rạc, tổng các khuyết góc của lưới bằng $2\pi\chi = -4\pi$. (@sec:ggb-genus, @sec:ggb-poincare-hopf, @sec:ggb-discrete.)
