---
title: "Tóm tắt"
source: content/G3-curves-and-surfaces/04-first-fundamental-form/summary.md
source_hash: "6e8c400a"
translator: agent
reviewed_by: ""
---

- Dạng cơ bản thứ nhất của một mặt chính quy là tích trong của $\mathbb{R}^3$ thu hẹp lên mỗi mặt phẳng tiếp xúc (@def:ffm-first-fundamental-form). Trong một bản đồ, nó có các hệ số $E = \langle \mathbf{x}_u, \mathbf{x}_u \rangle$, $F = \langle \mathbf{x}_u, \mathbf{x}_v \rangle$, $G = \langle \mathbf{x}_v, \mathbf{x}_v \rangle$, với ma trận $J^{\mathsf T}J$ và định thức $EG - F^2 = \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert^2$ (@eq:ffm-gram). Một phép đổi bản đồ đổi ma trận thành $D\boldsymbol{\phi}^{\mathsf T} M\,D\boldsymbol{\phi}$ (@eq:ffm-change).
- Một mặt tròn xoay với đường cong sinh có tốc độ đơn vị có $E = f^2$, $F = 0$, $G = 1$ (@prop:ffm-revolution). Mặt cầu theo vĩ độ và kinh độ có $E = \cos^2\varphi$, $F = 0$, $G = 1$ (@eq:ffm-sphere).
- Độ dài của đường cong và góc giữa các đường cong trên một mặt đến từ $E$, $F$, $G$ (@def:ffm-length, @eq:ffm-angle). Các đường tọa độ trực giao tại nơi $F = 0$. Một đường tà hành của mặt cầu cắt mọi kinh tuyến dưới cùng một góc và quay quanh mỗi cực vô hạn lần (@prop:ffm-loxodrome).
- Diện tích của một miền là tích phân của $\sqrt{EG - F^2}$ (@def:ffm-area), và nó không phụ thuộc vào bản đồ (@thm:ffm-area-invariant). Mặt xuyến có diện tích $4\pi^2AR$, và một chỏm có chiều cao $h$ của mặt cầu đơn vị có diện tích $2\pi h$.
- Một phép đẳng cự giữ nguyên dạng cơ bản thứ nhất, và hai mặt là đẳng cự địa phương đúng khi chúng có các bản đồ với cùng $E$, $F$, $G$ (@thm:ffm-isometry-criterion). Mặt phẳng đẳng cự địa phương với mặt trụ và với mặt nón, và mặt đinh ốc đẳng cự địa phương với mặt dây xích, qua một họ các mặt có cùng các hệ số (@prop:ffm-helicoid-catenoid).
- Một ánh xạ bảo giác nhân dạng cơ bản thứ nhất với $\lambda^2$ (@def:ffm-conformal, @thm:ffm-conformal-criterion). Phép chiếu nổi và phép chiếu Mercator là bảo giác, và trên bản đồ Mercator các đường tà hành là các đường thẳng (@prop:ffm-stereographic-conformal, @prop:ffm-mercator). Phép chiếu Archimedes lên mặt trụ bảo toàn diện tích (@thm:ffm-archimedes), và một ánh xạ vừa bảo giác vừa bảo toàn diện tích là một phép đẳng cự địa phương (@thm:ffm-conformal-equiareal).
- Độ biến dạng của một ánh xạ tại một điểm là cặp giá trị kỳ dị của vi phân của nó, được vẽ thành chỉ đồ Tissot (@prop:ffm-tissot). Mọi mặt đều có tọa độ đẳng nhiệt, với $E = G$ và $F = 0$ (@thm:ffm-isothermal-existence, chỉ được phát biểu ở đây), nên hai mặt bất kỳ đều bảo giác địa phương với nhau.
- Bằng máy tính, sai phân trung tâm cho $E$, $F$, $G$, độ dài của một đường cong trên một mặt và diện tích theo công thức trung điểm, với sai số trên mặt cầu gần bằng $\pi^3/(6n^2)$ (@alg:ffm-coefficients).
