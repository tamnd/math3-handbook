---
title: Tọa độ thuần nhất
source: content/G2-classical-geometry/08-projective-plane/02-rpp-homogeneous.md
source_hash: "50125ac1"
translator: agent
reviewed_by: ""
---

Mô hình các đường thẳng qua gốc dùng được cho mọi không gian vectơ trên mọi trường. Cho $F$ là một [[field|trường]] và $V$ là một [[vector-space|không gian vectơ]] trên $F$ có [[dimension|số chiều]] hữu hạn.

::: definition def:rpp-projective-space (Không gian xạ ảnh)
**Không gian xạ ảnh** $\mathbf{P}(V)$ là tập các không gian con có số chiều $1$ của $V$. Các điểm của nó là các không gian con này. Các đường thẳng của nó là các không gian con có số chiều $2$, và một điểm nằm trên một đường thẳng khi nó được chứa trong đường thẳng đó. Nếu $V$ có số chiều $n + 1$, thì $\mathbf{P}(V)$ có số chiều $n$, và $\mathbf{P}^n(F)$ là $\mathbf{P}(F^{n+1})$.
:::

::: lean def:rpp-projective-space
:::

Một điểm của $\mathbf{P}^2(F)$ là tập các bội $\lambda v$ của một vectơ khác không $v = (x, y, z)$. Ta viết nó là $[x : y : z]$. Đây là tọa độ thuần nhất của A1 (@def:homogeneous-coordinates), nay trên một trường bất kỳ. Chúng được xác định sai khác một thừa số chung: $[x : y : z] = [\lambda x : \lambda y : \lambda z]$ với mỗi $\lambda \ne 0$, và $[0 : 0 : 0]$ không phải là một điểm. Mặt phẳng xạ ảnh thực $\mathbb{RP}^2$ là $\mathbf{P}^2(\mathbb{R})$, mô hình của @sec:rpp-perspective.

## Đường thẳng như điểm của không gian đối ngẫu

Một không gian con có số chiều $2$ của $F^3$ là tập nghiệm của một phương trình $ax + by + cz = 0$, với $(a, b, c) \ne 0$. Hai phương trình cho cùng một không gian con khi và chỉ khi phương trình này là một bội của phương trình kia. Vậy một đường thẳng của $\mathbf{P}^2(F)$ cũng có tọa độ thuần nhất $[a : b : c]$, và điểm $[x : y : z]$ nằm trên đường thẳng $[a : b : c]$ khi
$$ax + by + cz = 0.$$
Điều kiện này đối xứng: các đường thẳng của $\mathbf{P}^2(F)$ tạo thành một mặt phẳng xạ ảnh thứ hai, gồm các điểm của không gian đối ngẫu của $F^3$. @sec:rpp-duality quay lại tính đối xứng này.

Tích có hướng của A1 (@def:cross-product) được định nghĩa trên mỗi trường bằng cùng công thức. Các quy tắc của nó trong @prop:cross-rules là các đồng nhất thức đa thức, nên chúng đúng trên mỗi trường. Nói riêng, $u \cdot (u \times v) = v \cdot (u \times v) = 0$, và $u \times v = 0$ khi và chỉ khi $u$ và $v$ phụ thuộc tuyến tính. Sự kiện thứ hai đúng trên mỗi trường. Nếu $u \ne 0$, chẳng hạn $u_1 \ne 0$, và $u \times v = 0$, thì $v = (v_1 / u_1) u$ theo ba phương trình $u_i v_j = u_j v_i$.

::: theorem thm:rpp-join-meet (Đường nối và giao điểm) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $P = [u]$ và $Q = [v]$ là hai điểm phân biệt của $\mathbf{P}^2(F)$. Đường thẳng qua $P$ và $Q$ là $[u \times v]$. Tương tự, điểm chung của hai đường thẳng phân biệt $[l]$ và $[m]$ là $[l \times m]$.
:::

::: proof
Vì $P \ne Q$, các vectơ $u$ và $v$ độc lập tuyến tính, nên $u \times v \ne 0$. Nó trực giao với $u$ và với $v$, nên đường thẳng $[u \times v]$ chứa $P$ và $Q$. Không gian con sinh bởi $u$ và $v$ có số chiều $2$, nên nó là đường thẳng duy nhất qua $P$ và $Q$. Khẳng định thứ hai là cùng phép tính với vai trò được đổi cho nhau: $[l \times m]$ nằm trên cả hai đường thẳng, và hai không gian con phân biệt có số chiều $2$ của $F^3$ gặp nhau theo một không gian con có số chiều đúng bằng $1$.
:::

