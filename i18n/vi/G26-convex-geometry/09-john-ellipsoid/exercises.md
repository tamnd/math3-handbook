---
title: "Bài tập"
source: content/G26-convex-geometry/09-john-ellipsoid/exercises.md
source_hash: "681dd8fc"
translator: agent
reviewed_by: ""
---

::: exercise exr:jhne-rectangle {level=1}
Chứng minh rằng hình elip lớn nhất trong hình chữ nhật $[-a, a] \times [-b, b]$ là $x^2/a^2 + y^2/b^2 \le 1$.
:::

::: exercise exr:jhne-polygon {level=1}
Cho $P$ là $m$-giác đều, $m \ge 3$, có các cạnh chạm đường tròn đơn vị tại $u_k = (\cos(2\pi k/m), \sin(2\pi k/m))$. Chứng minh rằng các trọng số $c_k = 2/m$ cho một phân tích John, và tìm $\mathcal{E}_P$.
:::

::: exercise exr:jhne-trace {level=1}
Cho $u_1, \dots, u_m$ và $c_1, \dots, c_m$ lập thành một phân tích John của ánh xạ đồng nhất trong $\mathbb{R}^n$.

1. Chứng minh rằng $m \ge n + 1$.
2. Giả sử chỉ biết $\sum_i c_i u_i u_i^T = I$. Chứng minh rằng điều kiện này chỉ cho phép $m = n$ khi các $u_i$ lập thành một cơ sở trực chuẩn và mọi $c_i = 1$.
3. Cho $m = n + 1$. Chứng minh rằng $c_i = n/(n + 1)$ và $\langle u_i, u_j \rangle = -1/n$ khi $i \ne j$. Gợi ý: xét các vectơ $\sqrt{c_i} (u_i, 1/\sqrt{n})$ trong $\mathbb{R}^{n+1}$.
:::

::: exercise exr:jhne-hexagon {level=1}
Tính tỉ số thể tích của một hình tròn và của một lục giác đều, và cho các trọng số của một phân tích John cho lục giác đều.
:::

::: exercise exr:jhne-half-disc {level=1}
Cho $K$ là nửa hình tròn $x^2 + y^2 \le 1$, $y \ge 0$. Chứng minh rằng hình elip lớn nhất trong $K$ là $x^2/a^2 + (y - b)^2/b^2 \le 1$ với $a^2 = 2/3$ và $b^2 = 2/9$. Dùng @exr:jhne-symmetry, tìm các điểm tiếp xúc, và kiểm tra rằng chúng nằm trên cung tròn và trên đáy. Hình elip chiếm phần nào của diện tích của $K$?
:::

::: exercise exr:jhne-compute-khachiyan {level=2 compute=true}
Chạy phương pháp Khachiyan cho các điểm $(0, 0)$, $(4, 0)$, $(5, 2)$, $(2, 4)$, $(0, 2)$ với $\varepsilon = 0.1$, $0.01$ và $0.001$. Ghi lại số bước, tâm và diện tích, và so sánh với @thm:jhne-khachiyan. Điểm nào nhận trọng số gần $0$, và vì sao? Cho một khoảng chứa diện tích nhỏ nhất.
:::

::: exercise exr:jhne-symmetry {level=2}
Cho $T$ là một ánh xạ afin khả nghịch với $TK = K$. Chứng minh rằng $T\mathcal{E}_K = \mathcal{E}_K$. Suy ra rằng $\mathcal{E}_K$ có tâm $0$ nếu $K = -K$, và $\mathcal{E}_K$ là một hình tròn nếu $K$ là một đa giác đều có tâm $0$.
:::

::: exercise exr:jhne-square-disc {level=2}
Chứng minh rằng khoảng cách Banach-Mazur giữa hình vuông $[-1, 1]^2$ và hình tròn $B$ là $\sqrt{2}$. Gợi ý: so sánh diện tích của một hình bình hành bao quanh $B$ với diện tích của một hình bình hành nằm trong $\lambda B$.
:::

::: exercise exr:jhne-lean-cube {level=2 lean=true}
Phát biểu và chứng minh trong Lean rằng $2n$ vectơ $\pm e_i$ với các trọng số $1/2$ thỏa $\sum_i c_i u_i u_i^T = I$ và $\sum_i c_i u_i = 0$.
:::

::: exercise exr:jhne-holder {level=2}
Từ @thm:jhne-brascamp-lieb với $n = 1$, hãy suy ra bất đẳng thức $\int \prod_i f_i^{c_i} \le \prod_i (\int f_i)^{c_i}$ với $c_i > 0$ và $\sum_i c_i = 1$. Từ đó suy ra bất đẳng thức Hölder $\int |gh| \le \|g\|_p \|h\|_q$ với $1/p + 1/q = 1$.
:::

::: exercise exr:jhne-three-directions {level=2}
Chứng minh rằng với các hàm đo được $F, G, H \ge 0$ trên $\mathbb{R}$,
$$ \int_{\mathbb{R}} \int_{\mathbb{R}} F(s) G(t) H(s + t) \, ds \, dt \le \frac{\sqrt{3}}{2} \|F\|_{3/2} \|G\|_{3/2} \|H\|_{3/2} , $$
và rằng các hàm Gauss cho dấu bằng.
:::

