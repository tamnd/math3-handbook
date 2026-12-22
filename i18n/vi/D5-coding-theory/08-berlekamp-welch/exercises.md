---
title: "Bài tập"
source: content/D5-coding-theory/08-berlekamp-welch/exercises.md
source_hash: "f202a97f"
translator: agent
reviewed_by: ""
---

::: exercise exr:bwd-hand {level=1}
Từ $y = (3, 5, 1, 1, 6, 0)$ đến từ $\operatorname{RS}_7[6, 2]$ với các điểm $1, 3, 2, 6, 4, 5$. Nó có một lỗi. Tìm $E$ bậc 1, $N$ bậc không quá 2, thông điệp và vị trí sai. Sau đó mô tả mọi nghiệm của @eq:bwd-welch với $t = 2$.
:::

::: exercise exr:bwd-lc-one {level=1}
Chứng minh rằng dãy $0, 0, 0, 1$ có độ phức tạp tuyến tính 4 trên mọi trường. Trên $\mathbb{F}_q$, có bao nhiêu thanh ghi độ dài 4 sinh ra nó? Độ phức tạp của $0, 0, 0, 1, 0$ là bao nhiêu?
:::

::: exercise exr:bwd-one-error {level=1}
Cho $w = 1$. Biểu diễn $X_1$ và $Y_1$ theo $S_1$ và $S_2$, và kiểm tra công thức Forney. Số định vị và giá trị là gì khi $S_1 = 1$, $S_2 = 2$ trên $\mathbb{F}_7$?
:::

::: exercise exr:bwd-homogeneous {level=2}
Thay điều kiện cho $E$ trong @eq:bwd-welch bằng $\deg E \le t$. Bây giờ $(0, 0)$ là một nghiệm.

1. Cho $n - k$ chẵn. Chứng minh rằng với mọi từ $y$ có một nghiệm khác $(0, 0)$.
2. Cho $w \le t$. Chứng minh rằng mọi nghiệm khác $(0, 0)$ đều có $E \ne 0$ và $N = fE$.
:::

::: exercise exr:bwd-too-many {level=2}
Cho $q \ge 5$ nguyên tố, và lấy $\operatorname{RS}_q[3, 1]$ với các điểm $1, 2, 3$. Chứng minh rằng @eq:bwd-welch không có nghiệm với $y = (1, 2, 3)$. Chứng minh rằng với $y_i = \alpha_i^{-1}$ thì có một nghiệm, nhưng $E$ không là ước của $N$. Vì sao điều này không mâu thuẫn với @thm:bwd-welch?
:::

::: exercise exr:bwd-start {level=2}
Một mã cyclic có các không điểm $\alpha^b, \dots, \alpha^{b+2t-1}$ với một $b \in \mathbb{Z}$ nào đó. Đặt $S_j = y(\alpha^{b+j-1})$ và định nghĩa $S(x)$ như trước. Những $\Lambda$ và $\Omega$ nào thỏa mãn phương trình khóa? Chứng minh rằng các giá trị lỗi là $-X_l^{1-b} \, \Omega(X_l^{-1})/\Lambda'(X_l^{-1})$.
:::

::: exercise exr:bwd-two-errors {level=2}
Một mã BCH nhị phân với $\delta = 5$ có $t = 2$. Chứng minh rằng khi có một hoặc hai lỗi thì $S_1 \ne 0$ và $\Lambda = 1 + S_1 x + (S_3/S_1 + S_1^2) x^2$. Làm sao bên nhận thấy được rằng chỉ có một bit sai?
:::

::: exercise exr:bwd-transform {level=2}
Lấy $\Lambda = 1 + 5x^2$ và $S_1, \dots, S_4 = 1, 1, 2, 2$ từ @ex:bwd-key. Tính $S_5$ và $S_6 = S_0$ bằng hệ thức truy hồi, và tìm lỗi $e$ bằng phép biến đổi ngược.
:::

::: exercise exr:bwd-erasures-sharp {level=2}
Cho $1 \le k \le n$, $0 \le s \le n$ và $e \ge 0$ với $2e + s > n - k$. Chứng minh rằng không có bộ giải mã nào cho $\operatorname{RS}_q[n, k]$ sửa được mọi kiểu gồm $s$ lỗi xóa và nhiều nhất $e$ lỗi.
:::

