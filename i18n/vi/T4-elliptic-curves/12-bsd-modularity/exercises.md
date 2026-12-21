---
title: "Bài tập"
source: content/T4-elliptic-curves/12-bsd-modularity/exercises.md
source_hash: "644fe1b6"
translator: agent
reviewed_by: ""
---

::: exercise exr:bsdm-traces-37 {level=1}
Cho $E$ là $y^2 + y = x^3 - x$. Hãy đếm các điểm của $E$ trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$, rồi tìm $a_2$, $a_3$, $a_5$ và các nhân tử $N_p/p$ của @eq:bsdm-partial-product.
:::

::: exercise exr:bsdm-conductor-32 {level=1}
Cho $E$ là $y^2 = x^3 - x$. (a) Hãy tìm $\Delta$ và $c_4$, và chứng minh rằng 2 là số nguyên tố xấu duy nhất. (b) Hãy giải thích vì sao phương trình là tối tiểu tại 2. (c) Hãy chứng minh rằng rút gọn tại 2 là rút gọn cộng, nên $E$ không nửa ổn định. (d) Độ dẫn bằng $32$, theo thuật toán Tate [@cremona1997]. Điều này dùng phần nào của @def:bsdm-conductor?
:::

::: exercise exr:bsdm-frey-odd {level=1}
Lấy các giá trị minh họa $A = 3$, $B = 5$ của @fig:bsdm-frey, khi đó $C = 8$, và đường cong $y^2 = x(x - 3)(x + 5)$. Hãy tìm $\Delta$ và $c_4$. Hãy chứng minh rằng rút gọn tại 3 và tại 5 là rút gọn nhân, như trong phần (b) của @prop:bsdm-frey-discriminant.
:::

::: exercise exr:bsdm-lean-flt-four {level=1 lean=true}
Mathlib chứng minh `FermatLastTheoremFor 4` dưới tên `fermatLastTheoremFour`. Hãy dùng nó để chứng minh trong Lean rằng $a^4 + b^4 \ne c^4$ với các số tự nhiên khác không $a$, $b$, $c$, rồi với các số nguyên khác không. Điều này bao quát phần nào của chứng minh @thm:bsdm-flt?
:::

::: exercise exr:bsdm-gamma0-cosets {level=1}
(a) Hãy chứng minh rằng $\Gamma_0(2)$ có chỉ số 3 trong $\mathrm{SL}_2(\mathbb{Z})$, với các đại diện lớp kề $I$, $S$ và $ST$. (b) Hãy tìm đại diện $I$ hoặc $ST^j$, $-5 \le j \le 5$, mà lớp kề theo $\Gamma_0(11)$ của nó chứa $\begin{pmatrix} 1 & 0 \\ 4 & 1 \end{pmatrix}$.
:::

::: exercise exr:bsdm-parity {level=1}
Cho $w(E) = -1$. Hãy đặt $s = 1$ trong @eq:bsdm-functional-equation và suy ra $L(E, 1) = 0$. Khi đó dạng yếu dự đoán gì về $E(\mathbb{Q})$?
:::

::: exercise exr:bsdm-local-37 {level=2}
Với 37a, rút gọn tại 37 là rút gọn nhân không tách. (a) Hãy chứng minh rằng nhân tử địa phương tại 37 là $(1 + 37^{-s})^{-1}$, và $a_{37^k} = (-1)^k$. (b) Hãy tìm $a_{74}$ và $a_{111}$. (c) Hãy chứng minh, không cần liệt kê, rằng rút gọn của $y^2 + y = x^3 - x$ tại 37 có đúng 39 điểm trên $\mathbb{F}_{37}$, tính cả điểm nút.
:::

::: exercise exr:bsdm-level-eleven-ten {level=2}
(a) Hãy khai triển $q(1 - q)^2(1 - q^2)^2 \cdots (1 - q^{10})^2$ đến $q^{10}$, trong đó các nhân tử $(1 - q^{11n})^2$ không ảnh hưởng. Hãy kiểm tra rằng các hệ số là $1, -2, -1, 2, 1, 2, -2, 0, -2, -2$. (b) Với 11a3, lấy $a_2 = -2$, $a_3 = -1$, $a_5 = 1$ và $a_7 = -2$, và hãy dựng $a_n$ với $n \le 10$ theo @prop:bsdm-local-factor. Hãy so sánh.
:::

