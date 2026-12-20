---
title: Bài tập
source: content/T4-elliptic-curves/06-curves-finite-fields/exercises.md
source_hash: "d9cb20b5"
translator: agent
reviewed_by: ""
---

::: exercise exr:ecff-x3-plus-1-f7 {level=1}
Hãy đếm các điểm của $y^2 = x^3 + 1$ trên $\mathbb{F}_7$ bằng cách liệt kê các lập phương trong $\mathbb{F}_7$. Tìm $a_7$.
:::

::: exercise exr:ecff-a5 {level=1}
Hãy liệt kê các điểm của $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$ và tìm $a_5$. Kiểm tra đáp số bằng @eq:ecff-legendre-count.
:::

::: exercise exr:ecff-x3-minus-x-f7 {level=1}
Hãy liệt kê 8 điểm của $y^2 = x^3 - x$ trên $\mathbb{F}_7$. Đường cong này có siêu kỳ dị trên $\mathbb{F}_7$ không?
:::

::: exercise exr:ecff-lean-nine {level=1 lean=true}
Trong Lean, hãy chứng minh bằng `decide` rằng tập các cặp $(x, y) \in \mathbb{Z}/5 \times \mathbb{Z}/5$ với $y^2 = x^3 + x + 1$ có 8 phần tử. Thêm $O$, đường cong có 9 điểm trên $\mathbb{F}_5$.
:::

::: exercise exr:ecff-no-twenty {level=1}
Hãy chứng minh rằng không có đường cong eliptic nào trên $\mathbb{F}_{11}$ có 20 điểm. Chặn Hasse cho phép những số điểm nào?
:::

::: exercise exr:ecff-char-two {level=1}
Đường cong $y^2 + y = x^3$ có biệt thức $-27$, nên nó là một đường cong eliptic trên $\mathbb{F}_2$. Hãy đếm các điểm của nó trên $\mathbb{F}_2$, quyết định nó có siêu kỳ dị hay không, và tìm $\#E(\mathbb{F}_4)$ bằng @thm:ecff-extension-count.
:::

::: exercise exr:ecff-group-x3-plus-2 {level=2}
Trên $y^2 = x^3 + 2$ trên $\mathbb{F}_7$, cho $P = (0, 3)$. (a) Tính $2P$ bằng công thức tiếp tuyến, và suy ra $3P = O$. (b) Chứng minh rằng $Q = (3, 1)$ cũng thỏa mãn $3Q = O$, và $Q$ không phải là một bội của $P$. (c) Suy ra $E(\mathbb{F}_7) \cong \mathbb{Z}/3 \times \mathbb{Z}/3$ mà không cần tính cấp của các điểm khác.
:::

::: exercise exr:ecff-extension-2x-plus-1 {level=2}
Đường cong $y^2 = x^3 + 2x + 1$ có 7 điểm trên $\mathbb{F}_5$. Hãy tìm vết của nó, các nghiệm $\alpha$ và $\bar{\alpha}$, cùng $\#E(\mathbb{F}_{25})$ và $\#E(\mathbb{F}_{125})$.
:::

::: exercise exr:ecff-order-0-1 {level=2}
Hãy chạy @alg:ecff-order cho $P = (0, 1)$ trên $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$. Bạn có thể dùng $2P = (76, 62)$, $3P = (72, 5)$, $7P = (28, 8)$, $21P = O$ và $82P = -2P$. Cho biết $M$ sau bước 5, các phép kiểm tra của bước 7, và cấp của $P$.
:::

::: exercise exr:ecff-all-f5 {level=2}
Hãy đếm các điểm của $y^2 = x^3 + ax + b$ trên $\mathbb{F}_5$ với cả 25 cặp $(a, b)$. Những cặp nào không cho đường cong eliptic? Những số điểm nào xuất hiện, và có phải mọi số điểm mà chặn Hasse cho phép đều xuất hiện, như @thm:ecff-deuring dự đoán?
:::

::: exercise exr:ecff-37a-compute {level=2 compute=true}
Hãy chạy `Traces` từ `examples/T4/ecfp` trên $y^2 + y = x^3 - x$ với mọi số nguyên tố $p < 10^5$ khác 37. Kiểm tra $|a_p| \le 2\sqrt{p}$ tại mỗi $p$. Cho biết giá trị lớn nhất và nhỏ nhất của $a_p/(2\sqrt{p})$, số các $p$ có $a_p = 0$, và số giá trị trong mỗi khoảng của mười khoảng độ rộng $0.2$ trên $[-1, 1]$. So sánh các số đếm này với nửa đường tròn của @fig:ecff-sato-tate.
:::

