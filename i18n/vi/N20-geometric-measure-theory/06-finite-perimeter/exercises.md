---
title: "Bài tập"
source: content/N20-geometric-measure-theory/06-finite-perimeter/exercises.md
source_hash: "b82600fc"
translator: agent
reviewed_by: ""
---

Mọi tập đều đo được, và $U \subset \mathbb{R}^n$ là một tập mở.

::: exercise exr:fper-polygon {level=1}
Cho $E_k$ là đa giác đều có $k$ đỉnh nằm trên đường tròn đơn vị. Tìm $P(E_k)$ và giới hạn của nó khi $k \to \infty$. Vì sao giới hạn này bằng chu vi của hình tròn, còn giới hạn cho các tập điểm ảnh thì không?
:::

::: exercise exr:fper-null-set {level=1}
Cho $E$ là hình tròn đơn vị mở trong mặt phẳng, bỏ đi các điểm có tọa độ hữu tỉ. Tìm $P(E)$, biên tôpô của $E$, và biên rút gọn của $E$.
:::

::: exercise exr:fper-annulus {level=1}
Cho $E = \{ x \in \mathbb{R}^2 : 1 < |x| < 2 \}$. Tìm $P(E)$ và $\nu_E$. Sau đó tìm $P(E)$ cho cùng tập đó trong $\mathbb{R}^n$.
:::

::: exercise exr:fper-corner-density {level=1}
Một đa giác có góc trong $\beta \ne 180°$ tại đỉnh $x$. Tìm mật độ của đa giác tại $x$. Điểm $x$ có thuộc biên rút gọn không, và nó có thuộc biên cốt yếu không?
:::

::: exercise exr:fper-complement {level=2}
Chứng minh rằng $P(E) = P(\mathbb{R}^n \setminus E)$ với mọi $E$. Cho $n \ge 2$ và $P(E) < \infty$. Chứng minh rằng đúng một trong hai số $|E|$ và $|\mathbb{R}^n \setminus E|$ là hữu hạn.
:::

::: exercise exr:fper-scaling {level=2}
Cho $\lambda > 0$ và $\lambda E = \{ \lambda x : x \in E \}$. Chứng minh rằng $P(\lambda E) = \lambda^{n-1} P(E)$. Với số mũ $q$ nào thì thương $P(E) / |E|^q$ không đổi dưới phép vị tự? Tính thương này cho một hình vuông và cho một hình tròn trong mặt phẳng.
:::

::: exercise exr:fper-infinite {level=2}
Tìm một tập $E \subset \mathbb{R}^2$ có diện tích hữu hạn và chu vi hữu hạn địa phương với $P(E) = \infty$. Sau đó tìm một tập bị chặn có $P(E; B(0, r)) = \infty$ với mọi $r > 0$.
:::

::: exercise exr:fper-half-space {level=2}
Cho $|E| < \infty$ và $H = \{ x : x \cdot \nu < t \}$ với một vectơ đơn vị $\nu$ và $t \in \mathbb{R}$. Chứng minh rằng $P(E \cap H) \le P(E)$. Cho một ví dụ có $|E| = \infty$ mà điều này sai.
:::

::: exercise exr:fper-rof {level=2}
Cho $f = c \, 1_{(0, L)}$ trên đường thẳng với $c, L > 0$. Tìm hàm $u \in BV(\mathbb{R})$ làm cho $\int_{\mathbb{R}} (u - f)^2 \, dx + |Du|(\mathbb{R})$ có giá trị nhỏ nhất. Với những bậc $f$ nào thì $u = 0$?
:::

::: exercise exr:fper-unbounded {level=2}
Cho $0 < a < 1$ và $u(x) = \max(|x|^{-a} - 1, 0)$ trên $\mathbb{R}^2$. Chứng minh rằng $u \in BV(\mathbb{R}^2)$, và tính $|Du|(\mathbb{R}^2)$ theo hai cách: bằng gradient và bằng @thm:fper-coarea. Trong $BV(\mathbb{R})$ có hàm nào không bị chặn không?
:::

::: exercise exr:fper-max {level=2}
Cho $u, v \in L^1_{\mathrm{loc}}(U)$. Chứng minh rằng
$$ |D \max(u, v)|(U) + |D \min(u, v)|(U) \le |Du|(U) + |Dv|(U) . $$
Cho một ví dụ mà trong đó vế trái nhỏ hơn.
:::

