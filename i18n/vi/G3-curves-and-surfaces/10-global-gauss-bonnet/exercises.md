---
title: Bài tập
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/exercises.md
source_hash: "9398dfff"
translator: agent
reviewed_by: ""
---

::: exercise exr:ggb-polyhedra-chi {level=1}
Đếm $V$, $E$ và $F$, và tìm $V - E + F$, cho:

1. một hình lập phương;
2. một khối bát diện đều;
3. một hình lăng trụ đáy tam giác, và một hình lăng trụ có đáy là một đa giác $n$ cạnh.

Sau đó cắt mỗi mặt của hình lập phương thành hai tam giác bằng một đường chéo, và tìm lại $V - E + F$.
:::

::: exercise exr:ggb-ellipsoid {level=1}
Cho $S$ là ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$.

1. Tìm $\iint_S K\,dA$.
2. Cho $\boldsymbol{\gamma}$ là một đường cong theo đó $S$ cắt một trong các mặt phẳng tọa độ, chẳng hạn $z = 0$. Chứng tỏ rằng pháp tuyến của $S$ dọc theo $\boldsymbol{\gamma}$ nằm trong mặt phẳng này, và suy ra rằng $\boldsymbol{\gamma}$ là một đường trắc địa.
3. Tìm $\iint K\,dA$ trên nửa $z \ge 0$ của $S$, và trên phần của $S$ nằm trong góc phần tám $x, y, z \ge 0$.
:::

::: exercise exr:ggb-saddle-index {level=1}
1. Tìm chỉ số tại $\mathbf{0}$ của trường phẳng $(x, -y)$ trực tiếp từ @def:winding-number.
2. Tìm chỉ số tại $\mathbf{0}$ của gradient của $h(x, y) = x^2 - y^2$, và của gradient của $h(x, y) = xy$.
3. Tìm chỉ số tại $\mathbf{0}$ của gradient của $h(x, y) = x^2 + y^2$, và của $h(x, y) = -x^2 - y^2$.
:::

::: exercise exr:ggb-torus-grid {level=2}
Cắt hình vuông $[0, 2\pi]^2$ thành $m \times n$ hình vuông nhỏ, và ánh xạ chúng lên mặt xuyến tròn xoay bằng bản đồ của @sec:ggb-triangulations.

1. Đếm các đỉnh, các cạnh và các hình vuông trên mặt xuyến, và tìm $V - E + F$.
2. Cắt mỗi hình vuông thành hai tam giác bằng một đường chéo. Tìm lại $V$, $E$ và $F$.
3. Chứng tỏ rằng với $m = n = 2$ các tam giác không tạo thành một phép tam giác phân theo nghĩa của @def:ggb-triangulation, và với $m, n \ge 3$ thì chúng tạo thành.
:::

::: exercise exr:ggb-genus-two-total {level=2}
Cho $S$ là một mặt compact giống $2$.

1. Tìm $\iint_S K\,dA$.
2. Cho $A$ là tích phân của $K$ trên tập mà $K > 0$, và $B$ là tích phân trên tập mà $K < 0$. Chứng tỏ rằng $A > 0$ và $B = -4\pi - A$.
3. Thừa nhận rằng $A \ge 4\pi$ với mỗi mặt compact, một sự kiện được chứng minh giống như @exr:gcv-total-at-least. Chứng tỏ rằng $B \le -8\pi$. Chặn tương ứng cho một mặt giống $g \ge 1$ là gì?
:::

::: exercise exr:ggb-hemisphere-geodesic {level=2}
Dùng @thm:ggb-gauss-bonnet-region trên mặt cầu đơn vị.

1. Kiểm tra định lý cho nửa mặt cầu trên, có biên là đường xích đạo.
2. Ba phần tư đường tròn lớn bao phần mặt cầu nằm trong góc phần tám $x, y, z \ge 0$. Tìm các góc và diện tích của nó.
3. Hai kinh tuyến gặp nhau dưới góc $\varphi$ tại các cực bao một múi cầu. Tìm diện tích của nó.
4. Một tam giác trắc địa trên mặt cầu có các góc $\frac{\pi}{2}$, $\frac{\pi}{3}$ và $\frac{\pi}{3}$. Tìm diện tích của nó.
:::

::: exercise exr:ggb-euler-from-descartes {level=2}
Giả sử ta biết định lý Descartes (@thm:ggb-descartes) cho một khối đa diện lồi $P$, nhưng không biết công thức Euler.

1. Chứng tỏ rằng tổng của mọi góc của các mặt của $P$ là $2\pi(E - F)$.
2. Suy ra rằng $V - E + F = 2$.
3. Kiểm tra định lý Descartes cho hình lập phương và khối bát diện đều bằng cách tìm từng khuyết góc.
:::

