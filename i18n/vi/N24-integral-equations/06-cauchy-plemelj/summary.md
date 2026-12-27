---
title: "Tóm tắt"
source: content/N24-integral-equations/06-cauchy-plemelj/summary.md
source_hash: "dbd7fa20"
translator: agent
reviewed_by: ""
---

- Trên một đường cong kín thuộc lớp $C^2$, khoảng cách $|\tau - t|$ so sánh được với hiệu của các tham số, và khoảng cách từ một điểm trên một pháp tuyến so sánh được với $|\sigma - s| + |\rho|$ (@lem:plem-chord-arc). Vậy ta có thể nhận ra lớp $C^\alpha(\Gamma)$ từ tham số. Một toán tử có nhân kỳ dị yếu biến các hàm bị chặn thành các hàm liên tục Hölder (@prop:plem-weak-kernel).
- Với $\varphi \in C^\alpha(\Gamma)$, tích phân $S\varphi(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau)}{\tau - t} \, d\tau$ tồn tại nếu phần bỏ ra đối xứng, không kể những sai số nhỏ, và $S1 = 1$. Nếu tỉ số các độ dài của hai bên phần bỏ ra có giới hạn khác 1, thì xuất hiện một số hạng thêm chứa $\varphi(t)$ (@prop:plem-principal-value).
- Tích phân Cauchy $\Phi = C\varphi$ có các giới hạn trên $\Gamma$ từ cả hai phía, với $\Phi^+ - \Phi^- = \varphi$ và $\Phi^+ + \Phi^- = S\varphi$ (@thm:plem-sokhotski-plemelj). Để chứng minh, ta trừ đi giá trị của $\varphi$ tại điểm gần nhất. Cũng phép trừ ấy cho phép tính $\Phi$ ở gần $\Gamma$ (@alg:plem-near).
- Với $0 < \alpha < 1$, toán tử $S$ biến $C^\alpha(\Gamma)$ vào chính nó, và $\Phi$ liên tục Hölder cho đến tận $\Gamma$ ở mỗi phía (@thm:plem-privalov). Với $\alpha = 1$ và với các hàm liên tục, điều này sai.
- Hàm $\varphi$ là giá trị biên của một hàm chỉnh hình trong $D$ khi và chỉ khi $S\varphi = \varphi$, và là giá trị biên của một hàm chỉnh hình ở ngoài $\Gamma$ có giới hạn 0 tại $\infty$ khi và chỉ khi $S\varphi = -\varphi$ (@thm:plem-boundary-values). Vậy $S^2 = I$, và mỗi $\varphi \in C^\alpha(\Gamma)$ với $\alpha < 1$ là một tổng $P_+ \varphi + P_- \varphi$ của hai loại hàm này theo đúng một cách.
- Ta có $\int_\Gamma (S\varphi) \psi \, d\tau = -\int_\Gamma \varphi \, (S\psi) \, d\tau$ (@prop:plem-pairing).
- Việc đổi thứ tự hai giá trị chính làm xuất hiện số hạng $-\pi^2 \varphi(t, t)$ (@thm:plem-poincare-bertrand).
- Trên đường tròn đơn vị, $S$ nhân $e^{ins}$ với 1 khi $n \ge 0$ và với $-1$ khi $n < 0$. Theo tham số, nhân của $S$ gồm nhân Hilbert $\cot \frac{\sigma - s}{2}$ và một hằng số. Trên một đường cong kín khác thuộc lớp $C^2$, nhân của $S$ chỉ khác đi bởi một số hạng là hàm liên tục (@prop:plem-hilbert-kernel). Vậy $S$ bị chặn trên $L^2(\Gamma)$, và các công thức ở trên đúng trong không gian đó (@thm:plem-l2).
- Trên đường thẳng, $S = iH$ với biến đổi Hilbert $H$ (@prop:plem-line). Theo nghĩa của các tích phân với một hàm thử, $\frac{1}{x \mp i0} = \operatorname{PV} \frac1x \pm \pi i \delta$. Phần ảo của giá trị biên của một hàm giảm dần về 0 trong nửa mặt phẳng trên là biến đổi Hilbert của phần thực (@cor:plem-half-plane).
- Tại một đầu mút $a$ của một cung, tích phân Cauchy tăng như $\log |z - a|$ nếu $\varphi(a) \ne 0$. Với một mật độ có dáng điệu như $(t - a)^{-\gamma}$, trong đó $0 < \gamma < 1$, tích phân này tăng như $|z - a|^{-\gamma}$, với các thừa số đã biết ở hai phía và cho giá trị chính (@prop:plem-ends).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Gamma$, $D$ | một đường cong kín thuộc lớp $C^2$ có chiều dương, và miền trong của nó | @sec:plem-hoelder |
| $\gamma$ | tham số hóa của $\Gamma$, có chu kỳ $2\pi$ | @sec:plem-hoelder |
| $z_\rho(s)$ | điểm $\gamma(s) + i\rho \gamma'(s)$ trên pháp tuyến; điểm này thuộc $D$ khi $\rho > 0$ nhỏ | @sec:plem-hoelder |
| $C^\alpha(\Gamma)$ | các hàm trên $\Gamma$ thỏa mãn điều kiện Hölder với số mũ $\alpha$ | @sec:plem-hoelder |
| $S\varphi$ | toán tử Cauchy kỳ dị, $\frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau)}{\tau - t} \, d\tau$ | @sec:plem-principal-value |
| $C\varphi$, $\Phi$ | tích phân Cauchy của $\varphi$, một hàm ở ngoài $\Gamma$ | @sec:plem-jump |
| $\Phi^+$, $\Phi^-$ | các giới hạn của $\Phi$ trên $\Gamma$ từ bên trái và từ bên phải | @sec:plem-jump |
| $P_+$, $P_-$ | các phép chiếu $\frac12(I + S)$ và $\frac12(I - S)$ | @sec:plem-involution |
| $w(s, \sigma)$ | hiệu giữa nhân của $\Gamma$ và $\frac12 \cot \frac{\sigma - s}{2}$ | @sec:plem-circle |
| $\frac{1}{x \mp i0}$ | giới hạn của $\frac{1}{x \mp i\varepsilon}$ trong các tích phân với một hàm thử | @sec:plem-line |