::: exercise exr:bwd-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, cho $F$ là một trường và cho $a, b \in F[x]$. Chứng minh rằng có $s$ và $t$ với $as + bt = \gcd(a, b)$, bằng `EuclideanDomain.gcd_eq_gcd_ab`. Một bộ giải mã cần những hàng nào của @eq:ffc-euclid mà phát biểu này không nhắc tới?
:::

::: exercise exr:bwd-rank {level=3}
Cho $w \le t$. Chứng minh rằng hạng của $H_\nu$ bằng $w$ với $w \le \nu \le t$. Tìm hai lỗi trên một trường nào đó sao cho $H_1$ suy biến.
:::

::: exercise exr:bwd-euclid-points {level=3}
Cho $n - k = 2t$ và $y \ne 0$. Đặt $P = \prod_i (x - \alpha_i)$, và gọi $R$ là đa thức bậc nhỏ hơn $n$ với $R(\alpha_i) = y_i$ với mọi $i$. Chạy thuật toán Euclid với $r_0 = P$ và $r_1 = R$, và dừng tại $r_i$ đầu tiên có bậc nhỏ hơn $t + k$. Chứng minh rằng $f = r_i / t_i$ nếu $w \le t$. Bộ giải mã này cần bao nhiêu phép toán?
:::

::: exercise exr:bwd-erasure-locator {level=3}
Cho $y$ có $s \le 2t$ lỗi xóa, được điền bằng 0, tại các số định vị $Z_1, \dots, Z_s$, và có $e$ lỗi ở các chỗ khác, với $2e + s \le 2t$. Đặt $\Gamma = \prod_i (1 - Z_i x)$ và $T = \Gamma S \bmod x^{2t}$. Gọi $\Lambda$ là đa thức định vị của $e$ lỗi, không tính các lỗi xóa.

1. Chứng minh rằng $\Lambda T \equiv \Omega \pmod{x^{2t}}$ với một $\Omega$ nào đó có bậc nhỏ hơn $e + s$ và không có không điểm chung với $\Lambda$.
2. Đặt $u = \lfloor (2t - s)/2 \rfloor$. Chứng minh rằng mọi cặp $(A, B)$ với $AT \equiv B \pmod{x^{2t}}$, $\deg A \le u$ và $\deg B < u + s$ đều có dạng $(h\Lambda, h\Omega)$.
:::

::: exercise exr:bwd-count {level=3}
Gọi $A_M(L)$ là số dãy độ dài $M$ trên $\mathbb{F}_q$ có độ phức tạp tuyến tính $L$. Chứng minh rằng $A_M(0) = 1$ và
$$ A_M(L) = (q - 1) \, q^{\min(2L - 1, \, 2M - 2L)} \qquad (1 \le L \le M) . $$
:::

::: exercise exr:bwd-compute {level=3 compute=true}
Giải mã 1000 từ ngẫu nhiên của $\operatorname{RS}_{256}[255, 223]$ với 16 lỗi ngẫu nhiên bằng bốn bộ giải mã (hạt giống 1), và kiểm tra rằng chúng cho cùng kết quả. Sau đó dùng 17 lỗi, rồi đếm số từ mã sai và số lần thất bại. So sánh với @ex:bwd-balls. Lặp lại cả hai việc với $\operatorname{RS}_{16}[15, 11]$, với 2 và 3 lỗi.
:::

::: exercise exr:bwd-paper {level=4 source=massey1969}
Cho $s_0, \dots, s_{M-1}$ có độ phức tạp tuyến tính $L$ với $2L > M$ và $L \le M$, và giả sử không phải mọi số hạng đều bằng 0. Gọi $C$, $B$ và $m$ là các giá trị khi kết thúc @alg:bwd-massey.

1. Chứng minh rằng $q^{2L-M}$ đa thức $C + Q x^m B$ với $\deg Q < 2L - M$ đều ứng với các thanh ghi ngắn nhất trên $\mathbb{F}_q$.
2. Chứng minh rằng $M - L$ phương trình @eq:bwd-register cho $L$ ẩn $c_1, \dots, c_L$ là độc lập. Suy ra rằng phần 1 cho mọi thanh ghi ngắn nhất.
3. Tìm định lý tương ứng trong bài báo, và tìm mục nối các thanh ghi với việc giải mã mã BCH.
:::
