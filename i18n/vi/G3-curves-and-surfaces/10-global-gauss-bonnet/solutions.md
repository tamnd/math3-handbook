---
title: Lời giải
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/solutions.md
source_hash: "4dee8fd0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ggb-triangulations
1. Cả hai đều là miền chính quy. Hình tròn là compact, và biên của nó trong mặt phẳng là đường tròn đơn vị, một đường cong đóng đơn không có đỉnh. Hình vuông là compact, và biên của nó là một đường cong đóng đơn có bốn cạnh trơn và bốn đỉnh, mỗi đỉnh có góc ngoài $\frac{\pi}{2}$.
2. Với mỗi cách chọn dấu, mặt có các đỉnh $\pm\mathbf{e}_1$, $\pm\mathbf{e}_2$, $\pm\mathbf{e}_3$ đi tới phần của $S^2$ nằm trong một góc phần tám, chẳng hạn $x, y, z \ge 0$. Các cạnh của nó là các phần tư đường tròn lớn, mỗi góc bằng $\frac{\pi}{2}$, và diện tích của nó là $\frac{4\pi}{8} = \frac{\pi}{2}$.
3. Với $m = 2$, hai cạnh dưới của các hình chữ nhật trong một hàng là hai cạnh khác nhau cùng nối hai đỉnh như nhau. Hai tam giác chứa các cạnh này gặp nhau tại cả hai đỉnh, và @exr:ggb-torus-grid cho thấy khi đó điều kiện 2 không còn đúng.
:::

::: answer chk:ggb-euler-characteristic
1. $V = 5$, $E = 8$ và $F = 5$, nên $V - E + F = 2$.
2. Mỗi tam giác trong $4$ tam giác nhận một đỉnh mới và ba cạnh mới, và trở thành ba tam giác. Vậy $V = 4 + 4 = 8$, $E = 6 + 12 = 18$ và $F = 12$, và lại có $V - E + F = 2$.
3. Mỗi mặt có $3$ cạnh, và mỗi cạnh nằm trong $2$ mặt, nên đếm các cặp (mặt, cạnh) cho $3F = 2E$. Thay $F = \frac{2E}{3}$ vào $V - E + F = 2$: khi đó $V - \frac{E}{3} = 2$, nên $E = 3V - 6$ và $F = 2V - 4$.
:::

::: answer chk:ggb-theorem
1. Các đỉnh là cực bắc và bốn điểm trên đường xích đạo, nên $V = 5$. Các cạnh là bốn phần tư kinh tuyến và bốn cung của đường xích đạo, nên $E = 8$, và $F = 4$. Vậy $\chi = 1$. Diện tích là $2\pi$, đường xích đạo là một đường trắc địa, và nó không có góc nào, nên vế trái của @eq:ggb-gauss-bonnet-region là $0 + 2\pi + 0 = 2\pi = 2\pi\chi$.
2. $V - E + F = 0$, nên $\iint_S K\,dA = 0$.
3. Cả ba số hạng ở vế trái của @eq:ggb-gauss-bonnet-region đều bằng $0$, nên $\chi(\mathcal{T}) = 0$. Một ví dụ là một dải của mặt trụ giữa hai đường tròn song song.
:::

::: answer chk:ggb-consequences
1. $2\pi\chi(S) = 4\pi$, nên $\chi(S) = 2$.
2. Trên mặt cầu đơn vị $K = 1$, nên định lý cho $-\pi + A = 2\pi \cdot 0$, và diện tích $A$ bằng $\pi$.
3. Khi $\chi(S) = 2$ độ cong toàn phần là $4\pi > 0$, và một tổng dương không cần đến các giá trị âm của $K$. Lập luận dùng sự kiện rằng một tổng $\le 0$ và một điểm với $K > 0$ buộc phải có một điểm với $K < 0$. Mặt cầu tròn có $K > 0$ ở mọi nơi.
:::

