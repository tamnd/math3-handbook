---
title: "Bài tập"
source: content/T4-elliptic-curves/08-complex-tori/exercises.md
source_hash: "80ffb9e4"
translator: agent
reviewed_by: ""
---

::: exercise exr:ctor-square-two-torsion {level=1}
Hãy liệt kê bốn điểm có cấp chia hết 2 trên xuyến $\mathbb{C}/(\mathbb{Z} + \mathbb{Z}i)$. Những điểm nào trong số đó được giữ cố định bởi $z \mapsto iz$?
:::

::: exercise exr:ctor-j-1728 {level=1}
Hãy tìm $j$ của $y^2 = x^3 - x$ từ $c_4$ và $c_6$. Sau đó hãy chứng minh $g_3(\mathbb{Z} + \mathbb{Z}i) = 0$ từ $i\Lambda = \Lambda$ và @eq:ell-scaling, rồi tìm $j$ của dàn vuông.
:::

::: exercise exr:ctor-order-four {level=1}
Hãy cho biết một đường cong eliptic trên $\mathbb{C}$ có bao nhiêu điểm có cấp đúng bằng 4. Với $y^2 = x^3 - x$, có bao nhiêu điểm trong số đó nằm trong $E(\mathbb{R})$?
:::

::: exercise exr:ctor-rhombic-example {level=1}
Cho $\Lambda = \mathbb{Z} + \mathbb{Z}(\tfrac12 + i)$. Hãy tìm $\Lambda \cap \mathbb{R}$ và $\Lambda \cap i\mathbb{R}$. $\Lambda$ là dàn chữ nhật hay dàn hình thoi, và dấu của $\Delta$ đối với đường cong của nó là gì?
:::

::: exercise exr:ctor-lean-1728 {level=1 lean=true}
Hãy chứng minh trong Lean rằng một dàn có $g_2 \neq 0$ và $g_3 = 0$ thì có $j = 1728g_2^3/(g_2^3 - 27g_3^2) = 1728$. Hãy phát biểu điều này cho một số phức $g_2 \neq 0$ và chứng minh nó bằng `norm_num`.
:::

::: exercise exr:ctor-square-lattice {level=2}
Hãy chứng minh rằng dàn của $Y^2 = 4X^3 - 4X$ là $\varpi(\mathbb{Z} + \mathbb{Z}i)$ với $\varpi^4 = g_2(\mathbb{Z} + \mathbb{Z}i)/4$. Hãy dùng $g_2(\mathbb{Z} + \mathbb{Z}i) \approx 189.0727$ để tìm $\varpi$ đến bốn chữ số thập phân.
:::

::: exercise exr:ctor-agm-x3-x {level=2}
Hãy tính chu kỳ thực của $y^2 = x^3 - x$ bằng @alg:ctor-periods, với ba bước AGM làm bằng tay. Sau mỗi bước có bao nhiêu chữ số đúng?
:::

::: exercise exr:ctor-three-torsion-grid {level=2}
Hãy vẽ $\tfrac13\Lambda/\Lambda$ với $\Lambda = \mathbb{Z} + \mathbb{Z}i$ dưới dạng một lưới 3 nhân 3. Hãy nhóm 8 điểm cấp 3 của nó thành các nhóm con cấp 3. Có bao nhiêu nhóm con như vậy, và với một đường cong thực có dàn chữ nhật thì bao nhiêu điểm trong số này là thực?
:::

::: exercise exr:ctor-x3-minus-2 {level=2}
Với $y^2 = x^3 - 2$, hãy tìm dấu của $\Delta$, số mảnh của $E(\mathbb{R})$ và loại dàn. Giá trị $z$ nào cho điểm thực cấp 2, và điểm đó là gì?
:::

::: exercise exr:ctor-r2 {level=2}
Hãy tìm $R_2$ trong @prop:ctor-multiplication-n cho $y^2 = x^3 - x$, và kiểm tra rằng nó có bậc 4. Những điểm $P$ nào có $2P = (0, 0)$?
:::

::: exercise exr:ctor-37a-compute {level=2 compute=true}
Hãy dùng gói `examples/T4/torus` để tính $\omega_1$, $\omega_2$ và $\Omega_E$ của $y^2 + y = x^3 - x$ đến 20 chữ số. Hãy kiểm tra rằng $e_1 = \wp(\omega_1/2)$ là một nghiệm của $4x^3 - 4x + 1$, và giải thích vì sao đa thức bậc ba đó xuất hiện.
:::

::: exercise exr:ctor-torsion-galois {level=3}
Hãy viết chi tiết cấu trúc nhóm trong @thm:ctor-torsion. Hãy chứng minh rằng ánh xạ $(a, b) \mapsto aP_1 + bP_2$ là một đẳng cấu, và một điểm $\psi(z)$ có cấp đúng bằng $n$ khi và chỉ khi $z = (a\omega_1 + b\omega_2)/n$ với $\gcd(a, b, n) = 1$. Hãy đếm các điểm này khi $n = p$ nguyên tố và khi $n = p^2$.
:::