::: exercise exr:bsdm-frey-disc {level=2}
Với $y^2 = x^3 + (B - A)x^2 - ABx$, hãy tính $b_2$, $b_4$, $b_6$ và $b_8$, rồi $\Delta = -b_2^2b_8 - 8b_4^3 - 27b_6^2 + 9b_2b_4b_6$. Hãy chứng minh rằng $\Delta = 16A^2B^2(A + B)^2$ mà không dùng các nghiệm, và suy ra $\Delta = 16(abc)^{2p}$ với một đường cong Frey.
:::

::: exercise exr:bsdm-root-number-six {level=2}
Cho $E_6$ là $y^2 = x^3 - 36x$, đường cong của số đồng dư 6, có độ dẫn $N = 576$. (a) Hãy kiểm tra rằng $P = (-3, 9)$ nằm trên $E_6$, và $x(2P) = 25/4$. Hãy suy ra từ Chương 3 rằng $P$ có cấp vô hạn. (b) Hạng của $E_6(\mathbb{Q})$ bằng 1 [@cremona1997]. Dạng yếu và @eq:bsdm-parity dự đoán số gốc nào? (c) Chương trình tìm được $w = -1$ và $L'(E_6, 1) = 1.902460049018$. Điều này có phù hợp với (b) và với quy tắc của @thm:cnum-parity cho $n \equiv 6 \pmod 8$ không?
:::

::: exercise exr:bsdm-compute {level=2 compute=true}
Hãy dùng `Partial` của `examples/T4/lseries` để tính $P_E(X)$ cho 11a3, 37a, 389a và 5077a tại 61 cận $X = 10^{3 + k/20}$, $0 \le k \le 60$. Hãy khớp một đường thẳng với các điểm $(\log\log X, \log P_E(X))$ bằng phương pháp bình phương tối thiểu, và so sánh các hệ số góc với các hạng. Hãy lặp lại phép khớp trên 9 cận $X = 10^{k/4}$, $4 \le k \le 12$. Khoảng nào cho các hệ số góc gần các hạng hơn?
:::

::: exercise exr:bsdm-l-eleven {level=2}
Với 11a3, hãy dùng @eq:bsdm-l-one với $w = 1$ và $e^{-2\pi/\sqrt{11}} = 0.1504008$ để tính $L(E, 1)$ từ các số hạng $n \le 7$. Hãy so sánh các tổng riêng với $\Omega_E/25 = 0.2538418609$. Cần bao nhiêu số hạng để được sáu chữ số thập phân?
:::

::: exercise exr:bsdm-convergence-product {level=3}
Hãy đưa ra một chứng minh thứ hai rằng tích Euler của @eq:bsdm-l-function hội tụ khi $\operatorname{Re} s > 3/2$. (a) Cho $x_p$ là các số phức, mỗi số nguyên tố một số, với $\sum_p |x_p| < \infty$ và $x_p \ne -1$. Hãy chứng minh rằng $\prod_{p \le X}(1 + x_p)$ hội tụ đến một giới hạn khác không khi $X \to \infty$. (b) Hãy viết nhân tử địa phương tại $p$ dưới dạng $1 + x_p(s)$, và chứng minh rằng $|x_p(s)| \le 8p^{1/2 - \sigma}$ với $\sigma = \operatorname{Re} s > 3/2$. (c) Hãy suy ra $L(E, s) \ne 0$ khi $\operatorname{Re} s > 3/2$.
:::

::: exercise exr:bsdm-frey-two {level=3}
Hãy chứng minh phần (c) của @prop:bsdm-frey-discriminant. (a) Hãy đặt $x = 4X$ và $y = 8Y + 4X$ trong @eq:bsdm-frey, và chứng minh rằng nó trở thành
$$ Y^2 + XY = X^3 + \frac{B - A - 1}{4}X^2 - \frac{AB}{16}X , $$
với các hệ số nguyên khi $A \equiv 3 \pmod 4$ và $32 \mid B$. (b) Hãy chứng minh rằng phương trình mới có $\Delta' = (abc)^{2p}/2^8$ và $c_4' = A^2 + AB + B^2$. (c) Hãy suy ra rằng rút gọn tại 2 là rút gọn nhân, và độ dẫn là $\prod_{q \mid abc} q$.
:::

::: exercise exr:bsdm-local-factor-roots {level=3}
Hãy đưa ra một chứng minh thứ hai cho chặn trong @prop:bsdm-local-factor. Cho $p$ là một số nguyên tố tốt và viết $1 - a_pT + pT^2 = (1 - \alpha T)(1 - \beta T)$. (a) Hãy chứng minh rằng $\alpha$ và $\beta$ là hai số phức liên hợp với $|\alpha| = |\beta| = \sqrt{p}$. (b) Hãy chứng minh rằng $a_{p^k} = \sum_{i + j = k}\alpha^i\beta^j$, và suy ra $|a_{p^k}| \le (k + 1)p^{k/2}$. (c) Hãy chứng minh rằng $a_{p^k} = (\alpha^{k + 1} - \beta^{k + 1})/(\alpha - \beta)$, và liên hệ nó với công thức chứa $\sin((k + 1)\theta)$.
:::

