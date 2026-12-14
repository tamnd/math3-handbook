---
title: Bài tập
source: content/S23-vectors-and-complex-numbers/11-every-polynomial/exercises.md
source_hash: "d9be992d"
translator: agent
reviewed_by: ""
---

::: exercise exr:fta-degree {level=1}
Cho biết bậc, hệ số cao nhất và hệ số tự do của mỗi đa thức.

(a) $3z^4 - iz + 2$ (b) $(z - i)^3$ (c) $(1 + i)z^2 - (1 + i)z^2 + 5z - 1$ (d) $(2z + i)(iz - 1)$
:::

::: exercise exr:fta-is-root {level=1}
Xét xem số đã cho có phải là nghiệm của đa thức hay không.

(a) $i$ và $z^3 - z^2 + z - 1$ (b) $1 + i$ và $z^2 - 2z + 2$ (c) $-1 + i$ và $z^2 + 2z - 2$ (d) $2i$ và $z^4 - 16$
:::

::: exercise exr:fta-factor {level=1}
Viết mỗi đa thức thành tích của các nhân tử bậc $1$.

(a) $z^2 + 9$ (b) $z^2 - 4z + 5$ (c) $z^4 - 16$ (d) $z^3 + z^2 + z + 1$
:::

::: exercise exr:fta-conjugate-given {level=1}
Số $1 + 2i$ là một nghiệm của $z^3 - 3z^2 + 7z - 5$. Không cần tính toán, hãy chỉ ra một nghiệm thứ hai. Sau đó tìm nghiệm thứ ba nhờ tổng các nghiệm.
:::

::: exercise exr:fta-sum-product {level=1}
Cho biết tổng và tích các nghiệm của mỗi đa thức.

(a) $z^2 - (3 + i)z + 4$ (b) $2z^3 - 4z^2 + iz + 6$ (c) $z^5 - 1$
:::

::: exercise exr:fta-build-roots {level=2}
Tìm một đa thức có hệ số cao nhất bằng $1$ và có các nghiệm đã cho, rồi khai triển nó.

(a) $2$, $i$ và $-i$ (b) $i$ và $2 + i$ (c) bậc nhỏ nhất, hệ số thực, và các nghiệm $3i$ và $1$
:::

::: exercise exr:fta-multiplicity {level=2}
Chứng tỏ rằng $1$ là một nghiệm của $z^3 - 3z + 2$, và viết đa thức thành tích của các nhân tử bậc $1$. Cho biết bội của mỗi nghiệm, và kiểm tra rằng tổng các nghiệm, đếm theo bội, bằng $0$.
:::

::: exercise exr:fta-real-sixth {level=2}
Viết $x^6 - 1$ thành tích của các nhân tử thực bậc $1$ và bậc $2$, như trong @cor:fta-real-factors. Hãy dùng các căn bậc sáu của đơn vị.
:::

::: exercise exr:fta-odd {level=2}
(a) Cho một ví dụ về đa thức bậc $4$ với hệ số thực và không có nghiệm thực.

(b) Giải thích vì sao một đa thức bậc $5$ với hệ số thực có $1$, $3$ hoặc $5$ nghiệm thực, đếm theo bội.
:::

::: exercise exr:fta-symmetric {level=2}
Gọi $z_1, z_2, z_3$ là các nghiệm của $z^3 - 2z^2 + 3z - 4$. Tính $z_1 + z_2 + z_3$, $z_1 z_2 + z_1 z_3 + z_2 z_3$, $z_1 z_2 z_3$ và $z_1^2 + z_2^2 + z_3^2$. Vì sao kết quả cuối cùng cho thấy không phải mọi nghiệm đều là số thực?
:::

::: exercise exr:fta-two-circles {level=2}
Cho $p(z) = z^2 + 2$. Dùng @lem:fta-small và @lem:fta-large để tìm số vòng quấn của ảnh của $|z| = 1$ và của $|z| = 3$. So sánh với các nghiệm của $p$.
:::

