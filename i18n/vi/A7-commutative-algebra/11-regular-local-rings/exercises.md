---
title: "Bài tập"
source: content/A7-commutative-algebra/11-regular-local-rings/exercises.md
source_hash: "0afb82c3"
translator: agent
reviewed_by: ""
---

::: exercise exr:rlr-cusp {level=1}
Cho $A$ là vành địa phương của đường cong lùi $y^2 = x^3$ tại gốc tọa độ. Chứng minh từ các định nghĩa rằng $\operatorname{edim} A = 2$ và $\dim A = 1$. Hãy cho một xích các iđêan nguyên tố có độ dài $1$.
:::

::: exercise exr:rlr-dvr-examples {level=1}
Chứng minh rằng $\mathbb{Z}_{(p)}$ và $k[[x]]$ là các vành địa phương chính quy có chiều $1$. Với mỗi vành, hãy cho hai hệ tham số chính quy khác nhau.
:::

::: exercise exr:rlr-cone-vertex {level=1}
Chứng minh rằng vành địa phương của nón $xz = y^2$ tại gốc tọa độ có chiều nhúng $3$ và chiều $2$. Sau đó tính cả hai số tại điểm $(1, 1, 1)$.
:::

::: exercise exr:rlr-table {level=1}
Tính $\dim A$ và $\operatorname{edim} A$ cho bốn vành địa phương, và cho biết những vành nào chính quy: $\mathbb{Z}/8$, hai trục $k[x, y]/(xy)$ tại $(0, 0)$ và tại $(1, 0)$, và $k[x, y]/(x^2, xy)$ tại $(0, 0)$.
:::

::: exercise exr:rlr-polynomial-local {level=2}
Làm theo chứng minh của @prop:rlr-polynomial-local cho hạt nhân $\mathfrak{n}$ của $\mathbb{Q}[x, y, z] \to \mathbb{R}$ với $x \mapsto \sqrt 2$, $y \mapsto \sqrt 3$ và $z \mapsto \sqrt 6$.

1. Tìm các trường $K_1$, $K_2$ và $K_3$, và các phần tử sinh $h_1, h_2, h_3$ của $\mathfrak{n}$.
2. Trong chứng minh tổng quát, cho $K_{i-1}[x_i] \to K_i$ là ánh xạ cảm sinh. Chứng minh rằng hạt nhân của nó sinh bởi đa thức tối tiểu của lớp của $x_i$ trên $K_{i-1}$.
3. Suy ra rằng $\dim_k P/\mathfrak{n}$ là tích các bậc của những đa thức tối tiểu này.
:::

::: exercise exr:rlr-dimension-one {level=2}
Cho $A$ là một vành địa phương Noether có iđêan tối đại $(\pi)$ là iđêan chính.

1. Chứng minh rằng mọi phần tử khác không của $A$ có dạng $u\pi^r$ với một phần tử khả nghịch $u$ và $r \ge 0$.
2. Giả sử $\pi^n = 0$ và $\pi^{n-1} \ne 0$. Liệt kê các iđêan của $A$, và chứng minh rằng $\dim A = 0$ và $\ell(A) = n$. Cho một ví dụ với mỗi $n \ge 1$.
3. Chứng minh lại @prop:rlr-dimension-one, từ @thm:rlr-domain và @thm:dede-dvr.
:::

::: exercise exr:rlr-quotient {level=2}
Cho $A = k[x, y, z]_{(x, y, z)}$.

1. Dùng @prop:rlr-quotient để quyết định những vành nào trong $A/(x + yz, y)$, $A/(z - xy)$, $A/(xy, z)$ và $A/(x - y^2, x + y^2)$ là chính quy, khi $2 \ne 0$ trong $k$.
2. Cho $B$ là một vành địa phương chính quy có chiều $d$ và $x_1, \dots, x_d$ là một hệ tham số chính quy. Chứng minh rằng $(x_1, \dots, x_i)$ là một iđêan nguyên tố có độ cao $i$ với mỗi $i$.
3. Cho $I$ và $J$ là các iđêan của $B$ sao cho $B/I$ và $B/J$ chính quy với chiều lần lượt là $a$ và $b$, và giả sử $I + J = \mathfrak{m}$. Chứng minh rằng $a + b \le d$.
:::

::: exercise exr:rlr-node {level=2}
Cho $f = y^2 - x^2 - x^3$ trên một trường đóng đại số $k$. Tìm mọi điểm của $f = 0$ mà tại đó ma trận Jacobi có hạng $0$. Hãy xét cả các đặc số $2$ và $3$. Sau đó tìm tiếp tuyến tại $(3, 6)$ trong đặc số $0$.
:::

