---
title: "Tóm tắt"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/summary.md
source_hash: "2769f167"
translator: agent
reviewed_by: ""
---

- Trường có chín phần tử với tích $a \circ b = ab^3$ khi $a$ không phải là bình phương là một gần trường. Các đường thẳng $y = m \circ x + b$ cho một mặt phẳng cấp $9$ trong đó một hình Desargues không khép lại (@def:ndpl-nine, @ex:ndpl-nine-figure).
- Bốn điểm của một mặt phẳng, không có ba điểm nào nằm trên một đường thẳng, cho các tọa độ trong một vành tam phân phẳng, và mỗi vành tam phân phẳng đến từ một mặt phẳng (@def:ndpl-ternary, @thm:ndpl-ternary).
- Một mặt phẳng là một mặt phẳng tịnh tiến đối với đường thẳng ở vô cực của nó khi và chỉ khi $T(m, x, b) = m \circ x + b$ với một tựa thể. Mặt phẳng đó là mặt phẳng Desargues khi và chỉ khi tựa thể là một vành chia (@thm:ndpl-quasifield, @prop:ndpl-associative, @cor:ndpl-desarguesian).
- Các mặt phẳng tịnh tiến là các mặt phẳng của các khung trải của các không gian vectơ trên hạt nhân của chúng. Vậy một mặt phẳng tịnh tiến hữu hạn có cấp là một lũy thừa của số nguyên tố (@thm:ndpl-spread, @cor:ndpl-order, @prop:ndpl-kernel).
- Thay một regulus của khung trải của $\mathbf{P}^2(\mathbb{F}_{q^2})$ bằng regulus đối cho mặt phẳng Hall cấp $q^2$. Mặt phẳng này không phải là mặt phẳng Desargues với $q \ge 3$ (@thm:ndpl-hall, @prop:ndpl-regulus).
- Với $q$ lẻ, gần trường cấp $q^2$ và một ma trận Singer cho mặt phẳng Hughes cấp $q^2$, với $\mathbf{P}^2(\mathbb{F}_q)$ là một mặt phẳng con Baer. Với $q = 3$, mặt phẳng này không phải là mặt phẳng Desargues (@prop:ndpl-near-field, @thm:ndpl-hughes, @ex:ndpl-hughes-nine).
- Phép nhân đôi Cayley-Dickson của một đại số kết hợp với một phép liên hợp có một chuẩn có tính nhân và thỏa các luật thay phiên. Nhân đôi $\mathbb{H}$ cho các số octonion $\mathbb{O}$, không có tính kết hợp (@thm:ndpl-doubling, @ex:ndpl-octonions).
- Trong một vành chia thay phiên, $a^{-1}(ab) = b = (ba)a^{-1}$. Mặt phẳng của một vành chia thay phiên là một mặt phẳng Moufang, và là mặt phẳng Desargues khi và chỉ khi tích có tính kết hợp. Vậy $\Pi(\mathbb{O})$ là một mặt phẳng Moufang không phải là mặt phẳng Desargues (@lem:ndpl-inverse, @thm:ndpl-moufang).
- Phân loại Lenz-Barlotti sắp xếp các mặt phẳng theo các cặp $(C, l)$ mà với chúng mặt phẳng là $(C, l)$-bắc cầu. Có đúng bốn mặt phẳng cấp $9$: mặt phẳng Pappus, mặt phẳng Hall, mặt phẳng đối ngẫu của mặt phẳng Hall và mặt phẳng Hughes (@sec:ndpl-classes).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a \circ b$ | tích của một tựa thể hoặc một gần trường | @sec:ndpl-opening |
| $T(m, x, b)$ | phép toán của một vành tam phân phẳng | @sec:ndpl-ternary |
| $\Pi(Q)$ | mặt phẳng của một tựa thể $Q$ | @sec:ndpl-quasifield |
| $\tau_{u, v}$ | phép tịnh tiến $(x, y) \mapsto (x + u, y + v)$ | @sec:ndpl-quasifield |
| $A(\Sigma)$, $\Pi(\Sigma)$ | mặt phẳng afin của một khung trải $\Sigma$ và bổ sung xạ ảnh của mặt phẳng afin đó | @sec:ndpl-spreads |
| $K(Q)$ | hạt nhân của một tựa thể | @sec:ndpl-spreads |
| $N(x)$ | chuẩn $x^{q + 1}$ của $\mathbb{F}_{q^2}$, hoặc chuẩn của một đại số có một phép liên hợp | @sec:ndpl-hall |
| $\mathcal{N}$ | gần trường cấp $q^2$ | @sec:ndpl-hughes |
| $L_t$ | đường thẳng $x + y \circ t + z = 0$ của một mặt phẳng Hughes | @sec:ndpl-hughes |
| $\bar a$, $t(a)$ | liên hợp và vết trong một đại số có một phép liên hợp | @sec:ndpl-doubling |
| $\mathbb{O}$, $e_1, \dots, e_7$ | các số octonion và các phần tử đơn vị của chúng | @sec:ndpl-doubling |
| $(x, y, z)$ | kết hợp tử $(xy)z - x(yz)$ | @sec:ndpl-moufang |
| $\mathcal{T}(\Pi)$ | tập các cặp $(C, l)$ mà với chúng $\Pi$ là $(C, l)$-bắc cầu | @sec:ndpl-classes |
