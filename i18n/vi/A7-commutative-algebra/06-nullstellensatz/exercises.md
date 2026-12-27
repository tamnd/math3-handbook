---
title: "Bài tập"
source: content/A7-commutative-algebra/06-nullstellensatz/exercises.md
source_hash: "20d65d30"
translator: agent
reviewed_by: ""
---

::: exercise exr:nlst-real-curve {level=1}
Chứng minh rằng $(x^2 + y^2 + 1)$ là một iđêan thực sự của $\mathbb{R}[x, y]$ không có không điểm thực nào. Bằng cách xem $x^2 + y^2 + 1$ như một đa thức theo $y$ trên $\mathbb{R}[x]$, hãy chứng minh rằng nó thậm chí là một iđêan nguyên tố.
:::

::: exercise exr:nlst-real-line {level=1}
Hãy tìm mọi iđêan tối đại của $\mathbb{R}[x]$ không có dạng $(x - a)$ với $a \in \mathbb{R}$. Cặp số phức nào ứng với mỗi iđêan đó?
:::

::: exercise exr:nlst-parabola {level=1}
Cho $k$ là một trường vô hạn và $X \subseteq k^2$ là parabol $y = x^2$. Chứng minh rằng $I(X) = (y - x^2)$ và $k[X] \cong k[x]$. Bước nào sai khi $k = \mathbb{F}_2$?
:::

::: exercise exr:nlst-residue-fields {level=2}
Chứng minh @prop:nlst-residue-fields theo từng bước.

1. Cho $B$ là đại số afin trên $k$ và $\mathfrak{n}$ là iđêan tối đại. Chứng minh rằng $B/\mathfrak{n}$ là một đại số afin, và suy ra rằng nó là một mở rộng hữu hạn của $k$.
2. Cho $\varphi : A \to B$ là một đồng cấu $k$-đại số. Chứng minh rằng $A/\varphi^{-1}(\mathfrak{n})$ là một miền nguyên và là một không gian vectơ hữu hạn chiều trên $k$. Bằng phép nhân với một phần tử khác không, hãy chứng minh trực tiếp rằng một miền nguyên như vậy là một trường.
3. Hãy tìm $\varphi^{-1}(\mathfrak{n})$ cho phép nhúng $\mathbb{R}[x] \to \mathbb{R}[x, y]$ và $\mathfrak{n} = (x^2 + 1, y)$, rồi so sánh các trường thặng dư.
:::

::: exercise exr:nlst-varieties {level=2}
Chứng minh @prop:nlst-varieties theo từng bước, với một trường đóng đại số $k$.

1. Chứng minh rằng $V(J) = V(\operatorname{rad}(J))$ với mọi iđêan $J$, và $I(X)$ là một iđêan căn với mọi $X \subseteq k^n$.
2. Chứng minh rằng $V$ và $I$ là ngược của nhau trên các iđêan căn và các đa tạp.
3. Với các đa tạp $X$ và $Y$, chứng minh rằng $I(X \cup Y) = I(X) \cap I(Y)$ và $I(X \cap Y) = \operatorname{rad}(I(X) + I(Y))$. Dùng parabol $y = x^2$ và đường thẳng $y = 0$, hãy chứng tỏ rằng căn là cần thiết.
4. Chứng minh rằng các ánh xạ đảo ngược quan hệ bao hàm, rằng $X$ bất khả quy đúng khi $I(X)$ nguyên tố, và rằng các điểm tương ứng với các iđêan tối đại.
:::

::: exercise exr:nlst-radical {level=2}
Cho $k$ là một trường và $J = (x^2, y)$ trong $k[x, y]$. Chứng minh rằng $\operatorname{rad}(J) = (x, y)$, và $V(J)$ là gốc tọa độ. Chứng minh rằng $k[x, y]/J$ có số chiều $2$ trên $k$, dù $V(J)$ chỉ là một điểm.
:::

::: exercise exr:nlst-hyperbola {level=2}
Cho $k$ là một trường và $A = k[x, y]/(xy - 1)$.

1. Đặt $u = x + y$. Chứng minh rằng $A$ là một đại số hữu hạn trên $k[u]$, và $u$ siêu việt trên $k$.
2. Chứng minh rằng $A$ không hữu hạn trên $k[x]$.
3. Cho $k = \mathbb{R}$. Với những giá trị thực $u$ nào thì không có điểm thực nào của hypebol nằm trên $u$? Vì sao điều này không mâu thuẫn với @prop:nlst-projection?
:::

