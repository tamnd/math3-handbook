---
title: "Lời giải"
source: content/D5-coding-theory/08-berlekamp-welch/solutions.md
source_hash: "e400f272"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bwd-opening
1. Ta có $t = 5$ và $t = 4$.
2. Nó trả về $y$ nếu $y$ là một từ mã, và báo thất bại trong trường hợp ngược lại.
3. Với các mã Hamming nhị phân. Chúng là mã hoàn hảo, nên các quả cầu bán kính 1 phủ mọi từ.
:::

::: answer chk:bwd-welch
1. Khi đó $w = 0$ và $t = 2$, nên có $7^2 = 49$ nghiệm.
2. Ta có $E = 1$, và $N$ là một đa thức bậc nhỏ hơn $k$ với $N(\alpha_i) = y_i$. Đa thức này chỉ tồn tại nếu $y$ là một từ mã.
3. Có $n - w$ điểm đúng, và chúng phải là $n - w$ nghiệm khác nhau của $P$.
:::

::: answer chk:bwd-syndromes
1. Ta có $e = 0$. Với $S = 0$ ta có $\Omega \equiv 0$, nên $\Omega = 0$ vì bậc của nó nhỏ hơn $2t$. Theo @eq:bwd-omega-value, điều này đòi hỏi $w = 0$.
2. Ta có $\Lambda = 1 - 2x = 1 + 5x$ và $\Omega = Y_1 X_1 = 8 = 1$. Các hội chứng $4 \cdot 2^j$ cho $S = 1 + 2x + 4x^2 + x^3$.
3. Có. Đồng dư thức vẫn đúng, $\deg(x\Lambda) = w + 1 \le t$, và $\deg(x\Omega) \le w < t$.
:::

::: answer chk:bwd-pgz
1. Ta có $w = t$, vì $H_t$ suy biến khi $w < t$.
2. Ma trận $H_2$ có các hàng $(1, 2)$ và $(2, 4)$, nên nó suy biến. Ma trận $H_1 = (1)$ khả nghịch, nên $w = 1$. Khi đó $\Lambda_1 = -2$, nên $X_1 = 2$ và $\Omega = 1$. Công thức Forney cho $Y_1 = -1/(-2) = 4$.
3. Số $X_l^{-1}$ là một không điểm đơn của $\Lambda$, và đạo hàm khác 0 tại một không điểm đơn.
:::

::: answer chk:bwd-sugiyama
1. Thuật toán dừng tại $r_4$, và $\deg t_4 = 10 - \deg r_3 = 3$. Vậy có 3 lỗi.
2. Đa thức tiếp theo $t_{i+1}$ có bậc $2t - \deg r_i > t$. Vậy nó không nằm trong một nghiệm của phương trình khóa.
:::

::: answer chk:bwd-massey
1. Cả hai đều có $L = 1$. Các thanh ghi là $C = 1 + x$ cho $1, 1, 1, 1$, và $C = 1$ cho $1, 0, 0, 0$.
2. Độ phức tạp mới là $20 + 1 - 7 = 14$.
3. Cần $2w$ hội chứng. Mọi đoạn gồm $2w$ hội chứng liên tiếp đều có độ phức tạp $w$, và theo @prop:bwd-lc-determined chỉ một thanh ghi có độ dài này sinh ra chúng. Bên nhận không biết $w$, nên nó đọc cả $2t$ hội chứng.
:::

::: answer chk:bwd-erasures
1. Từ $2e + 10 \le 32$ ta được 11 lỗi.
2. Ta có $t = 2$, nên các bộ giải mã sửa được 2 lỗi và dùng 4 hội chứng.
3. Số $s$ làm thay đổi độ dài, nên cần có $n - s \ge k$. Số $e$ được so sánh với bán kính giải mã duy nhất $\lfloor (n - s - k)/2 \rfloor$ của mã ngắn hơn.
:::

## Bài tập