::: exercise exr:ctor-automorphisms {level=3}
Hãy dùng @thm:ctor-maps để chứng minh rằng các song ánh chỉnh hình của $\mathbb{C}/\Lambda$ giữ cố định 0 là các ánh xạ $z \mapsto \alpha z$ với $|\alpha| = 1$ và $\alpha\Lambda = \Lambda$. Hãy chứng minh rằng chúng lập thành một nhóm cyclic cấp 2, 4 hoặc 6, và cho biết những dàn nào cho cấp 4 và cấp 6.
:::

::: exercise exr:ctor-j-short-form {level=3}
Hãy đưa ra một chứng minh thứ hai cho $j(\Lambda) = j(E)$ trong @thm:ctor-j-agree. Hãy đưa $E$ về một phương trình Weierstrass rút gọn bằng một phép đổi biến chấp nhận được, dùng việc $j$ không thay đổi, và so sánh $y^2 = x^3 + ax + b$ với dạng dàn của nó.
:::

::: exercise exr:ctor-real-count {level=3}
Hãy đưa ra một chứng minh thứ hai cho khẳng định trong @thm:ctor-real-components rằng một dàn thực là dàn chữ nhật đúng khi $\Delta > 0$. Hãy đếm các điểm thực cấp 2 trên xuyến cho mỗi loại dàn, và so sánh với các nghiệm thực của đa thức bậc ba.
:::

::: exercise exr:ctor-halving {level=3}
Cho $E$ là một đường cong trên $\mathbb{R}$. Hãy chứng minh rằng một điểm của $E(\mathbb{R})$ bằng hai lần một điểm của $E(\mathbb{R})$ khi và chỉ khi nó nằm trên $E^0(\mathbb{R})$. Từ đó hãy suy ra $(0, 0)$ không bằng hai lần một điểm hữu tỉ của $y^2 + y = x^3 - x$.
:::

::: exercise exr:ctor-abel1827b {level=4 source=abel1827b}
Abel đã lấy nghịch đảo tích phân eliptic và tìm ra các hàm tuần hoàn kép [@abel1827b]. Đặt $u(s) = \int_0^s dt/\sqrt{1 - t^4}$ với $0 \leq s \leq 1$, và gọi $s(u)$ là hàm ngược trên $[0, u(1)]$. (a) Hãy chứng minh $s'^2 = 1 - s^4$. (b) Với $X = 1/t^2$, hãy chứng minh rằng $u(s) = \int_{1/s^2}^\infty dX/\sqrt{4X^3 - 4X}$. (c) Hãy suy ra $\wp(u) = 1/s(u)^2$ đối với dàn của $Y^2 = 4X^3 - 4X$, và $u(1) = \varpi/2$. (d) Hãy kết luận rằng $s^2$ mở rộng thành một hàm eliptic đối với $\varpi(\mathbb{Z} + \mathbb{Z}i)$.
:::

::: exercise exr:ctor-eisenstein1847 {level=4 source=eisenstein1847}
Eisenstein đã xây dựng các hàm eliptic từ các tổng $E_k(z) = \sum_{\omega \in \Lambda}(z - \omega)^{-k}$ [@eisenstein1847]. (a) Hãy chứng minh rằng $E_k$ hội tụ khi $k \geq 3$ và là hàm eliptic, và $\wp' = -2E_3$. (b) Hãy chứng minh rằng $G_k(\Lambda) = 0$ khi $k$ lẻ. (c) Hãy lấy công thức Lipschitz $\sum_{n \in \mathbb{Z}}(\tau + n)^{-4} = \tfrac{(2\pi i)^4}{6}\sum_{r \geq 1} r^3q^r$ với $\operatorname{Im}\tau > 0$. Hãy suy ra $G_4(\Lambda_\tau) = \tfrac{\pi^4}{45}\big(1 + 240\sum\sigma_3(n)q^n\big)$ và công thức cho $g_2$ trong @eq:ctor-q-series.
:::

## Cùng trao đổi

1. Xuyến làm cho luật nhóm trở nên hiển nhiên, vậy mà sách lại chứng minh nó bằng dây cung. Mỗi cách chứng minh cho ta điều gì mà cách kia không cho?
2. Trên $\mathbb{R}$, nhóm $E(\mathbb{R})[n]$ có nhiều nhất $2n$ điểm. Điều này nói gì về $E(\mathbb{Q})$, và nó còn để ngỏ điều gì?
3. Hãy dạy lại: hãy giải thích cho một bạn cùng lớp, với @fig:ctor-real, vì sao một đường cong bậc ba có $\Delta < 0$ chỉ có một mảnh thực. Đừng dùng công thức nào ngoài dàn.
4. Dự án: hãy dùng `Log` để tính $z(P)$ với $P = (3, 5)$ trên $y^2 = x^3 - 2$, và vẽ $nz(P)$ modulo $\omega_1$ trên một đường tròn với $n \leq 50$. Hãy mô tả cách các điểm lấp đầy đường tròn.