::: answer chk:ggb-genus
1. $2\pi\chi = -12\pi$, nên $\chi = -6 = 2 - 2g$ và $g = 4$.
2. Mặt cầu là hợp của miền $P_3$ và ba chỏm. Chúng gặp nhau tại ba đường tròn biên trơn, và mỗi chỏm là một miền đơn với $\chi = 1$. Vậy @lem:ggb-gluing cho $2 = \chi(P_3) + 3$, và $\chi(P_3) = -1$.
3. Mệnh đề giả thiết $K > 0$ ở mọi nơi. Mặt xuyến có những điểm tại đó $K < 0$, và theo @prop:ggb-torus-total nó không vi phôi với một mặt cầu.
:::

::: answer chk:ggb-poincare-hopf
1. Dọc theo $(\cos t, \sin t)$, trường $(y, x)$ bằng $(\sin t, \cos t) = \big( \cos(\frac{\pi}{2} - t), \sin(\frac{\pi}{2} - t) \big)$. Góc $\frac{\pi}{2} - t$ của nó giảm $2\pi$, nên chỉ số là $-1$. Trường $(-y, -x)$ có góc $\frac{3\pi}{2} - t$, và chỉ số cũng là $-1$.
2. Tổng các chỉ số là $\chi = 2 - 2 \cdot 2 = -2$, nên có hai không điểm.
3. Chứng minh cho thấy một trường không có không điểm nào thì có $\chi(S) = 0$. Mặt xuyến có $\chi = 0$, nên không có mâu thuẫn nào, và @ex:ggb-torus-field cho một trường trên mặt xuyến không có không điểm nào.
:::

::: answer chk:ggb-discrete
1. Tại một góc của khối bát diện có bốn góc $\frac{\pi}{3}$ gặp nhau, nên khuyết góc là $2\pi - \frac{4\pi}{3} = \frac{2\pi}{3}$, và $6 \cdot \frac{2\pi}{3} = 4\pi$. Tại một góc của khối mười hai mặt có ba góc $\frac{3\pi}{5}$ gặp nhau, nên khuyết góc là $2\pi - \frac{9\pi}{5} = \frac{\pi}{5}$, và $20 \cdot \frac{\pi}{5} = 4\pi$.
2. Mỗi khuyết góc bằng $2\pi - 6 \cdot \frac{\pi}{3} = 0$, nên $2\pi\chi = 0$ và $\chi = 0$.
3. Khối đặc là hộp $[0, 3] \times [0, 2g + 1] \times [0, 1]$ bỏ đi $g$ cột đơn vị, và độ dày của nó là $1$. Vậy mỗi điểm của lưới nguyên trong hộp nằm trên mặt trên hoặc mặt dưới, và nó là một góc của một hình vuông đơn vị của mặt đó. Hộp có $4 \cdot (2g + 2) \cdot 2 = 16(g + 1)$ điểm như vậy.
:::

## Bài tập

::: solution exr:ggb-polyhedra-chi
1. Hình lập phương có $V = 8$, $E = 12$, $F = 6$, nên $V - E + F = 2$.
2. Khối bát diện có $V = 6$, $E = 12$, $F = 8$, nên $V - E + F = 2$.
3. Hình lăng trụ đáy tam giác có $V = 6$, $E = 9$, $F = 5$. Hình lăng trụ có đáy là một đa giác $n$ cạnh có $2n$ đỉnh, $n$ cạnh ở đáy trên, $n$ cạnh ở đáy dưới và $n$ cạnh thẳng đứng, và $n$ mặt bên cùng với đáy trên và đáy dưới. Vậy $V - E + F = 2n - 3n + (n + 2) = 2$.

Các đường chéo thêm $6$ cạnh, và mỗi đường chéo cắt một mặt thành hai, nên $V = 8$, $E = 18$, $F = 12$, và lại có $V - E + F = 2$.
:::

