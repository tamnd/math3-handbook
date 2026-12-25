---
title: "Tóm tắt"
source: content/N11-elliptic-equations/04-l2-regularity/summary.md
source_hash: "652cce2a"
translator: agent
reviewed_by: ""
---

- Với $u \in H_0^2(U)$, các tích phân của $|D^2 u|^2$ và của $(\Delta u)^2$ bằng nhau (@eq:edq-identity). Lý thuyết chính quy mở rộng cận này cho các nghiệm yếu, là các hàm lúc đầu chỉ có một đạo hàm.
- Với $1 < p < \infty$, một hàm có đạo hàm yếu $\partial_k u \in L^p(U)$ với chuẩn không vượt quá $K$ nếu các tỉ sai phân của nó có chuẩn không vượt quá $K$ trên mọi $V \Subset U$ (@prop:edq-quotients). Với $p = 1$ điều này sai (@ex:edq-step).
- Năng lượng của một nghiệm trong $B_\rho$ không vượt quá $\frac{C}{(R - \rho)^2}$ lần tích phân của $u^2$ trên $B_R$, nếu $f = 0$ (@prop:edq-caccioppoli).
- Nếu $A$ là Lipschitz và $f \in L^2(U)$, thì một nghiệm yếu thuộc $H^2(V)$ với mỗi $V \Subset U$ (@thm:edq-interior). Lấy $-D_k^{-h}(\zeta^2 D_k^h u)$ làm hàm thử. Với một hệ số có bước nhảy, điều này sai (@ex:edq-jump).
- Bằng quy nạp, $f \in H^k$ và các hệ số trơn cho $u \in H^{k+2}$ bên trong $U$, và dữ liệu trơn cho một nghiệm trơn (@thm:edq-interior-smooth).
- Tới một biên thuộc lớp $C^2$, điều tương tự đúng với $u \in H_0^1(U)$ (@thm:edq-boundary). Làm phẳng biên, dùng tỉ sai phân dọc theo biên, và lấy đạo hàm cuối cùng từ phương trình (@lem:edq-half-ball).
- Với một miền trơn và dữ liệu trơn, nghiệm yếu là nghiệm cổ điển của N9 (@cor:edq-classical).
- Trong một hình quạt có góc $\omega$, hàm $r^{\pi/\omega} \sin \frac{\pi\theta}{\omega}$ điều hòa và bằng $0$ trên các cạnh. Nó thuộc $H^2$ khi và chỉ khi $\omega \le \pi$ (@prop:edq-corner).
- Trong mọi miền lồi bị chặn, $\lVert D^2 u \rVert \le \lVert \Delta u \rVert$ với $u \in H_0^1(U)$ mà $\Delta u \in L^2(U)$ (@thm:edq-convex). Lý do là dấu của độ cong trong @lem:edq-curvature.
- Trong một đa giác lồi, phần tử hữu hạn tuyến tính có cấp $h$ trong chuẩn năng lượng và cấp $h^2$ trong $L^2$ (@thm:edq-l2-error). Trong miền hình chữ L, các cấp là $\frac23$ và $\frac43$, và một lưới phân cấp khôi phục chúng (@ex:edq-rates).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $D_k^h u$ | tỉ sai phân của một hàm theo hướng $k$ với bước $h$ | @sec:edq-quotients |
| $\Phi$ | ánh xạ làm phẳng biên ở gần một điểm của biên | @sec:edq-boundary |
| $S_\omega$ | hình quạt có góc $\omega$ và bán kính 1, viết là $S_{\omega}$ | @sec:edq-corners |
| $s$ | hàm góc $r^\alpha \sin(\alpha\theta)$ của một hình quạt | @sec:edq-corners |
| $\alpha$ | số mũ $\pi/\omega$ của hàm góc trong một hình quạt có góc $\omega$ | @sec:edq-corners |
| $H$ | tổng các độ cong của biên tại một điểm của biên | @sec:edq-corners |