::: exercise exr:nlst-rationals {level=2}
Chứng minh rằng $\mathbb{Q}$ không được sinh bởi hữu hạn phần tử như một vành. Hãy đưa ra một chứng minh dựa vào mẫu số của các phần tử sinh, và một chứng minh dựa vào @prop:nlst-z-residue.
:::

::: exercise exr:nlst-plane-line {level=2}
Cho $A = k[x, y, z]/(xy, xz)$, vành của mặt phẳng $x = 0$ và đường thẳng $y = z = 0$.

1. Chứng minh rằng mọi xích tối đại các iđêan nguyên tố của $A$ bắt đầu bằng lớp của $(x)$ hoặc lớp của $(y, z)$.
2. Chứng minh rằng các xích bắt đầu bằng $(x)$ có độ dài $2$, còn các xích bắt đầu bằng $(y, z)$ có độ dài $1$.
3. Hãy tìm độ cao của các iđêan tối đại $(x, y - 1, z)$, $(x - 1, y, z)$ và $(x, y, z)$ của $A$.
:::

::: exercise exr:nlst-zariski {level=3}
Đây là một chứng minh thứ hai của @thm:nlst-zariski, bằng quy nạp theo số $n$ phần tử sinh của $K = k[a_1, \dots, a_n]$.

1. Chứng minh trường hợp $n = 1$.
2. Cho $n \geq 2$. Chứng minh rằng $K$ là một mở rộng hữu hạn của $k(a_1)$. Vậy định lý được suy ra nếu $a_1$ đại số trên $k$.
3. Giả sử $a_1$ siêu việt trên $k$. Chứng minh rằng có một $f \in k[a_1]$ khác không sao cho với mọi $z \in K$, có một $f^N z$ nguyên trên $k[a_1]$.
4. Áp dụng phần 3 cho $z = 1/g$ với một $g \in k[a_1]$ bất khả quy không chia hết $f$. Dùng việc $k[a_1]$ đóng nguyên để tìm ra một mâu thuẫn.
:::

::: exercise exr:nlst-strong {level=3}
Hãy chứng minh @thm:nlst-strong từ @thm:nlst-weak mà không xem lại văn bản.

1. Cho $J = (f_1, \dots, f_m)$, và cho $f \neq 0$ triệt tiêu trên $V(J)$. Chứng minh rằng $f_1, \dots, f_m, 1 - tf$ không có không điểm chung trong $k^{n+1}$.
2. Hãy suy ra $f^N \in J$ từ một chứng chỉ, và giải thích vì sao được phép thế $t = 1/f$.
3. Hãy thực hiện điều này cho $J = (x^2 + y^2, xy)$ và $f = x + y$ trong $\mathbb{C}[x, y]$.
:::

::: exercise exr:nlst-normalization {level=3}
Chứng minh @thm:nlst-noether-normalization trên một trường vô hạn, và dùng nó.

1. Cho $g \in k[x_1, \dots, x_n]$ khác không với $k$ vô hạn. Bằng quy nạp theo $n$, hãy chứng minh rằng $g(c) \neq 0$ với một $c \in k^n$ nào đó. Hãy đưa ra một đa thức khác không trên $\mathbb{F}_q$ triệt tiêu tại mọi điểm của $\mathbb{F}_q$.
2. Hãy viết ra bước quy nạp của định lý cho $A = k[a_1, a_2]$ với một quan hệ $f(a_1, a_2) = 0$.
3. Hãy tìm một phép chuẩn hóa của $A = \mathbb{Q}[x, y, z]/(xyz - 1)$, và một cơ sở của $A$ như một môđun trên vành đa thức.
:::

::: exercise exr:nlst-z-residue {level=3}
Chứng minh @prop:nlst-z-residue từ bổ đề Zariski, không dùng vành Jacobson. Cho $L = \mathbb{Z}[a_1, \dots, a_n]$ là một trường.

1. Giả sử $L$ có đặc số $p > 0$. Chứng minh rằng $L$ hữu hạn.
2. Giả sử $L$ có đặc số $0$. Chứng minh rằng $L$ là một mở rộng hữu hạn của $\mathbb{Q}$, và có một số nguyên $c \neq 0$ sao cho $L$ nguyên trên $\mathbb{Z}[1/c]$.
3. Hãy suy ra một mâu thuẫn từ @prop:intx-field.
:::

::: exercise exr:nlst-degree-three {level=3}
Cho $d \geq 2$, và cho $f_1 = x^d$, $f_2 = x z^{d-1} - y^d$, $f_3 = 1 - y z^{d-1}$ trong $k[x, y, z]$.