::: solution exr:ggb-ellipsoid
1. Ánh xạ tuyến tính $(x, y, z) \mapsto (x/a, y/b, z/c)$ là một vi phôi của $\mathbb{R}^3$ ánh xạ $S$ lên mặt cầu đơn vị. Vậy $\chi(S) = 2$ theo @thm:ggb-chi-invariant, và @thm:ggb-gauss-bonnet cho $\iint_S K\,dA = 4\pi$.
2. Pháp tuyến của $S$ tại $(x, y, z)$ song song với gradient $(2x/a^2, 2y/b^2, 2z/c^2)$. Trên $z = 0$ thành phần thứ ba của nó bằng $0$, nên $\mathbf{N}$ nằm trong mặt phẳng $z = 0$. Cho $\boldsymbol{\gamma}$ có tốc độ đơn vị. Khi đó $\boldsymbol{\gamma}'$ và $\boldsymbol{\gamma}''$ nằm trong mặt phẳng, và $\boldsymbol{\gamma}'' \perp \boldsymbol{\gamma}'$. Trong mặt phẳng, các vectơ vuông góc với $\boldsymbol{\gamma}'$ tạo thành một đường thẳng, và $\mathbf{N}$ nằm trên đường thẳng này. Vậy $\boldsymbol{\gamma}''$ song song với $\mathbf{N}$, phần tiếp xúc của nó bằng $\mathbf{0}$, và $\boldsymbol{\gamma}$ là một đường trắc địa (@def:geo-geodesic).
3. Phép đối xứng $z \mapsto -z$ ánh xạ $S$ lên chính nó và là một phép đẳng cự, nên nó giữ nguyên $K$ và diện tích. Nó hoán đổi hai nửa, nên mỗi nửa có $\frac{4\pi}{2} = 2\pi$. Tương tự, các phép đối xứng qua ba mặt phẳng tọa độ ánh xạ tám phần ứng với tám góc phần tám lên nhau, nên mỗi phần có $\frac{4\pi}{8} = \frac{\pi}{2}$.

Định lý Gauss-Bonnet cho cùng các giá trị này. Nửa ellipsoid là một miền đơn có một đường cong biên trắc địa và không có đỉnh, nên $\iint K\,dA = 2\pi$. Phần trong góc phần tám là một tam giác có các cạnh là đường trắc địa theo mục 2. Tại $(a, 0, 0)$ mặt phẳng tiếp xúc là $x = a$, và hai cạnh có các tiếp tuyến $\mathbf{e}_2$ và $\mathbf{e}_3$, nên góc bằng $\frac{\pi}{2}$. Điều tương tự đúng tại hai đỉnh còn lại. Vậy $\iint K\,dA = 2\pi - 3 \cdot \frac{\pi}{2} = \frac{\pi}{2}$.
:::

::: solution exr:ggb-saddle-index
1. Dọc theo $\boldsymbol{\beta}(t) = (\cos t, \sin t)$, trường bằng $(\cos t, -\sin t) = (\cos(-t), \sin(-t))$. Góc $-t$ giảm $2\pi$, nên chỉ số là $-1$.
2. Gradient của $x^2 - y^2$ là $(2x, -2y) = 2(x, -y)$. Một thừa số dương không làm thay đổi góc, nên chỉ số là $-1$ theo mục 1. Gradient của $xy$ là $(y, x)$. Dọc theo $\boldsymbol{\beta}$ nó bằng $(\sin t, \cos t)$, với góc $\frac{\pi}{2} - t$, nên chỉ số là $-1$.
3. Gradient của $x^2 + y^2$ là $2(x, y)$, với góc $t$, nên chỉ số là $1$. Gradient của $-x^2 - y^2$ là $-2(x, y)$, với góc $t + \pi$, nên chỉ số cũng là $1$. Một điểm cực đại và một điểm cực tiểu có cùng chỉ số.
:::

::: solution exr:ggb-torus-grid
1. Các điểm lưới của hình vuông cho $mn$ đỉnh trên mặt xuyến, vì các điểm trên cạnh phải chính là các điểm trên cạnh trái, và các điểm trên cạnh trên chính là các điểm trên cạnh dưới. Mỗi hình vuông nhỏ đóng góp cạnh dưới và cạnh trái của nó, nên $E = 2mn$, và $F = mn$. Vậy $V - E + F = 0$.
2. Các đường chéo thêm $mn$ cạnh và cắt mỗi hình vuông thành hai, nên $V = mn$, $E = 3mn$, $F = 2mn$, và lại có $V - E + F = 0$.
3. Trước hết, điều kiện 2 không cho phép hai cạnh khác nhau $e \ne e'$ cùng nối hai đỉnh $\mathbf{p}$ và $\mathbf{q}$. Giả sử nó cho phép. Cho $T$ chứa $e$ và $T'$ chứa $e'$. Một tam giác có một cạnh cho mỗi cặp đỉnh của nó, nên $T \ne T'$. Tập $T \cap T'$ chứa $\mathbf{p}$ và $\mathbf{q}$, nên theo điều kiện 2 nó là một cạnh của mỗi tam giác, với hai đầu mút $\mathbf{p}$ và $\mathbf{q}$. Trong $T$ cạnh này là $e$, và trong $T'$ nó là $e'$, nên $e = e'$, mâu thuẫn.