::: exercise exr:rlr-twisted-cubic {level=2}
Cho $k$ đóng đại số và $X = \{(t, t^2, t^3)\} \subset k^3$.

1. Chứng minh rằng $I(X) = (y - x^2, z - x^3)$ và $k[X] \cong k[t]$. Không dùng đạo hàm, hãy suy ra rằng $X$ chính quy tại mọi điểm.
2. Các đa thức $y - x^2$ và $(z - x^3)^2$ có cùng tập không điểm $X$. Tính hạng của ma trận Jacobi của chúng tại các điểm của $X$. Vì sao điều này không mâu thuẫn với @thm:rlr-jacobian?
:::

::: exercise exr:rlr-sqrt3 {level=2}
Cho $A = \mathbb{Z}[\sqrt{-3}]$ và $\mathfrak{p} = (2, 1 + \sqrt{-3})$.

1. Chứng minh rằng $A/\mathfrak{p} \cong \mathbb{F}_2$ và $\mathfrak{p}^2 = 2\mathfrak{p}$.
2. Suy ra rằng $\mathfrak{p}/\mathfrak{p}^2$ có $4$ phần tử, và $A_{\mathfrak{p}}$ có chiều $1$ và chiều nhúng $2$.
3. Làm như vậy với $\mathfrak{q} = (2, 1 + \sqrt{-5})$ trong $\mathbb{Z}[\sqrt{-5}]$. Chứng minh rằng $\mathfrak{q}^2 = (2)$, và địa phương hóa tại $\mathfrak{q}$ là chính quy.
:::

::: exercise exr:rlr-domain {level=3}
Chứng minh lại @thm:rlr-domain, từ @thm:rlr-graded. Cho $A$ là một vành địa phương Noether và $G = \operatorname{gr}_{\mathfrak{m}}(A)$.

1. Chứng minh rằng với mỗi $a \in A$ khác không có một $r$ lớn nhất sao cho $a \in \mathfrak{m}^r$. Dạng đầu của nó là lớp của $a$ trong $\mathfrak{m}^r/\mathfrak{m}^{r+1}$.
2. Chứng minh rằng $A$ là một miền nguyên nếu $G$ là một miền nguyên, và suy ra định lý.
3. Dùng đường cong lùi để chứng tỏ rằng $A$ có thể là một miền nguyên trong khi $G$ thì không.
:::

::: exercise exr:rlr-graded {level=3}
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether có chiều $d \ge 1$ với $\mathfrak{m} = (x_1, \dots, x_d)$. Bài tập này phát biểu @thm:rlr-graded bằng các phần tử.

1. Cho $g$ là một dạng bậc $s \ge 1$ trong $S = k[X_1, \dots, X_d]$ với $g \neq 0$. Chứng minh @eq:rlr-too-small dưới giả thiết $\varphi(g) = 0$, và tìm số hạng bậc cao nhất của vế phải.
2. Cho $F \in A[X_1, \dots, X_d]$ là một dạng bậc $s$ với $F(x_1, \dots, x_d) = 0$. Chứng minh rằng mọi hệ số của $F$ nằm trong $\mathfrak{m}$.
3. Với $d = 2$, chứng minh rằng $ax_1 = bx_2$ trong $A$ buộc $a = cx_2$ và $b = cx_1$ với một $c \in A$ nào đó.
:::

::: exercise exr:rlr-completion {level=3}
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương chính quy có chiều $d$, chứa một trường $K$ được $A \to k$ ánh xạ đẳng cấu lên $k$. Cho $x_1, \dots, x_d$ là một hệ tham số chính quy.

1. Chứng minh rằng $X_i \mapsto x_i$ xác định một đồng cấu $\psi : K[[X_1, \dots, X_d]] \to \hat A$.
2. Chứng minh rằng $\psi$ là toàn ánh, bằng cách tìm các hạng tử của một chuỗi theo từng bậc một.
3. Chứng minh rằng $\psi$ là đơn ánh, nhờ @thm:rlr-graded cho $\hat A$. Vậy $A$ nhúng được vào một vành chuỗi lũy thừa hình thức.
4. Viết $y$ thành một chuỗi lũy thừa theo $x$ đến bậc $3$ cho đường tròn $x^2 + (y - 1)^2 = 1$ tại gốc tọa độ trên $\mathbb{Q}$.
:::

::: exercise exr:rlr-hypersurface {level=3}
Cho $k$ đóng đại số, $f \in P = k[x_1, \dots, x_n]$ bất khả quy, và $X = V(f)$.

