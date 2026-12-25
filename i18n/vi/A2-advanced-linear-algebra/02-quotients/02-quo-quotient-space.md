---
title: Không gian thương
source: content/A2-advanced-linear-algebra/02-quotients/02-quo-quotient-space.md
source_hash: "8c65133b"
translator: agent
reviewed_by: ""
---

Các lớp kề của $W$ có thể được cộng với nhau và nhân với vô hướng. Mục này chứng minh rằng các phép toán không phụ thuộc vào các đại diện, nên các lớp kề tạo thành một không gian vectơ, và đưa ra một cách tính toán trong đó.

## Các phép toán trên lớp kề

Định nghĩa
$$ (u + W) + (v + W) = (u + v) + W , \qquad c(v + W) = cv + W . $$ {#eq:quo-operations}
Vế phải dùng các đại diện $u$ và $v$. Một lớp kề có nhiều đại diện, nên ta phải kiểm tra rằng một cách chọn khác cho cùng kết quả.

::: proposition prop:quo-well-defined (Các phép toán được xác định tốt)
Nếu $u + W = u' + W$ và $v + W = v' + W$, thì $(u + v) + W = (u' + v') + W$ và $cu + W = cu' + W$ với mọi vô hướng $c$.
:::

::: proof
Theo @prop:quo-coset-equal, $u - u'$ và $v - v'$ thuộc $W$. Khi đó $(u + v) - (u' + v') = (u - u') + (v - v')$ thuộc $W$, vì $W$ đóng với phép cộng, và $cu - cu' = c(u - u')$ thuộc $W$, vì $W$ đóng với phép nhân với vô hướng. Lại theo @prop:quo-coset-equal, các lớp kề bằng nhau.
:::

::: lean prop:quo-well-defined
:::

@fig:quo-coset-sum minh họa chứng minh này cho một đường thẳng $W$ trong mặt phẳng. Hai cách chọn đại diện cho hai vectơ khác nhau $u + v$ và $u' + v'$, nhưng cả hai nằm trên cùng một đường song song.

::: figure fig:quo-coset-sum {fig=a2-quo-coset-sum width=0.8}
Cộng các lớp kề $u + W$ và $v + W$ của đường thẳng $W$ sinh bởi $(1, 1)$. Các đại diện $u$, $v$ và $u'$, $v'$ cho các tổng khác nhau, nhưng $u + v$ và $u' + v'$ nằm trên cùng lớp kề $(u + v) + W$.
:::

::: definition def:quo-quotient-space (Không gian thương)
Tập các lớp kề của $W$ trong $V$, với các phép toán @eq:quo-operations, là **không gian thương** $V/W$, đọc là “$V$ modulo $W$”.
:::

::: lean def:quo-quotient-space
:::

Tám quy tắc của không gian vectơ (@def:vector-space) đúng trong $V/W$ vì chúng đúng trong $V$: mỗi quy tắc cho lớp kề chính là quy tắc đó cho các đại diện. Phần tử không của $V/W$ là lớp kề $0 + W = W$, và phần tử đối của $v + W$ là $-v + W$. Lưu ý rằng $v + W$ là phần tử không của $V/W$ khi và chỉ khi $v$ thuộc $W$.

::: definition def:quo-quotient-map (Ánh xạ thương)
**Ánh xạ thương** $q \colon V \to V/W$ biến $v$ thành $v + W$.
:::

::: lean def:quo-quotient-map
:::

Theo @eq:quo-operations, $q(u + v) = q(u) + q(v)$ và $q(cv) = c\,q(v)$, nên $q$ là tuyến tính. Nó là toàn ánh, vì mỗi lớp kề $v + W$ là $q(v)$, và hạt nhân của nó là $W$. Nó là ánh xạ thương của F1 (@def:quotient-set) cho quan hệ $u - v \in W$, giờ là một ánh xạ tuyến tính.

## Một cơ sở của không gian thương

