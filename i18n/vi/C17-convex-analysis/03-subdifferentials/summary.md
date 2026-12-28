---
title: "Tóm tắt"
source: content/C17-convex-analysis/03-subdifferentials/summary.md
source_hash: "f30acded"
translator: agent
reviewed_by: ""
---

- Một dưới gradient của $f$ tại $x \in \operatorname{dom} f$ là một $y \in X^*$ với $f(u) \ge f(x) + \langle u - x, y \rangle$ với mọi $u$. Tập $\partial f(x)$ lồi và đóng yếu-sao (@def:cvsd-subdifferential).
- Cho $f$ lồi trên một không gian định chuẩn, hữu hạn và liên tục tại $x$. Khi đó $f$ Lipschitz gần $x$, $\partial f(x)$ không rỗng và compact yếu-sao, và $f'(x; d) = \max_{y \in \partial f(x)} \langle d, y \rangle$ (@thm:cvsd-max-formula). Một $f$ như vậy khả vi Gâteaux tại $x$ khi và chỉ khi $\partial f(x)$ có đúng một phần tử (@cor:cvsd-gateaux).
- Với một hàm chính thường $f$ trên một không gian định chuẩn, $y \in \partial f(x)$ khi và chỉ khi $f(x) + f^*(y) = \langle x, y \rangle$. Với $f \in \Gamma_0(X)$, điều này đúng khi và chỉ khi $x \in \partial f^*(y)$, trong đó $x$ được coi là phần tử của $X^{**}$ (@prop:cvsd-inverse).
- Cho $f, g$ lồi trên một không gian lồi địa phương, và cho $f$ hữu hạn và liên tục tại một điểm của $\operatorname{dom} g$. Khi đó $\partial (f + g) = \partial f + \partial g$ (@thm:cvsd-sum-rule). Cho $A$ là một ánh xạ tuyến tính bị chặn giữa hai không gian định chuẩn, và cho $f$ lồi, hữu hạn và liên tục tại một điểm của miền giá trị của $A$. Khi đó $\partial (f \circ A)(x) = A^* \partial f(A x)$ (@cor:cvsd-chain-rule). Với hữu hạn hàm lồi, hữu hạn và liên tục tại $x$, dưới vi phân của hàm max là bao lồi của các dưới vi phân của những hàm tích cực (@prop:cvsd-max-rule). Hai tập chạm nhau trong mặt phẳng cho thấy quy tắc tổng có thể không đúng khi thiếu giả thiết (@ex:cvsd-sum-fails).
- Với $f \in \Gamma_0(X)$, $x \in \operatorname{dom} f$ và $\varepsilon > 0$, tập $\partial_\varepsilon f(x)$ không rỗng (@sec:cvsd-epsilon), và hàm tựa của nó là $\inf_{t > 0} (f(x + t d) - f(x) + \varepsilon)/t$ (@thm:cvsd-epsilon-support). Với $f, g \in \Gamma_0(X)$ và $x$ thuộc cả hai miền hữu hiệu, $\partial (f + g)(x)$ là giao theo $\varepsilon > 0$ của các bao đóng yếu-sao của $\partial_\varepsilon f(x) + \partial_\varepsilon g(x)$ (@thm:cvsd-hiriart-urruty-phelps).
- Cho $f$ chính thường, nửa liên tục dưới và bị chặn dưới trên một không gian mêtric đầy đủ, cho $\varepsilon, \lambda > 0$ và $f(x_0) \le \inf f + \varepsilon$. Khi đó có một $z$ với $d(z, x_0) \le \lambda$ và $f(z) \le f(x_0)$ sao cho $f(w) > f(z) - \frac{\varepsilon}{\lambda} d(w, z)$ với mọi $w \ne z$ (@thm:cvsd-ekeland). Cho $X$ là một không gian Banach, $f \in \Gamma_0(X)$ và $y_0 \in \partial_\varepsilon f(x_0)$. Khi đó tồn tại $z$ và $y \in \partial f(z)$ với $\lVert z - x_0 \rVert \le \sqrt{\varepsilon}$ và $\lVert y - y_0 \rVert \le \sqrt{\varepsilon}$ (@thm:cvsd-brondsted-rockafellar), nên $\operatorname{dom} \partial f$ trù mật trong $\operatorname{dom} f$ (@cor:cvsd-dense-domain).
- Một tập không rỗng các cặp nằm trong đồ thị của $\partial f$ với một hàm $f$ chính thường, lồi, nửa liên tục dưới khi và chỉ khi nó đơn điệu tuần hoàn, và @eq:cvsd-rockafellar cho một hàm $f$ như vậy (@thm:cvsd-rockafellar). Trong $\mathbb{R}$, mỗi tập đơn điệu đều đơn điệu tuần hoàn (@prop:cvsd-real-line), còn phép quay của mặt phẳng đơn điệu nhưng không đơn điệu tuần hoàn.
- Một hàm lồi liên tục trên một tập con lồi mở của một không gian Banach khả li thì khả vi Gâteaux trên một tập $G_\delta$ trù mật (@thm:cvsd-mazur). Nếu $X$ là một không gian Banach với $X^*$ khả li, thì điều này đúng với đạo hàm Fréchet (@thm:cvsd-asplund). Chuẩn của $\ell^1$ không khả vi Fréchet tại điểm nào (@ex:cvsd-ell-one).
- Ánh xạ đối ngẫu chuẩn tắc $J = \partial (\frac12 \lVert \cdot \rVert^2)$ có $J(x) = \{ y : \lVert y \rVert = \lVert x \rVert , \ \langle x, y \rangle = \lVert x \rVert^2 \} \ne \emptyset$ (@prop:cvsd-duality-mapping). Với $x \ne 0$, chuẩn khả vi Fréchet tại $x$ khi và chỉ khi mỗi dãy phiếm hàm $y_n$ có chuẩn bằng một với $\langle x, y_n \rangle \to \lVert x \rVert$ hội tụ theo chuẩn (@thm:cvsd-smulian). Trên một không gian Banach, $J$ là toàn ánh lên $X^*$ khi và chỉ khi $X$ phản xạ (@prop:cvsd-onto).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\partial f(x)$ | dưới vi phân của $f$ tại $x$ | @sec:cvsd-max-formula |
| $f'(x; d)$ | đạo hàm một phía của $f$ tại $x$ theo hướng $d$ | @sec:cvsd-max-formula |
| $N_C(x)$ | nón pháp tuyến của $C$ tại $x$ | @sec:cvsd-max-formula |
| $\partial_\varepsilon f(x)$ | $\varepsilon$-dưới vi phân của $f$ tại $x$ | @sec:cvsd-epsilon |
| $J$ | ánh xạ đối ngẫu chuẩn tắc $\partial (\frac12 \lVert \cdot \rVert^2)$ | @sec:cvsd-duality-mapping |
