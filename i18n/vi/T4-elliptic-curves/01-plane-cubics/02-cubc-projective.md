---
title: Mặt phẳng xạ ảnh trên một trường
source: content/T4-elliptic-curves/01-plane-cubics/02-cubc-projective.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Để tìm điểm thứ ba của $x = 3$ trên $y^2 = x^3 - 2$, ta thêm một điểm ở vô cực cho mỗi phương của các đường thẳng, trên mọi trường.

## Các đường thẳng qua gốc tọa độ

A1 đã mô tả một điểm $(x, y)$ bằng tọa độ thuần nhất $(x, y, 1)$, sai khác một thừa số (@def:homogeneous-coordinates). Ý tưởng mới là lấy mọi đường thẳng qua gốc tọa độ của $K^3$ làm điểm, kể cả các đường thẳng nằm trong mặt phẳng $z = 0$.

::: definition def:cubc-projective-plane (Mặt phẳng xạ ảnh)
Cho $K$ là một trường. **Mặt phẳng xạ ảnh trên một trường** $K$ là tập $\mathbb{P}^2(K)$ gồm các không gian con số chiều 1 của $K^3$. Không gian con sinh bởi một vectơ khác không $p = (x, y, z)$ được viết là $[p] = [x : y : z]$, và $x$, $y$, $z$ là các tọa độ thuần nhất của nó. Một đường thẳng của $\mathbb{P}^2(K)$ là tập các điểm nằm trong một không gian con số chiều 2 của $K^3$, tức là tập các $[x : y : z]$ với $aX + bY + cZ = 0$ cho một $(a, b, c) \neq (0, 0, 0)$ nào đó.
:::

Vậy $[x : y : z] = [\lambda x : \lambda y : \lambda z]$ với $\lambda \neq 0$, và $[0 : 0 : 0]$ không phải là một điểm. Đường thẳng xạ ảnh $\mathbb{P}^1(K)$ là tập các không gian con số chiều 1 của $K^2$, với các điểm $[s : t]$.

Hai điểm phân biệt $[p]$ và $[q]$ sinh ra một không gian con số chiều 2, nên chúng nằm trên đúng một đường thẳng, với các điểm $[sp + tq]$ cho $[s : t] \in \mathbb{P}^1(K)$. Hai không gian con số chiều 2 phân biệt của $K^3$ giao nhau theo số chiều $2 + 2 - 3 = 1$, nên hai đường thẳng phân biệt cắt nhau tại đúng một điểm.

## Mặt phẳng afin và đường thẳng ở vô cực

Một điểm $[x : y : z]$ với $z \neq 0$ bằng $[x/z : y/z : 1]$. Vậy $(x, y) \mapsto [x : y : 1]$ là một song ánh từ $K^2$ lên các điểm có $z \neq 0$, tức là bản đồ afin, mà ta đồng nhất với $K^2$. Các điểm còn lại tạo thành đường thẳng $Z = 0$, đường thẳng ở vô cực, và các điểm $[x : y : 0]$ của nó là các điểm ở vô cực (@fig:cubc-chart).

::: figure fig:cubc-chart {fig=t4-cubc-chart width=0.8}
Một lát cắt của $\mathbb{R}^3$ bởi mặt phẳng $y = 0$. Mỗi đường thẳng qua gốc tọa độ là một điểm của mặt phẳng xạ ảnh. Một đường thẳng không nằm ngang cắt bản đồ $z = 1$ tại một điểm, chẳng hạn $[1 : 0 : 2] = (1/2, 0)$ và $[-3 : 0 : 2] = (-3/2, 0)$. Đường thẳng nằm ngang $z = 0$ không cắt bản đồ ở đâu cả: nó là điểm $[1 : 0 : 0]$ ở vô cực. Đường tròn đơn vị cắt mỗi đường thẳng tại hai điểm đối nhau.
:::

Đường thẳng afin $ax + by + c = 0$ trở thành $aX + bY + cZ = 0$, với một điểm ở vô cực là $[b : -a : 0]$. Điểm này chỉ phụ thuộc vào phương của đường thẳng, nên các đường thẳng song song cắt nhau ở vô cực. Mọi đường thẳng đứng đều đi qua $[0 : 1 : 0]$.

## Các mặt phẳng hữu hạn

Mỗi điểm có đúng một đại diện $[x : y : 1]$, $[x : 1 : 0]$ hoặc $[1 : 0 : 0]$: hãy chia cho tọa độ khác không cuối cùng.

::: proposition prop:cubc-fp-plane (Mặt phẳng trên trường có hai phần tử)
Mặt phẳng xạ ảnh $\mathbb{P}^2(\mathbb{F}_2)$ có bảy điểm và bảy đường thẳng. Mỗi đường thẳng có ba điểm, và mỗi điểm nằm trên ba đường thẳng.
:::

::: proof
Vô hướng khác không duy nhất là 1, nên các điểm là $2^3 - 1 = 7$ vectơ khác không, và các đường thẳng là bảy bộ $(a, b, c)$ khác không. Một đường thẳng là một mặt phẳng, với $2^2 - 1 = 3$ vectơ khác không. Các đường thẳng qua $[p]$ là các bộ $(a, b, c)$ khác không trong mặt phẳng $ap_1 + bp_2 + cp_3 = 0$, có ba bộ như vậy.
:::

