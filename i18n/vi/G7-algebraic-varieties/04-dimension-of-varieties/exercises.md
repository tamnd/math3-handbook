---
title: "Bài tập"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/exercises.md
source_hash: "b75237a4"
translator: agent
reviewed_by: ""
---

Như mọi khi trong cuốn sách này, $k$ là một trường đóng đại số.

::: exercise exr:vdim-axes {level=1}
Cho $X = V(xy, yz, zx) \subseteq \mathbb{A}^3$. Tìm các thành phần và số chiều của $X$. Sau đó tìm hai đa thức có tập không điểm chung là $X$.
:::

::: exercise exr:vdim-sl {level=1}
Tìm số chiều của nhóm $\mathrm{SL}_n(k)$, với tư cách một tập con đóng của $\mathbb{A}^{n^2}$.
:::

::: exercise exr:vdim-conics {level=1}
Các đường conic $V(F) \subseteq \mathbb{P}^2$, với $F \ne 0$ bậc $2$ sai khác một nhân tử hằng, lập thành một $\mathbb{P}^5$. Chứng tỏ rằng các đường conic đi qua hai điểm cho trước lập thành một không gian con tuyến tính của $\mathbb{P}^5$ này, và tìm số chiều của nó.
:::

::: exercise exr:vdim-cusp {level=1}
Cho $C = V(y^2 - x^3) \subseteq \mathbb{A}^2$. Chứng tỏ rằng hai ánh xạ $C \to \mathbb{A}^1$ cho bởi $x$ và bởi $y$ là các cấu xạ hữu hạn. Thớ trên $0$ có bao nhiêu điểm, và thớ trên $1$ có bao nhiêu điểm, trong mọi đặc số?
:::

::: exercise exr:vdim-proper-subset {level=2}
1. Cho $X$ là một đa tạp tựa xạ ảnh bất khả quy và $Y \subsetneq X$ là một tập con đóng. Chứng minh rằng $\dim Y < \dim X$.
2. Cho một ví dụ về một $X$ khả quy mà điều này sai.
:::

::: exercise exr:vdim-product {level=2}
Chứng minh công thức $\dim(X \times Y) = \dim X + \dim Y$ của @prop:vdim-product cho các đa tạp tựa xạ ảnh khác rỗng $X$ và $Y$.
:::

::: exercise exr:vdim-curve-finite {level=2}
Cho $X$ là một đường cong xạ ảnh bất khả quy và $\varphi : X \to Y$ là một cấu xạ không hằng đến một đa tạp tựa xạ ảnh. Chứng minh rằng $\varphi$ là một cấu xạ hữu hạn và $\varphi(X)$ là một đường cong đóng bất khả quy trong $Y$.
:::

::: exercise exr:vdim-plane-to-line {level=2}
Cho $n \ge 2$. Chứng minh rằng mọi cấu xạ $\mathbb{P}^n \to \mathbb{P}^1$ là hằng.
:::

::: exercise exr:vdim-two-surfaces {level=2}
1. Tìm hai mặt bất khả quy trong $\mathbb{A}^4$ có đúng một điểm chung. So sánh với @thm:vdim-intersection.
2. Đa tạp $Q = V(xw - yz) \subseteq \mathbb{A}^4$ có số chiều $3$. Chứng tỏ rằng nó chứa các mặt phẳng $x = y = 0$ và $z = w = 0$. Suy ra rằng phần 1 của @thm:vdim-intersection trở thành sai nếu thay $\mathbb{A}^4$ bằng $Q$.
:::

::: exercise exr:vdim-codimension-one {level=3}
Cho $n \ge 1$, và cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh có số chiều thuần $n - 1$. Chứng minh rằng $X$ là một siêu mặt, và rằng iđêan $I(X)$ được sinh bởi một dạng.
:::

::: exercise exr:vdim-semicontinuous {level=3}
Chứng minh @cor:vdim-semicontinuous. *Gợi ý:* với phần 1 hãy đưa về $X$ bất khả quy và $\varphi$ trội, và dùng quy nạp theo $\dim X$.
:::

::: exercise exr:vdim-nilpotent {level=3}
Cho $N \subseteq \mathbb{A}^{n^2}$ là tập các ma trận lũy linh $n \times n$. Chứng minh rằng $N$ là một đa tạp bất khả quy có số chiều $n^2 - n$. *Gợi ý:* tìm $n$ phương trình cho $N$. Sau đó dùng việc mỗi ma trận lũy linh có dạng $gug^{-1}$ với $g$ khả nghịch và $u$ là tam giác trên ngặt.
:::

::: exercise exr:vdim-linear-subspace {level=3}
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh khác rỗng có số chiều $r$.

1. Chứng minh bằng các siêu phẳng, không dùng @thm:vdim-projection, rằng có một không gian con tuyến tính có số chiều $n - r - 1$ không gặp $X$. (Tập rỗng có số chiều $-1$.)
2. Chứng minh rằng mọi không gian con tuyến tính có số chiều ít nhất $n - r$ đều gặp $X$.
3. Coi các danh sách $(L_0, \dots, L_r)$ gồm $r + 1$ dạng tuyến tính là các điểm của $\mathbb{A}^{(r + 1)(n + 1)}$. Chứng minh rằng các danh sách không có không điểm chung trong $X$ lập thành một tập mở khác rỗng.
:::