::: solution exr:bwd-hand
Ở đây $E = x + a$. Sáu phương trình tuyến tính có nghiệm duy nhất $E = x + 5 = x - 2$ và $N = x^2 + 3 = (x + 2)(x - 2)$. Vậy $f = x + 2$, và điểm 2 bị sai. Đây là chữ cái thứ ba: nó phải là 4, không phải 1.

Với $t = 2$ ta có $w = 1$. Theo @prop:bwd-welch-locator, các nghiệm là $E = (x - 2)(x - a)$ và $N = (x + 2)E$ với 7 phần tử $a$ của $\mathbb{F}_7$.
:::

::: solution exr:bwd-lc-one
Với $L \le 3$, phương trình ứng với $j = 3$ nói rằng $1 = 0$. Với $L = 4$ không có phương trình nào, nên cả $q^4$ thanh ghi độ dài 4 đều dùng được. Với $0, 0, 0, 1, 0$, độ phức tạp ít nhất là 4. Với độ dài 4, phương trình duy nhất là $s_4 + c_1 s_3 = c_1 = 0$, nên độ phức tạp bằng 4.
:::

::: solution exr:bwd-one-error
Từ $S_1 = Y_1 X_1$ và $S_2 = Y_1 X_1^2$ ta được $X_1 = S_2/S_1$ và $Y_1 = S_1^2/S_2$. Ở đây $\Lambda' = -X_1$ và $\Omega = Y_1 X_1$, nên $-\Omega/\Lambda' = Y_1$. Trong ví dụ, $X_1 = 2$ và $Y_1 = 1/2 = 4$.
:::

::: solution exr:bwd-homogeneous
1. Bây giờ có $t + 1$ ẩn trong $E$ và $t + k$ ẩn trong $N$. Tổng cộng có $2t + k + 1 = n + 1$ ẩn trong $n$ phương trình tuyến tính thuần nhất, nên có một nghiệm khác không.
2. Đa thức $P = N - fE$ có bậc nhỏ hơn $t + k$ và có ít nhất $n - w \ge t + k$ nghiệm. Vậy $N = fE$. Nếu $E = 0$ thì cũng có $N = 0$.
:::

::: solution exr:bwd-too-many
Ở đây $t = 1$ và $\deg N \le 1$. Với $y_i = \alpha_i$, một nghiệm $E = x + a$ sẽ làm cho $x(x + a) - N$ là một đa thức bậc 2 có ba nghiệm 1, 2, 3. Điều này không thể xảy ra. Với $y_i = \alpha_i^{-1}$, cặp $E = x$, $N = 1$ là một nghiệm.

Các từ mã là các từ hằng. Trong cả hai từ, ba chữ cái khác nhau, nên mỗi từ mã có ít nhất hai lỗi. Định lý chỉ cho phép một lỗi.
:::

::: solution exr:bwd-start
Ta có $S_j = \sum_l Y_l X_l^{b+j-1} = \sum_l Y'_l X_l^j$ với $Y'_l = Y_l X_l^{b-1} \ne 0$. Vậy @thm:bwd-key-equation đúng với cùng $\Lambda$, và với $Y'_l$ thay cho $Y_l$ trong $\Omega$. Công thức Forney cho $Y'_l$, và $Y_l = X_l^{1-b} Y'_l$.
:::

::: solution exr:bwd-two-errors
Với hai lỗi, $S_1 = X_1 + X_2 \ne 0$ vì $X_1 \ne X_2$. Trong đặc số 2,
$$ S_1^3 = X_1^3 + X_2^3 + X_1 X_2 (X_1 + X_2) = S_3 + X_1 X_2 S_1 . $$
Vậy $X_1 X_2 = S_3/S_1 + S_1^2$, và $\Lambda = 1 + (X_1 + X_2) x + X_1 X_2 x^2$. Với một lỗi, $S_1 = X_1 \ne 0$ và $S_3 = S_1^3$, nên hệ số cuối bằng 0, và $\Lambda = 1 + X_1 x$. Vậy bên nhận kiểm tra xem $S_3 = S_1^3$ hay không.
:::

