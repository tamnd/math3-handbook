---
title: "Bài tập"
source: content/D5-coding-theory/07-reed-solomon-bch/exercises.md
source_hash: "def28275"
translator: agent
reviewed_by: ""
---

::: exercise exr:rsb-list25 {level=1}
Liệt kê 25 từ mã của $\operatorname{RS}_5[4, 2]$ với các điểm $1, 2, 3, 4$. Có bao nhiêu từ có trọng số 3, và bao nhiêu từ có trọng số 4?
:::

::: exercise exr:rsb-defining-157 {level=1}
Tìm tập xác định và đa thức kiểm tra của mã $[15, 7, 5]$ trong @ex:rsb-fifteen. Cận BCH cho khoảng cách nào đối với mã con gồm các từ có trọng số chẵn của nó?
:::

::: exercise exr:rsb-bytes {level=1}
Viết mỗi byte của $\operatorname{RS}_{256}[255, 223]$ thành 8 bit. Đây là phép nối tiếp với mã tầm thường $[8, 8, 1]$. Tìm các tham số và cận khoảng cách của mã nhị phân thu được. Trong trường hợp tốt nhất, mã này sửa được bao nhiêu bit sai nếu mỗi byte được giải mã như một chữ cái?
:::

::: exercise exr:rsb-depth {level=1}
Một kênh tạo ra các cụm lỗi gồm nhiều nhất 100 byte sai. Ta cần độ sâu xen kẽ nào cho $\operatorname{RS}_{256}[255, 223]$, nếu mỗi khối của mã xen kẽ có nhiều nhất một cụm lỗi? Độ sâu 8 cho phép cụm lỗi có độ dài bao nhiêu?
:::

::: exercise exr:rsb-shorten {level=2}
Cho $2 \le k \le n$, và cho $C$ là một mã GRS độ dài $n$ và số chiều $k$. Rút ngắn $C$ tại vị trí cuối (@def:hgol-shortened). Chứng minh rằng kết quả là một mã GRS độ dài $n - 1$ và số chiều $k - 1$, và tìm các điểm và các hệ số nhân của nó. Suy ra rằng các mã $[28, 24]$ và $[32, 28]$ thu được bằng cách rút ngắn $\operatorname{RS}_{256}[255, 251]$ có khoảng cách tối thiểu 5.
:::

::: exercise exr:rsb-other-run {level=2}
Cho $q \ge 3$, $n = q - 1$, $1 \le k < n$ và $b \in \mathbb{Z}$, và cho $\alpha$ sinh ra $\mathbb{F}_q^\times$. Chứng minh rằng mã cyclic độ dài $n$ với các không điểm $\alpha^b, \alpha^{b+1}, \dots, \alpha^{b+n-k-1}$ là một mã GRS số chiều $k$ với các điểm $\alpha^i$ và các hệ số nhân $\alpha^{-i(b-1)}$, với $0 \le i < n$.
:::

::: exercise exr:rsb-ternary {level=2}
Cho $m$ là cấp của $q$ modulo $n$. Chứng minh rằng mã BCH trên $\mathbb{F}_q$ với $b = 1$ và khoảng cách thiết kế $\delta \le n$ có số chiều ít nhất là
$$ n - m \Bigl( \delta - 1 - \Bigl\lfloor \frac{\delta - 1}{q} \Bigr\rfloor \Bigr) . $$
Tính cả hai vế với $q = 3$, $n = 26$ và $\delta = 5$.
:::

::: exercise exr:rsb-simplex-concat {level=2}
1. Giả sử mọi từ khác không của mã trong có cùng trọng số $d$. Chứng minh rằng mã nối tiếp có khoảng cách tối thiểu đúng bằng $dD$. Tìm các tham số với $\operatorname{RS}_8[7, k]$ và mã đơn hình nhị phân $[7, 3, 4]$.
2. Cho $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$, cho mã ngoài là $\{(a, \omega a, \omega^2 a) : a \in \mathbb{F}_4\}$ và cho mã trong là mã tầm thường $[2, 2, 1]$ trên $\mathbb{F}_2$. Chứng minh rằng khoảng cách tối thiểu lớn hơn $dD$.
:::

::: exercise exr:rsb-interleaved-cyclic {level=2}
Cho $C$ là một mã cyclic độ dài $n$ với đa thức sinh $g(x)$. Chứng minh rằng mã xen kẽ của $C$ với độ sâu $I$ là mã cyclic độ dài $In$ với đa thức sinh $g(x^I)$.
:::

::: exercise exr:rsb-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, cho $F$ là một trường và cho $a$ là một đơn ánh từ `Fin n` vào $F$. Chứng minh rằng một đa thức $p$ trên $F$ với $p(a_i) = 0$ với mọi $i$ và `p.natDegree < n` là đa thức không. Dùng `Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero`. Từ đây suy ra @thm:rsb-rs-mds như thế nào?
:::

