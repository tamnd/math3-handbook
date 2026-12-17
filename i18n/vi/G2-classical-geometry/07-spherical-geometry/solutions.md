---
title: Lời giải
source: content/G2-classical-geometry/07-spherical-geometry/solutions.md
source_hash: "8e39c608"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sph-great-circles
1. $\arccos(1/\sqrt{2}) = \pi/4$ và $\arccos(-1) = \pi$.
2. $(1, 0, 0) \times (0, 0, 1) = (0, -1, 0)$, nên các cực là $\pm(0, 1, 0)$, và $x_2 = 0$.
3. Các cực là $e_3$ và $e_1$, và $e_3 \times e_1 = e_2$. Các đường tròn gặp nhau tại $(0, \pm 1, 0)$.
:::

::: answer chk:sph-isometries
1. Cực là $n = (1, -1, 0)/\sqrt{2}$, và $\sigma(x_1, x_2, x_3) = (x_2, x_1, x_3)$. Gương là đường tròn lớn $x_1 = x_2$.
2. Không, vì $-I$ không giữ cố định điểm nào. Nó là tích của các phép đối xứng qua $x_1 = 0$, $x_2 = 0$ và $x_3 = 0$, và nó cần ba phép, vì $\det(-I) = -1$.
3. Phép đối xứng qua xích đạo, như trong chứng minh của @thm:sph-three-reflections.
:::

::: answer chk:sph-trigonometry
1. $\cos(\pi/3) = \cos^2(\pi/3) + \sin^2(\pi/3) \cos A$ cho $1/2 = 1/4 + (3/4) \cos A$, nên $\cos A = 1/3$ và $A \approx 70.5^\circ$.
2. Theo @prop:sph-polar-duality, các cạnh là $\pi - \pi/2 = \pi/2$, $\pi/2$ và $\pi - \pi/3 = 2\pi/3$.
3. Định lý đối ngẫu tại $A$ cho $0 = \sin C \cos a$, nên $a = \pi/2$, và tương tự $b = \pi/2$.
:::

::: answer chk:sph-area
1. Diện tích của nó là $2\pi/3$, tức là một phần sáu của $4\pi$.
2. $\pi/2 + \pi/3 + \pi/4 - \pi = \pi/12$.
3. Không. Tổng các góc sẽ là $\pi$, nên theo @thm:sph-girard diện tích sẽ bằng $0$.
:::

::: answer chk:sph-stereographic
1. $(1, 0)$, $(0, 0)$ và $(0, 3)$, vì $1 - 4/5 = 1/5$.
2. Xích đạo được biến thành đường tròn đơn vị, và một kinh tuyến được biến thành một đường thẳng đi qua $0$, vì nó là một đường tròn đi qua $N$.
3. Với $r^2 = 2$ ta được $(2, 2, 1)/3$.
:::

::: answer chk:sph-elliptic
1. Tích trong là $-1/\sqrt{2}$, giá trị tuyệt đối của nó là $1/\sqrt{2}$, và khoảng cách là $\pi/4$.
2. Tích có hướng của các cực $(1, 0, 0)$ và $(0, 1, -1)$ cho cặp $\pm (0, 1, 1)/\sqrt{2}$.
3. Khoảng cách lớn nhất là $\pi/2$, chẳng hạn với các điểm của $e_1$ và $e_2$.
:::

::: answer chk:sph-compute
1. Arccos mất độ chính xác với các góc gần $0$ và $\pi$, và các vectơ tiếp xúc sẽ cần được chuẩn hóa.
2. Xích đạo là một đường tròn lớn và cũng là một đường tà hành với góc phương vị $90^\circ$, nên cả hai khoảng cách đều là $6371 \cdot \pi/2 \approx 10008$ km.
3. Các trung điểm là $(1, 1, 0)/\sqrt{2}$, $(0, 1, 1)/\sqrt{2}$ và $(1, 0, 1)/\sqrt{2}$, và mỗi hai điểm cách nhau $1$.
:::

