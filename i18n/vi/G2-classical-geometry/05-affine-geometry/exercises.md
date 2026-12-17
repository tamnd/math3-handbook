---
title: Bài tập
source: content/G2-classical-geometry/05-affine-geometry/exercises.md
source_hash: "4120010a"
translator: agent
reviewed_by: ""
---

::: exercise exr:afg-centroid-incentre {level=1}
Cho $A = (0, 0)$, $B = (4, 0)$, $C = (0, 3)$. Tìm tọa độ trọng tâm của trọng tâm tam giác $ABC$. Tâm đường tròn nội tiếp là $(a A + b B + c C)/(a + b + c)$, với các độ dài cạnh $a$, $b$, $c$. Hãy tìm nó, và kiểm tra rằng nó cách mỗi đường thẳng chứa cạnh một khoảng $1$.
:::

::: exercise exr:afg-triangle-map {level=1}
Tìm ánh xạ afin của $\mathbb{R}^2$ biến $(1, 0)$, $(0, 1)$, $(1, 1)$ thành $(0, 0)$, $(2, 0)$, $(0, 2)$, dưới dạng $x \mapsto Mx + t$. Nó biến $(0, 0)$ thành điểm nào?
:::

::: exercise exr:afg-span-three {level=1}
Tìm bao afin của các điểm $(1, 0, 0)$, $(0, 1, 1)$, $(2, 1, 0)$ của $\mathbb{R}^3$ dưới dạng tập nghiệm của một phương trình tuyến tính.
:::

::: exercise exr:afg-medians {level=2}
Chứng minh @prop:afg-centroid cho các tam giác trong $\mathbb{R}^2$ bằng phương pháp của @sec:afg-ceva-menelaus: kiểm tra nó với tam giác $(0, 0)$, $(2, 0)$, $(1, \sqrt3)$, và dùng một ánh xạ afin.
:::

::: exercise exr:afg-varignon-area {level=2}
Cho $ABCD$ là một tứ giác lồi trong $\mathbb{R}^2$. Chứng minh rằng diện tích của hình bình hành Varignon $KLMN$ của @prop:afg-varignon bằng một nửa diện tích của $ABCD$.
:::

::: exercise exr:afg-area-ratio {level=2}
Cho $f(x) = Mx + t$ là một ánh xạ afin của $\mathbb{R}^2$. Chứng minh rằng $f$ nhân diện tích với $|\det M|$. Suy ra rằng ba đường trung tuyến cắt một tam giác thành sáu tam giác có diện tích bằng nhau.
:::

::: exercise exr:afg-agl-line {level=2}
Chứng minh rằng $|\mathrm{AGL}_1(\mathbb{F}_p)| = p(p - 1)$ với một số nguyên tố $p$. Tìm $|\mathrm{AGL}_2(\mathbb{F}_q)|$.
:::

::: exercise exr:afg-helly-nonconvex {level=2}
Tìm ba tập trong $\mathbb{R}^2$, mỗi tập là hợp của hai hình tròn, sao cho mỗi hai tập gặp nhau, nhưng ba tập không có điểm chung. Sau đó tìm bốn tập liên thông trong $\mathbb{R}^2$, mỗi ba tập gặp nhau, nhưng cả bốn không có điểm chung. Bước nào của chứng minh @thm:afg-helly không đúng?
:::

::: exercise exr:afg-fundamental-rationals {level=3}
Chứng minh rằng một song ánh của $\mathbb{Q}^2$ biến mỗi đường thẳng thành một đường thẳng là afin. Hãy điều chỉnh chứng minh của @thm:afg-fundamental.
:::

::: exercise exr:afg-caratheodory {level=3}
Chứng minh @thm:afg-caratheodory. Cho $X = \sum_{i=1}^{k} \lambda_i X_i$ là một tổ hợp lồi với mọi $\lambda_i > 0$ và $k \ge n + 2$. Lấy một quan hệ phụ thuộc $\sum_i c_i X_i = 0$ với $\sum_i c_i = 0$, và chứng minh rằng $\lambda_i - t c_i$ với một $t > 0$ thích hợp cho một tổ hợp lồi có ít điểm hơn.
:::

