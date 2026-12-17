---
title: Bài tập
source: content/G2-classical-geometry/09-projective-maps/exercises.md
source_hash: "2cef3a68"
translator: agent
reviewed_by: ""
---

::: exercise exr:pmap-cross-ratio-example {level=1}
Tính tỉ số kép $(0, 1; \infty, 2)$ trên đường thẳng xạ ảnh thực. Điểm $D$ nào cho $(0, 1; \infty, D) = -1$?
:::

::: exercise exr:pmap-diagonal {level=1}
Tìm các điểm và các đường thẳng của $\mathbf{P}^2(\mathbb{R})$ được ánh xạ $[\operatorname{diag}(1, 2, 3)]$ giữ cố định.
:::

::: exercise exr:pmap-polar-example {level=1}
Tìm đường đối cực của điểm $(2, 0)$ đối với đường tròn đơn vị. Tìm hai điểm mà nó cắt đường tròn, và kiểm tra rằng các tiếp tuyến tại hai điểm này đi qua $(2, 0)$.
:::

::: exercise exr:pmap-six-values-example {level=2}
Với những giá trị $\lambda \ne 0, 1$ nào trong $\mathbb{C}$ thì sáu giá trị của @thm:pmap-six-values không phân biệt đôi một? Những giá trị nào trong số này là số thực?
:::

::: exercise exr:pmap-fourth-harmonic {level=2}
Cho $A$, $B$, $C$ là ba điểm phân biệt của một đường thẳng $\ell$ trong $\mathbf{P}^2(F)$, với $\operatorname{char} F \ne 2$. Chọn một điểm $P$ nằm ngoài $\ell$ và một điểm $R$ trên đường thẳng $PC$ khác $P$ và $C$. Cho $Q = PA \cap RB$, $S = PB \cap RA$ và $D = QS \cap \ell$. Chứng minh rằng $(A, B; C, D) = -1$. Suy ra rằng $D$ không phụ thuộc vào việc chọn $R$ và $P$.
:::

::: exercise exr:pmap-three-fixed {level=2}
Cho $A$ là một ma trận khả nghịch cỡ $2 \times 2$ sao cho $[A]$ giữ cố định ba điểm phân biệt của $\mathbf{P}^1(F)$. Dùng vectơ riêng, chứng minh rằng $A$ là một bội của $I$. Sau đó tìm mọi ánh xạ xạ ảnh của đường thẳng thực giữ cố định $0$ và $\infty$, và mọi ánh xạ xạ ảnh giữ cố định $\infty$ và không giữ cố định điểm nào khác.
:::

::: exercise exr:pmap-affine-types {level=2}
Tìm một phép biến đổi xạ ảnh biến đường tròn $x^2 + y^2 = z^2$ thành cônic $x^2 - y^2 = z^2$, và một phép biến đổi xạ ảnh biến nó thành $xz = y^2$. Trong bản đồ $z = 1$, các ảnh là một đường hypebol và một parabol. Trong mỗi trường hợp, đường thẳng nào đi đến đường thẳng ở vô cực, và nó cắt đường tròn tại bao nhiêu điểm?
:::

::: exercise exr:pmap-pappus {level=2}
Cho $A$, $C$, $E$ là các điểm của đường thẳng $x = 0$ và $B$, $D$, $F$ là các điểm của đường thẳng $z = 0$ trong $\mathbf{P}^2(\mathbb{R})$, tất cả đều khác $[0 : 1 : 0]$. Tìm các điểm $A_\varepsilon, \dots, F_\varepsilon$ của cônic $xz = \varepsilon y^2$ dần tới $A, \dots, F$ khi $\varepsilon \to 0$. Dùng @thm:pmap-pascal và tích có hướng để có được @thm:rpp-pappus cho các điểm này, khi sáu điểm và các đường thẳng của hình lục giác phân biệt.
:::

::: exercise exr:pmap-conjugation {level=2}
Chứng minh rằng phép cộng tuyến $[x : y : z] \mapsto [\bar{x} : \bar{y} : \bar{z}]$ của $\mathbf{P}^2(\mathbb{C})$ không phải là một phép biến đổi xạ ảnh. Hãy dùng mục tiêu chuẩn.
:::

::: exercise exr:pmap-pgl-count {level=3}
Đếm các mục tiêu có thứ tự của $\mathbf{P}^2(\mathbb{F}_q)$: chọn lần lượt từng điểm trong bốn điểm. Sau đó đếm $\mathrm{GL}_3(\mathbb{F}_q)$ bằng cách chọn lần lượt từng cột, và chia cho hạt nhân của @prop:pmap-pgl-kernel. Kiểm tra rằng cả hai cách đếm đều cho $q^3(q^3 - 1)(q^2 - 1)$.
:::

