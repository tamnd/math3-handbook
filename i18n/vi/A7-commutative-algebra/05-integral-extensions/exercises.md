---
title: "Bài tập"
source: content/A7-commutative-algebra/05-integral-extensions/exercises.md
source_hash: "ca656c8f"
translator: agent
reviewed_by: ""
---

::: exercise exr:intx-sqrt2-sqrt3 {level=1}
Chứng minh rằng $\sqrt 2 + \sqrt 3$ là một nghiệm của $x^4 - 10x^2 + 1$, và đa thức này bất khả quy trên $\mathbb{Q}$. Vậy nó là đa thức tối tiểu, và $\sqrt 2 + \sqrt 3$ nguyên trên $\mathbb{Z}$.
:::

::: exercise exr:intx-half {level=1}
Chứng minh trực tiếp từ @def:intx-integral rằng $\tfrac12$ không nguyên trên $\mathbb{Z}$. Hãy nhân một phương trình với $2^n$, rồi xét nó modulo $2$.
:::

::: exercise exr:intx-sqrt5 {level=1}
Chứng minh rằng $(1 + \sqrt 5)/2$ là một nghiệm của $x^2 - x - 1$ và không nằm trong $\mathbb{Z}[\sqrt 5]$. Suy ra rằng $\mathbb{Z}[\sqrt 5]$ không đóng nguyên.
:::

::: exercise exr:intx-tower {level=2}
Hãy điền các bước của chứng minh @prop:intx-tower.

1. Cho $A \subseteq A' \subseteq A''$, trong đó $A'$ được sinh như một $A$-môđun bởi $x_1, \dots, x_r$ và $A''$ được sinh như một $A'$-môđun bởi $y_1, \dots, y_s$. Chứng minh rằng các $x_i y_j$ sinh ra $A''$ như một $A$-môđun.
2. Chứng minh rằng một phần tử nguyên trên $A$ thì nguyên trên mọi vành nằm giữa $A$ và $B$.
3. Dùng phần 1 và phần 2 để chứng minh phần 2 và phần 4 của mệnh đề, và tìm các phần tử sinh của $\mathbb{Z}[\sqrt 2, \sqrt 3]$ như một $\mathbb{Z}$-môđun.
:::

::: exercise exr:intx-ufd-normal {level=2}
Chứng minh @prop:intx-ufd-normal theo từng bước.

1. Trong một miền phân tích duy nhất, chứng minh rằng mọi phân số đều viết được dưới dạng $a/b$ sao cho không có phần tử nguyên tố nào chia hết cả $a$ và $b$.
2. Chứng minh mệnh đề, và suy ra rằng $k[x, y]$ đóng nguyên.
3. Chứng minh rằng $\mathbb{Z}[\sqrt{-3}]$ không phải là một miền phân tích duy nhất, bằng @eq:intx-four hoặc bằng mệnh đề.
:::

::: exercise exr:intx-quadratic {level=2}
Chứng minh @prop:intx-quadratic cho $d = -3$ và $d = -5$ mà không dùng lập luận tổng quát.

1. Cho $x = r + s\sqrt{-3}$ với $t = 2r$ và $n = r^2 + 3s^2$ là các số nguyên. Chứng minh rằng $2r$ và $2s$ là các số nguyên cùng tính chẵn lẻ, và suy ra rằng $x \in \mathbb{Z}[\omega]$.
2. Làm tương tự cho $d = -5$, và chứng minh rằng $2r$ và $2s$ đều chẵn.
3. Tìm mọi phần tử có chuẩn $1$ và $3$ trong $\mathbb{Z}[\omega]$.
:::

::: exercise exr:intx-field {level=2}
Chứng minh @prop:intx-field theo từng bước.

1. Trong một miền nguyên, chứng minh rằng một phương trình phụ thuộc nguyên có bậc nhỏ nhất thì có hệ số tự do khác không.
2. Chứng minh phần 1 của mệnh đề, và chỉ ra bằng $k \subseteq k[x]/(x^2)$ rằng nó sai khi $B$ không phải là miền nguyên.
3. Chứng minh phần 2, và chứng minh rằng $(2) = \mathfrak{q} \cap \mathbb{Z}$ với iđêan tối đại $\mathfrak{q} = (1 + i)$ của $\mathbb{Z}[i]$.
:::

::: exercise exr:intx-cusp {level=2}
Cho $A = k[x^2, x^3] \subseteq k[x]$, vành các đa thức không có số hạng chứa $x$.

