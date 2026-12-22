---
title: Bài tập
source: content/N5-complex-analysis/03-cauchy-theorem/exercises.md
source_hash: "5293bf19"
translator: agent
reviewed_by: ""
---

::: exercise exr:cint-compute-integrals {level=1}
1. Tính $\int_{[0, 2 + i]} (z^2 + 1) \, dz$ và $\int_{[1, i]} \bar z \, dz$.
2. Tính $\oint_{C(0, 2)} (z^3 - 4z + 1) \, dz$ và $\oint_{C(i, 1)} \frac{dz}{z - i}$.
3. Tính $\oint_\gamma \frac{dz}{z}$, trong đó $\gamma$ là biên của hình vuông với các đỉnh $\pm 1 \pm i$, đi ngược chiều kim đồng hồ. Tính tích phân dọc cạnh phải $[1 - i, 1 + i]$ bằng $\int_{-1}^{1} \frac{i \, dy}{1 + iy}$, và dùng tính đối xứng của hình vuông cho ba cạnh còn lại.
:::

::: exercise exr:cint-length-estimates {level=1}
1. Chứng tỏ rằng $\big| \oint_{C(0, 2)} \frac{e^z}{z^2 + 1} \, dz \big| \le \frac{4\pi e^2}{3}$.
2. Chứng tỏ rằng $\big| \int_{[i, 2 + i]} \frac{dz}{z^4} \big| \le 2$.
3. Cho $S_R$ là nửa trên của $C(0, R)$, từ $R$ tới $-R$. Chứng tỏ rằng $\int_{S_R} \frac{dz}{z^2 + 4} \to 0$ khi $R \to \infty$, và tìm tốc độ.
:::

::: exercise exr:cint-indices-picture {level=1}
1. Phác họa đường cong $\gamma(t) = e^{it} + \frac12 e^{-it}$, $0 \le t \le 2\pi$, và tìm $n(\gamma, 0)$ và $n(\gamma, 2)$.
2. Phác họa đường limaçon $\gamma(t) = (1 + 2\cos t) e^{it}$, $0 \le t \le 2\pi$. Đọc các chỉ số đối với $0.5$, $2$ và $-1$ từ hình vẽ bằng quy tắc tia của @sec:cint-index.
3. Cho $\gamma$ đi hai lần quanh $C(0, 1)$ và một lần quanh $-C(2, \frac12)$. Tìm chỉ số đối với mỗi điểm của $\mathbb{C} \setminus \gamma^*$.
:::

::: exercise exr:cint-reverse-join {level=1}
Cho $\gamma_1 = [0, 1]$, $\gamma_2 = [1, 1 + i]$ và $\gamma_3 = [1 + i, 0]$.

1. Tính $\int f$ dọc $\gamma_1 + \gamma_2$ và dọc $-\gamma_3$ với $f(z) = z$ và $f(z) = \bar z$.
2. Giải thích vì sao hai kết quả bằng nhau với $z$ và khác nhau với $\bar z$.
3. Tìm độ dài của đường cong nối $\gamma_1 + \gamma_2 + \gamma_3$.
:::

::: exercise exr:cint-conjugate-area {level=2}
1. Chứng tỏ rằng $\oint_{C(c, r)} \bar z \, dz = 2\pi i r^2$.
2. Cho $\gamma$ là biên của một miền $D$ mà định lý Green áp dụng được (@thm:green-general), đi ngược chiều kim đồng hồ. Chứng tỏ rằng $\oint_\gamma \bar z \, dz = 2i \operatorname{Area}(D)$, bằng @prop:cint-green.
3. Kiểm tra phần 2 trên tam giác với các đỉnh $0$, $1$ và $i$, nơi @sec:cint-goursat tìm được giá trị $i$.
:::

::: exercise exr:cint-primitive-gauss {level=2}
1. Tìm một nguyên hàm của $z e^{z^2}$ trên $\mathbb{C}$, và tính tích phân của nó dọc nửa trên của $C(0, 1)$ từ $1$ tới $-1$.
2. Tìm $\int_\gamma z e^{z^2} \, dz$ với đường cong $\gamma(t) = t + i t^2 (1 - t)$, $0 \le t \le 1$.
3. Chứng tỏ rằng $e^{z^2}$ có một nguyên hàm trên $\mathbb{C}$, và không nguyên hàm nào có dạng $p(z) e^{z^2}$ với một đa thức $p$.
:::

