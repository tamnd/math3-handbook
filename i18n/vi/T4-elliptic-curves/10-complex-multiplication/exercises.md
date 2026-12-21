---
title: "Bài tập"
source: content/T4-elliptic-curves/10-complex-multiplication/exercises.md
source_hash: "477914fc"
translator: agent
reviewed_by: ""
---

::: exercise exr:cmul-forms-twenty {level=1}
Hãy liệt kê các dạng rút gọn có biệt thức $-20$ theo @def:cmul-reduced, và tìm $h(-20)$. Hãy vẽ các nghiệm $\tau_f$ trong miền cơ bản $F$.
:::

::: exercise exr:cmul-sqrt-minus-three {level=1}
Cho $\mathcal{O} = \mathbb{Z}[\sqrt{-3}]$. (a) Hãy tìm biệt thức của nó và chuẩn dẫn của nó trong $\mathbb{Z}[\omega]$. (b) Hãy tìm các phần tử khả nghịch của nó, và so sánh với sáu phần tử khả nghịch của $\mathbb{Z}[\omega]$. (c) Hãy tìm dạng rút gọn $f$ với $\tau_f = \sqrt{-3}$, và chứng minh rằng $h(-12) = 1$.
:::

::: exercise exr:cmul-j-i {level=1}
Tại $\tau = i$, ta có $q = e^{-2\pi} \approx 0.0018674427$. Các hệ số tiếp theo của @eq:cmul-q-expansion là $c_4 = 20245856256$ và $c_5 = 333202640600$. Hãy cộng lần lượt bảy số hạng $1/q, 744, c_1q, \dots, c_5q^5$, và so sánh các tổng riêng với $j(i) = 1728$.
:::

::: exercise exr:cmul-primary {level=1}
Với $p = 5$ và $p = 17$, hãy liệt kê mọi cặp $(A, B)$ với $p = A^2 + B^2$. Hãy chọn những cặp có $B$ chẵn và $A + B \equiv 1 \pmod 4$. Hãy kiểm tra $a_p = 2A$ của @thm:cmul-gaussian-count bằng cách đếm các điểm của $y^2 = x^3 - x$ trên $\mathbb{F}_p$ bằng ký hiệu Legendre.
:::

::: exercise exr:cmul-lean-i-four {level=1 lean=true}
Tự đẳng cấu $[i]$ của $y^2 = x^3 - x$ tác động lên mặt xuyến dưới dạng $z \mapsto iz$. Hãy chứng minh trong Lean rằng `Complex.I ^ 4 = 1` và `Complex.I ^ 2 ≠ 1`, dùng `Complex.I_sq` và `norm_num`. Hãy suy ra rằng $[i]$ có cấp 4 trong nhóm các tự đẳng cấu của $E$.
:::

::: exercise exr:cmul-h-twenty-three {level=2}
(a) Hãy chứng minh rằng các dạng rút gọn có biệt thức $-23$ là $[1, 1, 6]$, $[2, 1, 3]$ và $[2, -1, 3]$, nên $h(-23) = 3$. (b) Hãy chứng minh rằng giá trị của $j$ tại các nghiệm của $[2, 1, 3]$ và $[2, -1, 3]$ là hai số phức liên hợp, và giá trị của $j$ tại nghiệm của $[1, 1, 6]$ là số thực. (c) Các nghiệm của $H_{-23}$ xấp xỉ $-3493225.69997$ và $737.84998 \pm 1764.0189i$. Hãy kiểm tra rằng tổng của chúng gần với hệ số $-3491750$ của $x^2$ sau khi đổi dấu.
:::

::: exercise exr:cmul-omega {level=2}
Cho $E$ là $y^2 = x^3 + 1$ trên $\mathbb{C}$, với $\operatorname{End}(E) = \mathbb{Z}[[\omega]]$. (a) Hãy chứng minh rằng đẳng giống đối ngẫu của $[\omega]$ là $[\omega]^2 = -1 - [\omega]$. (b) Hãy dùng (a) để đưa ra một chứng minh thứ hai cho @eq:cmul-omega-degree. (c) Hãy tìm sáu tự đồng cấu bậc 3, và chứng minh rằng tất cả chúng đều có hạt nhân $\{O, (0, 1), (0, -1)\}$.
:::