Với $m = 2$, cạnh dưới của hình chữ nhật $[0, \pi] \times [v_j, v_{j+1}]$ và cạnh dưới của $[\pi, 2\pi] \times [v_j, v_{j+1}]$ đều nối ảnh của $(0, v_j)$ và $(\pi, v_j)$. Chúng là hai cạnh khác nhau, nên điều kiện 2 không còn đúng. Trường hợp $n = 2$ tương tự với các cạnh trái.

Bây giờ cho $m, n \ge 3$. Đánh số các cột hình chữ nhật bởi $i \in \mathbb{Z}_m$. Cột $i$ có các đường thẳng đứng $i$ và $i + 1$, và vì $m \ge 3$, hai cột khác nhau có nhiều nhất một đường thẳng đứng chung. Điều tương tự đúng với các hàng. Vậy hai hình chữ nhật gặp nhau nằm trong một khối $2 \times 2$ hình chữ nhật, với $3 \times 3$ điểm lưới. Vì $m, n \ge 3$, $9$ điểm lưới này đi tới $9$ điểm khác nhau của mặt xuyến, và bản đồ ánh xạ khối một đối một lên ảnh của nó. Trong mặt phẳng các tam giác của khối thỏa mãn điều kiện 2, nên ảnh của chúng cũng vậy. Mỗi cạnh nằm trong hai tam giác, mỗi tam giác ở một phía, đó là điều kiện 3.
:::

::: solution exr:ggb-genus-two-total
1. Theo @prop:ggb-genus-chi, $\chi(S) = 2 - 2 \cdot 2 = -2$, nên $\iint_S K\,dA = -4\pi$.
2. Theo @thm:gcv-compact-elliptic, $S$ có một điểm tại đó $K > 0$. Vì $K$ liên tục, $K > 0$ trên một hình tròn nhỏ quanh điểm đó, nên $A > 0$. Tập mà $K = 0$ không đóng góp gì vào tích phân, nên $A + B = -4\pi$ và $B = -4\pi - A$.
3. Với $A \ge 4\pi$ ta được $B \le -4\pi - 4\pi = -8\pi$. Với giống $g$, $A + B = 4\pi(1 - g)$, nên $B = 4\pi(1 - g) - A \le -4\pi g$. Mặt xuyến tròn xoay có $B = -4\pi$ (@exr:ggb-negative-genus), nên chặn này là tốt nhất với $g = 1$.
:::

::: solution exr:ggb-hemisphere-geodesic
Trên mặt cầu đơn vị $K = 1$, nên $\iint_R K\,dA$ là diện tích của $R$. Mỗi miền dưới đây là một miền đơn, nên $\chi = 1$, và các cạnh của nó là các cung của đường tròn lớn, nên $\kappa_g = 0$ trên chúng.

1. Diện tích là $2\pi$, và đường xích đạo không có đỉnh, nên vế trái của @eq:ggb-gauss-bonnet-region là $2\pi = 2\pi \cdot 1$.
2. Tại mỗi đỉnh hai cạnh gặp nhau dưới một góc vuông, nên mỗi góc ngoài là $\frac{\pi}{2}$, và diện tích là $2\pi - \frac{3\pi}{2} = \frac{\pi}{2}$.
3. Múi cầu có hai đỉnh là hai cực, mỗi đỉnh có góc $\varphi$ và góc ngoài $\pi - \varphi$. Vậy diện tích là $2\pi - 2(\pi - \varphi) = 2\varphi$. Với $\varphi = \pi$ đây là nửa mặt cầu.
4. Các góc ngoài là $\frac{\pi}{2}$, $\frac{2\pi}{3}$ và $\frac{2\pi}{3}$, nên diện tích là $2\pi - \frac{11\pi}{6} = \frac{\pi}{6}$. Đây là tổng các góc trừ $\pi$, như @thm:lgb-girard khẳng định.
:::

