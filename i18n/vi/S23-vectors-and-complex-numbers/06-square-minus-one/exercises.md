---
title: Bài tập
source: content/S23-vectors-and-complex-numbers/06-square-minus-one/exercises.md
source_hash: "82a44d9a"
translator: agent
reviewed_by: ""
---

::: exercise exr:cx-parts {level=1}
Cho biết phần thực và phần ảo của mỗi số sau. Số đó là số thực, số thuần ảo, hay không thuộc loại nào?

(a) $6 - i$ (b) $-4$ (c) $7i$ (d) $\frac{2 + i}{3}$ (e) $i^2$ (f) $0$
:::

::: exercise exr:cx-compute {level=1}
Tính.

(a) $(4 + i) + (2 - 3i)$ (b) $(4 + i) - (2 - 3i)$ (c) $(4 + i)(2 - 3i)$ (d) $(1 + 2i)^2$ (e) $(2 - i)(2 + i)$ (f) $i(1 - i)$ (g) $(1 + i)^3$
:::

::: exercise exr:cx-powers {level=1}
Tính.

(a) $i^9$ (b) $i^{15}$ (c) $i^{42}$ (d) $(-i)^5$ (e) $i + i^2 + i^3 + \dots + i^8$ (f) $\frac{1}{i^3}$
:::

::: exercise exr:cx-conjugates {level=1}
Cho $z = 2 - 5i$ và $w = -1 + 3i$. Tính $\overline{z}$, $\overline{w}$, $z\overline{z}$, $z + \overline{z}$ và $z - \overline{z}$. Sau đó tính $\overline{zw}$ và $\overline{z}\,\overline{w}$, rồi so sánh.
:::

::: exercise exr:cx-solve-simple {level=1}
Giải các phương trình sau trong $\mathbb{C}$.

(a) $z^2 = -16$ (b) $z^2 = -7$ (c) $z^2 + 9 = 0$ (d) $z^2 + 2z + 2 = 0$
:::

::: exercise exr:cx-root-pitfall {level=1}
(a) Tính $\sqrt{-3} \cdot \sqrt{-12}$ và $\sqrt{(-3)(-12)}$.

(b) Tính $\sqrt{-3} \cdot \sqrt{12}$ và $\sqrt{(-3) \cdot 12}$.

(c) Ở câu nào thì quy tắc $\sqrt{a}\sqrt{b} = \sqrt{ab}$ sai? Giải thích vì sao trong một câu.
:::

::: exercise exr:cx-divide {level=2}
Tính, và kiểm tra câu (a) bằng phép nhân.

(a) $\frac{1 + 3i}{1 - i}$ (b) $\frac{4 - 2i}{i}$ (c) $\frac{5}{2 - i}$ (d) $\frac{2 + i}{3 + 4i}$
:::

::: exercise exr:cx-equal-solve {level=2}
Tìm các số thực $x$ và $y$.

(a) $(2x - y) + (x + y)i = 1 + 5i$ (b) $(x + yi)(1 + 2i) = 7 + 4i$
:::

::: exercise exr:cx-real-condition {level=2}
Với những số thực $t$ nào thì $(1 + ti)(2 + i)$ là số thực? Với những số nào thì nó là số thuần ảo?
:::

::: exercise exr:cx-quadratics {level=2}
Giải các phương trình sau, và kiểm tra câu (c) bằng hệ thức Vieta.

(a) $z^2 - 6z + 13 = 0$ (b) $3z^2 - 2z + 1 = 0$ (c) $z^2 + z + 1 = 0$
:::

::: exercise exr:cx-from-roots {level=2}
(a) Tìm một phương trình bậc hai với hệ số thực có nghiệm $-1 + 4i$.

(b) Tìm một phương trình bậc hai có các nghiệm $2i$ và $-2i$.

(c) Có phương trình bậc hai nào với hệ số thực có hai nghiệm $i$ và $1 + i$ không? Giải thích.
:::

::: exercise exr:cx-sqrt {level=2}
Tìm các căn bậc hai của $-5 + 12i$ và của $2i$, như trong @ex:cx-sqrt-3-4i. Với mỗi số, kiểm tra một căn bằng cách bình phương.
:::

::: exercise exr:cx-false-proof {level=2}
Một người bạn viết
$$ -1 = i \cdot i = \sqrt{-1} \cdot \sqrt{-1} = \sqrt{(-1)(-1)} = \sqrt{1} = 1. $$
Hãy tìm bước sai, và giải thích lỗi đó cho bạn của bạn.
:::

