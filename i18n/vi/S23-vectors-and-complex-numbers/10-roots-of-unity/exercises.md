---
title: Bài tập
source: content/S23-vectors-and-complex-numbers/10-roots-of-unity/exercises.md
source_hash: "f0fa0b9e"
translator: agent
reviewed_by: ""
---

::: exercise exr:uni-list {level=1}
Viết các căn của đơn vị sau dưới dạng $a + bi$, và biểu diễn mỗi tập trên mặt phẳng.

(a) Các căn bậc sáu của đơn vị. (b) Các căn bậc tám của đơn vị. (c) Các căn bậc mười hai của đơn vị có $a \ge 0$ và $b \ge 0$.
:::

::: exercise exr:uni-powers {level=1}
Cho $n = 7$ và $\omega = \cos\frac{2\pi}{7} + i\sin\frac{2\pi}{7}$. Viết mỗi số sau dưới dạng $\omega^k$ với $0 \le k \le 6$.

(a) $\omega^{15}$ (b) $\omega^{-3}$ (c) $\omega^{50}$ (d) $\overline{\omega^5}$ (e) $\omega^4\,\omega^6$
:::

::: exercise exr:uni-cube-roots {level=1}
Tìm mọi căn bậc ba của mỗi số sau. Viết các căn của (a) và (b) dưới dạng $a + bi$, và các căn của (c) ở dạng lượng giác.

(a) $27$ (b) $-i$ (c) $1 + i$
:::

::: exercise exr:uni-square-roots {level=1}
Tìm các căn bậc hai dưới dạng $a + bi$ bằng cách làm của @ex:uni-square-root.

(a) $-3 - 4i$ (b) $8 - 6i$ (c) $2i$
:::

::: exercise exr:uni-is-root {level=1}
Những số nào sau đây là căn của đơn vị? Với mỗi số như vậy, hãy cho số $n \ge 1$ nhỏ nhất thỏa mãn $z^n = 1$.

(a) $-1$ (b) $i$ (c) $\frac{1 + i}{\sqrt{2}}$ (d) $1 + i$ (e) $\frac{-1 + \sqrt{3}\,i}{2}$ (f) $\frac{1 + i}{2}$
:::

::: exercise exr:uni-quadratic {level=2}
Giải các phương trình sau, và thử lại một nghiệm của mỗi phương trình bằng cách thay vào.

(a) $z^2 - (3 + i)\,z + (2 + 2i) = 0$ (b) $z^2 + iz + 2 = 0$
:::

::: exercise exr:uni-z6 {level=2}
Giải phương trình $z^6 + 7z^3 - 8 = 0$. Viết cả sáu nghiệm dưới dạng $a + bi$. (Trước hết đặt $u = z^3$.)
:::

::: exercise exr:uni-sum-cos7 {level=2}
Chứng minh rằng $\cos\frac{2\pi}{7} + \cos\frac{4\pi}{7} + \cos\frac{6\pi}{7} = -\frac{1}{2}$.
:::

::: exercise exr:uni-power-sums {level=2}
Cho $\omega = \cos 60^\circ + i\sin 60^\circ$. Tính và giải thích:

(a) $1 + \omega^2 + \omega^4$ (b) $\omega + \omega^3 + \omega^5$ (c) $\sum_{k = 0}^{5} \omega^{3k}$ (d) $(1 + \omega)(1 + \omega^5)$
:::

::: exercise exr:uni-primitive-list {level=2}
Với $n = 6$, $n = 8$ và $n = 10$, liệt kê các số $k$ với $0 \le k \le n - 1$ sao cho $\omega^k$ là một căn nguyên thủy bậc $n$ của đơn vị. Trong mỗi trường hợp có bao nhiêu căn nguyên thủy? Viết các căn nguyên thủy bậc sáu của đơn vị dưới dạng $a + bi$.
:::

::: exercise exr:uni-hexagon {level=2}
Một lục giác đều có tâm $2 + i$ và một đỉnh $4 + i$. Tìm năm đỉnh còn lại của nó dưới dạng $a + bi$, với giá trị chính xác.
:::

::: exercise exr:uni-third-vertex {level=2}
Cho $a = 1 + i$ và $b = 4 + 2i$. Tìm hai điểm $c$ sao cho $a$, $b$, $c$ là các đỉnh của một tam giác đều.
:::

::: exercise exr:uni-z4-real {level=2}
(a) Giải phương trình $z^4 = -4$.

