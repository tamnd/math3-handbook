---
title: Tóm tắt
source: content/G2-classical-geometry/11-disc-half-plane/summary.md
source_hash: "870687b0"
translator: agent
reviewed_by: ""
---

- Phép nghịch đảo qua một đường tròn biến các đường tròn suy rộng thành các đường tròn suy rộng (@thm:pdh-inversion-circles), giữ nguyên góc và đổi hướng (@thm:pdh-inversion-angles). Ở dạng phức nó là $z \mapsto a + r^2/(\overline{z} - \overline{a})$ (@prop:pdh-inversion-complex), và nó giữ cố định mỗi đường tròn trực giao với đường tròn của nó (@thm:pdh-orthogonal-fixed).
- Nhóm nghịch đảo gồm các ánh xạ Möbius $z \mapsto (az + b)/(cz + d)$ và các liên hợp của chúng (@thm:pdh-inversive-mobius). Ba điểm xác định một ánh xạ Möbius, và bốn điểm nằm trên một đường tròn suy rộng khi tỉ số kép của chúng là số thực (@prop:pdh-three-points).
- Phép chiếu từ $(0, 0, -1)$ đưa hyperboloid lên đĩa Poincaré (@def:pdh-disc), với các góc đúng. Các đường thẳng của nó là các đường kính và các cung trực giao với đường tròn đơn vị, các phép phản xạ của nó là các phép nghịch đảo (@thm:pdh-disc-isometric), và các phép đẳng cự của nó là $e^{i\theta}(z - a)/(1 - \overline{a} z)$ và các liên hợp của chúng (@thm:pdh-disc-isometries).
- Ánh xạ Cayley đưa đĩa lên nửa mặt phẳng (@prop:pdh-cayley-map), nơi $\cosh d = 1 + |z - w|^2/(2 \operatorname{Im} z \operatorname{Im} w)$ (@thm:pdh-distance-half-plane). Các phép đẳng cự là $\mathrm{PSL}_2(\mathbb{R})$ và các ánh xạ có định thức âm theo $\overline{z}$ (@thm:pdh-half-plane-isometries), và khoảng cách là $|\ln|$ của một tỉ số kép (@prop:pdh-distance-cross-ratio).
- Phần tử độ dài $|dz|/y$ làm cho các đoạn thẳng là các đường cong ngắn nhất (@thm:pdh-geodesics-shortest). Diện tích của một tam giác bằng độ hụt của nó (@thm:pdh-area-defect), và một tam giác lý tưởng có diện tích $\pi$ (@prop:pdh-ideal-area).
- Các đường tròn hyperbolic là các đường tròn Euclid (@thm:pdh-circles), với chu vi $2\pi \sinh r$ (@prop:pdh-circumference). Các đường horocycle và các đường cách đều là các đường tròn tiếp xúc với biên hoặc cắt biên tại các đầu mút của một đường thẳng (@def:pdh-horocycle, @def:pdh-equidistant).
- Các lát đều $\{p, q\}$ tồn tại khi và chỉ khi $1/p + 1/q < 1/2$ (@thm:pdh-tilings). @alg:pdh-geodesic và @alg:pdh-tiling vẽ chúng bằng các phép phản xạ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\iota_C$, $\iota_{a,r}$ | phép nghịch đảo qua đường tròn $C$, hoặc qua đường tròn có tâm $a$ và bán kính $r$ | @sec:pdh-inversion |
| $(A, B, C)$ | bộ ba của đường tròn suy rộng $A\lvert z\rvert^2 + \overline{B} z + B \overline{z} + C = 0$ | @sec:pdh-inversion |
| $(z_1, z_2; z_3, z_4)$ | tỉ số kép của bốn số phức | @sec:pdh-inversive-group |
| $\mathbb{D}$ | đĩa Poincaré | @sec:pdh-disc |
| $\sigma$ | phép chiếu từ $\mathbf{H}^2$ lên $\mathbb{D}$ | @sec:pdh-disc |
| $C_n$ | bộ ba của đường thẳng $\sigma(L_n)$ | @sec:pdh-disc |
| $\varphi_a$ | phép đẳng cự $z \mapsto (z - a)/(1 - \overline{a} z)$ của $\mathbb{D}$ | @sec:pdh-disc |
| $\mathbb{U}$ | nửa mặt phẳng trên | @sec:pdh-half-plane |
| $\psi$ | ánh xạ Cayley $z \mapsto i(1 + z)/(1 - z)$ | @sec:pdh-half-plane |
