---
title: "Bài tập"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/exercises.md
source_hash: "0ad732b5"
translator: agent
reviewed_by: ""
---

Ở đây $1 \le m \le n$, và $F$ là tập bốn góc.

::: exercise exr:rcfb-union {level=1}
Chứng minh rằng hợp của một số đếm được các tập $m$-khả trường là $m$-khả trường, và rằng mỗi tập con đo được của một tập $m$-khả trường là $m$-khả trường.
:::

::: exercise exr:rcfb-koch-length {level=1}
Bước thứ $k$ của đường cong Koch trên $[0, 1]$ có $4^k$ đoạn thẳng có độ dài $3^{-k}$. Tìm số $k$ đầu tiên mà độ dài của bước đó lớn hơn $100$.
:::

::: exercise exr:rcfb-circle-tangent {level=1}
Cho $E$ là đường tròn đơn vị trong mặt phẳng. Tìm $T_xE$ với mọi $x \in E$. Điều gì xảy ra tại các điểm $x \notin E$?
:::

::: exercise exr:rcfb-countable {level=1}
Cho $D \subset \mathbb{R}^n$ đếm được. Chứng minh rằng $D$ là $1$-khả trường và thuần túy không $1$-khả trường. Tại những điểm nào thì $D$ có đường thẳng tiếp xúc xấp xỉ?
:::

::: exercise exr:rcfb-product {level=2}
Cho $E \subset \mathbb{R}^n$ là $m$-khả trường. Chứng minh rằng $E \times [0, 1] \subset \mathbb{R}^{n+1}$ là $(m+1)$-khả trường. Trước hết chứng minh rằng $\mathcal{H}^{m+1}(Z \times [0, 1]) = 0$ nếu $\mathcal{H}^m(Z) = 0$.
:::

::: exercise exr:rcfb-image {level=2}
Cho $E \subset \mathbb{R}^n$ là $m$-khả trường và $f \colon \mathbb{R}^n \to \mathbb{R}^N$ Lipschitz với $N \ge m$. Chứng minh rằng $f(E)$ là $m$-khả trường. Ảnh của một tập thuần túy không $m$-khả trường có luôn là tập thuần túy không $m$-khả trường hay không?
:::

::: exercise exr:rcfb-infinite {level=2}
Đặt $E = \mathbb{R} \times \mathbb{Q}$. Chứng minh rằng $E$ là $1$-khả trường và có độ dài vô hạn trong mọi hình cầu. Chứng minh rằng với mỗi $x \in \mathbb{R}^2$ và mỗi $r > 0$, tích phân trong @eq:rcfb-tangent là vô hạn với một $\varphi \ge 0$ nào đó.
:::

::: exercise exr:rcfb-bv {level=2}
Cho $u \colon [a, b] \to \mathbb{R}$ có biến phân toàn phần hữu hạn $V$ (@def:bv-bounded-variation). Chứng minh rằng đồ thị $G$ của nó là $1$-khả trường và $\mathcal{H}^1(G) \le b - a + V$. Dùng tham số $s(x) = x + v(x)$, trong đó $v(x)$ là biến phân của $u$ trên $[a, x]$.
:::

::: exercise exr:rcfb-touching {level=2}
Cho $E$ là hợp của các parabol $y = x^2$ và $y = -x^2$. Tìm giới hạn trong @eq:rcfb-tangent tại điểm $0$. Tập $E$ có đường thẳng tiếp xúc xấp xỉ ở đó không? So sánh với @cor:rcfb-locality.
:::

::: exercise exr:rcfb-diagonal {level=2}
Chứng minh rằng mỗi đường chéo trong hai đường chéo của hình vuông đơn vị cắt $F$ theo một tập có số chiều $\frac12$.
:::

::: exercise exr:rcfb-arctan2 {level=2}
Đặt $h(x, y) = x + 2y$.

1. Chứng minh $h(F_k) = [0, 3]$ với mọi bước $F_k$.
2. Chứng minh rằng có một tập đếm được $N \subset [0, 3]$ sao cho mỗi $t \in [0, 3] \setminus N$ là $h(z)$ với đúng một $z \in F$.
3. Có một tập $A \subset F$ với $\mathcal{H}^1(A) > 0$ mà trên đó ánh xạ ngược của $h$ là Lipschitz hay không?
:::