(b) Nhân ra $(z - (1 + i))(z - (1 - i))$ và $(z + 1 - i)(z + 1 + i)$. Chứng minh rằng tích của hai kết quả là $z^4 + 4$. Như vậy $z^4 + 4$ là tích của hai nhân tử bậc hai có hệ số thực.
:::

::: exercise exr:uni-cos-sum-alpha {level=3}
Cho $n \ge 2$ và $\alpha$ là một số thực. Chứng minh rằng
$$ \sum_{k = 0}^{n - 1} \cos\left(\alpha + \frac{2\pi k}{n}\right) = 0 \quad\text{và}\quad \sum_{k = 0}^{n - 1} \sin\left(\alpha + \frac{2\pi k}{n}\right) = 0. $$
:::

::: exercise exr:uni-golden {level=3}
(a) Trong ngũ giác đều tạo bởi các căn bậc năm của đơn vị, đường chéo từ $1$ đến $\omega^2$ có độ dài $|1 - \omega^2|$. Chứng minh rằng tỉ số giữa đường chéo và cạnh là $\frac{1 + \sqrt{5}}{2}$.

(b) Suy ra $\cos 36^\circ = \frac{1 + \sqrt{5}}{4}$.
:::

::: exercise exr:uni-order-divides {level=3}
Cho $\zeta$ là một căn bậc $n$ của đơn vị, và gọi $d$ là số tự nhiên nhỏ nhất $d \ge 1$ thỏa mãn $\zeta^d = 1$. Chứng minh rằng $d$ chia hết $n$, và $\zeta$ là một căn nguyên thủy bậc $d$ của đơn vị. Kiểm tra cách đếm $12 = 1 + 1 + 2 + 2 + 2 + 4$ cho các căn bậc mười hai của đơn vị trong @fig:unity-primitive.
:::

::: exercise exr:uni-circle-triangle {level=3}
Cho $a$, $b$, $c$ nằm trên đường tròn đơn vị và $a + b + c = 0$. Chứng minh rằng tam giác $abc$ là tam giác đều.
:::

::: exercise exr:uni-sum-squares {level=3}
Cho $n \ge 2$, và $z$ là một điểm trên đường tròn đơn vị. Chứng minh rằng tổng bình phương các khoảng cách từ $z$ đến $n$ đỉnh $1, \omega, \dots, \omega^{n - 1}$ bằng $2n$. Kết quả không phụ thuộc vào $z$.
:::

::: exercise exr:uni-binomial {level=4 source=andreescu2005}
Cho $n \ge 1$. Chứng minh rằng
$$ \binom{n}{0} + \binom{n}{3} + \binom{n}{6} + \dots = \frac{1}{3}\left(2^n + 2\cos\frac{n\pi}{3}\right), $$
trong đó tổng ở vế trái lấy theo các hệ số nhị thức $\binom{n}{k}$ với $k$ là bội của 3.
:::

::: exercise exr:uni-napoleon {level=4 source=coxeter1967}
Trên mỗi cạnh của một tam giác, dựng một tam giác đều ra phía ngoài. Chứng minh rằng tâm của ba tam giác đều này là các đỉnh của một tam giác đều.
:::

## Cùng thảo luận

1. Một người bạn viết $i = \sqrt{-1}$ rồi viết $\sqrt{-1}\,\sqrt{-1} = \sqrt{1} = 1$. Hãy tìm chỗ sai nhờ @pit:uni-root-sign, và cùng thống nhất một cách viết căn bậc hai của số âm.
2. Giải thích cho một người bạn vì sao các căn bậc $n$ của đơn vị là các đỉnh của một đa giác đều. Hãy dùng phép quay ứng với $\omega$, và không dùng công thức nào của sin và côsin.
3. Phương trình thực $x^n = 1$ có một hoặc hai nghiệm, còn phương trình phức $z^n = 1$ có $n$ nghiệm. Vì sao đồ thị của $y = x^n - 1$ không cho thấy các nghiệm còn lại, và hình vẽ nào cho thấy chúng?
4. Dự án: đánh dấu các căn bậc mười hai của đơn vị trên một đường tròn. Với mỗi $m$ từ 1 đến 6, bắt đầu từ $1$ và nối mỗi điểm với điểm cách nó $m$ bước về phía trước. Với những $m$ nào thì một đường khép kín đi qua cả mười hai điểm? So sánh với @prop:uni-primitive.