::: exercise exr:cint-two-paths {level=2}
1. Tính $\int \frac{dz}{z}$ từ $-i$ tới $i$ dọc nửa phải của $C(0, 1)$ bằng lôgarit chính, và dọc nửa trái bằng một phép tham số hóa.
2. Trên mặt phẳng cắt dọc trục thực dương, tìm một nhánh $L$ của lôgarit với $L(-1) = \pi i$. Dùng $L$ để tính lại tích phân dọc nửa trái.
3. Cho $\gamma(t) = e^{it}$ trên $[-\frac{\pi}{2}, \frac{5\pi}{2}]$, đường cong này đi từ $-i$ tới $i$ một vòng rưỡi quanh $0$. Tính $\int_\gamma \frac{dz}{z}$, và tìm mọi giá trị của $\int \frac{dz}{z}$ dọc các đường cong trơn từng khúc từ $-i$ tới $i$ trong $\mathbb{C} \setminus \{0\}$.
:::

::: exercise exr:cint-index-components {level=2}
1. Cho $\gamma$ là một đường cong đóng trơn từng khúc và $a \notin \gamma^*$. Chứng tỏ rằng
$$ \frac{n(\gamma, a + h) - n(\gamma, a)}{h} = \frac{1}{2\pi i} \oint_\gamma \frac{dz}{(z - a - h)(z - a)} , $$
và biểu thức này dần tới $\frac{1}{2\pi i} \oint_\gamma \frac{dz}{(z - a)^2}$ khi $h \to 0$.
2. Chứng tỏ rằng giới hạn này bằng $0$, sao cho $a \mapsto n(\gamma, a)$ có đạo hàm phức $0$ trên $\mathbb{C} \setminus \gamma^*$.
3. Kết luận rằng chỉ số là hằng trên mỗi thành phần của $\mathbb{C} \setminus \gamma^*$, và kiểm tra điều này trên đường limaçon của @exr:cint-indices-picture bằng chương trình của @alg:cint-index.
:::

::: exercise exr:cint-exp-series {level=2}
1. Tính $\oint_{C(0, 1)} \frac{e^z}{z} \, dz$ từ chuỗi lũy thừa của $e^z$ và @prop:cint-uniform-limit.
2. Viết tích phân với $z = e^{it}$, và suy ra $\int_0^{2\pi} e^{\cos t} \cos(\sin t) \, dt = 2\pi$ và $\int_0^{2\pi} e^{\cos t} \sin(\sin t) \, dt = 0$.
3. Tìm $\int_0^{2\pi} e^{\cos t} \cos(t - \sin t) \, dt$ theo cùng cách, từ $\oint_{C(0, 1)} \frac{e^z}{z^2} \, dz$.
:::

::: exercise exr:cint-trapezoid-compute {level=2 compute=true}
Dùng chương trình của @alg:cint-trapezoid.

1. Tính $T_N$ cho $\oint_{C(0, 1)} \frac{dz}{z - 2}$ với $N = 5, 10, 20, 40$, và so sánh với sai số chính xác $-2\pi i/(2^N - 1)$.
2. Tính $\frac{1}{2\pi i} T_N$ cho $\oint_{C(0, 1)} \frac{e^z}{z^{k+1}} \, dz$ với $N = 32$ và $k = 0, \dots, 10$, và so sánh với $1/k!$ như trong @ex:cint-coefficients.
3. Lặp lại phần 1 với $\frac{1}{z - 1.1}$, và giải thích từ @eq:cint-trapezoid-error vì sao sai số giảm chậm hơn.
:::

::: exercise exr:cint-lean {level=2 lean=true}
Mathlib viết tích phân trên $C(c, R)$ là `∮ z in C(c, R), f z`.

1. Dùng `circleIntegral.integral_sub_center_inv` để chứng minh rằng $\oint_{C(c, 1)} \frac{dz}{z - c} = 2\pi i$ với mỗi $c \in \mathbb{C}$.
2. Dùng `circleIntegral.integral_sub_zpow_of_ne` để chứng minh rằng $\oint_{C(c, R)} (z - c)^2 \, dz = 0$, với số mũ là một số nguyên.
3. Vì sao bổ đề thứ hai không cần điều kiện nào trên $R$?
:::

