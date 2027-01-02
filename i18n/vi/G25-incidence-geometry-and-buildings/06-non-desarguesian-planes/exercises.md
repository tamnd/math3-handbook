---
title: "Bài tập"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/exercises.md
source_hash: "eec940b2"
translator: agent
reviewed_by: ""
---

::: exercise exr:ndpl-near-field-solve {level=1}
Trong gần trường của @def:ndpl-nine, giải $(1 + i) \circ x = i$ và $x \circ (1 + i) = i$.
:::

::: exercise exr:ndpl-ternary-field {level=1}
Giả sử $F$ là một trường. Trong $\mathbf{P}^2(F)$, lấy $O = [0 : 0 : 1]$, $X = [1 : 0 : 0]$, $Y = [0 : 1 : 0]$ và $J = [1 : 1 : 1]$. Chứng minh rằng vành tam phân phẳng của @thm:ndpl-ternary là $F$ với $T(m, x, b) = mx + b$.
:::

::: exercise exr:ndpl-spread-lines {level=1}
Giả sử $\Sigma$ là một khung trải của $\mathbb{F}_3^4$ có các thành phần có số chiều $2$. $\Sigma$ có bao nhiêu thành phần? Mặt phẳng afin của @thm:ndpl-spread có bao nhiêu đường thẳng, và bổ sung xạ ảnh của mặt phẳng afin đó có bao nhiêu đường thẳng?
:::

::: exercise exr:ndpl-octonion-product {level=1}
Tính $(e_1 + e_2)(e_4 + e_7)$ trong $\mathbb{O}$ bằng @eq:ndpl-octonion-rules, và kiểm tra phần 2 của @thm:ndpl-doubling với tích này.
:::

::: exercise exr:ndpl-square-rule {level=2}
Giả sử $q$ lẻ và $E = \mathbb{F}_{q^2}$.

1. Chứng minh rằng $b^q$ là một bình phương trong $E$ khi và chỉ khi $b$ là một bình phương.
2. Định nghĩa $a \star b = a b^q$ nếu $a$ là một bình phương và $a \star b = ab$ trong trường hợp còn lại, tức là quy tắc của @eq:ndpl-near-field theo chiều ngược lại. Chứng minh rằng $1$ không phải là phần tử đơn vị của $\star$ và $\star$ không có tính kết hợp.
:::

::: exercise exr:ndpl-moulton-laws {level=2}
Trong mặt phẳng Moulton với phép toán tam phân @eq:ndpl-moulton, đặt $m \circ x = T(m, x, 0)$. Chứng minh rằng $\circ$ có tính kết hợp và $1$ là một phần tử đơn vị. Chứng minh rằng cả hai luật phân phối đều không đúng. Những tính chất nào của @def:ndpl-quasifield đúng?
:::

::: exercise exr:ndpl-dual-translation {level=2}
Giả sử $Q$ là một tựa thể trong đó cũng có $(x + y) \circ a = x \circ a + y \circ a$. Chứng minh rằng các phép trượt $(x, y) \mapsto (x, y + a \circ x)$, với $(m) \mapsto (m + a)$, là các phép cộng tuyến của $\Pi(Q)$ thuộc $\Gamma((\infty), [0])$. Suy ra rằng $\Pi(Q)$ là $((\infty), l)$-bắc cầu với mỗi đường thẳng $l$ qua $(\infty)$, nên mặt phẳng đối ngẫu của $\Pi(Q)$ là một mặt phẳng tịnh tiến.
:::

::: exercise exr:ndpl-opposite-regulus {level=2}
Trong $\mathbf{P}^3(F)$, với $F = \mathbb{F}_q$, cho $H$ là tập các điểm $[x_0 : x_1 : x_2 : x_3]$ với $x_0 x_3 = x_1 x_2$. Với $[s : t] \in \mathbf{P}^1(F)$, cho $r_{s, t}$ là tập các điểm $[su : sv : tu : tv]$, và với $[u : v]$, cho $r'_{u, v}$ là tập các điểm đó với $[s : t]$ tự do. Chứng minh rằng $q + 1$ tập $r_{s, t}$ là các đường thẳng đôi một chéo nhau, và các tập $r'_{u, v}$ cũng vậy. Chứng minh thêm rằng mỗi $r_{s, t}$ cắt mỗi $r'_{u, v}$ tại một điểm, và cả hai họ phủ cùng $(q + 1)^2$ điểm, là tập $H$.
:::

::: exercise exr:ndpl-regulus-spreads {level=2 compute=true}
Giả sử $\Sigma_0$ là khung trải gồm các đường thẳng $y = mx$ và $x = 0$ của $\mathbb{F}_9^2$, xem như $\mathbb{F}_3^4$, và $R$ là regulus của $\Sigma_0$ gồm các thành phần với $m^4 = 1$. Dùng một chương trình để tìm mọi khung trải của $\mathbb{F}_3^4$ chứa bốn thành phần của $R$, và hạt nhân của mỗi khung trải.
:::

::: exercise exr:ndpl-quasifield-order {level=2}
Giả sử $Q$ là một tựa thể hữu hạn. Chứng minh rằng với $a \ne 0$, ánh xạ $x \mapsto a \circ x$ là một tự đẳng cấu của $(Q, +)$ biến $1$ thành $a$. Suy ra rằng mọi phần tử $\ne 0$ có cùng cấp đối với phép cộng, cấp này là một số nguyên tố $p$, và $|Q|$ là một lũy thừa của $p$.
:::