::: exercise exr:cmul-a-thirteen {level=2}
Hãy dùng $13 = 3^2 + 2^2$ để dự đoán $a_{13}$ và $\#E(\mathbb{F}_{13})$ với $E : y^2 = x^3 - x$. Hãy đếm các điểm bằng ký hiệu Legendre, và liệt kê chúng. Hãy kiểm tra rằng mọi điểm $P$ đều có $2P \in \{O, (0, 0)\}$.
:::

::: exercise exr:cmul-lattice-x3-plus-1 {level=2}
Cho $\Lambda$ là dàn của $y^2 = x^3 + 1$ theo @thm:ctor-j-agree. (a) Hãy chứng minh rằng $g_2(\Lambda) = 0$ và $g_3(\Lambda) = -4$. (b) Hãy chứng minh rằng $\omega\Lambda$ có cùng $g_2$ và $g_3$, và suy ra $\omega\Lambda = \Lambda$. (c) Cho $c \in \Lambda$ là một phần tử khác không có giá trị tuyệt đối nhỏ nhất. Hãy chứng minh rằng $\Lambda = c(\mathbb{Z} + \mathbb{Z}\omega)$, dùng sự kiện mỗi số phức cách một điểm nào đó của $\mathbb{Z}[\omega]$ không quá $1/\sqrt{3}$.
:::

::: exercise exr:cmul-seven-isogeny {level=2}
Cho $x_0 = (-7 + \sqrt{-7})/2$, $A = 3x_0$ và $B = 3x_0^2 - 35$, như trong chứng minh của @prop:cmul-j-values. (a) Hãy chứng minh rằng $x_0^2 + 7x_0 + 14 = 0$, và tìm $A$ và $B$ dưới dạng $u + v\sqrt{-7}$. (b) Hãy tìm $A' = -2A$ và $B' = A^2 - 4B$ của đường cong ảnh trong @prop:isog-two-isogeny. (c) Hãy chứng minh rằng đường cong ảnh có $j = -3375$.
:::

::: exercise exr:cmul-compute {level=2 compute=true}
(a) Hãy chạy `J` với 200 bit trên dạng $[1, 1, 41]$, và so sánh kết quả với $-640320^3$. Phần ảo lớn đến đâu? (b) Hãy chạy `Hilbert` với 200 bit cho mọi biệt thức $-100 \le D \le -3$. $D$ nào có bậc lớn nhất, và biệt thức nào có hệ số lớn nhất? (c) Hãy tìm độ chính xác nhỏ nhất có dạng $32k$ bit mà tại đó `Hilbert` thành công với $D$ đó.
:::

::: exercise exr:cmul-reduced-unique-proof {level=3}
Hãy chứng minh tính duy nhất trong @thm:cmul-reduced-unique mà không dùng khẳng định thứ hai của @prop:ell-fundamental-domain. (a) Với một dạng rút gọn $f = [a, b, c]$, hãy chứng minh rằng $f(x, y) \ge (a - |b| + c)\min(x^2, y^2)$. (b) Hãy suy ra rằng $a$ là giá trị nhỏ nhất của $f$ tại một cặp số nguyên nguyên tố cùng nhau. (c) Cho $f' = f \circ g$ là một dạng rút gọn, với $g \in \mathrm{SL}_2(\mathbb{Z})$. Hãy chứng minh rằng $f' = f$, trước hết khi $a < c$, rồi khi $a = c$.
:::

::: exercise exr:cmul-orders-proof {level=3}
Hãy chứng minh phần 1 của @thm:cmul-orders. Viết $\alpha = x + y\sqrt{-d}$ với $x, y \in \mathbb{Q}$, và chứng minh rằng vết và chuẩn nguyên buộc $2x$ và $2y$ là các số nguyên. Sau đó hãy chia trường hợp theo $-d \bmod 4$.
:::

::: exercise exr:cmul-gaussian-factor {level=3}
Hãy đưa ra một chứng minh thứ hai cho $\varphi \equiv 1$ modulo $2 + 2[i]$ trong @thm:cmul-gaussian-count. (a) Hãy chứng minh rằng $\ker(1 + [i]) = \{O, (0, 0)\}$. (b) Hãy chứng minh rằng $\ker(2 + 2[i])$ là nhóm con $H$ gồm 8 điểm trong chứng minh, và $2 + 2[i]$ tách được. (c) Hãy áp dụng @lem:isog-factor cho $1 - \varphi$, và suy ra các đồng dư thức đối với $A$ và $B$.
:::