::: solution exr:bwd-transform
Hệ thức truy hồi là $S_j = -5 S_{j-2} = 2 S_{j-2}$. Vậy $S_5 = 4$ và $S_6 = 4 = S_0$. Vì $n = 6 = -1$ trong $\mathbb{F}_7$, phép biến đổi ngược là $e_i = -\sum_{j=0}^{5} S_j 3^{-ij}$ với $(S_0, \dots, S_5) = (4, 1, 1, 2, 2, 4)$. Chẳng hạn $3^{-1} = 5$ và
$$ e_1 = -(4 + 1 \cdot 5 + 1 \cdot 4 + 2 \cdot 6 + 2 \cdot 2 + 4 \cdot 3) = -41 = 1 . $$
Kết quả là $e = (0, 1, 0, 0, 3, 0)$, như trong @ex:bwd-key.
:::

::: solution exr:bwd-erasures-sharp
Lấy hai từ mã $c$ và $c'$ ở khoảng cách $d = n - k + 1 \le 2e + s$. Xóa $s$ vị trí, trong đó có càng nhiều càng tốt các vị trí mà $c$ và $c'$ khác nhau. Còn lại nhiều nhất $2e$ vị trí với $c_i \ne c'_i$. Cho $y$ trùng với $c$ tại nhiều nhất $e$ vị trí trong số đó, và trùng với $c'$ tại các vị trí còn lại, cũng nhiều nhất là $e$. Tại các vị trí có $c_i = c'_i$, đặt $y_i = c_i$. Khi đó $y$ có thể đến từ $c$ và cũng có thể đến từ $c'$, và một bộ giải mã trả về nhiều nhất một trong hai từ đó.
:::

::: solution exr:bwd-lean
```lean
import Mathlib.Algebra.Polynomial.FieldDivision

open Polynomial

theorem bezout {F : Type*} [Field F] [DecidableEq F] (a b : F[X]) :
    ∃ s t : F[X], a * s + b * t = EuclideanDomain.gcd a b :=
  ⟨_, _, (EuclideanDomain.gcd_eq_gcd_ab a b).symm⟩
```

Phát biểu này nói về hàng cuối cùng. Một bộ giải mã dừng sớm hơn, tại $r_i$ đầu tiên có bậc nhỏ hơn $t$, và nó cần bậc của $t_i$ tại đó.
:::

::: solution exr:bwd-rank
Theo chứng minh của @thm:bwd-pgz, hạng của $H_\nu$ không vượt quá $w$. Các hàng và cột đầu tiên, mỗi loại $w$ cái, của $H_\nu$ tạo thành $H_w$, vốn khả nghịch, nên hạng ít nhất là $w$. Với $w = 0$, ma trận bằng 0.

Trên $\mathbb{F}_7$, lấy $X_1 = 1$, $Y_1 = 1$, $X_2 = 3$, $Y_2 = 2$. Khi đó $S_1 = 1 + 6 = 0$, nên $H_1$ suy biến, nhưng $w = 2$.
:::

::: solution exr:bwd-euclid-points
Ta có $\deg r_0 = n \ge t + k$, nên $i \ge 1$ và $\deg r_{i-1} \ge t + k$. Theo @prop:ffc-euclid-degrees, $\deg t_i = n - \deg r_{i-1} \le t$, và $t_i \ne 0$. Từ $r_i = s_i P + t_i R$ ta được $r_i(\alpha_j) = y_j t_i(\alpha_j)$ với mọi $j$. Vậy $r_i - f t_i$ có bậc nhỏ hơn $t + k$, và nó bằng 0 tại $n - w \ge t + k$ điểm đúng. Vậy $r_i = f t_i$.

Phép nội suy và thuật toán Euclid đều cần $O(n^2)$ phép toán, và các phép nhân để tính $P$ cũng vậy.
:::

