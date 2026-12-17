---
title: "Tóm tắt"
source: content/G3-curves-and-surfaces/12-constant-curvature/summary.md
source_hash: "d52853e3"
translator: agent
reviewed_by: ""
---

- Một mặt tròn xoay với đường cong sinh $(\varphi, \psi)$ tham số theo độ dài cung có độ cong hằng $K$ khi và chỉ khi $\varphi'' + K\varphi = 0$ (@eq:ccs-profile). Với $K = 1$ ta được mặt cầu, mặt hình con suốt và mặt phình, và với $K = -1$ ta được kiểu hyperboloid, kiểu nón và mặt giả cầu (@thm:ccs-revolution). Mặt giả cầu là mặt tròn xoay của đường tractrix, với $K = -1$ và diện tích $2\pi$ (@prop:ccs-pseudosphere).
- Trong tọa độ cực trắc địa, một mặt có độ cong hằng $K$ có mêtric chỉ phụ thuộc vào $K$ (@eq:ccs-polar-metric). Vậy hai mặt có cùng độ cong hằng thì đẳng cự địa phương với nhau, bởi một phép đẳng cự có vi phân tại một điểm cho trước tùy ý (@thm:ccs-minding).
- Mặt phẳng hyperbolic là nửa mặt phẳng $v > 0$ với $ds^2 = (du^2 + dv^2)/v^2$. Nó có $K = -1$ (@thm:ccs-hyperbolic-curvature), các đường trắc địa của nó chạy dọc các đường thẳng đứng và các nửa đường tròn có tâm trên trục $u$ và được xác định với mọi thời gian (@thm:ccs-hyperbolic-geodesics), và một tam giác có diện tích $\pi - (\alpha + \beta + \gamma)$ (@prop:ccs-hyperbolic-area). Mặt giả cầu là miền $v > 1$ với $u$ lấy theo modulo $2\pi$ (@ex:ccs-pseudosphere-map).
- Nếu $k_1$ có một cực đại địa phương và $k_2$ có một cực tiểu địa phương tại một điểm không phải điểm rốn, thì tại đó $K \le 0$ (@thm:ccs-hilbert-lemma). Vậy một mặt compact liên thông với $K$ hằng, hoặc với $K > 0$ và $H$ hằng, là một mặt cầu (@thm:ccs-liebmann, @thm:ccs-constant-mean).
- Một mặt là đầy đủ khi các đường trắc địa của nó được xác định với mọi thời gian, và định lý Hopf và Rinow cho các điều kiện tương đương (@def:ccs-complete, @thm:ccs-hopf-rinow). Với $K \le 0$ ánh xạ mũ là một vi phôi địa phương trên toàn mặt phẳng tiếp xúc (@thm:ccs-hadamard).
- Trên một mặt với $K = -1$ các đường tiệm cận tạo thành một lưới Chebyshev, với $E = G = 1$ và $F = \cos\theta$ (@thm:ccs-chebyshev). Góc thỏa phương trình sine-Gordon $\theta_{uv} = \sin\theta$ (@thm:ccs-sine-gordon), nên mỗi tứ giác của lưới có diện tích nhỏ hơn $2\pi$ (@prop:ccs-net-area). Một đĩa trong mặt phẳng hyperbolic có thể có diện tích bất kỳ, và vì vậy không có mặt đầy đủ nào với $K = -1$ nằm trong $\mathbb{R}^3$ (@thm:ccs-hilbert).
- Một nghiệm của phương trình sine-Gordon trên một lưới điểm cùng với các phương trình hệ khung cho các mặt với $K = -1$ bằng máy tính (@alg:ccs-goursat, @alg:ccs-surface). Nghiệm kink cho mặt giả cầu.
- Không có mặt đầy đủ nào với $K \le -\delta < 0$ nằm trong không gian (@thm:ccs-efimov), nhưng mọi mặt co ngắn đều có các phép nhúng đẳng cự thuộc lớp $C^1$ (@thm:ccs-nash-kuiper), và mặt xuyến dẹt có một phép nhúng như vậy.
