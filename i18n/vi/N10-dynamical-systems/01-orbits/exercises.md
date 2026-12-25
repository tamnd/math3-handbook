---
title: Bài tập
source: content/N10-dynamical-systems/01-orbits/exercises.md
source_hash: "5c819bd7"
translator: agent
reviewed_by: ""
---

::: exercise exr:orb-squaring-orbits {level=1}
Cho $f(x) = x^2$ trên $\mathbb{R}$. Với mỗi $x \in \mathbb{R}$, mô tả quỹ đạo thuận của $x$, cho biết $x$ là điểm bất động, điểm tuần hoàn hay điểm cuối cùng tuần hoàn, và tìm $\omega(x)$. Những điểm nào không có nghịch ảnh, và những điểm nào có hai nghịch ảnh?
:::

::: exercise exr:orb-quadratic-minus-one {level=1}
Cho $f(x) = x^2 - 1$.

1. Tìm các điểm bất động của $f$ và xác định chúng hút hay đẩy.
2. Chứng minh rằng $\{ 0, -1 \}$ là một chu trình $2$ điểm, và tính nhân tử của nó.
3. Giải $f^2(x) = x$, và chứng minh rằng $f$ không có chu trình $2$ điểm nào khác.
:::

::: exercise exr:orb-classify {level=1}
Tìm các điểm bất động của mỗi ánh xạ và phân loại chúng thành hút, đẩy hoặc trung hòa. Vẽ một biểu đồ mạng nhện từ một điểm xuất phát cho mỗi ánh xạ.

1. $x \mapsto \cos x$ trên $\mathbb{R}$.
2. $x \mapsto x^3$ trên $\mathbb{R}$.
3. $x \mapsto \frac12 x + \frac1x$ trên $(0, \infty)$.
:::

::: exercise exr:orb-doubling-prime {level=2}
Cho $P_n$ là số điểm có chu kỳ nguyên tố $n$ của ánh xạ nhân đôi.

1. Tính $P_n$ với $n \le 8$ từ @eq:orb-divisor-sum.
2. Cho $p$ là một số nguyên tố. Chứng minh rằng $P_p = 2^p - 2$, và $P_p / p$ là số chu trình có chu kỳ nguyên tố $p$.
3. Suy ra rằng $p$ chia hết $2^p - 2$. Đây là một trường hợp của định lý nhỏ Fermat.
:::