::: exercise exr:cmul-real-boundary {level=3}
(a) Hãy chứng minh rằng $g_k(\bar{\Lambda}) = \overline{g_k(\Lambda)}$ với $k = 2, 3$, và suy ra $j(-\bar\tau) = \overline{j(\tau)}$. (b) Hãy chứng minh rằng $j$ nhận giá trị thực trên trục ảo và trên toàn bộ biên của $F$. Trên cung tròn, hãy dùng $-\bar\tau = -1/\tau$. (c) Ngược lại, cho $\tau \in F$ với $j(\tau)$ thực. Hãy dùng @thm:ell-uniformization và khẳng định thứ hai của @prop:ell-fundamental-domain để chứng minh rằng $\tau$ nằm trên biên của $F$ hoặc trên trục ảo.
:::

::: exercise exr:cmul-eisenstein-proof {level=3}
Hãy đưa ra một chứng minh thứ hai cho các đồng dư thức trong @prop:cmul-eisenstein-count. (a) Hãy chứng minh rằng 12 điểm tìm được trong chứng minh tạo thành $\ker 2(1 - [\omega])$, và $2(1 - [\omega])$ tách được. (b) Hãy áp dụng @lem:isog-factor cho $1 - \varphi$, và suy ra $\varphi \equiv 1$ modulo $2(1 - [\omega])$. (c) Hãy chuyển điều này thành $a$ lẻ, $b$ chẵn và $a + b \equiv 1 \pmod 3$.
:::

::: exercise exr:cmul-gauss1801 {level=4 source=gauss1801}
Gauss viết các dạng dưới dạng $ax^2 + 2bxy + cy^2$, với định thức $b^2 - ac$, và nghiên cứu chúng trong Phần V của [@gauss1801]. (a) Hãy chứng minh rằng các dạng có định thức $-n$ với $\gcd(a, 2b, c) = 1$ của ông chính là các dạng nguyên thủy có biệt thức $-4n$ với hệ số giữa chẵn của ta. (b) Hãy chứng minh rằng mọi dạng có biệt thức $-4n$ đều có hệ số giữa chẵn, nên số lớp của Gauss với định thức $-n$ là $h(-4n)$. (c) Gauss đã phỏng đoán rằng mỗi số lớp chỉ xuất hiện với hữu hạn định thức. Hãy tìm các $n \le 100$ với $h(-4n) = 1$ từ @eq:cmul-class-one-list.
:::

::: exercise exr:cmul-heegner1952 {level=4 source=heegner1952}
Cho $p \equiv 3 \pmod 4$ là một số nguyên tố với $p \ge 7$, và $k = (p + 1)/4$. (a) Giả sử $h(-p) = 1$. Hãy chứng minh rằng $x^2 + x + k$ là số nguyên tố với $0 \le x \le k - 2$. Nếu $\ell$ là một ước nguyên tố của một giá trị hợp số, hãy xét dạng $[\ell, 2x + 1, (x^2 + x + k)/\ell]$. (b) Ngược lại, hãy chứng minh rằng nếu $h(-p) > 1$ thì có một giá trị với $0 \le x \le k - 2$ là hợp số. (c) Heegner chứng minh @thm:cmul-class-one năm 1952, và Stark tìm ra một chứng minh độc lập năm 1967 [@stark1967]. Hãy dùng định lý để tìm mọi $p$ như vậy, và kiểm tra rằng $x^2 + x + 41$ là số nguyên tố với $0 \le x \le 39$.
:::

## Cùng trao đổi

1. Vì sao một dàn có một nhân tử $\alpha \notin \mathbb{Z}$ lại có một $\tau$ là nghiệm của một phương trình bậc hai? Hãy giải thích điều đó bằng @fig:cmul-opening.
2. Các giá trị $j(\tau_f)$ được tìm bằng một chuỗi giải tích, thế nhưng chúng lại là các số nguyên đại số. Những bước nào của Mục 10.5 dùng giải tích, và những bước nào dùng đại số?
3. Hãy dạy lại: hãy giải thích, với @fig:cmul-gaussian, vì sao $a_p$ của $y^2 = x^3 - x$ bằng hai lần một số lẻ với mọi $p \equiv 1 \pmod 4$.
4. Dự án: với `Hilbert`, hãy tính $H_D$ cho mọi $D$ với $h(D) = 2$ và $|D| \le 100$. Hãy phân tích mỗi đa thức modulo một vài số nguyên tố $p$, và liên hệ các nghiệm modulo $p$ với các đường cong của Atkin và Morain.