1. Chứng minh rằng $A$ và $k[x]$ có cùng trường các thương $k(x)$.
2. Chứng minh rằng $k[x]$ nguyên trên $A$, và nó đóng nguyên.
3. Suy ra rằng bao đóng nguyên của $A$ trong $k(x)$ là $k[x]$, và $A$ không đóng nguyên.
:::

::: exercise exr:intx-discriminant {level=2}
1. Tìm cơ sở đối ngẫu của $1, \sqrt{-5}$ đối với dạng vết của $\mathbb{Q}(\sqrt{-5})$, và kiểm tra rằng $\mathbb{Z}[\sqrt{-5}]$ có chỉ số $20$ trong dàn căng bởi cơ sở đối ngẫu.
2. Chứng minh rằng cơ sở $1, \sqrt 2, \sqrt 3, \sqrt 6$ của $\mathbb{Q}(\sqrt 2, \sqrt 3)$ có biệt thức $9216 = 2^{10} \cdot 3^2$.
3. Chứng minh rằng $(\sqrt 2 + \sqrt 6)/2$ nguyên trên $\mathbb{Z}$. Vậy $\mathbb{Z}[\sqrt 2, \sqrt 3]$ không đóng nguyên, dù @exr:intx-sqrt2-sqrt3 đã tìm ra một phần tử nguyên sinh ra trường.
:::

::: exercise exr:intx-integral-criteria {level=3}
Chứng minh @thm:intx-integral-criteria với đầy đủ chi tiết.

1. Chứng minh @lem:intx-determinant-trick cho $n = 2$ bằng tay, bằng cách viết ra ma trận phụ hợp.
2. Dùng phần 3 để chứng minh rằng $\sqrt[3]{2} + \sqrt 2$ nguyên trên $\mathbb{Z}$ mà không cần tìm phương trình của nó. Hãy chỉ ra một vành con $C$ của $\mathbb{R}$ là một $\mathbb{Z}$-môđun hữu hạn.
3. Chứng minh rằng phần 4 cần môđun là trung thành. Tìm một $A[b]$-môđun $M \neq 0$, hữu hạn trên $A$, với $b$ không nguyên trên $A$.
:::

::: exercise exr:intx-lying-over {level=3}
Chứng minh @thm:intx-lying-over từ @prop:intx-field và phép địa phương hóa, theo từng bước.

1. Chứng minh rằng $S^{-1}B$ nguyên trên $S^{-1}A$ với mọi tập nhân $S \subseteq A$.
2. Chứng minh rằng một vành khác không có một iđêan tối đại, và $B_{\mathfrak{p}} \ne 0$.
3. Hoàn tất chứng minh. Với $k[x] \subseteq k[x, y]/(y^2 - x)$, trong đó $k$ có đặc số khác $2$, hãy tìm mọi iđêan nguyên tố nằm trên $(x - 4)$ và nằm trên $(x)$.
:::

::: exercise exr:intx-normal-local {level=3}
Chứng minh @prop:intx-normal-local theo từng bước.

1. Chứng minh rằng $c/s$ nguyên trên $S^{-1}A$ khi $c \in B$ nguyên trên $A$.
2. Chứng minh chiều ngược lại của phần đầu chứng minh, chú ý cẩn thận đến phần tử $u$.
3. Cho $A = k[x^2, x^3]$. Chứng minh rằng $A_{x^2} = k[x, 1/x]$, và mọi iđêan tối đại của $A$ khác $(x^2, x^3)$ đều không chứa $x^2$. Suy ra rằng $A_{\mathfrak{m}}$ đóng nguyên với mọi $\mathfrak{m}$ như vậy.
:::

::: exercise exr:intx-going-down {level=3}
Hãy điền các bước của chứng minh @thm:intx-going-down.

1. Chứng minh rằng $U$ là một tập nhân của $B$, và $0 \notin U$.
2. Cho $y = as$ với $a \in K$ khác không. Chứng minh rằng $a^{-r} m_y(ax)$ là đa thức tối tiểu của $s = y/a$ trên $K$.
3. Chứng minh rằng một iđêan nguyên tố của $B$ không giao với $U$ và chứa $\mathfrak{p}'B$ thì nằm trong $\mathfrak{q}$ và nằm trên $\mathfrak{p}'$. Tìm một iđêan nguyên tố như vậy cho $\mathfrak{q} = (x, 2 + i)$ và $\mathfrak{p}' = (5)$ trong $\mathbb{Z}[x] \subseteq \mathbb{Z}[i][x]$.
:::

::: exercise exr:intx-cusp-curve {level=3}
Cho $R = k[x, y]/(y^2 - x^3)$, vành của điểm lùi.