::: exercise exr:bsdm-deduce-flt {level=3}
Hãy hoàn tất các bước quy về trong chứng minh @thm:bsdm-flt. (a) Hãy chứng minh rằng một nghiệm nguyên dương của $x^p + y^p = z^p$ cho một nghiệm với $\gcd(x, y, z) = 1$, và khi đó các số hạng của nó đôi một nguyên tố cùng nhau, với đúng một số chẵn. (b) Dùng việc $p$ lẻ, hãy tìm một hoán vị của $(x, y, -z)$ và một dấu chung cho ra một nghiệm chuẩn hóa $(a, b, c)$. (c) Hãy kiểm tra rằng @prop:bsdm-frey-discriminant không dùng tính dương của $a$, $b$, $c$. (d) Hãy viết ra chuỗi của @fig:bsdm-proof-map, và nêu tên kết quả được trích dẫn dùng ở mỗi bước.
:::

::: exercise exr:bsdm-birch1965 {level=4 source=birch1965}
Birch và Swinnerton-Dyer làm việc với các đường cong $y^2 = x^3 - Dx$ [@birch1965]. (a) Cho $p \equiv 3 \pmod 4$ với $p \nmid 2D$. Hãy chứng minh rằng $N_p = p + 1$, bằng cách ghép cặp $x$ với $-x$. (b) Hãy suy ra rằng nhân tử của @eq:bsdm-partial-product tại một $p$ như vậy là $1 + 1/p$ với mọi $D$, nên chỉ các số nguyên tố $p \equiv 1 \pmod 4$ mới phân biệt được các đường cong này. (c) Với $D = 1$, chương trình cho $L(E, 1) = 0.6555143886$ và $\Omega_E = 5.2441151086$. Hãy tính $L(E, 1)/\Omega_E$. Với $\#E(\mathbb{Q})_{\mathrm{tors}} = 4$ và $c_2 = 2$ [@cremona1997], @eq:bsdm-strong dự đoán cấp nào của Ш?
:::

::: exercise exr:bsdm-frey1986 {level=4 source=frey1986}
Frey nhận thấy rằng các đường cong của ông sẽ có biệt thức quá lớn so với độ dẫn [@frey1986]. (a) Lấy $A = 3$, $B = 32$, $C = 35$, thỏa các điều kiện của một nghiệm chuẩn hóa, chỉ trừ việc chúng không phải là lũy thừa bậc $p$. Hãy dùng @exr:bsdm-frey-two để tìm biệt thức tối tiểu $\Delta'$ và độ dẫn $N$ của $y^2 = x(x - 3)(x + 32)$. Hãy tính $\log|\Delta'|/\log N$. (b) Với đường cong Frey của một nghiệm có $p \ge 5$, hãy chứng minh rằng $\log|\Delta'|/\log N \ge 2p - 8\log 2/\log 6$. (c) Szpiro đưa ra giả thuyết rằng $|\Delta| \le C_\varepsilon N^{6 + \varepsilon}$ với biệt thức tối tiểu của mọi đường cong, trong đó $C_\varepsilon$ chỉ phụ thuộc vào $\varepsilon > 0$. Hãy giải thích vì sao việc có nghiệm với vô hạn số nguyên tố $p$ sẽ mâu thuẫn với giả thuyết đó.
:::

## Cùng trao đổi

1. Các tích của @fig:bsdm-opening không hội tụ, vậy mà chúng đã dự đoán được giả thuyết. Chúng đo cái gì?
2. @prop:bsdm-37-check khớp mười chữ số. Đó là bao nhiêu bằng chứng, khi Mục 12.6 đã bao quát hạng 1?
3. Hãy dạy lại: hãy giải thích, với @fig:bsdm-proof-map, vì sao một đường cong có biệt thức $16(abc)^{2p}$ không thể tồn tại, cho một người bạn chỉ biết phát biểu của định lý lớn Fermat.
4. Dự án: hãy mở rộng phép tìm kiếm của @fig:bsdm-ranks đến $|a_4|, |a_6| \le 400$ bằng `Survey`, và tìm xem những lớp mới nào có hạng 2 xuất hiện dưới độ dẫn 1000.