::: solution exr:ggb-euler-from-descartes
1. Một đa giác phẳng lồi có $k$ cạnh có tổng các góc bằng $(k - 2)\pi$. Cho mặt $f$ có $k_f$ cạnh. Mỗi cạnh nằm trong hai mặt, nên $\sum_f k_f = 2E$, và tổng của mọi góc của các mặt là $\sum_f (k_f - 2)\pi = 2\pi E - 2\pi F$.
2. Tổng các góc của các mặt cũng là tổng, trên các đỉnh, của các góc tại mỗi đỉnh. Vậy tổng các khuyết góc là $\sum_v (2\pi - \text{angles at } v) = 2\pi V - 2\pi(E - F)$. Định lý Descartes nói rằng tổng này bằng $4\pi$, nên $V - E + F = 2$.
3. Tại một góc của hình lập phương có ba góc vuông gặp nhau, nên khuyết góc là $2\pi - \frac{3\pi}{2} = \frac{\pi}{2}$, và $8 \cdot \frac{\pi}{2} = 4\pi$. Tại một góc của khối bát diện có bốn góc $\frac{\pi}{3}$ gặp nhau, nên khuyết góc là $\frac{2\pi}{3}$, và $6 \cdot \frac{2\pi}{3} = 4\pi$.
:::

::: solution exr:ggb-negative-genus
1. Theo @prop:ggb-genus-chi, $\iint_S K\,dA = 4\pi(1 - g) \le 0$. Theo @thm:gcv-compact-elliptic, $K > 0$ tại một điểm nào đó, và do đó trên một hình tròn nhỏ quanh điểm đó. Nếu $K \ge 0$ ở mọi nơi, tích phân sẽ $> 0$. Vậy $K < 0$ tại một điểm nào đó.
2. Theo mục 1 giống bằng $0$, và theo @thm:ggb-classification mặt vi phôi với mặt cầu.
3. Với $\mathbf{x}(u, v) = \big( (a + r\cos v)\cos u, \ (a + r\cos v)\sin u, \ r\sin v \big)$, độ cong là $K = \dfrac{\cos v}{r(a + r\cos v)}$ và $dA = r(a + r\cos v)\,du\,dv$. Vì $a + r\cos v > 0$, $K < 0$ đúng tại những nơi $\cos v < 0$, tức là $\frac{\pi}{2} < v < \frac{3\pi}{2}$, nửa mặt xuyến quay về phía trục. Diện tích của nó là
$$ \int_0^{2\pi} \int_{\pi/2}^{3\pi/2} r(a + r\cos v)\,dv\,du = 2\pi r(\pi a - 2r) . $$
Trên tập này $K\,dA = \cos v\,du\,dv$, nên $\iint_{K < 0} K\,dA = 2\pi \cdot (-2) = -4\pi$.
:::

::: solution exr:ggb-refinement
Gợi ý. Trong phép chia trọng tâm, mỗi cạnh cũ trở thành $2$ cạnh, và mỗi tam giác có thêm $6$ cạnh mới bên trong, nên $V' = V + E + F$, $E' = 2E + 6F$, $F' = 6F$. Trong phép chia trung điểm $V' = V + E$, $E' = 2E + 3F$, $F' = 4F$. Với mục 3, thực hiện bước 1 trong mỗi tam giác rồi bước 2 hoặc bước 3 tại trung điểm của mỗi cạnh cũ. Các bước biến đổi không bao giờ xóa một đoạn của một cạnh, và bước đầu tiên bên trong một tam giác $T$ thêm một cạnh chạy bên trong $T$ tới một đỉnh của $T$. Gần đỉnh đó phép chia trung điểm không có cạnh nào như vậy.
:::