::: exercise exr:rcfb-circles {level=2}
Cho $E \subset \mathbb{R}^2$ là hợp của mọi đường tròn có tâm hữu tỉ và bán kính hữu tỉ. Chứng minh rằng $E$ là $1$-khả trường và có độ dài vô hạn trong mọi hình cầu. Chứng minh rằng tuy vậy parabol $y = x^2$ cắt $E$ theo một tập có độ đo không.
:::

::: exercise exr:rcfb-projection-length {level=2 compute=true}
Tính độ dài của hình chiếu của $F_6$ theo các hướng $(1, q)$ với $q = 1, \dots, 8$. Ngoài $q = 2$ còn có một $q$ mà độ dài như nhau ở mọi bước cho đến bước $6$. Tìm số đó, và tìm độ dài của hình chiếu của $F$ theo hướng này.
:::

::: exercise exr:rcfb-half {level=2}
Chứng minh @eq:rcfb-golab với nhân tử $2$ ở vế phải, từ @thm:rcfb-continua và định lý Arzelà-Ascoli. Không dùng mật độ.
:::

::: exercise exr:rcfb-normal-cone {level=3}
1. Tìm một tập $1$-khả trường compact $E \subset \mathbb{R}^2$ có độ dài dương hữu hạn với tính chất sau. Với hầu hết mọi $x \in E$, mọi $\varepsilon > 0$ và mọi $r > 0$, có một điểm $y \in E \cap B(x, r)$, $y \ne x$, sao cho $|P_T(y - x)| \le \varepsilon |P_{T^\perp}(y - x)|$, trong đó $T = T_xE$.
2. Chứng minh rằng một continuum có độ dài dương hữu hạn không bao giờ có tính chất này.
:::

::: exercise exr:rcfb-density-set {level=3}
Cho $E$ là một tập compact $1$-khả trường trong mặt phẳng có độ dài hữu hạn. Cho $D(E)$ là tập mọi $x \in E$ mà tại đó mật độ $\Theta^1(\mathcal{H}^1 \llcorner E, x)$ không tồn tại hoặc khác $1$. Chứng minh rằng $D(E)$ là một tập có độ đo không. Tìm một $E$ mà $D(E)$ không đếm được. Để làm điều này, hãy xét đồ thị của $x \mapsto d(x, C)$ trên $[0, 1]$.
:::

::: exercise exr:rcfb-lean {level=3 lean=true}
Trong Lean với Mathlib, cho `f : X → Y` là Lipschitz với hằng số `K` giữa hai không gian mêtric, và cho `s` là một tập con của `X`. Chứng minh rằng `f '' s` có độ đo Hausdorff `0` trong mỗi số chiều `d` lớn hơn `dimH s`. Sau đó chứng minh `dimH (f '' s) ≤ dimH s`, không dùng định lý của thư viện nói điều này.
:::

::: exercise exr:rcfb-inner {level=4 source=eilenbergharrold1943}
Cho $E$ là một continuum có độ dài hữu hạn. Với $x \ne y$ trong $E$, gọi $d_E(x, y)$ là hằng số nhỏ nhất $\ell$ của @lem:rcfb-arcs, và đặt $d_E(x, x) = 0$.

1. Chứng minh rằng $d_E$ là một mêtric trên $E$ và $|x - y| \le d_E(x, y)$.
2. Chứng minh rằng $d_E(x_j, x) \to 0$ khi và chỉ khi $|x_j - x| \to 0$, với $x_j, x \in E$.
3. Chứng minh rằng hai điểm $x \ne y$ bất kỳ được nối bằng một đường cong $\gamma \colon [0, 1] \to E$ sao cho $d_E(\gamma(s), \gamma(t)) = |s - t| \, d_E(x, y)$ với mọi $s, t$.
:::

## Cùng trao đổi

1. Một người bạn nói: “Một tập có độ dài hữu hạn là một đường cong thiếu một số điểm.” Hai ví dụ nào của chương này trả lời điều đó?
2. Bạn thấy một bức ảnh của một tập trong mặt phẳng, với một số hữu hạn điểm ảnh. Bạn có thể biết tập đó có khả trường hay không? Các số beta có thể nói lên điều gì?
3. Chứng minh nào của chương này cho thấy rõ nhất vì sao các tỉ lệ phải được phép phụ thuộc vào điểm?

Dự án: lấy đường viền của một bờ biển hoặc một chiếc lá từ một bức ảnh dưới dạng một tập các điểm. Tính các tổng theo mức của @sec:rcfb-computing với một vài $k$, và so sánh chúng với các tổng của một đường tròn và của $F$.
