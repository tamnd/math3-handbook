---
title: Nguyên lý môđun cực đại
source: content/N5-complex-analysis/04-integral-formula/06-cif-maximum.md
source_hash: "491a714f"
translator: agent
reviewed_by: ""
---

Tính chất giá trị trung bình @eq:cif-mean-value nói rằng $f(a)$ là trung bình của $f$ trên mỗi đường tròn nhỏ tâm $a$. Trung bình của các số phức có môđun không lớn hơn môđun lớn nhất trong chúng, và nó bằng giá trị lớn nhất đó chỉ khi tất cả bằng nhau. Điều này cho bất đẳng thức được dùng nhiều nhất của giải tích phức.

## Nguyên lý

::: theorem thm:cif-maximum-modulus (Nguyên lý môđun cực đại)
Cho $U$ là một miền và $f$ chỉnh hình trên $U$. Nếu $|f|$ có một cực đại địa phương tại một điểm $a \in U$, thì $f$ là hằng trên $U$.
:::

::: proof
Cho $|f(z)| \le |f(a)|$ với $z \in D(a, R) \subseteq U$. Với $0 < r < R$, @eq:cif-mean-value cho
$$ |f(a)| \le \frac{1}{2\pi} \int_0^{2\pi} |f(a + re^{it})| \, dt \le |f(a)| . $$
Vậy tích phân ở giữa bằng $|f(a)|$, và hàm liên tục $|f(a)| - |f(a + re^{it})| \ge 0$ có tích phân bằng $0$. Vậy nó triệt tiêu với mọi $t$, và $|f| = |f(a)|$ trên mỗi đường tròn $C(a, r)$. Do đó $|f|$ là hằng trên đĩa $D(a, R)$, và $f$ là hằng trên đĩa đó theo @prop:hol-modulus-constant. Theo @thm:cif-identity, $f$ là hằng trên $U$.
:::

::: lean thm:cif-maximum-modulus
:::

Đây là **nguyên lý môđun cực đại**. Một hàm chỉnh hình khác hằng không có môđun lớn nhất bên trong miền của nó. Với một miền bị chặn, nguyên lý cho biết nơi đạt giá trị lớn nhất: trên biên.

::: corollary cor:cif-maximum-boundary (Cực đại nằm trên biên)
Cho $U$ là một miền bị chặn, và cho $f$ liên tục trên bao đóng $\bar U$ và chỉnh hình trên $U$. Khi đó $|f|$ đạt giá trị lớn nhất của nó trên $\bar U$ tại một điểm của biên $\partial U$. Nếu nó cũng đạt giá trị đó tại một điểm của $U$, thì $f$ là hằng.
:::

::: proof
Bao đóng $\bar U$ đóng và bị chặn, nên compact (@thm:cpt-heine-borel), và $|f|$ đạt giá trị lớn nhất tại một điểm $b$ nào đó của $\bar U$ (@thm:mcont-extreme-value). Nếu $b \in U$, thì $|f|$ có một cực đại địa phương tại $b$, và $f$ là hằng trên $U$ theo @thm:cif-maximum-modulus. Theo tính liên tục, nó là hằng trên $\bar U$, và giá trị lớn nhất cũng đạt được trên $\partial U$, tập này khác rỗng vì $U$ bị chặn và $\mathbb{C}$ liên thông.
:::

::: lean cor:cif-maximum-boundary
:::

Vậy một cận trên biên là một cận bên trong: nếu $|f| \le M$ trên $\partial U$, thì $|f| \le M$ trên $U$. Đây là cách chứng minh phần lớn các bất đẳng thức cho hàm chỉnh hình, từ bổ đề Schwarz ở Chương 9 tới các định lý tăng trưởng của Chương 11.

