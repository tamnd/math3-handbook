---
title: Tóm tắt
source: content/N5-complex-analysis/13-elliptic/summary.md
source_hash: "5614af84"
translator: agent
reviewed_by: ""
---

- Một dàn là $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$ với $\omega_2/\omega_1 \notin \mathbb{R}$. Một hàm eliptic là một hàm phân hình nhận mọi $\omega \in \Lambda$ làm chu kỳ. Nó là một hàm trên xuyến phức $\mathbb{C}/\Lambda$, và một hình bình hành cơ bản chứa một điểm của mỗi lớp (@def:ell-lattice, @def:ell-elliptic-function, @def:ell-fundamental-parallelogram, @def:ell-torus).
- Các định lý Liouville nói bốn điều. Một hàm eliptic không có cực điểm là hằng; tổng các thặng dư trong một hình bình hành bằng $0$; số không điểm bằng số cực điểm, và số đó là cấp. Tổng các không điểm trừ tổng các cực điểm nằm trong $\Lambda$. Không có hàm eliptic nào cấp $1$ (@thm:ell-liouville-constant, @thm:ell-residue-sum, @thm:ell-zeros-poles, @thm:ell-abel, @cor:ell-no-order-one).
- Chuỗi $\sum' |\omega|^{-s}$ hội tụ với $s > 2$ (@prop:ell-lattice-sum). Hàm $\wp(z) = z^{-2} + \sum' ((z - \omega)^{-2} - \omega^{-2})$ chẵn và là hàm eliptic cấp $2$, với chuỗi Laurent $z^{-2} + \sum (2n + 1) G_{2n+2} z^{2n}$ (@def:ell-wp, @thm:ell-wp-elliptic, @def:ell-eisenstein, @prop:ell-wp-laurent).
- $\wp'^2 = 4\wp^3 - g_2\wp - g_3$ với $g_2 = 60 G_4$, $g_3 = 140 G_6$ (@thm:ell-differential-equation). Các giá trị $e_1, e_2, e_3$ tại các nửa chu kỳ là các nghiệm phân biệt của đa thức bậc ba (@prop:ell-distinct-roots). Mọi hàm eliptic đều có dạng $R_1(\wp) + \wp' R_2(\wp)$ (@thm:ell-rational-in-wp).
- $z \mapsto (\wp(z), \wp'(z))$ là một song ánh từ xuyến lên đường cong eliptic $y^2 = 4x^3 - g_2 x - g_3$ cùng một điểm ở vô cực (@def:ell-elliptic-curve, @prop:ell-torus-curve). Định lý cộng cho $\wp(z + w)$, và phép dựng dây cung biến đường cong thành một nhóm đẳng cấu với $\mathbb{C}/\Lambda$ (@thm:ell-addition, @eq:ell-group-law).
- $\wp$ đảo ngược tích phân eliptic $\int dt/\sqrt{4t^3 - g_2 t - g_3}$, và các nửa chu kỳ là các tích phân đầy đủ (@def:ell-elliptic-integral, @eq:ell-inversion). Chu kỳ của một con lắc là $4\sqrt{L/g} \, K(\sin\frac{\theta_0}{2})$ (@eq:ell-pendulum).
- Trung bình cộng-nhân hội tụ bậc hai, và $\int_0^{\pi/2} (a^2\cos^2\varphi + b^2\sin^2\varphi)^{-1/2} d\varphi = \pi/(2M(a, b))$. Nó cho $K(k)$ và các chu kỳ thực chỉ sau vài bước (@def:ell-agm, @thm:ell-agm-period, @eq:ell-half-period).
- Các dàn sai khác phép co giãn là các điểm của $\mathbb{H}$ sai khác nhóm modula $\mathrm{SL}_2(\mathbb{Z})$, với miền cơ bản $|\operatorname{Re}\tau| \le \frac12$, $|\tau| \ge 1$ (@def:ell-modular-group, @prop:ell-similar-lattices, @prop:ell-fundamental-domain). Bất biến $j$ $1728 g_2^3/(g_2^3 - 27 g_3^2)$ phân loại chúng, và mọi đường cong eliptic đều đến từ một dàn (@def:ell-j-invariant, @thm:ell-uniformization).
