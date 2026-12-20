---
title: Bài tập
source: content/T4-elliptic-curves/05-two-descent/exercises.md
source_hash: "aa623340"
translator: agent
reviewed_by: ""
---

::: exercise exr:tdsc-image-origin {level=1}
Trên $y^2 = x^3 - x$, lấy $e_1 = 0$, $e_2 = 1$, $e_3 = -1$. Hãy tính $\delta(0, 0)$, $\delta(1, 0)$ và $\delta(-1, 0)$, và kiểm tra rằng tích của ba cặp là $(1, 1)$.
:::

::: exercise exr:tdsc-divisors {level=1}
Hãy liệt kê các ước không có ước chính phương của 2 và của 6, với dấu bất kỳ. Nếu $d_1$ chạy trên danh sách thứ nhất và $d_2$ chạy trên danh sách thứ hai, có bao nhiêu ứng viên, và bao nhiêu ứng viên qua được phép thử $d_1d_2 > 0$?
:::

::: exercise exr:tdsc-real-conic {level=1}
Phương trình $2x^2 = -y^2 + 1$ có giải được trên $\mathbb{R}$ không? Trên $\mathbb{Q}$ thì sao? Còn $2x^2 = -y^2 - 1$ thì sao?
:::

::: exercise exr:tdsc-covering-x3-x {level=1}
Hãy viết ra phủ $C_{1,2}$ của $y^2 = x^3 - x$, với $e_1 = 0$, $e_2 = 1$, $e_3 = -1$. Hãy tìm một điểm hữu tỉ trên nó với $v = 0$, và tìm ảnh của điểm đó trên đường cong.
:::

::: exercise exr:tdsc-lean-mod8 {level=1 lean=true}
Trong Lean, hãy chứng minh bằng `decide` rằng 3 không phải là bình phương modulo 8, dưới dạng `∀ x : ZMod 8, x ^ 2 ≠ 3`. Hãy chứng minh thêm rằng mọi bình phương modulo 8 là 0, 1 hoặc 4, và 2 không phải là bình phương modulo 8. Những bước nào của @sec:tdsc-local và @sec:tdsc-examples dùng các sự kiện này?
:::

::: exercise exr:tdsc-x3-4x-isogeny {level=2}
@prop:tdsc-n2-n3 tìm hạng của $y^2 = x^3 - 4x$ bằng phép xuống thang 2 đầy đủ. Hãy tìm lại nó bằng đẳng giống bậc 2, như trong @sec:tdsc-isogeny. Hãy chứng tỏ rằng $\alpha$ chạm tới cả bốn lớp $\pm 1$, $\pm 2$, và $\bar{\alpha}$ trên $y^2 = x^3 + 16x$ chỉ chạm tới 1.
:::

::: exercise exr:tdsc-x3-9x-isogeny {level=2}
Hãy tìm hạng của $y^2 = x^3 - 9x$ bằng đẳng giống bậc 2. Đường cong đi cặp là $y^2 = x^3 + 36x$; hãy loại các ứng viên 2, 3 và 6 của nó bằng các phép thử tại 2 và 3.
:::

::: exercise exr:tdsc-grid-36 {level=2}
Lấy lưới của @fig:tdsc-grid cho $y^2 = x^3 - 36x$. (a) Có bao nhiêu trong 64 ô thất bại ở phép thử thực? (b) Hãy tìm các điểm nguyên chạm tới $(2, 3)$, $(3, 6)$ và $(-2, -2)$. (c) Hãy chứng tỏ rằng $(2, 1)$ không được chạm tới, dùng chứng minh của @prop:tdsc-n6.
:::

::: exercise exr:tdsc-x3-5x {level=2}
Hãy tìm hạng của $y^2 = x^3 + 5x$ bằng đẳng giống bậc 2. Hãy chứng tỏ rằng $\alpha$ có ảnh $\{1, 5\}$, tìm một điểm trên đường cong đi cặp $y^2 = x^3 - 20x$ với $\bar{\alpha} = -1$, và loại lớp 2 bằng một phép thử tại 5.
:::

::: exercise exr:tdsc-n7 {level=2}
Hãy kiểm tra rằng $(25, 120)$ nằm trên $E_7 : y^2 = x^3 - 49x$, và tính ảnh của nó qua $\delta$. Hãy chứng tỏ bằng @thm:tors-nagell-lutz rằng nó có cấp vô hạn. Điều này nói gì về số 7?
:::

::: exercise exr:tdsc-congruent-table {level=2 compute=true}
Hãy chạy @alg:tdsc-rank trên $E_n : y^2 = x^3 - n^2x$ với mọi $n \leq 50$ không có ước chính phương, với cận tìm kiếm $B = 100$. Hãy liệt kê các $n$ có hạng Selmer $s > 0$ và các $n$ có $f < s$. Hãy nâng cận cho các khoảng trống, và nói khoảng trống nào không cận nào lấp được.
:::