::: exercise exr:cx-cardano-use {level=2}
Dùng @eq:cx-cardano để tìm một nghiệm thực của $x^3 = 6x + 6$. Kiểm tra nghiệm đó mà không dùng máy tính: đặt $u = \sqrt[3]{4}$ và $v = \sqrt[3]{2}$, rồi tính $uv$ và $u^3 + v^3$.
:::

::: exercise exr:cx-bombelli-other {level=2}
Chia $x^3 - 15x - 4$ cho $x - 4$, và tìm hai nghiệm còn lại của $x^3 = 15x + 4$. So sánh với @fig:cx-opening.
:::

::: exercise exr:cx-associative {level=3}
Cho $z = a + bi$, $w = c + di$ và $u = e + fi$. Dùng @eq:cx-product để chứng minh $(zw)u = z(wu)$. Bài này hoàn tất chứng minh của @prop:cx-rules (b).
:::

::: exercise exr:cx-sqrt-general {level=3}
Cho $a$ và $b$ là các số thực với $b \ne 0$, và giả sử $(x + yi)^2 = a + bi$ với $x$ và $y$ là số thực.

(a) Chứng minh rằng $x^2 + y^2 = \sqrt{a^2 + b^2}$.

(b) Tìm $x^2$ và $y^2$. Chứng minh rằng $a + bi$ có đúng hai căn bậc hai, và chúng là hai số đối nhau.

(c) Áp dụng các công thức của bạn cho $3 + 4i$, và so sánh với @ex:cx-sqrt-3-4i.
:::

::: exercise exr:cx-complex-coefficients {level=3}
Giải phương trình $z^2 - 3z + (3 - i) = 0$. Hai nghiệm có phải là hai số liên hợp không? Vì sao không áp dụng được @thm:cx-quadratic?
:::

::: exercise exr:cx-depress {level=3}
(a) Chứng minh rằng phép đặt $x = y + 2$ biến $x^3 - 6x^2 + 9x - 4 = 0$ thành $y^3 = 3y + 2$.

(b) Giải $y^3 = 3y + 2$ bằng @eq:cx-cardano, và tìm một nghiệm $x$ của phương trình ban đầu.

(c) Giải thích vì sao phép đặt $x = y - \frac{b}{3}$ biến mọi phương trình bậc ba $x^3 + bx^2 + cx + d = 0$ thành một phương trình bậc ba không có số hạng chứa $y^2$.
:::

::: exercise exr:cx-conj-poly {level=3}
Cho $p(z) = z^3 + bz^2 + cz + d$ với $b$, $c$ và $d$ là các số thực.

(a) Chứng minh rằng $p(\overline{z}) = \overline{p(z)}$ với mọi số phức $z$.

(b) Suy ra rằng nếu $z$ là một nghiệm của $p(z) = 0$ thì $\overline{z}$ cũng là một nghiệm.

(c) Kiểm tra rằng $1 + i$ là một nghiệm của $z^3 - 4z^2 + 6z - 4 = 0$, và tìm cả ba nghiệm.
:::

::: exercise exr:cx-z-squared-conj {level=4 source=andreescu2005}
Tìm tất cả các số phức $z$ thỏa mãn $z^2 = \overline{z}$.
:::

## Cùng thảo luận

1. Một bạn nói: “Phương trình $x^2 + 1 = 0$ vô nghiệm.” Một bạn khác nói: “Nó có hai nghiệm.” Ai đúng? Hãy cùng thống nhất một câu phát biểu đúng trong mọi trường hợp.
2. Trong một thời gian dài, nhiều nhà toán học cũng không chấp nhận số âm. Hãy thảo luận xem điều gì làm cho một loại số mới được chấp nhận: các quy tắc dùng được, một hình ảnh, hay các ứng dụng trong việc giải toán.
3. Vì sao ta được cộng các số phức theo từng phần, nhưng không được chia chúng theo từng phần? Hãy dùng @fig:cx-product-grid trong câu trả lời.
4. Dự án: tìm hiểu thêm về cuộc thi năm 1535 và về cuộc tranh chấp giữa Tartaglia và Cardano, rồi kể lại câu chuyện cho cả lớp. Cho biết phần nào là chắc chắn và phần nào chỉ đến từ lời kể của một phía.
