---
title: Bài tập
source: content/G2-classical-geometry/07-spherical-geometry/exercises.md
source_hash: "aa1b9e6d"
translator: agent
reviewed_by: ""
---

::: exercise exr:sph-new-york-madrid {level=1}
New York có vĩ độ $40.7128^\circ$ N và kinh độ $74.0060^\circ$ W, và Madrid có $40.4168^\circ$ N và $3.7038^\circ$ W. Tìm khoảng cách của chúng trên một mặt cầu bán kính $6371$ km.
:::

::: exercise exr:sph-three-right {level=1}
Một tam giác cầu có ba góc vuông. Tìm các cạnh và diện tích của nó. Nó phủ bao nhiêu phần của mặt cầu?
:::

::: exercise exr:sph-polar-octant {level=1}
Tìm tam giác cực của tam giác một phần tám có các đỉnh $e_1$, $e_2$, $e_3$. Kiểm tra @prop:sph-polar-duality cho nó.
:::

::: exercise exr:sph-cosines-dot {level=2}
Chứng minh rằng $\langle p \times q, r \times s \rangle = \langle p, r \rangle \langle q, s \rangle - \langle p, s \rangle \langle q, r \rangle$ với các vectơ của $\mathbb{R}^3$. Áp dụng nó cho các pháp tuyến $C \times A$ và $C \times B$, và chứng minh lại @thm:sph-law-cosines.
:::

::: exercise exr:sph-law-sines {level=2}
Cho $ABC$ là một tam giác cầu, và $\Delta$ là số trong chứng minh của @thm:sph-law-sines. Chứng tỏ rằng $\Delta$ là định thức của ma trận các tích trong của $A$, $B$, $C$. Suy ra $|\det(A, B, C)| = \sin a \sin b \sin C$.
:::

::: exercise exr:sph-small-cosines {level=2}
Một tam giác cầu đều có cạnh $a$ và góc $A$. Chứng tỏ rằng $\cos A = \cos a / (1 + \cos a)$. Tìm giới hạn của $A$ khi $a \to 0$, cạnh để $A = \pi/2$, và giới hạn của $A$ khi $a \to 2\pi/3$.
:::

::: exercise exr:sph-stereo-angles {level=2}
1. Cho $C$ là một đường tròn lớn không đi qua $N$. Chứng tỏ rằng ảnh $s(C)$ gặp đường tròn đơn vị tại hai điểm đối nhau.
2. Tìm ảnh của đường tròn lớn $x_1 = x_3$.
3. Chứng tỏ rằng ảnh của một kinh tuyến và ảnh của một vĩ tuyến gặp nhau dưới một góc vuông, như @thm:sph-stereographic-conformal dự đoán.
:::

::: exercise exr:sph-pentagon {level=2}
Một ngũ giác cầu đều có năm cạnh bằng nhau và năm góc bằng nhau $\alpha$, và nó nằm trong một nửa mặt cầu. Tìm diện tích của nó khi $\alpha = 2\pi/3$. Chứng tỏ rằng $\alpha > 3\pi/5$ với mỗi ngũ giác cầu đều. So sánh với mặt phẳng.
:::

::: exercise exr:sph-stereo-antipode {level=2}
Chứng minh hai công thức trong phần cuối của @sec:sph-stereographic: $s(-x) = -1/\overline{s(x)}$, và phép đối xứng qua xích đạo trở thành $z \mapsto 1/\bar{z}$. Chứng tỏ rằng ánh xạ $z \mapsto -1/\bar{z}$ không có điểm bất động, và giải thích điều này bằng mặt cầu.
:::

::: exercise exr:sph-fix-three {level=3}
1. Chứng minh rằng một phép đẳng cự của mặt cầu giữ cố định ba điểm không cùng nằm trên một đường tròn lớn là ánh xạ đồng nhất.
2. Cho $x$ và $y$ là các điểm của $S^2$ với $y \ne \pm x$. Chứng minh rằng một phép đẳng cự giữ cố định $x$ và $y$ là ánh xạ đồng nhất hoặc phép đối xứng qua đường tròn lớn đi qua $x$ và $y$. Dùng đẳng thức $A(p \times q) = \det(A) \, (Ap \times Aq)$ với $A \in \mathrm{O}(3)$.
:::