::: exercise exr:orb-floyd {level=2}
1. Chạy @alg:orb-orbit bằng tay cho ánh xạ nhân đôi và $x_0 = \frac{1}{10}$. Ghi lại các giá trị của $k$, $\mu$ và $\lambda$.
2. Cho $x = p/q$ ở dạng tối giản với $q = 2^e q'$ và $q'$ lẻ. Chứng minh rằng $D^e(x)$ có mẫu số lẻ và $D^j(x)$ thì không với $j < e$. Kết luận rằng tiền chu kỳ của $x$ là $e$.
3. Chứng minh rằng chu kỳ của $x$ là $\lambda \ge 1$ nhỏ nhất với $2^\lambda \equiv 1 \pmod{q'}$.
:::

::: exercise exr:orb-power-conjugacy {level=2}
Cho $f(x) = 2x$ và $g(x) = 3x$ trên $[0, \infty)$.

1. Tìm $\gamma > 0$ sao cho $h(x) = x^\gamma$ là một liên hợp từ $f$ tới $g$.
2. Chứng minh rằng $h$ là một vi phôi của $(0, \infty)$, nhưng $h^{-1}$ không khả vi tại $0$.
3. Chứng minh rằng không có liên hợp nào từ $f$ tới $g$ trên $[0, \infty)$ là một vi phôi. (Gợi ý: lấy đạo hàm $h \circ f = g \circ h$ tại $0$.)
:::

::: exercise exr:orb-two-cycle-born {level=2}
Với ánh xạ logistic và $\mu > 3$, cho $q_1 < q_2$ là chu trình $2$ điểm của @ex:orb-logistic-two-cycle.

1. Chứng minh rằng $q_1$ và $q_2$ dần tới điểm bất động $p_3 = \frac23$ khi $\mu \to 3$.
2. Chứng minh rằng chu trình là đẩy với $\mu > 1 + \sqrt6$, và nhân tử của nó bằng $-1$ tại $\mu = 1 + \sqrt6$.
3. Tìm chu trình $2$ điểm và nhân tử của nó tại $\mu = 4$, và so sánh với ảnh của chu trình $2$ điểm $\{ \frac25, \frac45 \}$ của ánh xạ lều qua $h$.
:::

::: exercise exr:orb-degree-power {level=2}
Đồng nhất đường tròn $\mathbb{R}/\mathbb{Z}$ với đường tròn đơn vị của $\mathbb{C}$ qua $x \mapsto e^{2\pi i x}$.

1. Chứng minh rằng $z \mapsto z^d$, với $d$ là một số nguyên, là ánh xạ đường tròn $x \mapsto dx$, và tìm bậc của nó.
2. Tìm bậc của $z \mapsto \bar z$ và của $z \mapsto z^2 \bar z^5$.
3. Chứng minh rằng một ánh xạ đường tròn không toàn ánh có bậc $0$.
:::

::: exercise exr:orb-degree-minus-one {level=2}
1. Chứng minh rằng một ánh xạ đường tròn liên tục bậc $-1$ có ít nhất hai điểm bất động. Tìm chúng cho phép phản xạ $x \mapsto -x$.
2. Chứng minh rằng một phép đồng phôi bậc $1$ có thể không có điểm bất động nào, và cũng có thể có vô hạn điểm bất động.
3. Cho $f$ là một phép đồng phôi bậc $-1$. Chứng minh rằng $f^2$ có bậc $1$ và có ít nhất hai điểm bất động.
:::

::: exercise exr:orb-suspension {level=2}
1. Chứng minh rằng dòng tuyến tính $x' = 1$, $y' = \alpha$ trên mặt xuyến $\mathbb{R}^2/\mathbb{Z}^2$ có ánh xạ Poincaré $R_\alpha$ trên đường tròn $x = 0$, với thời gian quay về $1$.
2. Chứng minh rằng dòng này là phép treo của $R_\alpha$.
3. Dùng @thm:orb-irrational-rotation để chứng minh rằng với $\alpha$ vô tỉ, mọi quỹ đạo của dòng đều trù mật trong mặt xuyến.
:::

::: exercise exr:orb-count-periodic {level=2 compute=true}
Đếm các điểm chu kỳ $n$ của ánh xạ lều và của ánh xạ logistic $L(x) = 4x(1 - x)$, với $n = 1, \ldots, 14$.

1. Với ánh xạ lều, dùng @alg:orb-periodic-count, với gói `iterate` hoặc chương trình của riêng bạn, và kiểm tra số đếm $2^n$.
2. Với $L$, đếm số lần đổi dấu của $L^n(x) - x$ trên một lưới gồm $N + 1$ điểm cách đều của $[0, 1]$, với $N = 10^5$ và $N = 10^6$, và so sánh với $2^n$.
3. Giải thích sự khác biệt. Ở đâu trong $[0, 1]$ các khúc của $L^n$ hẹp nhất, và chúng hẹp tới mức nào?
:::

::: exercise exr:orb-lean {level=2 lean=true}
Chứng minh trong Lean rằng $0$ là một điểm tuần hoàn chu kỳ $2$ của $f(x) = x^2 - 1$ trên $\mathbb{R}$, ở dạng `Function.IsPeriodicPt f 2 0` của Mathlib, bằng `norm_num`. Sau đó chứng minh rằng $0$ không là điểm bất động và chu kỳ nhỏ nhất `Function.minimalPeriod f 0` của nó bằng $2$.
:::

::: exercise exr:orb-neutral-cases {level=3}
1. Chứng minh rằng $0$ là một điểm bất động hút của $x \mapsto x - x^3$ và một điểm bất động đẩy của $x \mapsto x + x^3$, và tìm tốc độ mà các quỹ đạo của ánh xạ thứ nhất tiến tới $0$.
2. Chứng minh rằng $0$ là điểm hút với $x \mapsto -x + x^3$ và là điểm đẩy với $x \mapsto -x - x^3$, bằng cách nghiên cứu các lần lặp thứ hai.
3. Cho $p$ là một điểm bất động của một ánh xạ lớp $C^1$ của một khoảng. Chứng minh rằng nếu $p$ hút thì $|f'(p)| \le 1$, và nếu $p$ đẩy thì $|f'(p)| \ge 1$.
:::

::: exercise exr:orb-conjugacy-keeps {level=3}
Cho $h$ là một liên hợp từ $f \colon X \to X$ tới $g \colon Y \to Y$.

1. Chứng minh phần 3 của @thm:orb-conjugacy-keeps: $h(\omega(x)) = \omega(h(x))$.
2. Chứng minh phần 4: $p$ hút đối với $f$ khi và chỉ khi $h(p)$ hút đối với $g$, và điều tương tự cho đẩy.
3. Cho $h$ chỉ là một nửa liên hợp. Chứng minh rằng $h(\omega(x)) \subseteq \omega(h(x))$, với dấu bằng khi $X$ compact.
:::

::: exercise exr:orb-subgroup-rotation {level=3}
Bài tập này cho một chứng minh thứ hai của tính trù mật trong @thm:orb-irrational-rotation.

1. Cho $G$ là một nhóm con của $(\mathbb{R}, +)$ khác $\{ 0 \}$, và cho $a = \inf \{ g \in G : g > 0 \}$. Chứng minh rằng $G = a\mathbb{Z}$ nếu $a > 0$, và $G$ trù mật trong $\mathbb{R}$ nếu $a = 0$.
2. Cho $\alpha$ vô tỉ. Chứng minh rằng $\mathbb{Z} + \alpha \mathbb{Z}$ không có dạng $a\mathbb{Z}$, nên nó trù mật.
3. Suy ra rằng quỹ đạo thuận của $0$ dưới $R_\alpha$ trù mật, và từ đó mọi quỹ đạo thuận đều trù mật.
:::

::: exercise exr:orb-chebyshev {level=3}
Cho $C(x) = 2x^2 - 1$ trên $[-1, 1]$.

1. Chứng minh rằng $C(\cos \theta) = \cos 2\theta$, và $k(x) = \cos \pi x$ là một liên hợp từ ánh xạ lều tới $C$.
2. Tìm một ánh xạ afin $a(x) = sx + t$ liên hợp $C$ với ánh xạ logistic $L(x) = 4x(1 - x)$, và hợp thành để được một chứng minh thứ hai của @prop:orb-tent-logistic.
3. Tìm mọi điểm chu kỳ $3$ của $C$ ở dạng tường minh, và nhóm chúng thành các chu trình.
:::

::: exercise exr:orb-newton-doubling {level=4 source=devaney2003}
Phương pháp Newton cho $g(x) = x^2 + 1$ là $N(x) = \frac12 (x - 1/x)$ trên $\mathbb{R} \setminus \{ 0 \}$. Sách giáo khoa của Devaney xem nó như một hệ động lực [@devaney2003].

1. Chứng minh rằng $h(\theta) = \cot(\pi \theta)$ là một phép đồng phôi từ $(0, 1)$ lên $\mathbb{R}$ với $N(h(\theta)) = h(2\theta \bmod 1)$ mỗi khi $2\theta \not\equiv 0$.
2. Mở rộng $N$ lên $\mathbb{R} \cup \{ \infty \}$ bằng $N(0) = N(\infty) = \infty$, và chứng minh rằng nó liên hợp với ánh xạ nhân đôi của đường tròn.
3. Suy ra rằng các điểm tuần hoàn của $N$ trù mật trong $\mathbb{R}$, và $N$ có một quỹ đạo trù mật. Tìm một chu trình $2$ điểm của $N$ ở dạng tường minh.
4. Đọc cách Devaney xử lý phương pháp Newton, và so sánh lập luận của ông với lập luận của bạn.
:::

::: exercise exr:orb-poincare-torus {level=4 source=poincare1885}
Trong phần thứ ba của công trình về các đường cong xác định bởi phương trình vi phân [@poincare1885], Poincaré nghiên cứu các đường cong tích phân trên một mặt xuyến.

1. Đọc chương về mặt xuyến. Ông cắt mặt xuyến dọc theo mặt cắt nào, và ông gọi ảnh của một điểm của mặt cắt qua ánh xạ quay về là gì?
2. Ông chỉ ra rằng ánh xạ quay về giữ thứ tự vòng của các điểm trên mặt cắt. Giải thích vì sao điều này đúng, dùng sự kiện rằng hai nghiệm không thể cắt nhau.
3. Ông đưa ra một số đo độ quay trung bình của ánh xạ quay về. Tính số đó cho ánh xạ quay về $R_\alpha$ của @exr:orb-suspension, và so sánh các kết luận của ông cho các giá trị hữu tỉ và vô tỉ với @thm:orb-irrational-rotation.
:::