::: exercise exr:ggb-negative-genus {level=2}
1. Chứng tỏ rằng một mặt compact giống $g \ge 1$ có một điểm tại đó $K < 0$.
2. Chứng tỏ rằng một mặt compact liên thông có $K \ge 0$ ở mọi nơi vi phôi với một mặt cầu.
3. Trên mặt xuyến tròn xoay với các bán kính $a > r > 0$, tìm tập mà $K < 0$, và diện tích của nó.
:::

::: exercise exr:ggb-refinement {level=3}
Cho $\mathcal{T}$ là một phép tam giác phân của một miền chính quy với $V$ đỉnh, $E$ cạnh và $F$ tam giác.

1. Phép chia trọng tâm của $\mathcal{T}$ thêm một đỉnh bên trong mỗi cạnh và bên trong mỗi tam giác, và cắt mỗi tam giác thành sáu. Tìm $V'$, $E'$ và $F'$, và chứng tỏ rằng $\chi$ không thay đổi.
2. Phép chia trung điểm thêm một đỉnh bên trong mỗi cạnh, và cắt mỗi tam giác thành bốn bằng cách nối các đỉnh mới trên các cạnh của nó. Làm tương tự.
3. Chứng tỏ rằng phép chia trọng tâm là kết quả của các bước biến đổi của @thm:ggb-refinement. Phép chia trung điểm có phải là một kết quả như vậy không?
:::

::: exercise exr:ggb-closed-geodesics-sharp {level=3}
@prop:ggb-closed-geodesics-meet giả thiết $K > 0$. Bài tập này cho thấy giả thiết đó là cần thiết, và mệnh đề nói lên một điều có nội dung.

1. Cho $S$ là một mặt tròn xoay có đường cong sinh chứa một đoạn thẳng đứng ở giữa, và lồi ở những chỗ khác, sao cho $K \ge 0$ ở mọi nơi. Chứng tỏ rằng hai vĩ tuyến trên phần ứng với đoạn thẳng là các đường trắc địa đóng không cắt nhau.
2. Trên ellipsoid có ba trục khác nhau, ba đường cong của @exr:ggb-ellipsoid là các đường trắc địa đóng. Chứng tỏ rằng hai đường bất kỳ trong số chúng cắt nhau, như mệnh đề khẳng định.
3. Tìm hai đường trắc địa đóng trên mặt xuyến tròn xoay không cắt nhau, và giải thích bước nào của chứng minh không còn đúng ở đó.
:::

::: exercise exr:ggb-index-power {level=3}
Đồng nhất mặt phẳng với các số phức, $z = x + iy$, và một trường với một hàm phức.

1. Chứng tỏ rằng trường $z^n$ có chỉ số $n$ tại $0$, và $\bar{z}^n$ có chỉ số $-n$, với $n \ge 1$.
2. Cho $f$ là một đa thức bậc $n$ có các nghiệm phân biệt. Chứng tỏ rằng trường $f(z)$ có chỉ số $1$ tại mỗi nghiệm, và số vòng quấn của nó dọc theo một đường tròn lớn là $n$.
3. Suy ra rằng một đa thức bậc $n \ge 1$ có một nghiệm, và so sánh với @thm:ggb-poincare-hopf.
:::

::: exercise exr:ggb-genus-from-gb {level=3}
Dùng @lem:ggb-gluing.

1. Cho $T_k$ là mặt xuyến tròn xoay bỏ đi phần trong của $k$ chỏm nhỏ rời nhau. Chứng tỏ rằng $\chi(T_k) = -k$.
2. Một mặt giống $g \ge 2$ là hợp của hai bản sao của $T_1$ và $g - 2$ bản sao của $T_2$, được dán thành một hàng dọc theo các đường tròn biên của chúng. Suy ra $\chi = 2 - 2g$ mà không dùng @def:ggb-genus.
3. Suy ra độ cong toàn phần của một mặt như vậy.
:::

::: exercise exr:ggb-bonnet1848 {level=4 source=bonnet1848}
Trong công trình năm 1848 về lý thuyết tổng quát của các mặt [@bonnet1848], Bonnet mở rộng định lý của Gauss về các tam giác trắc địa cho một miền được bao bởi một đường cong đóng bất kỳ trên một mặt. Ông dùng độ cong trắc địa của biên, tức là độ cong của đường cong nhìn trong mặt phẳng tiếp xúc, và ông tìm ra rằng tích phân của nó dọc theo biên cộng với độ cong tích phân của miền bằng $2\pi$ đối với một miền kiểu hình tròn.

1. Viết khẳng định của Bonnet theo ký hiệu của @thm:lgb-gauss-bonnet. Vai trò của các góc trong đó là gì?
2. Suy ra từ nó định lý của Gauss rằng các góc của một tam giác trắc địa cộng lại bằng $\pi$ cộng với độ cong tích phân.
3. Bonnet xét các miền kiểu hình tròn. Phải thêm số hạng nào cho một dải giữa hai đường cong đóng, và cho một mặt compact? So sánh với @thm:ggb-gauss-bonnet-region.
:::

