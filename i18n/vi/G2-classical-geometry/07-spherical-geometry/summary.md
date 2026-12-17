---
title: Tóm tắt
source: content/G2-classical-geometry/07-spherical-geometry/summary.md
source_hash: "c407b7c1"
translator: agent
reviewed_by: ""
---

- Các đường thẳng của mặt cầu là các đường tròn lớn (@def:sph-great-circle), và hai đường trong số đó gặp nhau tại hai điểm xuyên tâm đối (@def:sph-antipodal, @prop:sph-great-circles-meet). Khoảng cách $d(x, y) = \arccos \langle x, y \rangle$ thỏa bất đẳng thức tam giác (@def:sph-distance, @thm:sph-triangle-inequality).
- Các phép đẳng cự của mặt cầu là các ma trận trực giao (@def:sph-isometry, @thm:sph-isometries). Mỗi phép là một tích của nhiều nhất ba phép đối xứng qua các đường tròn lớn (@def:sph-reflection, @thm:sph-three-reflections).
- Một tam giác cầu có các cạnh và các góc trong $(0, \pi)$ (@def:sph-triangle). Ba định lý liên hệ chúng (@thm:sph-law-cosines, @thm:sph-dual-law-cosines, @thm:sph-law-sines). Tam giác cực đổi các cạnh với các góc bù của các góc (@def:sph-polar-triangle, @prop:sph-polar-duality).
- Một múi cầu có góc $\alpha$ có diện tích $2\alpha$ (@def:sph-lune, @prop:sph-lune-area). Định lý Girard nói rằng diện tích của một tam giác cầu bằng số dư cầu $A + B + C - \pi$ của nó (@def:sph-excess, @thm:sph-girard). Vậy hai tam giác có các góc bằng nhau thì bằng nhau (@cor:sph-no-similar), và công thức Euler $V - E + F = 2$ được suy ra (@thm:sph-legendre-euler).
- Phép chiếu nổi (@def:sph-stereographic) biến đường tròn thành đường tròn và đường thẳng, và nó giữ nguyên góc (@thm:sph-stereographic-circles, @thm:sph-stereographic-conformal).
- Mặt phẳng eliptic là mặt cầu với các điểm xuyên tâm đối được đồng nhất (@def:sph-elliptic-plane). Hai đường thẳng của nó gặp nhau tại đúng một điểm (@prop:sph-elliptic-lines).
- @alg:sph-solve giải một tam giác từ các đỉnh của nó bằng atan2, và @alg:sph-area tính diện tích của nó theo hai cách.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S^2$ | mặt cầu đơn vị của $\mathbb{R}^3$, các vectơ có độ dài $1$ | @sec:sph-great-circles |
| $d(x, y)$ | khoảng cách cầu $\arccos \langle x, y \rangle$ của hai điểm của mặt cầu đơn vị | @sec:sph-great-circles |
| $\sigma_C$ | phép đối xứng của mặt cầu đơn vị qua đường tròn lớn $C$ | @sec:sph-isometries |
