---
title: Diện tích mặt
source: content/N2-multivariable-calculus/14-surfaces/03-surf-area.md
source_hash: "c21484a2"
translator: agent
reviewed_by: ""
---

Cho $\mathbf{r}$ là một mảnh mặt chính quy trên $D$, và cắt $D$ thành các hình chữ nhật nhỏ có các cạnh $\Delta u$ và $\Delta v$. Gần một góc $(u_0, v_0)$, ánh xạ gần với xấp xỉ tuyến tính của nó,
$$ \mathbf{r}(u_0 + s, \ v_0 + t) \approx \mathbf{r}(u_0, v_0) + s \, \mathbf{r}_u(u_0, v_0) + t \, \mathbf{r}_v(u_0, v_0) . $$
Ánh xạ afin này biến hình chữ nhật $[u_0, u_0 + \Delta u] \times [v_0, v_0 + \Delta v]$ thành hình bình hành dựng trên các vectơ $\Delta u \, \mathbf{r}_u$ và $\Delta v \, \mathbf{r}_v$. Theo @prop:cross-orthogonal, diện tích của nó là
$$ \lVert \Delta u \, \mathbf{r}_u \times \Delta v \, \mathbf{r}_v \rVert = \lVert \mathbf{N}(u_0, v_0) \rVert \, \Delta u \, \Delta v . $$
Vậy ảnh của hình chữ nhật nhỏ có diện tích gần với $\lVert \mathbf{N} \rVert \, \Delta u \, \Delta v$, như @fig:surf-area-element cho thấy. Tổng của các số này là một tổng Riemann của tích phân của $\lVert \mathbf{N} \rVert$ trên $D$, và ta lấy tích phân này làm định nghĩa của diện tích.