::: solution exr:ggb-closed-geodesics-sharp
Gợi ý. Trong mục 1, phần ứng với đoạn thẳng đứng là một mảnh mặt trụ, và các vĩ tuyến của nó là các đường trắc địa, như trên mặt trụ; ở đó $K = 0$, nên giả thiết $K > 0$ không thỏa mãn. Trong mục 2, các elip trong các mặt phẳng $z = 0$ và $y = 0$ cắt nhau tại $(\pm a, 0, 0)$, và tương tự với các cặp khác. Trong mục 3, lấy xích đạo ngoài và xích đạo trong $v = 0$ và $v = \pi$, là các đường trắc địa theo lập luận của @exr:ggb-ellipsoid. Chứng minh dùng sự kiện rằng một đường trắc địa đóng cắt $S$ thành hai miền đơn, mỗi miền có $\iint K\,dA = 2\pi$; trên mặt xuyến không đường xích đạo nào cắt nó thành hai phần.
:::

::: solution exr:ggb-index-power
Gợi ý. Trên đường tròn $z = \rho e^{it}$, trường $z^n$ bằng $\rho^n e^{int}$, với góc $nt$. Gần một nghiệm đơn $a$, $f(z) = f'(a)(z - a) + O(\lvert z - a \rvert^2)$ với $f'(a) \ne 0$, và đường tròn nhỏ thấy trường $f'(a)(z - a)$ sai khác một sai số nhỏ (@prop:li-winding-rules). Trên một đường tròn lớn $f(z) = c z^n (1 + o(1))$. Nếu $f$ không có nghiệm, thì theo định lý Green, như trong @lem:ggb-index-region với $K = 0$, số vòng quấn trên mọi đường tròn bằng số vòng quấn trên một đường tròn nhỏ, tức là $0$.
:::

::: solution exr:ggb-genus-from-gb
Gợi ý. Mặt xuyến là $T_k$ được dán với $k$ chỏm dọc theo $k$ đường tròn trơn, và mỗi chỏm có $\chi = 1$, nên $0 = \chi(T_k) + k$. Một vi phôi ánh xạ một phép tam giác phân thành một phép tam giác phân có cùng các số đếm, nên các mảnh trong mục 2 có $\chi = -1$ và $\chi = -2$. Dán chúng lần lượt từng mảnh một: $2(-1) + (g - 2)(-2) = 2 - 2g$. Khi đó $\iint K\,dA = 2\pi(2 - 2g)$.
:::

::: solution exr:ggb-bonnet1848
Nguồn: [@bonnet1848]. Với một miền đơn, @eq:lgb-gauss-bonnet được viết là $\int_C \kappa_g\,ds + \iint_R K\,dA + \sum \theta_l = 2\pi$, và mỗi góc thêm vào góc ngoài của nó. Với một tam giác trắc địa $\kappa_g = 0$ và $\theta_l = \pi - \alpha_l$, điều này cho $\alpha_1 + \alpha_2 + \alpha_3 = \pi + \iint_R K\,dA$. Với một dải và với một mặt compact, vế phải trở thành $2\pi\chi$, tức là $0$ và $2\pi\chi(S)$, như trong @thm:ggb-gauss-bonnet-region.
:::

::: solution exr:ggb-poincare1885
Nguồn: [@poincare1885]. Các trường $(x, y)$ và $(-x, -y)$ là các điểm nút, với các góc $t$ và $t + \pi$. Trường $(x - y, x + y)$ bằng $\sqrt{2}\big( \cos(t + \frac{\pi}{4}), \sin(t + \frac{\pi}{4}) \big)$ dọc theo đường tròn đơn vị, một điểm tiêu có chỉ số $1$. Trường $(x, -y)$ là một điểm yên ngựa có chỉ số $-1$ (@exr:ggb-saddle-index). Vậy @thm:ggb-poincare-hopf và @prop:ggb-genus-chi cho $N + F - C = \chi(S) = 2 - 2p$. Trên mặt xuyến dựng đứng, độ cao có một điểm cực đại, một điểm cực tiểu và hai điểm yên ngựa trên xích đạo trong, và $2 - 2 = 0$.
:::