::: theorem thm:quo-dimension (Số chiều của một không gian thương)
Cho $(w_j)_{j \in J}$ là một cơ sở của $W$, và mở rộng nó thành một cơ sở $(w_j)_{j \in J} \cup (v_k)_{k \in K}$ của $V$. Khi đó các lớp kề $(v_k + W)_{k \in K}$ tạo thành một cơ sở của $V/W$. Đặc biệt, nếu $V$ hữu hạn chiều,
$$ \dim V/W = \dim V - \dim W . $$ {#eq:quo-dimension}
:::

::: proof
Phép mở rộng tồn tại theo @thm:fld-basis-exists. Các lớp kề sinh ra không gian: mỗi $v$ là $\sum a_j w_j + \sum b_k v_k$, và $q$ tuyến tính và bằng không trên mỗi $w_j$, nên $v + W = \sum b_k (v_k + W)$. Chúng độc lập: nếu $\sum b_k (v_k + W) = 0$, thì $\sum b_k v_k$ thuộc $W$, nên nó bằng một tổng $\sum a_j w_j$ nào đó. Khi đó $\sum b_k v_k - \sum a_j w_j = 0$ là một tổ hợp của cơ sở của $V$, và mọi $b_k$ bằng 0. Các $k$ khác nhau cho các lớp kề khác nhau, vì $v_k - v_l$ không thuộc $W$ khi $k \neq l$.
:::

::: lean thm:quo-dimension
:::

Với một mặt phẳng $W$ trong $\mathbb{R}^3$, hãy mở rộng một cơ sở $w_1$, $w_2$ của $W$ bằng một vectơ $v_1$ nằm ngoài mặt phẳng. Khi đó $\mathbb{R}^3/W$ là một đường thẳng với cơ sở $v_1 + W$, và mỗi mặt phẳng song song là $t v_1 + W$ với đúng một $t$.

## Tính toán trong F^n / W

Để tính toán trong $F^n/W$, ta cần một tên gọi cho mỗi lớp kề. Cho $W$ là không gian hàng của một ma trận, và đưa ma trận về dạng bậc thang rút gọn (@alg:fld-rref). Các hàng khác không $r_1, \dots, r_k$ của nó tạo thành một cơ sở của $W$, hàng $r_i$ có phần tử 1 ở cột trụ $p_i$ của nó, và các hàng khác bằng 0 ở cột đó. Trừ $v_{p_i} r_i$ khỏi $v$ làm cho phần tử thứ $p_i$ bằng không và giữ nguyên các phần tử trụ khác.

::: algorithm alg:quo-normal-form (Dạng chuẩn modulo một không gian con)
1. đưa một danh sách sinh của $W$ về dạng bậc thang rút gọn, với các hàng khác không $r_1, \dots, r_k$ và các cột trụ $p_1, \dots, p_k$
2. đặt $u = v$
3. với $i = 1, \dots, k$
4. | thay $u$ bằng $u - u_{p_i} r_i$
5. trả về $u$, dạng chuẩn của $v$
:::

```go file=examples/A2/quotient/quotient.go region=normal
for i, col := range w.Pivots {
    if f.IsZero(u[col]) {
        continue
    }
    c := f.Neg(u[col]) // subtract u[col] times basis row i
    for j := range u {
        u[j] = f.Add(u[j], f.Mul(c, w.Basis[i][j]))
    }
}
```

::: proposition prop:quo-normal-form (Dạng chuẩn) {lean="none: dạng chuẩn dùng các cột trụ của một cơ sở của W ở dạng bậc thang rút gọn, mà Mathlib không có"}
Dạng chuẩn của $v$ thuộc $v + W$ và bằng không ở mỗi cột trụ. Hai vectơ $u$ và $v$ nằm trong cùng một lớp kề khi và chỉ khi dạng chuẩn của chúng bằng nhau.
:::

::: proof
Thuật toán trừ đi các vectơ của $W$, nên kết quả thuộc $v + W$. Nếu $u$ và $v$ nằm trong cùng một lớp kề, thì các dạng chuẩn $n_u$ và $n_v$ của chúng cũng vậy, và $n_u - n_v$ là một vectơ $\sum c_i r_i$ của $W$ bằng không ở mỗi cột trụ. Phần tử của nó ở cột $p_i$ là $c_i$, nên mọi $c_i$ bằng 0 và $n_u = n_v$. Ngược lại, hai dạng chuẩn bằng nhau cho $u + W = n_u + W = n_v + W = v + W$.
:::

Các phần tử ở cột không phải cột trụ của dạng chuẩn là tọa độ của $v + W$ trong cơ sở gồm các lớp kề $e_j + W$, với $j$ không phải cột trụ. Đây là cơ sở của @thm:quo-dimension ứng với phép mở rộng $r_1, \dots, r_k$ bằng các $e_j$ này. Chi phí là $O(nk)$ phép toán cho mỗi vectơ, khi đã biết dạng bậc thang.

::: example ex:quo-normal-form-f5 (Các lớp kề của một đường thẳng trên trường có năm phần tử)
Trong $\mathbb{F}_5^2$ cho $W$ là bao tuyến tính của $(1, 2)$, với phần tử trụ ở cột 1. Dạng chuẩn của $(x, y)$ là $(x, y) - x(1, 2) = (0, y - 2x)$. Các vectơ $(1, 4)$ và $(3, 3)$ có dạng chuẩn $(0, 4 - 2) = (0, 2)$ và $(0, 3 - 6) = (0, 2)$, nên chúng nằm trong cùng một lớp kề. Thật vậy, hiệu của chúng $(-2, 1) = (3, 1)$ là $3 \cdot (1, 2)$ trong $\mathbb{F}_5$. 25 vectơ của mặt phẳng chia thành 5 lớp kề, mỗi lớp 5 vectơ, ứng với mỗi giá trị của $y - 2x$, như @fig:quo-normal-form cho thấy. Không gian thương $\mathbb{F}_5^2 / W$ có $5 = 5^{2 - 1}$ phần tử, đúng như @thm:quo-dimension dự đoán.
:::

::: figure fig:quo-normal-form {fig=a2-quo-normal-form width=0.7}
25 vectơ của $\mathbb{F}_5^2$, được tô màu theo lớp kề của chúng modulo đường thẳng $W$ sinh bởi $(1, 2)$. Các điểm đen tạo thành $W$. Mỗi lớp kề cắt cột $x = 0$ tại đúng một vectơ, là dạng chuẩn của nó (được khoanh tròn).
:::

::: check chk:quo-quotient-space
1. Trong $\mathbb{R}^3$ cho $W$ là bao tuyến tính của $(1, 1, 1)$. Tìm dạng chuẩn của $(2, 3, 5)$ và số chiều của $\mathbb{R}^3/W$.
2. Vì sao lớp kề $v + W$ là phần tử không của $V/W$ khi $v$ thuộc $W$?
:::