::: exercise exr:pmap-perspectivity-fixed {level=3}
Cho $\ell \ne m$ là hai đường thẳng của $\mathbf{P}^2(F)$ cắt nhau tại $X_0$, và cho $\varphi \colon \ell \to m$ là một ánh xạ xạ ảnh với $\varphi(X_0) = X_0$. Chứng minh rằng $\varphi$ là một phép phối cảnh.
:::

::: exercise exr:pmap-five-points {level=3}
Cho $\operatorname{char} F \ne 2$. Chứng minh rằng năm điểm của $\mathbf{P}^2(F)$, không có ba điểm nào nằm trên một đường thẳng, nằm trên đúng một cônic xạ ảnh. Hãy dùng @thm:pmap-steiner với hai trong các điểm làm $P$ và $Q$, và dùng đối ngẫu của @exr:pmap-perspectivity-fixed.
:::

::: exercise exr:pmap-polar-ruler {level=3}
Cho $P$ là một điểm nằm ngoài một cônic $C$. Vẽ hai đường thẳng qua $P$ cắt $C$ tại $A$, $B$ và tại $C'$, $D'$. Chứng minh rằng các điểm $AC' \cap BD'$ và $AD' \cap BC'$ nằm trên đường đối cực của $P$. Trước hết hãy chỉ ra rằng đường đối cực cắt đường thẳng $AB$ tại điểm liên hợp điều hòa của $P$ đối với $A$ và $B$. Điều này cho đường đối cực bằng thước kẻ, không dùng compa.
:::

::: exercise exr:pmap-rectify {level=3 compute=true}
Một bức ảnh chụp một tờ giấy hình chữ nhật với các góc $(0, 0)$, $(2, 0)$, $(2, 1)$, $(0, 1)$. Trong bức ảnh, các góc nằm tại $(0, 0)$, $(4, 0)$, $(3, 2)$, $(1, 2)$. Dùng @alg:pmap-four-points trên $\mathbb{R}$ để tìm ánh xạ xạ ảnh $H$ từ tờ giấy đến bức ảnh, và nghịch đảo của nó. Tâm của tờ giấy nằm ở đâu trong bức ảnh? Kiểm tra rằng nó là giao điểm của các đường chéo. Tìm ảnh của đường thẳng ở vô cực, tức là đường chân trời của bức ảnh.
:::

::: exercise exr:pmap-pascal-hexagram {level=4 source=pascal1640}
Sáu điểm phân biệt của một cônic, lấy theo mọi thứ tự, cho $6!$ hình lục giác. Hai thứ tự cho cùng một hình lục giác khi chúng khác nhau bởi một phép quay vòng hoặc một phép đảo ngược. Chứng tỏ rằng có $60$ hình lục giác, và do đó có $60$ đường thẳng Pascal. Lấy sáu điểm của một đường elip thực và tính $60$ đường thẳng đó bằng chương trình. Tìm các điểm nằm trên ba đường thẳng trở lên trong số đó, và đếm chúng.
:::

::: exercise exr:pmap-von-staudt {level=4 source=staudt1847}
Von Staudt định nghĩa một phép xạ ảnh của đường thẳng thực là một song ánh biến hàng điểm điều hòa thành hàng điểm điều hòa. Cho $f$ là một song ánh như vậy của $\mathbf{P}^1(\mathbb{R})$ với $f(\infty) = \infty$, $f(0) = 0$ và $f(1) = 1$. Dùng @ex:pmap-midpoint để chứng tỏ rằng $f$ biến trung điểm thành trung điểm, và suy ra $f(x + y) = f(x) + f(y)$. Dùng hàng điểm điều hòa $(x, -x; 1, x^2)$ với $x > 0$ để chứng tỏ $f(x^2) = f(x)^2$. Kết luận rằng $f$ giữ nguyên thứ tự của $\mathbb{R}$, và do đó $f$ là ánh xạ đồng nhất.
:::

::: exercise exr:pmap-poncelet-reciprocal {level=4 source=poncelet1822}
Poncelet biến các định lý về một đường tròn thành các định lý về cônic nhờ các đường đối cực đối với một đường tròn cố định. Lấy đường tròn đơn vị làm đường tròn cố định, và cho $K$ là đường tròn $(x - c)^2 + y^2 = r^2$ với $r > 0$. Chứng minh rằng các đường đối cực của các điểm của $K$ là các tiếp tuyến của một cônic. Chứng minh rằng trong bản đồ $z = 1$, cônic này là một đường elip, một parabol hay một đường hypebol khi $|c| < r$, $|c| = r$ hay $|c| > r$.
:::

## Cùng trao đổi

- Một ánh xạ xạ ảnh có thể biến một đường tròn thành một đường hypebol. Bạn có thể tin những tính chất nào của một hình trong một bức ảnh, và không thể tin những tính chất nào?
- Định lý Pascal có một chứng minh vài dòng bằng tọa độ, và Pascal không có tọa độ nào trong số đó. Một chứng minh bằng tọa độ cho bạn biết điều gì, và nó che giấu điều gì?