::: solution exr:ggb-hopf1927
Nguồn: [@hopf1927]. Ở đây $\mathbf{w}(\mathbf{x}) \cdot \mathbf{x} = -x_2 x_1 + x_1 x_2 - x_4 x_3 + x_3 x_4 = 0$ và $\lvert \mathbf{w}(\mathbf{x}) \rvert = \lvert \mathbf{x} \rvert = 1$, nên $\mathbf{w}$ tiếp xúc và không có không điểm nào, và định lý của Hopf cho đặc trưng Euler bằng $0$. Trên đường tròn lấy $(-x_2, x_1)$. Ý tưởng này cần các tọa độ đi theo cặp, và $S^2$ có ba tọa độ. Trên mặt cầu có số chiều lẻ $n$ có $n + 1$ tọa độ, một số chẵn, nên cùng trường đó dùng được và $1 + (-1)^n = 0$ phù hợp. Với $n$ chẵn đặc trưng Euler là $2 \ne 0$, nên mỗi trường tiếp xúc đều có một không điểm.
:::

::: solution exr:ggb-rado1925
Nguồn: [@rado1925]. Theo lập luận của @exr:ggb-torus-grid, hai đỉnh được nối bởi nhiều nhất một cạnh, nên $E \le V(V - 1)/2$. Từ $3F = 2E$ và $V - E + F = \chi$ ta được $V - \frac{E}{3} = \chi$, nên $E = 3(V - \chi)$. Khi đó $6(V - \chi) \le V(V - 1)$, tức là $V^2 - 7V + 6\chi \ge 0$. Với mặt cầu điều này là $(V - 3)(V - 4) \ge 0$, và $V = 3$ là không thể, vì $F = 2$ tam giác sẽ có cùng ba đỉnh và không thể gặp nhau như điều kiện 2 yêu cầu. Vậy $V \ge 4$, và tứ diện có $4$ đỉnh. Với mặt xuyến $V(V - 7) \ge 0$, nên $V \ge 7$, và mặt xuyến bảy đỉnh của @fig:ggb-seven-vertex có $7$ đỉnh.
:::

::: solution exr:ggb-mesh-compute
1. Chương trình in ra bảng của @sec:ggb-discrete, với các tổng $12.566370614359$, $0.000000000000$, $-12.566370614359$ và $-25.132741228718$.
2. Khi các đỉnh của `Slab(2)` được dịch chuyển bởi các vectơ ngẫu nhiên có độ dài nhiều nhất $0.1$, một số khuyết góc thay đổi tới khoảng $0.46$. Các số đếm $V$, $E$ và $F$ không thay đổi, và tổng bằng $-12.566370614359 = -4\pi$ tới mọi chữ số được in ra, vì chứng minh của @thm:ggb-discrete-gauss-bonnet chỉ dùng các số đếm và tổng các góc của các tam giác.
3. Bỏ đi một tam giác, `Slab(0)` có $V = 16$, $E = 42$, $F = 27$, nên $V - E + F = 1$, và tổng các khuyết góc là $5\pi$. Các góc của tam giác bị bỏ đi cộng lại bằng $\pi$, và chúng không còn được tính tại ba đỉnh của nó, nên tổng tăng từ $4\pi$ thêm $\pi$. Lưới không còn đóng, và @thm:ggb-discrete-gauss-bonnet không áp dụng được. Tại mỗi đỉnh trong ba đỉnh trên biên, đại lượng đúng là $\pi$ trừ các góc, như trong @eq:ggb-gauss-bonnet-region với độ quay tại góc. Với ba số hạng này tổng là $5\pi - 3\pi = 2\pi = 2\pi \cdot 1$.
:::

::: solution exr:ggb-lean
Từ $3F = 2E$ và $V - E + F = 0$ ta được $3V - 3E + 2E = 0$, nên $E = 3V$, và `omega` tìm ra điều này. Khi đó $6V \le V(V - 1)$, nên $V(V - 7) \ge 0$, và vì $V > 0$ điều này cho $V \ge 7$. Tactic `nlinarith` tìm ra nó.

```lean
example (V E F : ℤ) (hV : 0 < V) (hF : 3 * F = 2 * E) (hχ : V - E + F = 0)
    (hK : 2 * E ≤ V * (V - 1)) : E = 3 * V ∧ 7 ≤ V := by
  have hE : E = 3 * V := by omega
  refine ⟨hE, ?_⟩
  subst hE
  nlinarith
```
:::