::: exercise exr:afg-helly-infinite {level=3}
1. Chứng minh trực tiếp @thm:afg-helly cho các khoảng đóng của $\mathbb{R}$.
2. Cho $\mathcal{F}$ là một họ vô hạn các tập lồi compact trong $\mathbb{R}^n$, mỗi $n + 1$ tập trong đó gặp nhau. Chứng minh rằng mọi tập của $\mathcal{F}$ có một điểm chung.
3. Chứng minh rằng phần 2 không đúng với các tập đóng $[k, \infty)$, $k = 1, 2, 3, \dots$ của $\mathbb{R}$.
:::

::: exercise exr:afg-f2-bijections {level=3}
Trong $\mathbb{F}_2^n$, mỗi đường thẳng có đúng hai điểm, nên mỗi song ánh biến đường thẳng thành đường thẳng.

1. Chứng minh rằng mỗi song ánh của $\mathbb{F}_2^2$ là afin.
2. Chứng minh rằng song ánh của $\mathbb{F}_2^3$ đổi chỗ $(0, 0, 0)$ và $(1, 0, 0)$ và giữ cố định sáu điểm còn lại không afin.
3. Bước nào của chứng minh @thm:afg-fundamental không đúng trên $\mathbb{F}_2$? Chứng minh rằng song ánh của phần 2 không biến mỗi mặt phẳng thành một mặt phẳng.
:::

::: exercise exr:afg-helly-discs {level=3 compute=true}
Viết một chương trình vẽ $m$ hình tròn ngẫu nhiên và quyết định xem mỗi ba hình tròn và cả $m$ hình tròn có một điểm chung hay không. Chạy nó nhiều lần, và kiểm tra @thm:afg-helly.
:::

::: exercise exr:afg-mobius-areas {level=4 source=mobius1827}
Cho $X_1$, $X_2$, $X_3$ có tọa độ trọng tâm $(x_i, y_i, z_i)$ đối với tam giác $ABC$.

1. Chứng minh rằng diện tích có dấu của $X_1 X_2 X_3$ bằng $\det [x_i \ y_i \ z_i]$ nhân với diện tích có dấu của $ABC$.
2. Cho $P$, $Q$, $R$ là các điểm của các cạnh $BC$, $CA$, $AB$ với $\overline{BP}/\overline{PC} = \overline{CQ}/\overline{QA} = \overline{AR}/\overline{RB} = 2$. Chứng minh rằng các đường Ceva $AP$, $BQ$, $CR$ giới hạn một tam giác có diện tích bằng một phần bảy diện tích của $ABC$.
:::

::: exercise exr:afg-helly-sharp {level=4 source=helly1923}
Chứng minh rằng không thể làm số $n + 1$ trong @thm:afg-helly nhỏ hơn: tìm $n + 1$ tập lồi trong $\mathbb{R}^n$, mỗi $n$ tập trong đó gặp nhau, nhưng tất cả không có điểm chung.
:::

::: exercise exr:afg-radon-sharp {level=4 source=radon1921}
Chứng minh rằng số $n + 2$ là nhỏ nhất có thể: $n + 1$ điểm độc lập afin của $\mathbb{R}^n$ không có phân hoạch Radon. Sau đó chứng minh rằng bốn điểm trong mặt phẳng, không có ba điểm nào nằm trên một đường thẳng, có đúng một phân hoạch Radon, và nó có dạng (a) hoặc (b) của @fig:afg-radon.
:::

## Cùng trao đổi

- Những sự kiện nào của hình học ở trường còn đúng trong hình học afin, và những sự kiện nào cần đến khoảng cách?
- Định lý cơ bản đúng trên $\mathbb{R}$ và $\mathbb{Q}$, sai trên $\mathbb{C}$ và $\mathbb{F}_2$, và gần đúng trên các trường khác. Mỗi trường hợp không đúng nói gì về trường?
- Dự án: vẽ ảnh của một lục giác đều qua các ánh xạ afin ngẫu nhiên. Những tính chất nào của lục giác còn được giữ lại?