::: exercise exr:jhne-cross-lowner {level=2}
Cho $C = \operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$. Chứng minh rằng ellipsoid Löwner của $C$ là $B$ và $\mathcal{E}_C = n^{-1/2} B$. Vậy hai ellipsoid của $C$ khác nhau một hệ số $\sqrt{n}$.
:::

::: exercise exr:jhne-few-points {level=2}

1. Cho $K = -K$ với $\mathcal{E}_K = B$, và cho các điểm tiếp xúc của $K$ là đúng $2n$ điểm $\pm u_1, \dots, \pm u_n$. Chứng minh rằng các $u_j$ trực chuẩn và $K \subseteq U [-1, 1]^n$, với $U$ là ma trận trực giao có các cột $u_j$.
2. Cho $K$ là lục giác đều bao quanh $B$. Chứng minh rằng không có hai cặp điểm tiếp xúc nào của nó mang một phân tích John, nên một phân tích cần cả ba cặp.
:::

::: exercise exr:jhne-polar-ellipsoids {level=3}
Với một vật thể lồi $K$ có $0$ nằm trong phần trong, đặt $K^\circ = \{ y : \langle x, y \rangle \le 1 \text{ với mọi } x \in K \}$. Chứng minh rằng $(AB)^\circ = A^{-1} B$ với một ma trận xác định dương $A$. Cho $K = -K$. Chứng minh rằng ellipsoid Löwner của $K^\circ$ là $(\mathcal{E}_K)^\circ$.
:::

::: exercise exr:jhne-gaussian-equality {level=3}
Cho $\sum_i c_i u_i u_i^T = I$ như trong @thm:jhne-brascamp-lieb.

1. Chứng minh rằng $f_i(t) = e^{-\lambda t^2}$, với cùng một $\lambda > 0$ cho mọi $i$, cho dấu bằng.
2. Chứng minh rằng $f_i(t) = e^{-\pi (t - a_i)^2}$ cho dấu bằng khi và chỉ khi có một $z \in \mathbb{R}^n$ sao cho $a_i = \langle z, u_i \rangle$ với mọi $i$.
:::

::: exercise exr:jhne-cube-section {level=3}
Cho $H \subseteq \mathbb{R}^n$ là một không gian con có số chiều $k$, và cho $y \in \mathbb{R}^n$. Chứng minh rằng thể tích $k$ chiều của $(H + y) \cap [-1/2, 1/2]^n$ không quá $(n/k)^{k/2}$. Gợi ý: với phép chiếu trực giao $P$ lên $H$, lấy $u_i = Pe_i / |Pe_i|$ và $c_i = |Pe_i|^2$, và bỏ đi các $i$ có $Pe_i = 0$.
:::

::: exercise exr:jhne-near-simplex {level=3}
Cho $n = 2$, cho $\mathcal{E}_K = B$, và cho $P$ là tam giác đều với $\mathcal{E}_P = B$.

1. Chứng minh rằng mọi cung mở của đường tròn đơn vị có độ dài lớn hơn $2\pi/3$ đều chứa ít nhất một điểm của một phân tích John. Gợi ý: dùng các mômen cấp $1$ và cấp $2$ với $q(x) = (x + \cos a)(1 - x)$.
2. Suy ra $\operatorname{vol}(K) \le 3\sqrt{3}$, và dấu bằng chỉ xảy ra khi $K$ là ảnh của $P$ qua một phép quay.
3. Chứng minh: với mỗi $\varepsilon > 0$ có $\delta > 0$ sao cho $\operatorname{vol}(K) \ge 3\sqrt{3} - \delta$ kéo theo $d_H(K, RP) \le \varepsilon$ với một phép quay $R$ nào đó.
:::

::: exercise exr:jhne-barthe-reverse {level=4 source=barthe1998}
Barthe chứng minh một dạng ngược của @thm:jhne-brascamp-lieb [@barthe1998, Theorem 5]: nếu $\sum_i c_i u_i u_i^T = I$, thì
$$ \int_{\mathbb{R}^n}^{*} \sup \Big\{ \prod_i f_i(\theta_i)^{c_i} : x = \sum_i c_i \theta_i u_i \Big\} \, dx \ge \prod_i \Big( \int f_i \Big)^{c_i} , $$
trong đó $\int^*$ là tích phân ngoài, tức là cận dưới đúng của $\int g$ trên các hàm đo được $g$ nằm trên hàm dưới dấu tích phân. Chứng minh bất đẳng thức này cho các $f_i$ như ở bước 1 của chứng minh của @thm:jhne-brascamp-lieb. Gợi ý: dùng các ánh xạ ngược $G^{-1}$ và $F_i^{-1} \circ G$.
:::

## Cùng trao đổi

1. Vì sao chứng minh của @thm:jhne-john cần lượng tăng cấp $t$, mà không chỉ cần $\det(I + tH) \le 1$?
2. Những kết quả nào của chương này thay đổi nếu ta dùng ellipsoid nhỏ nhất bao quanh $K$ thay cho ellipsoid lớn nhất nằm trong nó?
3. Hãy giải thích cho một người bạn vì sao các hàm Gauss là trường hợp cực biên của @thm:jhne-brascamp-lieb.

Dự án: mở rộng chương trình để tính ellipsoid John của một đa giác cho bởi các cạnh của nó, và thử nó trên nửa hình tròn bị cắt bởi nhiều đường thẳng.
