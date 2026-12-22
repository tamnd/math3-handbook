---
title: "Bài tập"
source: content/G7-algebraic-varieties/02-projective-varieties/exercises.md
source_hash: "51b86bfb"
translator: agent
reviewed_by: ""
---

::: exercise exr:pvar-hyperbola-infinity {level=1}
Tìm các điểm ở vô cực của hypebol $x^2 - y^2 = 1$ trên $k$. Có bao nhiêu điểm như vậy trong đặc số $2$?
:::

::: exercise exr:pvar-parabola-tangent {level=1}
Viết bao đóng xạ ảnh của $y = x^2$ trong $\mathbb{P}^2$, và tìm mọi điểm chung của bao đóng với đường thẳng ở vô cực. Chứng tỏ rằng trong mảnh $y \ne 0$ đường thẳng ở vô cực là tiếp tuyến của đường cong tại điểm ở vô cực của nó.
:::

::: exercise exr:pvar-space-f3 {level=1}
$\mathbb{P}^3(\mathbb{F}_3)$ có bao nhiêu điểm? Bao nhiêu điểm trong số đó nằm trong một mặt phẳng cho trước, và có bao nhiêu đường thẳng đi qua một điểm cho trước?
:::

::: exercise exr:pvar-rank-xyz {level=1}
Tìm hạng của $xy + yz + zx$ trên $\mathbb{C}$. Dạng này có là một tích của hai dạng tuyến tính không?
:::

::: exercise exr:pvar-homogeneous-ideal {level=2}
Chứng minh rằng một iđêan $J$ của $S = k[x_0, \dots, x_n]$ là thuần nhất khi và chỉ khi nó được sinh bởi các dạng. Sau đó quyết định xem $(x + y^2, \, x - y^2)$ có thuần nhất không khi $\operatorname{char} k \ne 2$, và khi $\operatorname{char} k = 2$.
:::

::: exercise exr:pvar-ideal-homogeneous {level=2}
1. Cho $K$ là một trường vô hạn và $X \subseteq \mathbb{P}^n(K)$. Chứng minh rằng iđêan $I(X)$ gồm các đa thức triệt tiêu tại mọi vectơ tọa độ của các điểm của $X$ là thuần nhất.
2. Cho $K = \mathbb{F}_2$ và $X = \{ [1 : 0] \}$ trong $\mathbb{P}^1(\mathbb{F}_2)$. Chứng tỏ rằng $I(X)$ không thuần nhất.
:::

::: exercise exr:pvar-linear {level=2}
Chứng minh phần 2 của @prop:pvar-linear. Đường thẳng này chứa những điểm nào của $L$ và $M$?
:::

::: exercise exr:pvar-irreducible-cone {level=2}
Cho $X$ là một đa tạp xạ ảnh khác rỗng. Chứng minh rằng các điều sau là tương đương: $X$ là bất khả quy, nón afin $C(X)$ là bất khả quy, và $I(X)$ là một iđêan nguyên tố.
:::

::: exercise exr:pvar-closure-irreducible {level=2}
1. Chứng minh rằng bao đóng xạ ảnh của một đa tạp afin bất khả quy là bất khả quy.
2. Cho $X \subseteq \mathbb{A}^n$ là một đa tạp afin với các thành phần bất khả quy $X_1, \dots, X_r$. Chứng minh rằng các thành phần bất khả quy của $\overline{X}$ là $\overline{X_1}, \dots, \overline{X_r}$, và không thành phần nào trong số chúng nằm trong $H_\infty$.
:::

::: exercise exr:pvar-cubic-ideal {level=3}
Cho $C$ là đường bậc ba xoắn, và cho $Q_1, Q_2, Q_3$ là các dạng của @eq:pvar-three-quadrics.

1. Chứng tỏ rằng modulo $(Q_1, Q_2, Q_3)$ mọi đơn thức bằng một đơn thức $x_0^ax_3^b$, $x_0^ax_1x_3^b$ hoặc $x_0^ax_2x_3^b$.
2. Chứng minh rằng $I(C) = (Q_1, Q_2, Q_3)$.
3. Chứng minh rằng $I(C)$ là nguyên tố.
:::

::: exercise exr:pvar-frames {level=3}
1. Cho $p_0, \dots, p_{n + 1}$ là $n + 2$ điểm của $\mathbb{P}^n$ ở vị trí tổng quát tuyến tính. Chứng tỏ rằng một ánh xạ xạ ảnh giữ cố định mỗi $p_i$ là ánh xạ đồng nhất. Suy ra rằng ánh xạ của @prop:pvar-frames là duy nhất.
2. Đếm các danh sách gồm bốn điểm của $\mathbb{P}^2(\mathbb{F}_q)$ mà không có ba điểm nào nằm trên một đường thẳng. Dùng phần 1 để tìm số phần tử của $\mathrm{PGL}_3(\mathbb{F}_q)$.
:::

::: exercise exr:pvar-char-two {level=3}
Cho $\operatorname{char} k = 2$, và cho $X$ là đường conic $x^2 + yz = 0$ trong $\mathbb{P}^2$.