::: exercise exr:ndpl-octonion-norm {level=2}
Chứng minh rằng chuẩn của $x = \sum_{s = 0}^{7} x_s e_s$ trong $\mathbb{O}$, với $e_0 = 1$, là $x_0^2 + \dots + x_7^2$. Suy ra rằng $\mathbb{O}$ không có ước của không, và tích của hai tổng của tám bình phương các số thực là một tổng của tám bình phương.
:::

::: exercise exr:ndpl-two-elements {level=2}
Cho $u \in \mathbb{H}$ với $\bar u = -u$ và $u \ne 0$, cho $b \in \mathbb{H}$, $b \ne 0$, và cho $f = (0, b)$ trong $\mathbb{O}$. Chứng minh rằng $e = (u, 0)$ và $f$ thỏa $e^2 = -N(u)$, $f^2 = -N(b)$ và $fe = -ef$. Tìm $e(ef)$, $(ef)f$, $(ef)e$, $f(ef)$ và $(ef)^2$, và chứng minh rằng $1$, $e$, $f$, $ef$ sinh ra một đại số con là một đại số quaternion. Suy ra rằng với mọi $a, b \in \mathbb{H}$, $(a, 0)$ và $(0, b)$ nằm trong một đại số con có tính kết hợp.
:::

::: exercise exr:ndpl-quaternion-group {level=3}
Chứng minh rằng các phần tử khác $0$ của gần trường của @def:ndpl-nine tạo thành nhóm quaternion cấp $8$ với phép $\circ$. Dùng $I = i$ và $J = 1 + i$.
:::

::: exercise exr:ndpl-fano-count {level=3 compute=true}
Một mặt phẳng con cấp $2$ là một tập gồm $7$ điểm và $7$ đường thẳng tạo thành một mặt phẳng Fano. Đếm các mặt phẳng con cấp $2$ trong mỗi mặt phẳng trong bốn mặt phẳng cấp $9$. Dùng sự kiện rằng một mặt phẳng con cấp $2$ được xác định bởi mỗi tứ giác của nó.
:::

::: exercise exr:ndpl-two-translation-lines {level=3}
Giả sử $l_1 \ne l_2$ là các đường thẳng tịnh tiến của một mặt phẳng xạ ảnh, và $P$ là điểm chung của chúng. Cho $Q \ne P$ là một điểm của $l_1$ và $R \ne P$ là một điểm của $l_2$. Chứng minh rằng các phép elation có tâm $Q$ và trục $l_1$ biến $l_2$ lên mỗi đường thẳng qua $P$ khác $l_1$. Suy ra rằng mỗi đường thẳng qua $P$ là một đường thẳng tịnh tiến.
:::

::: exercise exr:ndpl-hughes-dual {level=3 compute=true}
Dùng một chương trình để chứng minh rằng mặt phẳng Hughes cấp $9$ đẳng cấu với mặt phẳng đối ngẫu của nó: tìm một song ánh từ các điểm lên các đường thẳng của mặt phẳng này biến các điểm thẳng hàng thành các đường thẳng đồng quy.
:::

::: exercise exr:ndpl-lean-nine {level=2 lean=true}
Chứng minh trong Lean rằng tích của @def:ndpl-nine không có tính phân phối phải. Mô hình hóa $\mathbb{F}_9$ bằng các cặp phần tử của `ZMod 3`, và để `decide` kiểm tra một trường hợp.

```lean
import Mathlib

abbrev F9 := ZMod 3 × ZMod 3

def fmul (x y : F9) : F9 := (x.1 * y.1 - x.2 * y.2, x.1 * y.2 + x.2 * y.1)

def all9 : List F9 := [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)]

def isSq (a : F9) : Bool := a != 0 && all9.any (fun b => fmul b b == a)

def nmul (a b : F9) : F9 :=
  if a = 0 ∨ isSq a = true then fmul a b else fmul a (fmul b (fmul b b))

theorem nmul_not_right_distrib : ∃ x y c : F9, nmul (x + y) c ≠ nmul x c + nmul y c := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói rằng một mặt phẳng là các tọa độ của nó. Sau chương này, những tọa độ nào thuộc về một mặt phẳng, và những tọa độ nào phụ thuộc vào bốn điểm mà bạn đã chọn?
- Mặt phẳng gần trường cấp $9$ và mặt phẳng Hall cấp $9$ đến từ các ý tưởng khác nhau và là cùng một mặt phẳng. Nếu bạn có hai mặt phẳng cấp $25$ và muốn biết chúng có đẳng cấu với nhau hay không, bạn sẽ kiểm tra điều gì trước tiên?
- Mỗi mặt phẳng của chương này không phải là mặt phẳng Desargues thì hoặc vô hạn, hoặc có một đường thẳng không phải là đường thẳng tịnh tiến. Vì sao các số octonion không thể cho một ví dụ hữu hạn?
- *Dạy lại cho người khác.* Đưa cho một người nghe bảng của chín số của Mục 6.1 và bảy điểm của @ex:ndpl-nine-figure. Để người nghe vẽ hình Desargues và thấy rằng hình không khép lại.
- Dự án: Viết một chương trình dựng mặt phẳng Hughes cấp $25$ từ @def:ndpl-hughes và kiểm tra P1 và P2. Sau đó tìm một hình Desargues không khép lại.