::: exercise exr:vdim-two-quadrics {level=3}
Chứng minh rằng đường bậc ba xoắn $C \subseteq \mathbb{P}^3$ không là tập không điểm chung của hai dạng bậc hai. *Gợi ý:* tìm mọi dạng bậc hai triệt tiêu trên $C$. Viết chúng dưới dạng các định thức $3 \times 3$ với các hàng $(c_1, c_2, c_3)$, $(x, y, z)$ và $(y, z, w)$, trong đó các $c_i$ là các hằng số.
:::

::: exercise exr:vdim-lang-weil {level=4 source=langweil1954}
Cho $k$ là một bao đóng đại số của $\mathbb{F}_q$, và cho $X \subseteq \mathbb{A}^n$ là một tập không điểm khác rỗng của các đa thức với các hệ số trong $\mathbb{F}_q$, có số chiều $r$.

1. Chứng minh rằng có một hằng số $c$ với $\lvert X(\mathbb{F}_{q^m}) \rvert \le c\, q^{mr}$ với mọi $m \ge 1$.
2. Giả sử mỗi thành phần của $X$ là tập không điểm của các đa thức với các hệ số trong $\mathbb{F}_q$, và đúng $l$ thành phần có số chiều $r$. Dùng định lý Lang và Weil @eq:vdim-lang-weil, không chứng minh, để chứng tỏ rằng $\lvert X(\mathbb{F}_{q^m}) \rvert = l\,q^{mr} + R_m$ với $\lvert R_m \rvert \le c'\, q^{m(r - 1/2)}$ với một hằng số $c'$.
3. Cho $q = 3$ và $X = V(x^2 + y^2) \subseteq \mathbb{A}^2$. Tìm $\lvert X(\mathbb{F}_{3^m}) \rvert$ với mọi $m$. Giả thiết nào của @eq:vdim-lang-weil không đúng, mặc dù $x^2 + y^2$ bất khả quy trên $\mathbb{F}_3$?
:::

::: exercise exr:vdim-n-hypersurfaces {level=4 source=eisenbudevans1973}
Cho $n \ge 1$. Chứng minh định lý Eisenbud và Evans cho không gian xạ ảnh: mọi đa tạp xạ ảnh khác rỗng $X \subseteq \mathbb{P}^n$ là tập không điểm chung của $n$ dạng. (Cho phép dạng $0$.) Bạn có thể dùng các bước sau.

1. Cho $p = [0 : \dots : 0 : 1] \in X$, và cho $\pi$ là phép chiếu từ $p$. Với một tập đóng $B \subseteq \mathbb{P}^{n - 1}$ cho $C_B = \{ p \} \cup \pi^{-1}(B)$. Chứng tỏ rằng chỉ cần chứng minh khẳng định: *có $\dim B + 1$ dạng trong $I(X)$ mà các không điểm chung trong $C_B$ là các điểm của $X \cap C_B$.*
2. Cho $B$ bất khả quy. Coi các dạng của $I(X)$ là các đa thức theo $x_n$ với các hệ số theo môđun $I(B)$. Chứng tỏ rằng một dạng $g \in I(X)$ là đủ bên ngoài $C_{B'}$, với một tập đóng $B' \subsetneq B$.
3. Mở rộng bước 2 cho $B$ khả quy, và chứng minh khẳng định bằng quy nạp theo $\dim B$.
:::

::: exercise exr:vdim-monomials {level=2 compute=true}
Với $n \ge 2$ cho $P_n \subseteq \mathbb{A}^n$ là tập không điểm của các đơn thức $x_1x_2, x_2x_3, \dots, x_{n - 1}x_n$.

1. Dùng @alg:vdim-monomial để tìm $\dim P_n$ với $n = 2, \dots, 6$, và đếm các điểm của $P_n$ trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$ bằng một danh sách mọi điểm.
2. Cho $N_n(q)$ là số điểm của $P_n$ trên $\mathbb{F}_q$. Tìm một hệ thức truy hồi cho $N_n(q)$ và chứng minh nó. Tính $N_n(q)$ dưới dạng một đa thức theo $q$ với $n \le 6$, và so sánh bậc và hệ số cao nhất của nó với $P_n$.
:::

::: exercise exr:vdim-lean {level=2 lean=true}
Trong Mathlib `topologicalKrullDim X` là cận trên đúng của độ dài của các xích gồm các tập con đóng bất khả quy của một không gian tôpô `X`. Chứng minh rằng một không gian con không bao giờ có số chiều lớn hơn không gian. Bổ đề `Topology.IsInducing.topologicalKrullDim_le` xử lý các ánh xạ cảm sinh tôpô.

```lean
import Mathlib.Topology.KrullDimension

example {X : Type*} [TopologicalSpace X] (Y : Set X) :
    topologicalKrullDim Y ≤ topologicalKrullDim X := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao các không điểm chung của hai phương trình trong không gian có thể chứa một mặt phẳng, mặc dù mỗi phương trình riêng nó mô tả một mặt.
- Thảo luận với nhóm của bạn: ánh xạ $(x, y) \mapsto (x, xy)$ co một đường thẳng về một điểm. Bạn biết những ánh xạ nào khác giữa các mặt có một thớ quá lớn, và các điểm như vậy có thể nằm ở đâu trong đích?
- Dạy lại ý chính bằng lời của bạn: làm sao ta có thể tìm số chiều của một tập ma trận mà không giải một phương trình nào cho các phần tử của chúng?
- Dự án: đếm các không điểm của ba hệ phương trình do bạn chọn trên $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_5$ và $\mathbb{F}_7$ bằng một chương trình. Vẽ lôgarit của số các không điểm theo $\log q$, đọc một số chiều từ mỗi độ dốc, và so sánh nó với một chứng minh.