## Bài tập

::: solution exr:sph-new-york-madrid
Tích trong của hai điểm là $0.6174$, nên khoảng cách là $\arccos 0.6174 = 0.9054$, tức là $51.87^\circ$, hay $6371 \cdot 0.9054 \approx 5768$ km.
:::

::: solution exr:sph-three-right
Theo @thm:sph-dual-law-cosines, $\cos a = (\cos A + \cos B \cos C)/(\sin B \sin C) = 0$, nên $a = b = c = \pi/2$. Theo @thm:sph-girard, diện tích là $3\pi/2 - \pi = \pi/2$, một phần tám của mặt cầu.
:::

::: solution exr:sph-polar-octant
Vectơ đơn vị trực giao với $e_2$ và $e_3$ với $\langle A', e_1 \rangle > 0$ là $e_1$. Vậy tam giác một phần tám là tam giác cực của chính nó, và quả thật $\pi - \pi/2 = \pi/2$.
:::

::: hint exr:sph-cosines-dot
Viết $\langle p \times q, r \times s \rangle = \langle p, q \times (r \times s) \rangle$ và khai triển $q \times (r \times s) = \langle q, s \rangle r - \langle q, r \rangle s$. Với các pháp tuyến, $\langle C \times A, C \times B \rangle = \cos c - \cos a \cos b$, và $|C \times A| = \sin b$, $|C \times B| = \sin a$, và góc giữa các pháp tuyến là $C$.
:::

::: hint exr:sph-law-sines
Khai triển định thức của ma trận có các phần tử $1$ trên đường chéo và $\cos a$, $\cos b$, $\cos c$ ở những chỗ khác. Ma trận này là $N^{\mathsf{T}} N$, trong đó $N$ có các cột $A$, $B$, $C$, nên $\Delta = \det(N)^2$. Chứng minh của @thm:sph-law-sines cho $\Delta = \sin^2 a \sin^2 b \sin^2 C$.
:::

::: hint exr:sph-small-cosines
Định lý côsin cho $\cos a = \cos^2 a + \sin^2 a \cos A$, và $\sin^2 a = (1 - \cos a)(1 + \cos a)$. Các giới hạn là $\pi/3$ và $\pi$, và $A = \pi/2$ khi $a = \pi/2$.
:::

::: solution exr:sph-stereo-angles
1. Đường tròn $C$ gặp xích đạo tại hai điểm xuyên tâm đối $\pm w$, và $s$ giữ cố định xích đạo.
2. Ở đây $\alpha = 1/\sqrt{2}$, $\beta = 0$, $\gamma = -1/\sqrt{2}$, $h = 0$. Theo @thm:sph-stereographic-circles, ảnh là đường tròn có tâm $(1, 0)$ và bán kính $\sqrt{2}$. Nó đi qua $(0, \pm 1)$.
3. Một kinh tuyến được biến thành một đường thẳng đi qua $0$, và một vĩ tuyến $x_3 = h$ được biến thành một đường tròn có tâm $0$. Chúng gặp nhau dưới một góc vuông.
:::

::: solution exr:sph-pentagon
Cắt ngũ giác thành ba tam giác bằng các cung đi từ một đỉnh. Theo @thm:sph-girard, diện tích của nó là $5\alpha - 3\pi$, bằng $\pi/3$ khi $\alpha = 2\pi/3$. Diện tích dương, nên $\alpha > 3\pi/5 = 108^\circ$, góc của một ngũ giác đều trong mặt phẳng.
:::

::: hint exr:sph-stereo-antipode
Dùng $|z|^2 = (1 + x_3)/(1 - x_3)$, nên $1/\bar{z} = z/|z|^2 = (x_1 + i x_2)/(1 + x_3)$. Một điểm bất động của $z \mapsto -1/\bar{z}$ sẽ có $|z|^2 = -1$, và ánh xạ xuyên tâm đối cũng không có điểm bất động.
:::