1. Chứng minh rằng $I(X) = (f)$ và $\dim k[X] = n - 1$. Chứng minh @thm:rlr-jacobian cho $X$ từ @cor:rlr-hypersurface và @eq:rlr-taylor.
2. Giả sử mọi $\partial f/\partial x_j$ đều triệt tiêu trên $X$. Chứng minh rằng chúng bằng $0$ như các đa thức.
3. Suy ra rằng $\operatorname{char} k = p > 0$ và $f$ là một lũy thừa bậc $p$, điều này sai. Vậy $X$ có một điểm chính quy.
:::

::: exercise exr:rlr-zariski {level=4 source=zariski1947}
Trên một trường không hoàn chỉnh, một vành địa phương có thể chính quy trong khi phép thử bằng đạo hàm thất bại. Cho $\operatorname{char} k = p > 0$, và cho $t \in k$ không có căn bậc $p$ nào trong $k$. Đặt $f = y^2 - x^p + t$ trong $P = k[x, y]$ và $\mathfrak{n} = (y, x^p - t)$.

1. Chứng minh rằng $\mathfrak{n}$ là một iđêan tối đại chứa $f$, và $(P/(f))_{\mathfrak{n}}$ là một vành định giá rời rạc với phần tử đơn trị hóa $y$.
2. Chứng minh rằng $\partial f/\partial x$ và $\partial f/\partial y$ nằm trong $\mathfrak{n}$. Vậy hạng của ma trận Jacobi trên $P/\mathfrak{n}$ là $0$.
3. Cho $K$ là một bao đóng đại số của $k$ và $\tau \in K$ với $\tau^p = t$. Chứng minh rằng vành địa phương của $K[x, y]/(f)$ tại $(\tau, 0)$ không chính quy.
4. Cho $k$ là một trường bất kỳ, $\mathfrak{n}$ là một iđêan tối đại của $k[x_1, \dots, x_n]$ có trường thặng dư $\kappa$, và $I = (f_1, \dots, f_m) \subseteq \mathfrak{n}$. Gọi $r$ là hạng của $(\partial f_i/\partial x_j)$ trên $\kappa$. Chứng minh rằng vành địa phương $A$ của $P/I$ tại $\mathfrak{n}$ có $\operatorname{edim} A \le n - r$. Vậy $r = n - \dim A$ kéo theo $A$ chính quy.
:::

::: exercise exr:rlr-ufd {level=4 source=auslanderbuchsbaum1959}
Auslander và Buchsbaum đã chứng minh rằng mọi vành địa phương chính quy đều là miền phân tích duy nhất. Cho $(A, \mathfrak{m}, k)$ là một vành địa phương chính quy có chiều $d \ge 2$ và $\mathfrak{p}$ là một iđêan nguyên tố có độ cao $1$.

1. Chứng minh rằng có $x \in \mathfrak{m}$ nằm ngoài $\mathfrak{m}^2$ và nằm ngoài $\mathfrak{p}$, và $B = A/(x)$ là một vành địa phương chính quy có chiều $d - 1$.
2. Giả sử ảnh của $\mathfrak{p}$ trong $B$ là một iđêan chính. Chứng minh rằng $\mathfrak{p}$ là iđêan chính.
3. Cho $d = 2$. Chứng minh rằng $A$ là một miền phân tích duy nhất.
4. Bước nào của phần 3 không còn đúng khi $d = 3$?
:::

::: exercise exr:rlr-compute {level=2 compute=true}
Xét các đường cong $y^2 = x^3 + x^2$, $y^2 = x^3$ và $y^2 = x^3 - x$ trên $\mathbb{Q}$.

1. Trên mỗi đường cong, liệt kê các điểm $(a, b)$ mà tử số và mẫu số của $a$ và $b$ có giá trị tuyệt đối không quá $12$. Chạy @alg:rlr-jacobian tại từng điểm, và tìm các điểm kỳ dị.
2. Phép tìm kiếm này chỉ thấy hữu hạn điểm hữu tỉ. Chứng minh bằng tay rằng các đường cong không có điểm kỳ dị nào khác, kể cả với tọa độ trong một bao đóng đại số của $\mathbb{Q}$.
3. Trong những đặc số nào thì đường cong thứ ba có một điểm kỳ dị?
:::

::: exercise exr:rlr-lean {level=2 lean=true}
Mathlib viết không gian đối tiếp xúc của một vành địa phương là `CotangentSpace`. Chứng minh rằng nó bằng không đúng khi vành địa phương Noether đang xét là một trường.

```lean
import Mathlib

open IsLocalRing

example (R : Type*) [CommRing R] [IsLocalRing R] [IsNoetherianRing R] :
    Module.finrank (ResidueField R) (CotangentSpace R) = 0 ↔ IsField R := by
  sorry
```
:::

::: lean exr:rlr-lean
:::