Đường thẳng qua $[p]$ và $[q]$ có các điểm $[p]$, $[q]$ và $[p + q]$ (@fig:cubc-fano). Trên $\mathbb{F}_q$, mặt phẳng có $q^2 + q + 1$ điểm (@exr:cubc-pq-count).

::: figure fig:cubc-fano {fig=t4-cubc-fano width=0.6}
Bảy điểm và bảy đường thẳng của $\mathbb{P}^2(\mathbb{F}_2)$. Sáu đường thẳng được vẽ thẳng. Đường thứ bảy, $X + Y + Z = 0$, là đường tròn qua $[1 : 1 : 0]$, $[0 : 1 : 1]$ và $[1 : 0 : 1]$. Đường thẳng ở vô cực $Z = 0$ chứa $[1 : 0 : 0]$, $[0 : 1 : 0]$ và $[1 : 1 : 0]$.
:::

## Đa thức thuần nhất và đường cong

::: definition def:cubc-projective-curve (Đường cong phẳng xạ ảnh)
Một **đa thức thuần nhất** bậc $d$ trong $K[X, Y, Z]$ là một tổng khác không của các đơn thức $cX^iY^jZ^k$ với $i + j + k = d$. Một **đường cong phẳng xạ ảnh** $C$ bậc $d \geq 1$ trên $K$ được cho bởi một đa thức thuần nhất $F$ bậc $d$, xét sai khác một thừa số khác không trong $K$. Với một trường $L$ chứa $K$, các điểm của $C$ trên $L$ tạo thành tập $C(L)$ gồm các $[x : y : z] \in \mathbb{P}^2(L)$ với $F(x, y, z) = 0$. Một đường cong bậc 1 là một đường thẳng, một đường cong bậc 2 là một conic, và một đường cong bậc 3 là một **đường bậc ba phẳng**.
:::

Điều kiện $F(x, y, z) = 0$ không phụ thuộc vào cách chọn tọa độ, vì $F(\lambda x, \lambda y, \lambda z) = \lambda^d F(x, y, z)$. Ta viết $C : F = 0$.

Một phương trình afin $f(x, y) = 0$ bậc $d$ cho đa thức thuần nhất $F(X, Y, Z) = Z^d f(X/Z, Y/Z)$, và ngược lại $f(x, y) = F(x, y, 1)$. Các điểm ở vô cực của $C$ là các $[x : y : 0]$ với $F(x, y, 0) = 0$.

::: example ex:cubc-weierstrass-infinity (Điểm ở vô cực của một đường bậc ba Weierstrass)
Một *đường bậc ba Weierstrass* là một đường cong $y^2 = x^3 + ax + b$. Nó có dạng thuần nhất $Y^2Z = X^3 + aXZ^2 + bZ^3$. Tại $Z = 0$, phương trình nói rằng $X^3 = 0$, nên điểm ở vô cực duy nhất là $[0 : 1 : 0]$, mà ta gọi là $O$. Nó nằm trên mọi đường thẳng đứng, nên $x = 3$ cắt $y^2 = x^3 - 2$ tại $(3, \pm 5)$ và $O$.
:::

Điều tương tự đúng với mọi phương trình $y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6$.

## Các điểm trên một trường hữu hạn

::: algorithm alg:cubc-proj (Các điểm của một đường cong trên một trường nguyên tố)
1. đầu vào: một đa thức thuần nhất $F$ và một số nguyên tố $p$
2. liệt kê các điểm của $\mathbb{P}^2(\mathbb{F}_p)$: $[x : y : 1]$ với $x, y \in \mathbb{F}_p$, rồi $[x : 1 : 0]$ với $x \in \mathbb{F}_p$, rồi $[1 : 0 : 0]$
3. với mỗi điểm $[x : y : z]$ trong danh sách:
4. | nếu $F(x, y, z) = 0$ trong $\mathbb{F}_p$ thì xuất $[x : y : z]$
:::

Hàm `CurvePoints` của gói `examples/T4/cubic` làm việc này.

::: example ex:cubc-f5-points (Sáu điểm trên trường có năm phần tử)
Trên $\mathbb{F}_5$, các số chính phương là $0$, $1$ và $4$, và $x^3 + 1$ nhận các giá trị $1, 2, 4, 3, 0$ tại $x = 0, \ldots, 4$. Vậy $y^2 = x^3 + 1$ có các điểm $(0, 1)$, $(0, 4)$, $(2, 2)$, $(2, 3)$, $(4, 0)$ và $O$, đúng như phép thử của gói tìm được.
:::

::: check chk:cubc-projective
1. Những điểm nào trong $[2 : 4 : 6]$, $[1 : 2 : 3]$, $[-1 : -2 : 3]$ và $[1/3 : 2/3 : 1]$ là cùng một điểm của $\mathbb{P}^2(\mathbb{Q})$?
2. Tìm điểm ở vô cực của đường thẳng $2x - 3y + 1 = 0$, và điểm mà các đường thẳng $x - y = 0$ và $x - y + 1 = 0$ cắt nhau.
3. Viết dạng thuần nhất của $y^2 = x^3 - x$, và tìm các điểm ở vô cực của nó.
:::