::: example ex:rpp-join-meet (Một đường nối và một giao điểm)
Đường thẳng qua $[1 : 0 : 1]$ và $[0 : 1 : 1]$ là $[1 : 0 : 1] \times [0 : 1 : 1] = [-1 : -1 : 1]$, đường thẳng $x + y = z$. Trong bản đồ $z = 1$, nó là $x + y = 1$. Các đường thẳng $y = 0$ và $y = z$, tức là $[0 : 1 : 0]$ và $[0 : 1 : -1]$, gặp nhau tại $[0 : 1 : 0] \times [0 : 1 : -1] = [-1 : 0 : 0] = [1 : 0 : 0]$. Hai đường thẳng song song trong bản đồ, và chúng gặp nhau tại điểm ở vô cực của các đường thẳng nằm ngang.
:::

::: theorem thm:rpp-collinear-det (Các điểm thẳng hàng) {lean="none: thư viện này chưa phát biểu kết quả này"}
Ba điểm $[u]$, $[v]$, $[w]$ của $\mathbf{P}^2(F)$ nằm trên một đường thẳng khi và chỉ khi [[determinant|định thức]] với các hàng $u$, $v$, $w$ bằng $0$. Một cách đối ngẫu, ba đường thẳng $[l]$, $[m]$, $[n]$ đi qua một điểm khi và chỉ khi định thức với các hàng $l$, $m$, $n$ bằng $0$.
:::

::: proof
Định thức bằng $0$ khi và chỉ khi $u$, $v$, $w$ phụ thuộc tuyến tính, tức là khi chúng nằm trong một không gian con có số chiều $2$. Một không gian con như vậy là một đường thẳng chứa ba điểm. Khẳng định thứ hai là khẳng định thứ nhất cho mặt phẳng đối ngẫu.
:::

Khi $u$ và $v$ độc lập, định thức là tích hỗn hợp $(u \times v) \cdot w$, như trong @prop:triple-product. Vậy phép kiểm tra nói rằng $w$ nằm trên đường thẳng $u \times v$.

## Bản đồ afin

Các điểm $[x : y : z]$ với $z \ne 0$ có một đại diện duy nhất với $z = 1$. Chúng tạo thành một bản sao của $F^2$, và các điểm còn lại tạo thành đường thẳng $z = 0$.

::: definition def:rpp-affine-chart (Bản đồ afin)
**Bản đồ afin** $z \ne 0$ của $\mathbf{P}^2(F)$ là ánh xạ $F^2 \to \mathbf{P}^2(F)$, $(x, y) \mapsto [x : y : 1]$. Ảnh của nó là phần bù của đường thẳng $z = 0$, chính là đường thẳng ở vô cực của bản đồ. Các bản đồ $x \ne 0$ và $y \ne 0$ được định nghĩa tương tự.
:::

::: lean def:rpp-affine-chart
:::

Bản đồ biến đường thẳng $ax + by + c = 0$ của $F^2$ vào đường thẳng $[a : b : c]$, đường thẳng này có thêm một điểm $[b : -a : 0]$ trên đường thẳng ở vô cực. Các đường thẳng song song của $F^2$ có các $(a, b)$ tỉ lệ, nên chúng có chung điểm này. Vậy mặt phẳng $\mathbf{P}^2(F)$ là mặt phẳng mở rộng của $F^2$ theo @def:rpp-point-at-infinity. Ba bản đồ phủ $\mathbf{P}^2(F)$, vì một điểm có ít nhất một tọa độ khác không, nên không điểm nào của $\mathbf{P}^2(F)$ là đặc biệt.

::: example ex:rpp-chart-change (Một đường conic trong hai bản đồ)
Trong bản đồ $z \ne 0$, hyperbol $xy = 1$ có phương trình thuần nhất $xy = z^2$. Nó gặp đường thẳng $z = 0$ tại nơi $xy = 0$, tức là tại $[1 : 0 : 0]$ và $[0 : 1 : 0]$. Đây là các điểm ở vô cực của hai đường tiệm cận của nó. Trong bản đồ $x \ne 0$, với $x = 1$, cùng đường cong đó là $y = z^2$, một parabol qua điểm $(y, z) = (0, 0)$.
:::

::: check chk:rpp-homogeneous
1. Tìm đường thẳng qua $[1 : 2 : 3]$ và $[1 : 1 : 1]$ của $\mathbf{P}^2(\mathbb{Q})$.
2. Các điểm $[1 : 0 : 1]$, $[2 : 1 : 3]$ và $[0 : 1 : 1]$ có nằm trên một đường thẳng không?
3. Tìm điểm ở vô cực của đường thẳng $2x - 3y + 5 = 0$ trong bản đồ $z \ne 0$.
:::