::: exercise exr:tdsc-torsion-index {level=2}
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ có hạng $r$, và cho $t$ là số điểm $P$ của $E(\mathbb{Q})$ với $2P = O$. Hãy chứng tỏ rằng $|E(\mathbb{Q})/2E(\mathbb{Q})| = t \cdot 2^r$. Với các đường cong của @sec:tdsc-isogeny chỉ có một điểm hữu tỉ cấp 2, điều này cho gì?
:::

::: exercise exr:tdsc-doubling {level=3}
Cho $E$ là @eq:tdsc-full-two và $P = (x, y)$ với $y \neq 0$. Hãy chứng tỏ rằng
$$ x(2P) - e_1 = \frac{\bigl((x - e_1)^2 - (e_1 - e_2)(e_1 - e_3)\bigr)^2}{4y^2} , $$
nên thành phần thứ nhất của $\delta(2P)$ là 1, như @thm:tdsc-descent-hom dự đoán. Hãy kiểm tra công thức trên $y^2 = x^3 - 36x$ tại $P = (-3, 9)$.
:::

::: exercise exr:tdsc-rational-roots {level=3}
Cho $E : y^2 = (x - e_1)(x - e_2)(x - e_3)$ với các số hữu tỉ phân biệt $e_i$, không phải tất cả đều nguyên. Chọn một số nguyên $c > 0$ sao cho mọi $ce_i$ đều nguyên. Hãy chứng tỏ rằng $(x, y) \mapsto (c^2x, c^3y)$ ánh xạ $E(\mathbb{Q})$ lên các điểm của một đường cong có các nghiệm nguyên $c^2e_i$, và nó không làm thay đổi $\delta$. Hãy suy ra rằng @thm:tdsc-image-finite và @thm:tdsc-rank-formula đúng với $E$.
:::

::: exercise exr:tdsc-odd-classes {level=3}
Cho $p$ là một số nguyên tố lẻ và $c$ là một số nguyên không phải bình phương modulo $p$. (a) Hãy chứng tỏ bằng @prop:tdsc-local-test rằng $\mathbb{Q}_p^\times/\mathbb{Q}_p^{\times 2}$ có đúng bốn lớp của 1, $c$, $p$ và $cp$. (b) Những số nào trong 10, 15, $-1$, $1/5$ và 6 là bình phương trong $\mathbb{Q}_5$? (c) Hãy chứng tỏ rằng $-1$ là một bình phương trong $\mathbb{Q}_p$ đúng khi $p \equiv 1 \pmod 4$.
:::

::: exercise exr:tdsc-alpha-first {level=3}
Trên $E_n : y^2 = x^3 - n^2x$, điểm $T_1 = (0, 0)$ đóng vai trò của $T$ trong @sec:tdsc-isogeny, với $a = 0$ và $b = -n^2$. Hãy chứng tỏ rằng $\alpha(P)$ là thành phần thứ nhất của $\delta(P)$ với mọi điểm $P$. Hãy suy ra rằng ảnh của $\alpha$ là tập các thành phần thứ nhất của ảnh của $\delta$, và kiểm tra điều này với $n = 6$.
:::

::: exercise exr:tdsc-selmer-cubic-local {level=4 source=selmer1951}
Đường bậc ba của Selmer $3x^3 + 4y^3 + 5z^3 = 0$ của @prop:tdsc-selmer-cubic được nghiên cứu trong [@selmer1951]. Hãy tìm một điểm trên $\mathbb{R}$, và các điểm trên $\mathbb{Q}_2$, $\mathbb{Q}_3$ và $\mathbb{Q}_5$. Với $\mathbb{Q}_2$ lấy $x = y = 1$, với $\mathbb{Q}_5$ lấy $y = 1$ và $z = 0$, và với $\mathbb{Q}_3$ lấy $x = 0$, $z = 1$ và tìm $y$ gần 7.
:::

::: exercise exr:tdsc-quartic-model {level=4 source=birch1963}
Birch và Swinnerton-Dyer chạy các phép xuống thang của họ bằng máy, với các phủ viết dưới dạng phương trình bậc bốn $w^2 = g(M, N)$ [@birch1963]. Lấy phủ $C_{-3,-1}$ của $y^2 = x^3 - 36x$, với các phương trình $v^2 - 3u^2 = 6t^2$ và $u^2 + w^2 = 2t^2$. (a) Hãy tham số hóa conic thứ nhất bằng các đường thẳng qua điểm $(u, v, t) = (1, 3, 1)$ của nó. (b) Hãy thế vào phương trình thứ hai để được một phương trình bậc bốn $w^2 = g(M, N)$. (c) Hãy tìm hai điểm hữu tỉ trên phương trình bậc bốn đó và ảnh của chúng trên đường cong.
:::
