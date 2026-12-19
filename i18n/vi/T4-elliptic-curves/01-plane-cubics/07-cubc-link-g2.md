---
title: "Liên kết: mặt phẳng xạ ảnh trong hình học"
source: content/T4-elliptic-curves/01-plane-cubics/07-cubc-link-g2.md
source_hash: "819877c8"
translator: agent
reviewed_by: ""
---

G2 dựng mặt phẳng xạ ảnh từ hình học, như mặt phẳng của một họa sĩ, trong đó các đường thẳng song song cắt nhau. Mục này đối chiếu nó với mặt phẳng của chương này; các chương sau không dùng mục này.

## Điểm ở vô cực, bản đồ và cônic {#sec:cubc-link-projective link=G2}

G2, Chương 8, bắt đầu từ phép vẽ phối cảnh: mỗi lớp đường thẳng song song nhận một điểm mới, một [[point-at-infinity|điểm ở vô cực]] (@def:rpp-point-at-infinity), và các điểm mới tạo thành một đường thẳng mới. Sau đó G2 định nghĩa [[projective-space|không gian xạ ảnh]] $\mathbf{P}(V)$ của một không gian vectơ $V$ trên một trường $F$ bất kỳ là tập các không gian con số chiều 1 của nó (@def:rpp-projective-space). Với $V = F^3$, đây là mặt phẳng $\mathbb{P}^2(K)$ của @def:cubc-projective-plane, với $F = K$; G2 viết $\mathbf{P}^2(F)$. [[affine-chart|Bản đồ afin]] của G2 (@def:rpp-affine-chart) là bản đồ $z \neq 0$ của @sec:cubc-projective.

[[fano-plane|Mặt phẳng Fano]] của G2 (@prop:rpp-fano) là mặt phẳng $\mathbb{P}^2(\mathbb{F}_2)$ của @prop:cubc-fp-plane, với bảy điểm và bảy đường thẳng của nó. Các tiên đề mặt phẳng của G2 đối xứng giữa điểm và đường thẳng, và G2 biến điều này thành nguyên lý [[projective-duality|đối ngẫu xạ ảnh]] (@thm:rpp-duality). Theo tọa độ, nó gửi $[a : b : c]$ tới đường thẳng $aX + bY + cZ = 0$. Các tiếp tuyến của một cônic không kỳ dị tạo thành một cônic trong mặt phẳng đối ngẫu; trên $\mathbb{C}$, các tiếp tuyến của một đường bậc ba không kỳ dị tạo thành một đường cong bậc 6.

G2, Chương 9, nghiên cứu [[projective-conic|cônic xạ ảnh]] $x^{\mathsf T}Sx = 0$ với $S$ đối xứng và khả nghịch (@def:pmap-projective-conic). Nó là một đường cong phẳng xạ ảnh bậc 2 (@def:cubc-projective-curve), và là ảnh của $xz = y^2$ qua một phép biến đổi xạ ảnh (@thm:pmap-conic-normal-form). G2 tham số hóa $xz = y^2$ bằng $[s : t] \mapsto [s^2 : st : t^2]$ (@prop:pmap-conic-parametrization). Một đường cong $H = 0$ bậc $d$ trở thành dạng hai biến $H(s^2, st, t^2)$ bậc $2d$, cho ta một chứng minh thứ hai của @prop:cubc-bezout-conic. @ex:cubc-parabola-e2 đã dùng cùng ánh xạ này.

Một cônic là một bản sao của đường thẳng, với $q + 1$ điểm trên $\mathbb{F}_q$. Một đường bậc ba không kỳ dị thì không (@thm:cubc-not-rational), và số điểm của nó thay đổi: đường bậc ba $y^2 = x^3 + 1$ có $6 = 5 + 1$ điểm trên $\mathbb{F}_5$, nhưng có 12 điểm trên $\mathbb{F}_7$.

::: check chk:cubc-link-g2
1. Trong mặt phẳng $\mathbb{P}^2(\mathbb{F}_2)$, liệt kê ba điểm của đường thẳng $X + Y + Z = 0$, và kiểm tra rằng điểm thứ ba là tổng của hai điểm đầu.
2. Cônic $xz = y^2$ cắt đường bậc ba $y^3 = xz^2$. Thay $[s^2 : st : t^2]$ vào và tìm dạng hai biến bậc 6 cùng các nghiệm của nó.
:::