::: exercise exr:fta-unity-vieta {level=2}
Cho $\omega = \cos\frac{2\pi}{5} + i\sin\frac{2\pi}{5}$. Dùng @thm:fta-vieta cho $z^5 - 1$ để tính $\sum_{0 \le j < k \le 4} \omega^j \omega^k$, tức là tổng các tích của hai căn bậc năm khác nhau của đơn vị.
:::

::: exercise exr:fta-diagonals {level=3}
Cho $n \ge 2$, và gọi $1, \omega, \dots, \omega^{n - 1}$ là các căn bậc $n$ của đơn vị, tức là các đỉnh của một đa giác đều nội tiếp đường tròn đơn vị. Chứng minh rằng tích các khoảng cách từ đỉnh $1$ đến $n - 1$ đỉnh còn lại bằng $n$:
$$ |1 - \omega|\,|1 - \omega^2| \cdots |1 - \omega^{n - 1}| = n. $$
:::

::: exercise exr:fta-equal {level=3}
Cho $p$ và $q$ là hai đa thức có bậc không quá $n$, và giả sử $p(c) = q(c)$ với $n + 1$ số phức $c$ phân biệt. Chứng minh rằng $p$ và $q$ có các hệ số như nhau.
:::

::: exercise exr:fta-root-bound {level=3}
Cho $p$ có bậc $n \ge 1$, và đặt $M = |a_0| + \dots + |a_{n - 1}|$. Chứng minh rằng mọi nghiệm $c$ của $p$ đều thỏa mãn $|c| \le \max\left(1, \frac{M}{|a_n|}\right)$. Áp dụng cho $z^3 - z + 1$, và so sánh với các nghiệm.
:::

::: exercise exr:fta-cubes {level=3}
Gọi $z_1, z_2, z_3$ là các nghiệm của $z^3 - z + 1$. Tính $z_1^3 + z_2^3 + z_3^3$ và $\frac{1}{z_1} + \frac{1}{z_2} + \frac{1}{z_3}$ mà không cần tìm các nghiệm.
:::

::: exercise exr:fta-real-roots-pair {level=3}
Một đa thức $p$ có hệ số thực, và $c$ là một nghiệm bội $2$ không thực của $p$. Chứng minh rằng $p$ có bậc ít nhất là $4$, và $(z^2 - 2\operatorname{Re} c\; z + |c|^2)^2$ là một nhân tử của $p$.
:::

::: exercise exr:fta-min-modulus {level=4 source=fefferman1967}
Bài tập này trình bày ý tưởng của một chứng minh khác cho @thm:fta-fundamental, có từ thời d'Alembert và Argand. Cho $p$ có bậc $n \ge 1$, và $p(c) \ne 0$. Chứng minh rằng có một số $z$ với $|p(z)| < |p(c)|$. Vậy $|p|$ chỉ có thể đạt giá trị nhỏ nhất tại một nghiệm.
:::

::: exercise exr:fta-real-enough {level=4 source=fine1997}
Với một đa thức $p$ có hệ số phức, gọi $\overline{p}$ là đa thức có các hệ số là liên hợp của các hệ số của $p$. Chứng minh rằng $p\,\overline{p}$ có hệ số thực. Suy ra: nếu mọi đa thức bậc ít nhất $1$ với hệ số thực đều có một nghiệm phức, thì mọi đa thức bậc ít nhất $1$ với hệ số phức đều có một nghiệm phức.
:::

## Cùng thảo luận

1. Một người bạn nói: “Phương trình $z^2 = i$ cần một số mới, cũng như $x^2 = -1$ đã cần đến $i$.” Định lý cơ bản của đại số trả lời thế nào?
2. Định lý nói rằng nghiệm tồn tại, nhưng không cho công thức tính nghiệm. Một khẳng định kiểu này có ích không? Bạn sẽ tìm các nghiệm của $z^5 + z + 1$ với bốn chữ số như thế nào?
3. Hãy giải thích cho một người bạn về con chó được dắt bằng dây ở @fig:fta-leash. Vì sao con chó không thể đi qua cái cây?
4. Dự án: dùng máy tính vẽ ảnh của $|z| = r$ qua $z^4 - 2z + 2$ với nhiều giá trị của $r$. Với những giá trị $r$ nào thì số vòng quấn thay đổi, và môđun của các nghiệm bằng bao nhiêu?