::: lean exr:cint-lean
:::

::: exercise exr:cint-goursat-rectangle {level=3}
Cho $f$ chỉnh hình trên một tập mở $U$, và cho $Q \subseteq U$ là một hình chữ nhật đóng với các cạnh song song với các trục.

1. Cắt $Q$ thành bốn hình chữ nhật bởi các đường thẳng qua tâm của nó. Chứng tỏ rằng tích phân dọc $\partial Q$ bằng tổng bốn tích phân dọc biên của các phần.
2. Chứng minh rằng $\oint_{\partial Q} f(z) \, dz = 0$, theo chứng minh của @thm:cint-goursat. Hai số nào thay cho đường kính và chu vi của một tam giác?
3. Suy ra kết quả cho tam giác từ kết quả cho hình chữ nhật, bằng nguyên hàm của @exr:cint-primitive-rectangles.
:::

::: exercise exr:cint-primitive-rectangles {level=3}
Cho $f$ liên tục trên một đĩa $D = D(c, R)$, với $\oint_{\partial Q} f = 0$ với mỗi hình chữ nhật $Q \subseteq D$ có các cạnh song song với các trục.

1. Với $z \in D$, cho $\sigma_z$ là đường đi từ $c$ chạy trước hết theo phương ngang tới $\operatorname{Re} z + i \operatorname{Im} c$ rồi theo phương thẳng đứng tới $z$. Chứng tỏ rằng $\sigma_z$ nằm trong $D$, và định nghĩa $F(z) = \int_{\sigma_z} f$.
2. Chứng tỏ rằng $F(z + h) - F(z) = \int_{[z, z + h]} f$ với $h$ thực và với $h$ thuần ảo đủ nhỏ.
3. Suy ra $\partial F/\partial x = f$ và $\partial F/\partial y = i f$, và $F$ chỉnh hình với $F' = f$, theo các phương trình Cauchy-Riemann (@thm:hol-cr-sufficient).
:::

::: exercise exr:cint-close-curves {level=3}
Cho $f$ chỉnh hình trên một tập mở $U$, và cho $\gamma_0, \gamma_1 \colon [0, 1] \to U$ là các đường cong đóng trơn từng khúc. Cho $\delta > 0$ sao cho $D(\gamma_0(s), \delta) \subseteq U$ với mọi $s$, và giả sử $|\gamma_0(s) - \gamma_1(s)| < \delta$ với mọi $s$.

1. Đặt $\eta = \delta - \max_s |\gamma_0(s) - \gamma_1(s)|$. Chọn $n$ sao cho cả hai đường cong di chuyển ít hơn $\eta / 2$ trên mỗi khoảng $[\frac{j}{n}, \frac{j + 1}{n}]$. Chứng tỏ rằng các phần của cả hai đường cong trên khoảng này nằm trong đĩa $D(\gamma_0(\frac{j}{n}), \delta)$.
2. Dùng các nguyên hàm của $f$ trên các đĩa này để chứng tỏ rằng $\oint_{\gamma_0} f = \oint_{\gamma_1} f$.
3. Cho $a \notin \gamma_0^*$, và cho $\delta$ là khoảng cách từ $a$ tới $\gamma_0^*$. Suy ra $n(\gamma_0, a) = n(\gamma_1, a)$ nếu $|\gamma_0(s) - \gamma_1(s)| < \delta$ với mọi $s$. Áp dụng điều này cho một đường gấp khúc đi qua $N$ điểm của một đường cong đóng trơn.
:::

::: exercise exr:cint-square-root {level=3}
Cho $U$ là một miền đơn liên và $f$ chỉnh hình trên $U$ không có không điểm.