1. Chứng minh rằng $\varphi : k[x, y] \to k[t]$ với $x \mapsto t^2$ và $y \mapsto t^3$ có hạt nhân $(y^2 - x^3)$. Hãy viết $f = f_0(x) + y f_1(x)$ modulo $y^2 - x^3$, và tách $\varphi(f)$ thành phần bậc chẵn và phần bậc lẻ.
2. Suy ra rằng $R \cong k[t^2, t^3]$ là một miền nguyên, và trường các thương của nó là $k(t)$, với $t = y/x$.
3. Chứng minh rằng bao đóng nguyên của $R$ trong $k(t)$ là $k[t]$.
:::

::: exercise exr:intx-going-down-fails {level=4 source=eisenbud1995}
Cho $B = k[x, y]$ và cho $A$ là vành gồm các $f \in B$ với $f(0, y) = f(1, y)$, như trong @fig:intx-counterexample.

1. Chứng minh rằng $B = A[x]$ nguyên trên $A$. Đặt $\mathfrak{q} = (x, y)$ và $\mathfrak{p} = \mathfrak{q} \cap A$. Đặt $\mathfrak{p}' = (x + y - 1)B \cap A$. Chứng minh rằng $\mathfrak{p}' \subsetneq \mathfrak{p}$, bằng cách dùng $x^2 - x$.
2. Giả sử $\mathfrak{q}' \subseteq \mathfrak{q}$ là một iđêan nguyên tố của $B$ nằm trên $\mathfrak{p}'$. Chứng minh rằng $(x + y - 1)(y - x) \in A$, và suy ra rằng $y - x \in \mathfrak{q}'$.
3. Chứng minh rằng $f = x(x - 1)(y - x) \in A$ nằm trong $\mathfrak{q}'$ nhưng không nằm trong $(x + y - 1)B$. Suy ra rằng tính đi xuống không đúng cho $A \subseteq B$.

Các sách về đại số giao hoán, chẳng hạn [@eisenbud1995], đưa ra những ví dụ loại này, được dựng bằng cách dán các điểm hoặc các đường thẳng.
:::

::: exercise exr:intx-cohen-seidenberg {level=4 source=cohenseidenberg1946}
Cohen và Seidenberg chứng minh tính nằm trên, tính đi lên và tính đi xuống vào năm 1946. Bài tập này chứng minh các dạng cho xích, và sự kiện về iđêan mở rộng nằm sau tính nằm trên.

1. Chứng minh rằng tính đi lên cho từng bước đơn lẻ cho phép nâng mọi xích hữu hạn $\mathfrak{p}_0 \subseteq \dots \subseteq \mathfrak{p}_n$, bắt đầu từ một $\mathfrak{q}_0$ bất kỳ nằm trên $\mathfrak{p}_0$. Phát biểu và chứng minh điều tương tự cho tính đi xuống.
2. Cho $A \subseteq B$ là nguyên và $\mathfrak{p}$ là một iđêan nguyên tố của $A$. Chứng minh rằng $\mathfrak{p}B \cap A = \mathfrak{p}$, bằng cách dùng @lem:intx-ideal-integral.
3. Cho $\mathfrak{q}$ là phần tử tối đại trong số các iđêan của $B$ chứa $\mathfrak{p}B$ và không giao với $A \setminus \mathfrak{p}$. Chứng minh rằng $\mathfrak{q}$ tồn tại, nó là iđêan nguyên tố, và nó nằm trên $\mathfrak{p}$. Điều này chứng minh tính nằm trên mà không cần phép địa phương hóa.
:::

::: exercise exr:intx-compute {level=2 compute=true}
Hãy chạy @alg:intx-fibre trên các số nguyên tố nhỏ hơn $30$. Phân loại chúng thành phân nhánh, phân rã và trơ, và kiểm tra rằng các số nguyên tố phân rã là những số $\equiv 1 \pmod 4$. Với mỗi số nguyên tố phân rã $p$, tìm $a + bi$ với $(p, i - r) = (a + bi)$ cho nghiệm nhỏ hơn $r$.
:::

::: exercise exr:intx-lean {level=2 lean=true}
Trong Mathlib, một miền đóng nguyên là `IsIntegrallyClosed`. Hãy chứng minh rằng một miền phân tích duy nhất thì đóng nguyên.

```lean
import Mathlib

example (R : Type*) [CommRing R] [IsDomain R] [UniqueFactorizationMonoid R] :
    IsIntegrallyClosed R := by
  sorry
```
:::

::: lean exr:intx-lean
:::