::: solution exr:bwd-erasure-locator
1. Mọi chữ cái sai của $y$ đều nằm tại $e + s$ số định vị của các lỗi và các lỗi xóa. Lấy $\Omega$ như trong @def:bwd-error-evaluator trên tất cả các số định vị này. Giá trị tại một vị trí bị xóa có thể bằng 0. Như trong chứng minh của @thm:bwd-key-equation, ta có $\Lambda \Gamma S \equiv \Omega$, và $\deg \Omega < e + s$. Nếu $X_l$ là số định vị của một lỗi thì $\Omega(X_l^{-1}) = Y_l X_l \prod (1 - X X_l^{-1}) \ne 0$, trong đó $X$ chạy qua các số định vị khác.
2. Ta có $A\Omega \equiv A\Lambda T \equiv \Lambda B \pmod{x^{2t}}$. Vì $e \le u$, cả hai vế đều có bậc nhỏ hơn $e + u + s \le 2u + s \le 2t$. Vậy $A\Omega = \Lambda B$. Theo phần 1, $\Lambda$ và $\Omega$ nguyên tố cùng nhau, nên $A = h\Lambda$ và $B = h\Omega$.
:::

::: solution exr:bwd-count
Lấy một dãy độ dài $M$ có độ phức tạp $L$, và thêm một số hạng. Với một giá trị của số hạng mới, thanh ghi không thất bại, và $L$ không đổi. Với $q - 1$ giá trị còn lại, độ phức tạp mới là $\max(L, M + 1 - L)$, theo chứng minh của @thm:bwd-massey. Vậy với $1 \le L \le M + 1$ và $A_M(M + 1) = 0$:

- với $2L \le M$ ta có $A_{M+1}(L) = A_M(L)$;
- với $2L = M + 1$ ta có $A_{M+1}(L) = q A_M(L)$;
- với $2L \ge M + 2$ ta có $A_{M+1}(L) = q A_M(L) + (q - 1) A_M(M + 1 - L)$.

Với $M = 1$, công thức đúng: $A_1(0) = 1$ và $A_1(1) = q - 1$. Giả sử công thức đúng với $M$. Trong trường hợp thứ nhất, giá trị nhỏ nhất là $2L - 1$ với cả $M$ và $M + 1$. Trong trường hợp thứ hai, nó là $M - 1$ với $M$, và $M = 2L - 1$ với $M + 1$. Trong trường hợp thứ ba, trước hết cho $L \le M$. Cả $A_M(L)$ và $A_M(M + 1 - L)$ đều đã biết, và tổng là
$$ (q - 1) q^{2M - 2L + 1} + (q - 1)^2 q^{2M - 2L + 1} = (q - 1) q^{2(M+1) - 2L} . $$
Với $L = M + 1$, tổng là $(q - 1) A_M(0) = q - 1$. Số $A_{M+1}(0)$ bằng 1.
:::

::: solution exr:bwd-compute
Hàm `TestDecoders` làm việc này cho $\operatorname{RS}_{256}[255, 223]$. Với 16 lỗi, cả 1000 từ đều được giải mã đúng. Với 17 lỗi, cả 1000 từ đều cho kết quả thất bại, và bốn bộ giải mã cho cùng kết quả. Theo @ex:bwd-balls, một từ ngẫu nhiên nằm trong một quả cầu với xác suất $2.6 \cdot 10^{-14}$, nên ta không chờ đợi một từ mã sai nào trong 1000 lần thử.

Hàm `TestSmallCodes` làm việc này cho $\operatorname{RS}_{16}[15, 11]$. Với 2 lỗi, mọi từ đều đúng. Với 3 lỗi, 300 trong 1000 từ cho một từ mã sai và 700 từ cho kết quả thất bại. Con số này cùng cỡ với thương $0.364$.
:::

::: hint exr:bwd-paper
Với phần 1, dùng chứng minh của @thm:bwd-massey: $B$ có độ dài $L_B = j' + 1 - L$, và cuối cùng $m = M - j'$. Với phần 2, giả sử các hàng phụ thuộc tuyến tính, và gọi $j_0$ là hàng cuối cùng trong quan hệ phụ thuộc. Khi đó một thanh ghi độ dài $j_0 - L$ sinh ra $s_0, \dots, s_{j_0 - 1}$. So sánh với @prop:bwd-massey-length. Với phần 3, đọc tiêu đề bài báo: nó nêu tên cả hai chủ đề.
:::