1. Chứng tỏ rằng có một hàm chỉnh hình $h$ trên $U$ với $h^2 = f$, từ @cor:cint-log-simply-connected. Chứng tỏ rằng có đúng hai hàm như vậy.
2. Miền $\mathbb{C} \setminus [-1, 1]$ không đơn liên. Chứng tỏ rằng $z^2 - 1$ vẫn có một căn bậc hai chỉnh hình ở đó, cụ thể là $z \sqrt{1 - 1/z^2}$ với căn bậc hai chính. Trước hết chứng tỏ rằng $1 - 1/z^2$ không nhận giá trị nào trong $(-\infty, 0]$ với $z \notin [-1, 1]$.
3. Chứng tỏ rằng $z$ không có căn bậc hai chỉnh hình trên $\mathbb{C} \setminus \{0\}$. Nếu $h^2 = z$, so sánh $\oint_{C(0, 1)} \frac{h'(z)}{h(z)} \, dz$, bằng $2\pi i$ nhân chỉ số của đường cong $h \circ C(0, 1)$ đối với $0$, với $\frac12 \oint_{C(0, 1)} \frac{dz}{z}$.
:::

::: exercise exr:cint-fresnel {level=3}
Lấy tích phân $e^{-z^2}$ dọc biên của hình quạt $\{ re^{i\theta} : 0 \le r \le R, \ 0 \le \theta \le \frac{\pi}{4} \}$.

1. Chứng tỏ rằng tích phân dọc cung tròn dần tới $0$ khi $R \to \infty$, bằng $\cos 2\theta \ge 1 - \frac{4\theta}{\pi}$ trên $[0, \frac{\pi}{4}]$ và một cận chặt hơn ước lượng theo độ dài.
2. Suy ra $\int_0^\infty e^{-i t^2} \, dt = \frac{\sqrt{\pi}}{2} e^{-i\pi/4}$.
3. Kết luận rằng $\int_0^\infty \cos(t^2) \, dt = \int_0^\infty \sin(t^2) \, dt = \frac12 \sqrt{\frac{\pi}{2}}$, các tích phân Fresnel.
:::

::: exercise exr:cint-dixon {level=4 source=dixon1971}
Bài tập này theo chứng minh của Dixon cho @thm:cint-general. Cho $f$ chỉnh hình trên $U$ và $\Gamma$ là một chu trình trong $U$ với $n(\Gamma, a) = 0$ với $a \notin U$. Dùng các kết quả của Chương 4 trên đĩa.

1. Đặt $g(z, w) = \frac{f(z) - f(w)}{z - w}$ với $z \ne w$ và $g(w, w) = f'(w)$. Chứng tỏ rằng $g$ liên tục trên $U \times U$.
2. Đặt $V = \{ w \notin \Gamma^* : n(\Gamma, w) = 0 \}$. Định nghĩa $h(w) = \oint_\Gamma g(z, w) \, dz$ với $w \in U$ và $h(w) = \oint_\Gamma \frac{f(z)}{z - w} \, dz$ với $w \in V$. Chứng tỏ rằng hai công thức trùng nhau trên $U \cap V$ và $U \cup V = \mathbb{C}$.
3. Chứng tỏ rằng $h$ là hàm nguyên và dần tới $0$ tại vô cực, nên $h = 0$ theo định lý Liouville. Suy ra công thức tích phân $n(\Gamma, w) f(w) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(z)}{z - w} \, dz$, rồi suy ra @eq:cint-general bằng cách áp dụng nó cho $(z - w) f(z)$.
:::

::: exercise exr:cint-pringsheim {level=4 source=goursat1900}
Bài báo năm 1900 của Goursat dùng hình vuông, và Pringsheim [@pringsheim1901] đưa ra chứng minh bằng tam giác.

1. Bổ đề Goursat: chứng tỏ rằng với mỗi $\varepsilon > 0$ một hình vuông $Q \subseteq U$ có thể được cắt thành hữu hạn hình vuông nhỏ $Q_j$, sao cho mỗi $Q_j$ có một điểm $z_j$ với $|f(z) - f(z_j) - f'(z_j)(z - z_j)| < \varepsilon |z - z_j|$ với mọi $z \in Q_j$. Lập luận bằng phản chứng với các hình vuông lồng nhau.
2. Suy ra $\oint_{\partial Q} f = 0$ từ phần 1, với cận $4\varepsilon \, \operatorname{diam}(Q_j) \, s_j$ trên mỗi hình vuông nhỏ có cạnh $s_j$.
3. Giải thích vì sao chứng minh bằng tam giác của @thm:cint-goursat tránh được lập luận phủ của phần 1, và vì sao tam giác hợp với các nguyên hàm của @cor:cint-primitive-star hơn.
:::