::: exercise exr:rsb-self-dual {level=3}
Cho $q$ là một lũy thừa của 2, và cho $n = 2k \le q$ với $k \ge 1$. Chứng minh rằng với mọi bộ điểm phân biệt $\alpha_1, \dots, \alpha_n \in \mathbb{F}_q$, có đúng một cách chọn các hệ số nhân khác không $v_i$ với $v_i = u_i$ trong @thm:rsb-grs-dual. Khi đó mã GRS số chiều $k$ là tự đối ngẫu. Với $n = q$, đó là mã nào?
:::

::: exercise exr:rsb-bch-step {level=3}
Cho $\gcd(n, q) = 1$, cho $C \ne \{0\}$ là một mã cyclic độ dài $n$ trên $\mathbb{F}_q$ với tập xác định $T$, và cho $a$ nguyên tố cùng nhau với $n$.

1. Giả sử $T$ chứa $b, b + a, \dots, b + (\delta - 2)a$ modulo $n$, với $2 \le \delta \le n$. Chứng minh rằng $C$ có khoảng cách tối thiểu ít nhất là $\delta$.
2. Cho $C$ là mã cyclic nhị phân độ dài 17 với $T = \{1, 2, 4, 8, 9, 13, 15, 16\}$. Các bước nhảy 1 và 3 cho những cận nào?
3. Dùng các từ có trọng số chẵn để chứng minh $d \ge 5$ cho mã này.
:::

::: exercise exr:rsb-delsarte-bch {level=3}
Cho $n = 2^m - 1$, cho $\alpha$ sinh ra $\mathbb{F}_{2^m}^\times$ và cho $2t + 1 \le n$ với $t \ge 1$. Cho $C$ là mã BCH nhị phân độ dài $n$ với khoảng cách thiết kế $2t + 1$.

1. Chứng minh rằng $C^{\perp}$ gồm các từ $(\operatorname{Tr} f(\alpha^i))_{0 \le i < n}$ với $f = a_1 x + a_3 x^3 + \dots + a_{2t-1} x^{2t-1}$ và $a_j \in \mathbb{F}_{2^m}$.
2. Chứng minh rằng với $t = 1$, mọi từ khác không của $C^{\perp}$ có trọng số $2^{m-1}$.
3. Với $m = 4$ và $t = 3$, có $2^{12}$ đa thức $f$, nhưng $C^{\perp}$ có $2^{10}$ từ. Tìm các đa thức $f$ cho từ 0.
:::

::: exercise exr:rsb-wozencraft {level=3}
Cho $N = 2^m - 1$ và $0 < \omega < 1/2$, và lấy các mã trong của @eq:rsb-wozencraft.

1. Chứng minh rằng trong $N$ mã trong, có nhiều nhất $2^{2m h(\omega)}$ mã chứa một từ khác không có trọng số nhiều nhất là $2m\omega$.
2. Cho $0 < R < 1/2$ và $K = \lceil 2RN \rceil < N$. Chứng minh @prop:rsb-justesen cho các mã có mã ngoài là $\operatorname{RS}_{2^m}[N, K]$.
:::

::: exercise exr:rsb-compute-bch {level=3 compute=true}
Dùng @alg:rsb-bch để tính số chiều $k$ và khoảng cách tối thiểu $d$ của mọi mã BCH nhị phân độ dài 15 và 31 với $b = 1$. Với những khoảng cách thiết kế nào thì $d = \delta$? Sau đó tìm một mã cyclic độ dài 15, khác $\{0\}$, mà dãy số mũ liên tiếp dài nhất của nó cho một cận nhỏ hơn $d$.
:::

::: exercise exr:rsb-paper {level=4 source=reedsolomon1960}
Reed và Solomon đề xuất một bộ giải mã bằng bỏ phiếu. Bên nhận lấy mọi tập gồm $k$ vị trí của từ nhận được $y$, tìm đa thức bậc nhỏ hơn $k$ đi qua $k$ giá trị này, và cho đa thức đó một phiếu. Đa thức có nhiều phiếu nhất thắng.

1. Cho $f$ là thông điệp, và cho $y$ có $e$ lỗi. Chứng minh rằng $f$ nhận được ít nhất $\binom{n - e}{k}$ phiếu và mọi đa thức khác nhận được nhiều nhất $\binom{e + k - 1}{k}$ phiếu.
2. Suy ra rằng phép bỏ phiếu cho kết quả đúng khi $e \le (n - k)/2$.
3. Đếm số tập với $n = 15$, $k = 5$ và với $n = 255$, $k = 223$. Điều này nói gì về phương pháp?
4. Trong bài báo, hãy tìm xem các tác giả dùng những điểm nào, và họ được độ dài và bảng chữ cái nào.
:::