::: exercise exr:ggb-poincare1885 {level=4 source=poincare1885}
Trong phần thứ ba của công trình về các đường cong xác định bởi phương trình vi phân [@poincare1885], Poincaré nghiên cứu các đường dòng của một trường vectơ trên một mặt đóng giống $p$. Ông gọi một không điểm là một điểm nút (nœud), một điểm tiêu (foyer) hoặc một điểm yên ngựa (col), và ông chứng minh rằng $N + F - C = 2 - 2p$, trong đó $N$, $F$ và $C$ là số điểm nút, số điểm tiêu và số điểm yên ngựa.

1. Chứng tỏ rằng các trường phẳng $(x, y)$, $(-x, -y)$ và $(x - y, x + y)$ có chỉ số $1$, và $(x, -y)$ có chỉ số $-1$. Trường nào trong số chúng là điểm nút, điểm tiêu và điểm yên ngựa?
2. Suy ra công thức của Poincaré từ @thm:ggb-poincare-hopf và @prop:ggb-genus-chi, cho các trường có các không điểm thuộc ba loại này.
3. Dựng đứng mặt xuyến tròn xoay, và cho $\mathbf{w}$ là gradient của độ cao. Tìm các không điểm của nó, loại của chúng, và kiểm tra công thức.
:::

::: exercise exr:ggb-hopf1927 {level=4 source=hopf1927}
Trong "Vektorfelder in n-dimensionalen Mannigfaltigkeiten" [@hopf1927], Hopf chứng minh rằng tổng các chỉ số của một trường vectơ có các không điểm cô lập trên một đa tạp đóng có số chiều bất kỳ bằng đặc trưng Euler của nó, một số được định nghĩa bằng một phân tích ô theo cùng cách như $V - E + F$.

1. Trên mặt cầu $x_1^2 + x_2^2 + x_3^2 + x_4^2 = 1$ trong $\mathbb{R}^4$, chứng tỏ rằng $\mathbf{w}(\mathbf{x}) = (-x_2, x_1, -x_4, x_3)$ tiếp xúc và không có không điểm nào. Định lý của Hopf nói gì về đặc trưng Euler của mặt cầu này?
2. Tìm một trường không có không điểm nào trên đường tròn $x_1^2 + x_2^2 = 1$, và giải thích vì sao cùng ý tưởng đó không dùng được trên $S^2$.
3. Giải thích vì sao định lý quả cầu lông đúng trên các mặt cầu có số chiều chẵn và không đúng trên các mặt cầu có số chiều lẻ, biết rằng đặc trưng Euler của mặt cầu số chiều $n$ là $1 + (-1)^n$.
:::

::: exercise exr:ggb-rado1925 {level=4 source=rado1925}
Radó chứng minh năm 1925 rằng mọi mặt đều có một phép tam giác phân [@rado1925]. Bài tập này hỏi một phép tam giác phân của một mặt compact có thể có ít nhất bao nhiêu đỉnh.

1. Trong một phép tam giác phân, mỗi cặp đỉnh được nối bởi nhiều nhất một cạnh. Chứng tỏ rằng $E \le V(V - 1)/2$.
2. Với một mặt compact, $3F = 2E$. Chứng tỏ rằng $E = 3(V - \chi)$.
3. Suy ra rằng một phép tam giác phân của mặt cầu có $V \ge 4$, và một phép tam giác phân của mặt xuyến có $V \ge 7$. Những phép tam giác phân nào của @sec:ggb-triangulations đạt được các chặn này?
:::

::: exercise exr:ggb-mesh-compute {level=2 compute=true}
Dùng `Slab`, `EulerCharacteristic` và `DefectSum` của gói `examples/G3/mesh`.

1. Tái tạo bảng của @sec:ggb-discrete.
2. Dịch chuyển mỗi đỉnh của `Slab(2)` bởi một vectơ ngẫu nhiên có độ dài nhiều nhất $0.1$. Chứng tỏ rằng mỗi khuyết góc thay đổi, nhưng tổng vẫn bằng $-4\pi$ sai khác sai số làm tròn.
3. Bỏ một tam giác khỏi `Slab(0)`. Tìm $V - E + F$ và tổng các khuyết góc của lưới mới, và giải thích chênh lệch so với $2\pi\chi$.
:::

::: exercise exr:ggb-lean {level=2 lean=true}
Một phép tam giác phân của mặt xuyến có $3F = 2E$ và $V - E + F = 0$, và mỗi cặp đỉnh được nối bởi nhiều nhất một cạnh. Hoàn thành chứng minh rằng $E = 3V$ và $V \ge 7$. Các tactic `omega` và `nlinarith` sẽ giúp ích.

```lean
example (V E F : ℤ) (hV : 0 < V) (hF : 3 * F = 2 * E) (hχ : V - E + F = 0)
    (hK : 2 * E ≤ V * (V - 1)) : E = 3 * V ∧ 7 ≤ V := by
  sorry
```
:::

::: lean exr:ggb-lean
:::