::: exercise exr:sph-twelve-pentagons {level=3}
Mặt cầu được phủ bởi $F$ ngũ giác cầu đều bằng nhau gặp nhau dọc theo các cạnh của chúng, với ba ngũ giác tại mỗi đỉnh. Chứng minh rằng $F = 12$ theo hai cách: bằng @thm:sph-girard, và bằng @thm:sph-legendre-euler. Khối đa diện nào cho một cách phủ như vậy?
:::

::: exercise exr:sph-angle-sum-range {level=3}
Chứng minh rằng tổng các góc của mỗi tam giác cầu nằm trong khoảng mở $(\pi, 3\pi)$. Dùng các tam giác đều để chứng tỏ rằng mỗi giá trị trong khoảng này đều xảy ra.
:::

::: exercise exr:sph-two-reflections {level=3}
Hai đường tròn lớn gặp nhau tại $u$ và $-u$ dưới góc $\theta$. Chứng minh rằng tích của các phép đối xứng qua chúng là một phép quay quanh trục đi qua $u$ một góc $2\theta$. Suy ra mỗi phép quay của mặt cầu là một tích của hai phép đối xứng.
:::

::: exercise exr:sph-solve-sas {level=3 compute=true}
Viết một chương trình giải một tam giác cầu từ hai cạnh $b$, $c$ và góc xen giữa $A$. Nó trả về $a$, $B$, $C$ và diện tích. Giải tam giác có $b = 60^\circ$, $c = 80^\circ$ và $A = 50^\circ$. Vì sao định lý sin là một cách kém để tìm $B$ và $C$ ở đây?
:::

::: exercise exr:sph-girard-invention {level=4 source=girard1629}
Năm 1629, Albert Girard phát biểu định lý của ông dưới dạng một tỉ lệ thức. Diện tích của một tam giác cầu so với diện tích của nửa mặt cầu bằng phần tổng các góc của nó vượt quá hai góc vuông so với bốn góc vuông.

1. Chứng tỏ rằng tỉ lệ thức này là @thm:sph-girard.
2. Phát biểu và chứng minh cùng tỉ lệ thức đó cho một đa giác cầu lồi $n$ cạnh nằm trong một nửa mặt cầu.
3. Dùng nó để tìm diện tích của hình vuông cầu có các đỉnh $(\pm 1, \pm 1, 1)/\sqrt{3}$.
:::

::: exercise exr:sph-legendre-euler {level=4 source=legendre1794}
Chứng minh của Legendre cho @thm:sph-legendre-euler chiếu khối đa diện từ một điểm $O$ bên trong nó.

1. Chứng tỏ rằng chứng minh đúng với mỗi khối đa diện có một điểm $O$ sao cho mỗi tia từ $O$ gặp biên đúng một lần, và không mặt nào nằm trong một mặt phẳng đi qua $O$.
2. Một khung ảnh là khối đa diện tạo bởi một hình vuông có một lỗ vuông, được làm dày. Chứng tỏ rằng nó có $V = 16$, $E = 32$ và $F = 16$ khi mỗi mặt là một tứ giác. Bước nào của chứng minh không đúng?
:::

::: exercise exr:sph-euler-trig {level=4 source=euler1782}
Năm 1782, Leonhard Euler suy ra các công thức của lượng giác cầu từ một vài nguyên lý đầu tiên. Cho $ABC$ là một tam giác cầu với $C = \pi/2$, và với các cạnh nhỏ hơn $\pi/2$. Chứng minh các công thức cho tam giác vuông:
$$\cos c = \cos a \cos b, \quad \sin a = \sin c \sin A, \quad \tan b = \tan c \cos A, \quad \tan a = \sin b \tan A.$$
Sau đó tìm các công thức khác của mỗi loại bằng cách đổi $a$ với $b$ và $A$ với $B$.
:::

## Cùng trao đổi

- Trên mặt cầu, tổng các góc của một tam giác đo diện tích của nó. Một tổng các góc nhỏ hơn $\pi$ gợi ý điều gì? So sánh với Chương 10.
- Những bản đồ Trái Đất nào vẽ các đường tròn lớn thành đường thẳng? Những bản đồ nào vẽ các đường tà hành thành đường thẳng? Một bản đồ có thể làm được cả hai không?