::: example ex:cif-maximum-square (Cực đại trên một hình vuông)
Cho $f(z) = z^2 - 1$ trên hình vuông đóng $Q = [-1.5, 1.5]^2$. @fig:cif-maximum vẽ các đường mức của $|f|$, đó là các ô van Cassini $|z - 1||z + 1| = c$. Trên cạnh $x = 1.5$, $|f|^2 = |2.25 - y^2 - 1 + 3yi|^2 = (1.25 - y^2)^2 + 9y^2$, tăng theo $|y|$. Trên cạnh $y = 1.5$, $|f|^2 = (x^2 - 3.25)^2 + 9x^2$ tăng theo $|x|$, và hai cạnh còn lại giống vậy theo tính đối xứng. Vậy giá trị lớn nhất của $|f|$ trên $Q$ đạt tại bốn đỉnh, $|(1.5 + 1.5i)^2 - 1| = |{-1} + 4.5i| = \sqrt{21.25} \approx 4.61$.
:::

::: figure fig:cif-maximum {fig=n5-cif-maximum width=0.45}
Các đường mức $|z^2 - 1| = c$ trên hình vuông $[-1.5, 1.5]^2$ với $c = 0.5$ (hai ô van nhỏ quanh $\pm 1$), $c = 1$ (đường lemniscate qua $0$), và $c = 1.5$, $2$, $3$. Giá trị lớn nhất $4.61$ của $|z^2 - 1|$ trên hình vuông đạt tại bốn đỉnh, được đánh dấu bằng chấm. Giá trị nhỏ nhất $0$ đạt tại các không điểm $\pm 1$, ở bên trong.
:::

## Nguyên lý môđun cực tiểu

Giá trị nhỏ nhất của $|f|$ có thể nằm bên trong miền, như các không điểm $\pm 1$ trong @fig:cif-maximum cho thấy. Nếu $f$ không có không điểm, nguyên lý áp dụng cho $1/f$ loại trừ điều này.

::: corollary cor:cif-minimum-modulus (Nguyên lý môđun cực tiểu)
Cho $U$ là một miền và $f$ chỉnh hình trên $U$ không có không điểm trong $U$. Nếu $|f|$ có một cực tiểu địa phương tại một điểm của $U$, thì $f$ là hằng.
:::

::: proof
Hàm $1/f$ chỉnh hình trên $U$, và $|1/f|$ có một cực đại địa phương tại nơi $|f|$ có một cực tiểu địa phương. Áp dụng @thm:cif-maximum-modulus.
:::

::: lean cor:cif-minimum-modulus
:::

Nguyên lý cực tiểu cho một chứng minh thứ hai của @thm:cif-fta. Cho $p$ là một đa thức khác hằng. Vì $|p(z)| \to \infty$ khi $|z| \to \infty$, giá trị nhỏ nhất của $|p|$ trên một đĩa đóng lớn đạt được bên trong đĩa. Theo @cor:cif-minimum-modulus, $p$ phải có một không điểm ở đó.

Phần thực của $f$ tuân theo cùng nguyên lý. Nếu $u = \operatorname{Re} f$ có một cực đại địa phương tại $a$, thì $|e^f| = e^u$ cũng vậy, và $e^f$ sẽ là hằng, nên $f$ sẽ là hằng trên miền. Chương 8 chứng minh nguyên lý cực đại cho mọi hàm điều hòa.

::: check chk:cif-maximum
1. Tìm giá trị lớn nhất của $|e^z|$ trên hình vuông đóng $[0, 1] \times [0, 1]$, và nơi nó đạt được.
2. Cho $f$ chỉnh hình trên một lân cận của $\bar{\mathbb{D}}$, với $|f| \le 1$ trên đường tròn và $f(0) = 1$. Chứng tỏ rằng $f = 1$.
3. Cho một hàm chỉnh hình trên $\mathbb{D}$ và liên tục trên $\bar{\mathbb{D}}$ mà môđun của nó có một cực tiểu địa phương tại $0$, và giải thích vì sao điều đó không mâu thuẫn với @cor:cif-minimum-modulus.
:::