::: hint exr:sph-fix-three
(1) Theo @thm:sph-isometries, phép đẳng cự là một ma trận $A$ giữ cố định một cơ sở, nên $A = I$. (2) Đặt $w = x \times y$. Khi đó $A w = \det(A) \, w$. Nếu $\det A = 1$, dùng (1). Nếu $\det A = -1$, thì $A$ trùng với phép đối xứng có cực $w/|w|$ trên $x$, $y$, $w$.
:::

::: hint exr:sph-twelve-pentagons
Mỗi góc bằng $2\pi/3$, nên theo @exr:sph-pentagon mỗi ngũ giác có diện tích $\pi/3$, và $F \pi/3 = 4\pi$. Với công thức Euler, đếm $E = 5F/2$ và $V = 5F/3$, nên $F/6 = 2$. Khối mười hai mặt đều cho cách phủ này.
:::

::: hint exr:sph-angle-sum-range
Nửa mặt cầu $\langle x, A' \rangle \ge 0$ là hợp của $T$, $T_B$, $T_C$ và $-T_A$ trong chứng minh của @thm:sph-girard, nên $\operatorname{area}(T) < 2\pi$. Với các giá trị, dùng @exr:sph-small-cosines: một tam giác đều có cạnh $a$ tồn tại với $0 < a < 2\pi/3$, và góc của nó chạy khắp $(\pi/3, \pi)$.
:::

::: hint exr:sph-two-reflections
Cả hai phép đối xứng đều giữ cố định $u$ và biến mặt phẳng $P$ trực giao với $u$ thành chính nó. Trong $P$, chúng là các phép phản xạ qua hai đường thẳng đi qua $0$ tạo với nhau góc $\theta$, và tích của chúng là phép quay một góc $2\theta$. Với chiều ngược lại, lấy hai đường tròn lớn đi qua trục, tạo với nhau một nửa góc quay.
:::

::: hint exr:sph-solve-sas
Tìm $a$ bằng @thm:sph-law-cosines. Sau đó giải cùng định lý đó theo $\cos B$ và $\cos C$, rồi tìm $B$ và $C$ bằng arccos. Tam giác có $a = 50.58^\circ$, $B = 59.18^\circ$, $C = 102.42^\circ$ và diện tích $0.5516$. Định lý sin chỉ cho $\sin C$, và arcsin cho $C = 77.58^\circ$, vì $C$ và $\pi - C$ có cùng giá trị sin. Góc $C$ thật là góc tù.
:::

::: hint exr:sph-girard-invention
(1) Nửa mặt cầu có diện tích $2\pi$, và bốn góc vuông là $2\pi$. (2) Cắt đa giác thành $n - 2$ tam giác: diện tích của nó là tổng các góc của nó trừ đi $(n - 2)\pi$. (3) Hình vuông là một mặt của hình lập phương chiếu từ tâm của nó, có diện tích $4\pi/6$ và bốn góc $2\pi/3$.
:::

::: hint exr:sph-legendre-euler
(1) Mỗi mặt được biến thành một đa giác cầu lồi, và các ảnh phủ mặt cầu đúng một lần. (2) Khung có $8 + 8$ đỉnh, $16$ mặt tứ giác và $12 + 12 + 8$ cạnh. Không có điểm $O$ nào nhìn thấy toàn bộ biên dọc theo các tia gặp biên đúng một lần.
:::

::: hint exr:sph-euler-trig
Với hai công thức đầu, thay $\cos C = 0$ và $\sin C = 1$ vào định lý côsin và định lý sin. Với công thức thứ ba, thay $\cos a = \cos c / \cos b$ vào định lý côsin tại $A$ và dùng $1 - \cos^2 b = \sin^2 b$. Với công thức thứ tư, viết $\tan A = \sin A / \cos A$ và dùng ba công thức đầu.
:::