::: definition def:surface-area (Diện tích mặt)
Cho $\mathbf{r}$ là một mảnh mặt chính quy với miền tham số $D$, và cho $S = \mathbf{r}(D)$. **Diện tích mặt** của $S$ là
$$ \operatorname{area}(S) = \iint_D \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, dA . $$ {#eq:surf-area}
Ta viết $dS = \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, du \, dv$ cho [phần tử diện tích]{.idx}. Diện tích của một mặt gồm hữu hạn mảnh có các ảnh chỉ gặp nhau dọc theo các cạnh của chúng là tổng diện tích của các mảnh.
:::

::: lean def:surface-area
:::

Hàm dưới dấu tích phân liên tục trên miền đóng và bị chặn $D$, nên tích phân tồn tại theo Chương 10. Trong @sec:surf-reparametrization, ta chứng minh rằng diện tích không phụ thuộc vào mảnh chính quy mà ta dùng cho $S$. Với một mảnh phẳng $\mathbf{r}(u, v) = (u, v, 0)$, ta được $\mathbf{N} = (0, 0, 1)$ và diện tích của $D$, đúng như phải thế.

## Mặt cầu và đồ thị

::: proposition prop:sphere-area (Diện tích của mặt cầu)
Mặt cầu bán kính $a$ có diện tích $4\pi a^2$.
:::

::: proof
Theo @ex:surf-sphere-normal, mảnh của @ex:surf-sphere có $\lVert \mathbf{N} \rVert = a^2 \sin\varphi$, không âm với $0 \le \varphi \le \pi$. Theo định lý Fubini,
$$ \operatorname{area} = \int_0^{2\pi} \int_0^\pi a^2 \sin\varphi \, d\varphi \, d\theta = 2\pi a^2 \big[ -\cos\varphi \big]_0^\pi = 4\pi a^2 . $$
:::

::: lean prop:sphere-area
:::

Cùng phép tính đó trên $0 \le \varphi \le \varphi_0$ cho diện tích của một chỏm cầu, $2\pi a^2 (1 - \cos\varphi_0)$. Chỏm cầu đi xuống đến độ cao $a \cos\varphi_0$, nên diện tích của nó bằng $2\pi a$ nhân với chiều cao $a - a\cos\varphi_0$ của nó. Archimedes đã biết điều này: một đới cầu nằm giữa hai mặt phẳng song song có diện tích bằng $2\pi a$ nhân với khoảng cách giữa hai mặt phẳng. @exr:surf-hat-box yêu cầu bạn chứng minh điều đó.

::: proposition prop:graph-surface-area (Diện tích của một đồ thị)
Cho $f$ thuộc lớp $C^1$ trên một tập mở chứa miền $D$. Đồ thị của $f$ trên $D$ có diện tích
$$ \iint_D \sqrt{1 + f_x^2 + f_y^2} \, dA . $$
:::

::: proof
Theo @eq:surf-graph-normal, đồ thị có $\mathbf{N} = (-f_x, -f_y, 1)$, với độ dài $\sqrt{f_x^2 + f_y^2 + 1}$.
:::

::: lean prop:graph-surface-area
:::

Thừa số $\sqrt{1 + f_x^2 + f_y^2}$ ít nhất bằng 1, và nó bằng 1 tại nơi mặt phẳng tiếp xúc nằm ngang. Nó bằng $1 / \cos\alpha$, trong đó $\alpha$ là góc giữa pháp tuyến $\mathbf{N}$ và trục $z$, vì $\mathbf{N} \cdot \mathbf{e}_3 = 1$. Một mảnh nhỏ của một mặt phẳng nghiêng lớn hơn bóng của nó trên mặt phẳng $xy$ theo thừa số này.

::: example ex:surf-paraboloid-area (Một paraboloid)
Paraboloid $z = x^2 + y^2$ trên hình tròn đơn vị có $f_x = 2x$ và $f_y = 2y$, nên diện tích của nó là $\iint \sqrt{1 + 4x^2 + 4y^2} \, dA$. Trong tọa độ cực (@thm:polar-integral),
$$ \int_0^{2\pi} \int_0^1 \sqrt{1 + 4r^2} \, r \, dr \, d\theta = 2\pi \Big[ \tfrac{1}{12} (1 + 4r^2)^{3/2} \Big]_0^1 = \frac{\pi}{6} \big( 5\sqrt{5} - 1 \big) \approx 5.3304 . $$
Hình tròn bên dưới nó có diện tích $\pi \approx 3.1416$.
:::

::: example ex:surf-torus-area (Mặt xuyến)
Theo @ex:surf-torus-normal, mặt xuyến có $\lVert \mathbf{N} \rVert = a(R + a \cos v)$. Diện tích của nó là
$$ \int_0^{2\pi} \int_0^{2\pi} a (R + a \cos v) \, du \, dv = 2\pi \cdot a \cdot 2\pi R = 4\pi^2 a R , $$
vì $\int_0^{2\pi} \cos v \, dv = 0$. Đây là độ dài $2\pi a$ của đường tròn nhỏ nhân với độ dài $2\pi R$ của đường tròn mà tâm của nó vạch ra. @exr:surf-pappus giải thích vì sao.
:::

Với một mặt tròn xoay, @eq:surf-revolution-normal cho diện tích
$$ 2\pi \int_c^d g(t) \sqrt{g'(t)^2 + h'(t)^2} \, dt . $$ {#eq:surf-revolution-area}
Thừa số $\sqrt{g'^2 + h'^2} \, dt$ là phần tử độ dài cung của đường cong sinh, và $2\pi g(t)$ là độ dài của đường tròn mà một điểm ở khoảng cách $g(t)$ đến trục vạch ra.

## Diện tích bằng cầu phương

Phần lớn các tích phân diện tích không có dạng đóng. Hàm `Area` của các ví dụ xấp xỉ @eq:surf-area trên một hình chữ nhật $[a, b] \times [c, d]$ bằng công thức trung điểm với $m \times n$ ô. Nó tính $\mathbf{r}_u$ và $\mathbf{r}_v$ bằng sai phân trung tâm với một bước nhỏ $h$, nên nó chỉ cần ánh xạ $\mathbf{r}$:

```go file=examples/N2/surfacearea/surfacearea.go region=area
du, dv := (b-a)/float64(m), (d-c)/float64(n)
sum := 0.0
for i := 0; i < m; i++ {
    u := a + (float64(i)+0.5)*du
    for j := 0; j < n; j++ {
        v := c + (float64(j)+0.5)*dv
        ru := sub(r(u+h, v), r(u-h, v)) // 2h times r_u
        rv := sub(r(u, v+h), r(u, v-h)) // 2h times r_v
        sum += norm(cross(ru, rv)) / (4 * h * h)
    }
}
return sum * du * dv
```

Bài kiểm thử của nó áp dụng hàm cho mặt cầu đơn vị, cho mặt xuyến với $R = 2$ và $a = 1$, có diện tích $8\pi^2$, và cho ellipsoid $x^2/4 + y^2/4 + z^2 = 1$, có diện tích ở dạng đóng chứa một lôgarit. Nó in ra số ô $m = n$ trên mỗi cạnh và các sai số:

```text
     m       sphere        torus    ellipsoid
    10     5.18e-02    -5.00e-09     2.09e-01
    20     1.29e-02    -4.31e-09     5.18e-02
    40     3.23e-03    -4.62e-09     1.29e-02
    80     8.07e-04    -4.67e-09     3.23e-03
```

Với mặt cầu và ellipsoid, sai số giảm khoảng 4 lần khi $m$ tăng gấp đôi, như với công thức trung điểm cho một biến. Với mặt xuyến, sai số rất nhỏ với mọi $m$. Hàm dưới dấu tích phân $a(R + a\cos v)$ của nó tuần hoàn theo cả hai tham số, và công thức trung điểm lấy tích phân $\cos v$ trên cả một chu kỳ mà không có sai số. Phần còn lại là sai số của sai phân trung tâm.

## Đèn lồng Schwarz

Trong Chương 3, ta đã định nghĩa độ dài của một đường cong là cận trên đúng của độ dài các đường gấp khúc nội tiếp (@def:arc-length). Cùng ý tưởng đó không dùng được cho mặt. Các khối đa diện nội tiếp có các mặt ngày càng nhỏ có thể có diện tích không tiến đến diện tích của mặt, và thậm chí có diện tích tăng không bị chặn.

Lấy mặt trụ bán kính 1 và chiều cao 1 quanh trục $z$. Cố định hai số tự nhiên $m \ge 2$ và $n \ge 1$. Trên $n + 1$ đường tròn của mặt trụ ở các độ cao $k/n$ với $k = 0, \dots, n$, đánh dấu $m$ điểm cách đều, và quay các điểm trên mỗi đường tròn thứ hai đi một góc $\pi/m$. Mỗi điểm được đánh dấu và hai điểm được đánh dấu gần nhất trên đường tròn kế tiếp tạo thành một tam giác, và mỗi điểm được đánh dấu cùng với hai điểm gần nhất trên đường tròn liền trước cũng vậy. $2mn$ tam giác này tạo thành một khối đa diện nội tiếp trong mặt trụ, gọi là **đèn lồng Schwarz** $L(m, n)$. @fig:surf-schwarz-lantern cho thấy ba đèn lồng như vậy.

::: figure fig:surf-schwarz-lantern {fig=n2-schwarz-lantern width=0.95}
Ba đèn lồng Schwarz nội tiếp trong mặt trụ bán kính 1 và chiều cao 1, mỗi đèn lồng có $m = 8$ điểm trên mỗi đường tròn. (a) $L(8, 1)$ có diện tích $6.14$. (b) $L(8, 4)$ có diện tích $6.40$. (c) $L(8, 16)$ có diện tích $9.65$. Mặt trụ có diện tích $2\pi \approx 6.28$. Khi các đường tròn đến gần nhau hơn, các tam giác gấp lại như một chiếc đàn xếp và diện tích của chúng tăng lên.
:::

::: proposition prop:schwarz-lantern (Diện tích của đèn lồng Schwarz)
Đèn lồng Schwarz $L(m, n)$ có diện tích
$$ A(m, n) = 2m \sin\frac{\pi}{m} \sqrt{1 + n^2 \Big( 1 - \cos\frac{\pi}{m} \Big)^2} . $$
:::

::: proof
Mọi tam giác đều bằng nhau, nên ta tính một tam giác. Lấy cạnh đáy từ $(1, 0, 0)$ đến $(\cos(2\pi/m), \sin(2\pi/m), 0)$ trên đường tròn dưới cùng. Nó có độ dài $2\sin(\pi/m)$, và trung điểm $\mathbf{q}$ của nó nằm ở khoảng cách $\cos(\pi/m)$ đến trục theo hướng của góc $\pi/m$. Đỉnh thứ ba $\mathbf{c}$ nằm trên đường tròn kế tiếp tại góc $\pi/m$, ở khoảng cách 1 đến trục và độ cao $1/n$. Vectơ $\mathbf{c} - \mathbf{q}$ có phần nằm ngang $1 - \cos(\pi/m)$ theo hướng của góc $\pi/m$ và phần thẳng đứng $1/n$, nên nó trực giao với cạnh đáy. Do đó chiều cao của tam giác là
$$ \lVert \mathbf{c} - \mathbf{q} \rVert = \sqrt{\frac{1}{n^2} + \Big( 1 - \cos\frac{\pi}{m} \Big)^2} . $$
Diện tích của $2mn$ tam giác là $2mn \cdot \tfrac{1}{2} \cdot 2\sin(\pi/m)$ nhân với chiều cao này, và đó là công thức.
:::

::: lean prop:schwarz-lantern
:::

Thừa số $2m \sin(\pi/m)$ tiến đến $2\pi$ khi $m \to \infty$. Thừa số dưới dấu căn phụ thuộc vào tốc độ tăng của $n$ theo $m$. Theo chuỗi Taylor của hàm côsin, $1 - \cos(\pi/m)$ gần với $\pi^2 / (2m^2)$. Vậy nếu cả $m$ và $n$ tiến đến $\infty$ và mọi tam giác trở nên nhỏ:

1. với $n = m$, số hạng $n (1 - \cos(\pi/m))$ gần với $\pi^2/(2m)$, tiến đến 0, và $A(m, m) \to 2\pi$;
2. với $n = m^2$, số hạng tiến đến $\pi^2/2$, và $A(m, m^2) \to 2\pi \sqrt{1 + \pi^4/4} \approx 31.6$;
3. với $n = m^3$, số hạng gần với $\pi^2 m / 2$, và $A(m, m^3) \to \infty$.

Hàm `Lantern` của các ví dụ tính giá trị của công thức, và bài kiểm thử của nó in ra ba trường hợp này:

```text
     m        n = m      n = m^2      n = m^3
    10       6.8809      30.8737     302.5505
   100       6.2898      31.6288    3099.8691
  1000       6.2833      31.6364   31006.2008
```

Vậy cận trên đúng của diện tích các khối đa diện nội tiếp là $\infty$, ngay cả với một mảnh của mặt trụ. Điều sai nằm ở hướng của các mặt. Một mặt của $L(m, m^3)$ gần như nằm ngang: pháp tuyến của nó tạo một góc lớn với pháp tuyến của mặt trụ tại các đỉnh của nó. Các đường gấp khúc tiến đến một đường cong có các cạnh với phương tiến đến các phương tiếp tuyến, theo định lý giá trị trung bình, nhưng các mặt của một khối đa diện nội tiếp không nhất thiết tiến đến các mặt phẳng tiếp xúc. @def:surface-area dùng các mặt phẳng tiếp xúc, qua $\mathbf{r}_u \times \mathbf{r}_v$, và do đó tránh được vấn đề này.

::: check chk:surf-area
1. Tính diện tích của phần mặt phẳng $x + y + z = 1$ với $x, y, z \ge 0$ bằng @prop:graph-surface-area.
2. Tính $A(4, 1)$ và so sánh nó với $2\pi$. $L(4, 1)$ lớn hơn hay nhỏ hơn mặt trụ?
:::
