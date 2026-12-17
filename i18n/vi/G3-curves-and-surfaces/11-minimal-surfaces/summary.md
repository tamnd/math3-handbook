---
title: "Tóm tắt"
source: content/G3-curves-and-surfaces/11-minimal-surfaces/summary.md
source_hash: "7acedc74"
translator: agent
reviewed_by: ""
---

- Biến phân pháp tuyến của một miền theo $\varphi$ làm diện tích thay đổi với tốc độ $-2\iint H\varphi\sqrt{EG - F^2} \, du \, dv$ (@thm:msf-first-variation). Vậy một mặt là tới hạn đối với diện tích khi và chỉ khi $H = 0$, và đó là các mặt cực tiểu (@def:msf-minimal-surface, @cor:msf-critical). Một đồ thị $z = h(x, y)$ là cực tiểu khi và chỉ khi $(1 + h_y^2)h_{xx} - 2h_x h_y h_{xy} + (1 + h_x^2)h_{yy} = 0$ (@prop:msf-minimal-equation).
- Mặt dây xích là mặt tròn xoay cực tiểu duy nhất ngoài mặt phẳng (@thm:msf-catenoid), và mặt đinh ốc là mặt kẻ cực tiểu duy nhất (@thm:msf-catalan). Mặt Scherk $z = \log(\cos y/\cos x)$ và mặt Enneper cũng là cực tiểu (@def:msf-scherk, @def:msf-enneper).
- Trong tọa độ đẳng nhiệt $\mathbf{x}_{uu} + \mathbf{x}_{vv} = 2\lambda^2 HN$, nên một mặt là cực tiểu khi và chỉ khi các tọa độ của nó là điều hòa (@thm:msf-harmonic). Mỗi mặt cực tiểu có tọa độ đẳng nhiệt (@thm:msf-isothermal), và không có mặt compact nào là cực tiểu (@thm:msf-no-compact).
- Dữ liệu Weierstrass $(f, g)$ cho mặt cực tiểu $\operatorname{Re}\int \big( \frac12 f(1 - g^2), \frac{i}{2} f(1 + g^2), fg \big) \, dz$, với $\lambda = \frac12\lvert f \rvert(1 + \lvert g \rvert^2)$ và ánh xạ Gauss $g$ được đọc qua phép chiếu nổi (@thm:msf-weierstrass). Dữ liệu $(1, z)$ cho mặt Enneper. Dữ liệu $(e^{it} f, g)$ cho họ liên kết, mà các thành viên đẳng cự địa phương với nhau và có cùng pháp tuyến (@prop:msf-associate-family). Mặt dây xích và mặt đinh ốc là liên hợp.
- Một mặt cực tiểu có $K = -k_1^2 \le 0$ (@prop:msf-nonpositive), và ánh xạ Gauss của nó là bảo giác nơi $K \ne 0$ (@thm:msf-gauss-map-conformal). Với dữ liệu Weierstrass $K = -\big( 4\lvert g' \rvert / (\lvert f \rvert (1 + \lvert g \rvert^2)^2) \big)^2$ (@prop:msf-curvature-data), và mặt Enneper có độ cong toàn phần $-4\pi$ (@prop:msf-enneper-total).
- Mỗi đường cong đóng đơn có độ dài hữu hạn bao một mặt cực tiểu dạng đĩa (@thm:msf-douglas-rado). Hai vòng tròn bán kính $1$ ở khoảng cách $2c$ được nối bởi hai mặt dây xích khi $c < c^* \approx 0.6627$ và không được nối bởi mặt nào khi $c > c^*$ (@alg:msf-catenoid). Một đồ thị cực tiểu trên toàn mặt phẳng là một mặt phẳng (@thm:msf-bernstein).
- Phép nới lỏng giải phương trình mặt cực tiểu trên một lưới với sai số cấp $d^2$ (@alg:msf-relax). Các công thức Weierstrass-Enneper tính các mặt cực tiểu từ dữ liệu đa thức (@alg:msf-weierstrass).