::: exercise exr:ecff-degree-form {level=3}
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$ với vết $a$. (a) Chứng minh rằng $\deg(r\varphi - s) = qr^2 - ars + s^2$ với mọi số nguyên $r$ và $s$. (b) Suy ra $qx^2 - axy + y^2 \ge 0$ với mọi số thực $x$ và $y$. (c) Suy ra chặn Hasse từ (b), không dùng @eq:ecff-cauchy-schwarz.
:::

::: exercise exr:ecff-families {level=3}
(a) Cho $p \equiv 3 \pmod 4$ và $A \in \mathbb{F}_p$ với $A \ne 0$. Chứng minh rằng $y^2 = x^3 + Ax$ có $p + 1$ điểm trên $\mathbb{F}_p$. (b) Cho $p \equiv 2 \pmod 3$ với $p \ge 5$, và $B \in \mathbb{F}_p$ với $B \ne 0$. Chứng minh rằng $y^2 = x^3 + B$ có $p + 1$ điểm trên $\mathbb{F}_p$.
:::

::: exercise exr:ecff-fp2-torsion {level=3}
Cho $p \equiv 3 \pmod 4$ và $E : y^2 = x^3 - x$ trên $\mathbb{F}_p$. Chứng minh rằng $\varphi^2 = -p$, rằng $E(\mathbb{F}_{p^2}) = E[p + 1]$, và rằng $E(\mathbb{F}_{p^2}) \cong \mathbb{Z}/(p + 1) \times \mathbb{Z}/(p + 1)$. Kiểm tra số điểm với $p = 7$.
:::

::: exercise exr:ecff-fp-structure {level=3}
Cho $p \equiv 3 \pmod 4$ và $E : y^2 = x^3 - x$ trên $\mathbb{F}_p$. Chứng minh rằng $E(\mathbb{F}_p) \cong \mathbb{Z}/2 \times \mathbb{Z}/\tfrac{p + 1}{2}$. Dùng @thm:ecff-structure và các điểm cấp 2.
:::

::: exercise exr:ecff-supersingular-counts {level=3}
Cho $p \ge 5$ và $E$ là một đường cong siêu kỳ dị trên $\mathbb{F}_p$. Tìm $\#E(\mathbb{F}_{p^n})$ với $n$ lẻ và với $n$ chẵn. Chứng minh rằng $E(\mathbb{F}_{p^n})$ đạt dấu bằng trong chặn Hasse trên $\mathbb{F}_{p^n}$ khi và chỉ khi $n$ chẵn.
:::

::: exercise exr:ecff-hasse1936 {level=4 source=hasse1936}
Hasse phát biểu định lý của ông dưới dạng giả thuyết Riemann cho hàm zeta [@hasse1936]. Bài tập này cho thấy một chặn yếu trên mọi mở rộng sẽ cho chặn đầy đủ. Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$ với vết $a$, và cho $\alpha$, $\beta$ là các nghiệm của $T^2 - aT + q$, không dùng chặn Hasse. Giả sử có một hằng số $C$ sao cho $|\#E(\mathbb{F}_{q^n}) - q^n - 1| \le Cq^{n/2}$ với mọi $n \ge 1$. (a) Chứng minh rằng chuỗi $\sum_{n \ge 1} (\alpha^n + \beta^n) T^n$ hội tụ với số phức $|T| < q^{-1/2}$. (b) Chứng minh rằng trên miền đó nó bằng $\alpha T/(1 - \alpha T) + \beta T/(1 - \beta T)$, và suy ra $|\alpha|, |\beta| \le \sqrt{q}$. (c) Suy ra $|\alpha| = |\beta| = \sqrt{q}$ và $a^2 \le 4q$.
:::

::: exercise exr:ecff-deuring1941 {level=4 source=deuring1941}
Bài báo của Deuring [@deuring1941] nghiên cứu kỹ các đường cong siêu kỳ dị. Bài tập này cho một phép thử nhận biết chúng mà không cần đếm. Cho $p \ge 5$, $E : y^2 = f(x)$ với $f = x^3 + ax + b$ trên $\mathbb{F}_p$, và cho $c$ là hệ số của $x^{p-1}$ trong $f^{(p-1)/2}$. (a) Chứng minh rằng $\sum_{x \in \mathbb{F}_p} x^k$ bằng $-1$ nếu $k \ge 1$ và $(p - 1) \mid k$, và bằng 0 với các $k \ge 1$ còn lại. (b) Chứng minh rằng $a_p \equiv c \pmod p$, nên $E$ siêu kỳ dị khi và chỉ khi $c = 0$. (c) Dùng (b) để chứng minh lại @prop:ecff-x3-minus-x, và để tìm $a_{13}$ modulo 13 cho $y^2 = x^3 - x$.
:::