1. Chứng minh rằng $f_1, f_2, f_3$ không có không điểm chung, trên mọi trường.
2. Hãy tìm một đường cong $(t^a, t^b, 1/t)$ mà trên đó $f_2$ và $f_3$ triệt tiêu.
3. Chứng minh rằng $\deg g_1 \geq d^3 - d$ với mọi chứng chỉ $1 = g_1 f_1 + g_2 f_2 + g_3 f_3$. Hãy so sánh $\deg(g_1 f_1)$ với @eq:nlst-kollar.
:::

::: exercise exr:nlst-hilbert {level=4 source=hilbert1893}
Hilbert chứng minh định lý của ông bằng cách khử lần lượt từng biến, dùng kết thức. Bài tập này chứng minh phần 2 của @thm:nlst-weak theo cách đó. Nó không dùng bổ đề Zariski hay mở rộng nguyên. Cho $k$ đóng đại số, $P = k[x_1, \dots, x_n]$ và $P' = k[x_1, \dots, x_{n-1}]$. Cho $J \neq (0)$ là một iđêan thực sự của $P$, và giả sử khẳng định đúng cho $P'$.

1. Chứng minh rằng ta có thể giả sử $J$ chứa một đa thức $g$ monic theo $x_n$, có bậc $e \geq 1$ theo $x_n$. Chứng minh rằng $J' = J \cap P'$ có một không điểm $a' \in k^{n-1}$.
2. Cho $f \in J$, viết dưới dạng $f = f_0 + f_1 x_n + \dots + f_s x_n^s$ với $f_i \in P'$ và $s \geq 1$, trong đó cho phép $f_s = 0$. Cho $R \in P'$ là định thức của ma trận Sylvester của $f$ và $g$, xem như các đa thức theo $x_n$ có bậc $s$ và $e$ (A5, @sec:splf-symmetric). Bằng cách cộng các bội của các cột khác vào cột cuối cùng, hãy chứng minh rằng $R \in J'$.
3. Giả sử $f(a', x_n) = 1$ như một đa thức theo $x_n$. Chứng minh rằng $R(a') = \pm 1$, mâu thuẫn.
4. Hãy suy ra rằng các đa thức $f(a', x_n)$ với $f \in J$ tạo thành một iđêan thực sự của $k[x_n]$, và $J$ có một không điểm.
:::

::: exercise exr:nlst-uncountable {level=4 source=goelpatilverma2018}
Có một chứng minh ngắn của định lý không điểm trên một trường không đếm được như $\mathbb{C}$, bằng cách đếm số chiều. Cho $k$ là một trường đóng đại số không đếm được, và cho $K = k[x_1, \dots, x_n]/\mathfrak{m}$ với một iđêan tối đại $\mathfrak{m}$.

1. Chứng minh rằng $K$ là một không gian vectơ trên $k$ được sinh bởi một tập đếm được.
2. Giả sử $t \in K$ không nằm trong $k$. Chứng minh rằng các phần tử $1/(t - c)$ với $c \in k$ độc lập tuyến tính trên $k$.
3. Hãy suy ra $K = k$, và chứng minh phần 1 của @thm:nlst-weak.
4. Lập luận này sai ở đâu với bao đóng đại số của $\mathbb{Q}$?
:::

::: exercise exr:nlst-compute {level=2 compute=true}
Cho $f = x^2 + y^2 - 1$ và $g = x - 1$ trong $\mathbb{Q}[x, y]$. Dùng @alg:nlst-certificate để chứng tỏ rằng $y^2$ nằm trong $(f, g)$, và in ra các hệ số. Tìm $y = uf + vg$ với $N = 0, 1, \dots, 4$. Sau đó chứng minh rằng $y \notin (f, g)$, nên không có chứng chỉ nào với bất kỳ $N$ nào, và tìm $V(f, g)$ cùng $\operatorname{rad}(f, g)$.
:::

::: exercise exr:nlst-lean {level=2 lean=true}
Trong Mathlib, tập không điểm của một iđêan đa thức là `MvPolynomial.zeroLocus`. Hãy chứng minh định lý không điểm mạnh ở dạng có một lũy thừa của $f$, từ `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`.

```lean
import Mathlib

open MvPolynomial

example {k : Type*} [Field k] [IsAlgClosed k] {n : ℕ}
    (J : Ideal (MvPolynomial (Fin n) k)) (f : MvPolynomial (Fin n) k)
    (hf : ∀ a ∈ zeroLocus k J, aeval a f = 0) : ∃ m : ℕ, f ^ m ∈ J := by
  sorry
```
:::

::: lean exr:nlst-lean
:::