1. Chứng tỏ rằng mọi đường thẳng đi qua $p = [1 : 0 : 0]$ gặp $X$ tại đúng một điểm.
2. Chứng tỏ rằng nếu $\operatorname{char} k \ne 2$ thì với mọi đường conic hạng $3$, không có điểm $p$ nào của mặt phẳng có tính chất này.
:::

::: exercise exr:pvar-transversals {level=3}
Cho $L_1, L_2, L_3$ là ba đường thẳng trong $\mathbb{P}^3$, hai đường bất kỳ trong số chúng chéo nhau. Chứng minh rằng các đường thẳng gặp cả ba đường này đôi một chéo nhau, rằng có đúng một đường trong số chúng đi qua mỗi điểm của $L_1$, và rằng hợp của chúng là một mặt bậc hai hạng $4$ khi $\operatorname{char} k \ne 2$.
:::

::: exercise exr:pvar-four-points {level=3}
Cho $X$ là một tập gồm bốn điểm của $\mathbb{P}^2$, không có ba điểm nào trong số chúng nằm trên một đường thẳng. Chứng minh rằng $I(X)$ được sinh bởi hai dạng bậc $2$.
:::

::: exercise exr:pvar-pappus {level=4 source=hartshorne1967}
Cho $D$ là một *vành chia*: một vành trong đó $1 \ne 0$ và mọi phần tử khác không có nghịch đảo, nhưng không giả thiết $ab = ba$. Các điểm và các đường thẳng của mặt phẳng $\mathbb{P}^2(D)$ là các không gian con trái của $D^3$ có số chiều $1$ và $2$. *Định lý Pappus* là phát biểu sau: nếu $A_1, A_2, A_3$ là các điểm khác nhau trên một đường thẳng $\ell$ và $B_1, B_2, B_3$ là các điểm khác nhau trên một đường thẳng khác $m$, tất cả đều khác $\ell \cap m$, thì ba điểm
$$ A_1B_2 \cap A_2B_1 , \qquad A_2B_3 \cap A_3B_2 , \qquad A_1B_3 \cap A_3B_1 $$
nằm trên một đường thẳng. Chứng minh rằng định lý Pappus đúng trong $\mathbb{P}^2(D)$ khi và chỉ khi $D$ giao hoán. Bạn có thể dùng rằng các đường thẳng và các điểm của $\mathbb{P}^2(D)$ tuân theo công thức số chiều, và rằng các ma trận khả nghịch tác động bởi $v \mapsto vM$ trên các vectơ hàng.
:::

::: exercise exr:pvar-rational-normal-curve {level=4 source=harris1992}
Cho $n \ge 2$. Một *đường cong hữu tỉ chuẩn tắc* trong $\mathbb{P}^n$ là ảnh của $[s : t] \mapsto [F_0(s, t) : \dots : F_n(s, t)]$, trong đó $F_0, \dots, F_n$ là một cơ sở của các dạng bậc $n$ theo $s$ và $t$. Với $n = 2$ và $n = 3$ đó là các đường conic hạng $3$ (khi $\operatorname{char} k \ne 2$) và các đường bậc ba xoắn. Chứng minh rằng qua $n + 3$ điểm của $\mathbb{P}^n$ ở vị trí tổng quát tuyến tính có đúng một đường cong hữu tỉ chuẩn tắc.
:::

::: exercise exr:pvar-conics-f5 {level=2 compute=true}
Viết một chương trình chạy qua mọi đường conic trên $\mathbb{F}_5$, tức là mọi điểm của $\mathbb{P}^5(\mathbb{F}_5)$, và sắp xếp chúng theo hạng và số điểm. Sau đó tính bằng tay số các đường conic hạng $1$ và hạng $2$, và so sánh.
:::

::: exercise exr:pvar-homogenize-product {level=2 lean=true}
1. Chứng minh phần 3 của @lem:pvar-homogenization: với $f$ và $g$ khác không trong $k[x_1, \dots, x_n]$ ta có $(fg)^{\mathrm{h}} = f^{\mathrm{h}}g^{\mathrm{h}}$.
2. Với một biến, `Polynomial.homogenize` trong Mathlib nhận một đa thức và một bậc, và cho một dạng theo hai biến. Chứng minh quy tắc này trong Lean, cả cho đa thức không.

```lean
import Mathlib

open Polynomial

example {k : Type*} [Field k] (f g : k[X]) :
    (f * g).homogenize (f * g).natDegree =
      f.homogenize f.natDegree * g.homogenize g.natDegree := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn hai đường thẳng song song gặp nhau như thế nào trong mặt phẳng xạ ảnh.
- Thảo luận: một elip, một parabol và một hypebol là cùng một đường conic trong $\mathbb{P}^2$, sai khác các tọa độ. Ta mất gì, và ta được gì?
- Dạy lại ý chính: vì sao ta cần các phương trình thuần nhất?
- Dự án: vẽ một đường cong bậc ba trong ba mảnh afin của $\mathbb{P}^2$, và để một người đọc khác tìm các điểm thuộc về nhau.