::: exercise exr:fper-graph {level=2}
Cho $n \ge 2$, cho $D \subset \mathbb{R}^{n-1}$ mở, và cho $\psi \colon D \to \mathbb{R}$ Lipschitz. Đặt $E = \{ (x', y) : x' \in D, \ y < \psi(x') \}$. Chứng minh rằng $P(E; D \times \mathbb{R}) = \int_D \sqrt{1 + |\nabla \psi|^2} \, dx'$, và tìm $\nu_E$. Tính số này với $D = (-1, 1)$ và $\psi(x) = |x|$.
:::

::: exercise exr:fper-grid-directions {level=2 compute=true}
Lấy bài toán của @ex:fper-grid với một nửa mặt phẳng có bờ với hệ số góc $\frac12$, rồi với hệ số góc $\frac13$. Tính các chi phí nhỏ nhất với $h = \frac18$, $\frac1{16}$ và $\frac1{32}$ khi dùng bốn và khi dùng tám điểm ảnh kề. So sánh chúng với $2 \varphi_4$ và $2 \varphi_8$. Lát cắt cực tiểu có duy nhất không?
:::

::: exercise exr:fper-support {level=2}
Cho $E$ có chu vi hữu hạn địa phương trong $U$.

1. Cho $|E \Delta E'| = 0$. Chứng minh rằng $E$ và $E'$ có cùng biên rút gọn trong $U$. Điều này có đúng với biên tôpô không?
2. Chứng minh rằng bao đóng của $\partial^*E$ trong $U$ là tập mọi điểm $x \in U$ có $0 < |E \cap B(x, r)| < |B(x, r)|$ với mọi $r > 0$ đủ nhỏ.
:::

::: exercise exr:fper-convex {level=3}
Cho $K \subset \mathbb{R}^n$ đóng và lồi, và $|E| < \infty$. Chứng minh rằng $P(E \cap K) \le P(E)$. Suy ra rằng $P(K) \le P(E)$ nếu $K \subset E$. Ở đây $K$ cũng có thể là một tập lồi mở.
:::

::: exercise exr:fper-half-density {level=3}
Cho $E$ là hợp các hình tròn trong @ex:fper-dense, và cho $Z$ là hợp các đường tròn $\partial B(q_j, 2^{-j})$. Chứng minh rằng $\mathcal{H}^1(E^{(1/2)} \setminus Z) = 0$ và $0 < \mathcal{H}^1(E^{(1/2)}) \le 2\pi$.
:::

::: exercise exr:fper-lean {level=3 lean=true}
Cho $E$ là hợp của $k$ khoảng rời nhau $(a_i, b_i]$, và cho $\varphi \in C^1(\mathbb{R})$ với $|\varphi| \le 1$. Chứng minh rằng $\big| \int_E \varphi' \, dx \big| \le 2k$. Chứng minh rằng với các khoảng bị chặn có bao đóng rời nhau, không số nào nhỏ hơn $2k$ dùng được cho mọi $\varphi$. Chứng minh phần thứ nhất trong Lean với Mathlib.
:::

::: exercise exr:fper-discs {level=4 source=ambrosiocasellesmasnoumorel2001}
Cho $D_1, D_2, \dots$ là các hình tròn mở trong mặt phẳng, có bán kính $r_j$ và có bao đóng rời nhau. Cho $\sum_j r_j < \infty$, $E = \bigcup_j D_j$ và $Z = \bigcup_j \partial D_j$.

1. Chứng minh rằng $P(E) = 2\pi \sum_j r_j$ và $\partial^*E$ khác $Z$ chỉ bởi một tập có độ đo không đối với $\mathcal{H}^1$.
2. Tìm các hình tròn như vậy trong hình vuông đơn vị sao cho biên tôpô của $E$ có diện tích dương.
:::

## Cùng trao đổi

1. Một bức ảnh chụp một cái hồ có bờ gồ ghề. Số điểm ảnh trên bờ tăng nhanh khi máy ảnh có nhiều điểm ảnh hơn. Hồ có chu vi hữu hạn không? Một bức ảnh nói được gì về điều này, và không nói được gì?
2. Ba biên $\partial^*E$, $E^{(1/2)}$ và $\partial^eE$ là như nhau, sai khác một tập có độ đo không. Với câu hỏi nào bạn dùng biên nào?
3. Chứng minh sự tồn tại trong @sec:fper-existence thì ngắn. Phần việc khó mà nó cần nằm ở đâu, và nó không nói gì về tập mà nó tìm được?

Dự án: chụp một bức ảnh có hai màu dễ tách nhau. Cố định một số điểm ảnh là vật thể và một số là nền, và gán chi phí thấp cho các cặp điểm ảnh kề nhau có màu khác nhau. Dùng @alg:fper-min-cut để cắt lấy vật thể. Sau đó thay đổi các chi phí, và dùng bốn rồi tám điểm ảnh kề. Khi nào đường viền chạy theo các trục của lưới?
