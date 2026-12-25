---
title: Tóm tắt
source: content/N2-multivariable-calculus/15-stokes-gauss/summary.md
source_hash: "a4e94b3d"
translator: agent
reviewed_by: ""
---

- Rot của $\mathbf{F} = (P, Q, R)$ là $(R_y - Q_z, \ P_z - R_x, \ Q_x - P_y)$ và độ phân kỳ là $P_x + Q_y + R_z$ (@def:curl, @def:divergence). Với $\nabla = (\partial_x, \partial_y, \partial_z)$, chúng là $\nabla \times \mathbf{F}$ và $\nabla \cdot \mathbf{F}$. Một phép quay với vận tốc góc $\boldsymbol{\omega}$ có rot $2\boldsymbol{\omega}$, và trường $\mathbf{x}$ có độ phân kỳ 3.
- Thành phần của rot theo $\mathbf{n}$ là lưu số trên một đơn vị diện tích quanh các hình tròn nhỏ trực giao với $\mathbf{n}$, và độ phân kỳ là thông lượng trên một đơn vị thể tích ra khỏi các hình lập phương nhỏ (@eq:sg-curl-limit, @eq:sg-div-limit).
- Định lý Stokes cho một mảnh: $\oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} = \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S}$, trong đó bờ là ảnh của biên của hình chữ nhật (@thm:stokes-patch). Chứng minh kéo tích phân đường về hình chữ nhật và áp dụng định lý Green.
- Bờ của một mặt định hướng nhận định hướng cảm sinh: với đầu hướng theo $\mathbf{n}$, bạn đi dọc theo bờ với mặt ở bên trái của bạn (@def:sg-induced-orientation). Định lý Stokes đúng cho các mặt ghép từ nhiều mảnh, vì các cạnh bên trong triệt tiêu nhau (@thm:stokes-surface). Các mặt có cùng bờ có cùng thông lượng của một rot, và thông lượng của một rot ra khỏi một mặt kín bằng 0.
- Định lý Gauss cho một hình hộp suy ra từ định lý cơ bản của giải tích và định lý Fubini (@thm:gauss-box). Cùng chứng minh đó đúng cho các khối sơ cấp, là các miền nằm giữa hai đồ thị theo mỗi hướng trong ba hướng (@thm:gauss-elementary).
- Định lý divergence $\iint_{\partial E} \mathbf{F} \cdot \mathbf{n} \, dS = \iiint_E \operatorname{div} \mathbf{F} \, dV$ đúng cho các khối có biên gồm các mảnh với pháp tuyến hướng ra ngoài, với các trường thuộc lớp $C^1$ trên toàn bộ khối (@thm:gauss-general). Một trường có một điểm kỳ dị bên trong, như trường nghịch đảo bình phương, có thể có một thông lượng mà độ phân kỳ không “thấy”.
- Định luật Gauss: thông lượng của điện trường ra khỏi một mặt kín bằng $4\pi$ nhân với điện tích bên trong (@prop:sg-gauss-law). Ở dạng địa phương, nó là $\operatorname{div} \mathbf{E} = 4\pi\rho$. Sự bảo toàn khối lượng cho phương trình liên tục $\rho_t + \operatorname{div}(\rho \mathbf{u}) = 0$, và dòng nhiệt cho phương trình truyền nhiệt $\kappa T_t = k \Delta T$ (@eq:sg-continuity, @eq:sg-heat).
- Rot của một gradient bằng $\mathbf{0}$, và độ phân kỳ của một rot bằng 0 (@prop:curl-grad-zero, @prop:div-curl-zero). Trên một hình hộp, mỗi trường có rot $\mathbf{0}$ là một gradient, và mỗi trường có độ phân kỳ 0 là một rot (@thm:poincare-lemma, @prop:sg-vector-potential). Trên các tập có lỗ, điều này không còn đúng, như trường góc và trường nghịch đảo bình phương cho thấy.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{curl} \mathbf{F}$ | rot của một trường vectơ trong không gian, $(R_y - Q_z, P_z - R_x, Q_x - P_y)$ | @sec:sg-curl-div |
| $\nabla \times \mathbf{F}$ | rot của một trường vectơ $\mathbf{F}$ trong không gian, viết bằng toán tử nabla | @sec:sg-curl-div |
| $\nabla \cdot \mathbf{F}$ | độ phân kỳ của một trường vectơ $\mathbf{F}$, viết bằng toán tử nabla | @sec:sg-curl-div |
