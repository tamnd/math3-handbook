---
title: "Lời giải"
source: content/A7-commutative-algebra/09-hilbert-samuel/solutions.md
source_hash: "6a3fc4b3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hsam-opening
1. Đó là $x^2, xz, z^2, xy, yz$, với các ảnh $u^4, u^2v^2, v^4, u^3v, uv^3$. Đây là năm đơn thức bậc $4$ theo $u, v$.
2. Mặt phẳng có vành $k[x, y]$ và $n + 1$ dạng. Đường thẳng có $k[x]$ và một dạng trong mỗi bậc.
3. Các đơn thức nằm ngoài $(xy)$ là $x^n$ và $y^n$. Vậy có $1$ dạng với $n = 0$ và có $2$ dạng với mỗi $n \ge 1$.
:::

::: answer chk:hsam-graded
1. Iđêan thứ nhất thì có, vì $(x + y^2, y^2) = (x, y^2)$. Iđêan thứ hai thì không. Nó chứa $x + y^2$, nhưng phần bậc $1$ của phần tử này là $x$ không phải là một bội của $x + y^2$.
2. Tầng $p^n\mathbb{Z}/p^{n + 1}\mathbb{Z}$ được sinh bởi lũy thừa bậc $n$ của lớp $T$ của $p$, và nó có $p$ phần tử. Vậy vành này là $\mathbb{F}_p[T]$.
3. Dạng bậc thấp nhất của $y - x^2$ là $y$, nên nón tiếp xúc là đường thẳng $y = 0$, tức là tiếp tuyến. Dạng bậc thấp nhất của $x^2y - x^4 - y^4$ là $x^2y$. Nón tiếp xúc là đường thẳng $x = 0$, được đếm hai lần, cùng với đường thẳng $y = 0$.
:::

::: answer chk:hsam-hilbert
1. Theo @eq:hsam-hypersurface-series, chuỗi là $(1 + t + t^2)/(1 - t)^2$. Vậy $H(n) = (n + 1) + n + (n - 1) = 3n$ với $n \ge 1$, và $P = 3n$. Tại $n = 0$, hàm bằng $1$.
2. Với $(x^2)$, tử số là $1 - t^2$. Với $m = xy$, ta có $(x^2 : xy) = (x)$ với tử số $1 - t$. Vậy $N = 1 - t^2 - t^2(1 - t) = 1 - 2t^2 + t^3 = (1 - t)(1 + t - t^2)$. Chia cho $(1 - t)^2$, ta được chuỗi của ví dụ thứ ba.
3. Các đơn thức còn lại là $1, x, y, xy$, nên $H_S = 1, 2, 1, 0, 0, \dots$ và $P_S = 0$. Chuỗi là $(1 + t)^2$, nên $c = 0$.
:::

::: answer chk:hsam-samuel
1. Vành $A/(x^n)$ có cơ sở $x^i, x^iy$ với $i < n$, nên độ dài của nó là $2n$. Bậc là $1$, như với $2n - 1$.
2. Với $\mathbb{Z}_{(p)}$, độ dài của $\mathbb{Z}/p^n$ là $n$. Với $k[x]/(x^3)$, đó là $\min(n, 3)$.
3. Cấp là $s = 3$. Các tầng là $1, 2, 3, 3, \dots$, nên các độ dài là $0, 1, 3, 6, 9, \dots$. Đó là $3n - 3$ với $n \ge 2$.
:::

::: answer chk:hsam-three
1. Với $k[x, y]_{(x, y)}$, cả ba số đều là $2$. Xích $0 \subset (x) \subset (x, y)$ cho $\dim \ge 2$, và $x, y$ sinh ra $\mathfrak{m}$, nên $\delta \le 2$. Với $k[x]/(x^3)$, cả ba số đều là $0$.
2. Ta có $\ell(M/p^nM) = n + 1$ với $n \ge 1$, nên $d(M) = 1$.
3. Ở đây $\chi_{\mathfrak{q}, M} = \chi_{\mathfrak{q}, N} = n$, và $L = k$ có $\chi_{\mathfrak{q}, L} = 1$. Vậy $\rho = 1$, có bậc $0 < 1$. Ta có $N \cap \mathfrak{q}^n = (x^n)$ với $n \ge 1$, trong khi $\mathfrak{q}^nN = (x^{n + 1})$. Vậy $c = 0$ không được, còn $c = 1$ thì được.
:::

::: answer chk:hsam-dimension
1. Vành này có các iđêan nguyên tố tối tiểu $(x)$ và $(y, z)$, với các thương có số chiều $2$ và $1$, nên số chiều của nó là $2$. Modulo $x$, nó là $k[y, z]$, có số chiều $2$, vì $x$ nằm trong iđêan nguyên tố $(x)$. Modulo $y$, nó là $k[x, z]/(xz)$, có số chiều $1$. Modulo $x - y$, nó là $k[x, z]/(x^2, xz)$, có số chiều $1$.
2. Vành địa phương của $k[x, y, z]$ tại gốc tọa độ có số chiều $3$. Dùng phần 1 của @prop:hsam-hypersurface hai lần.
3. Không gian $\mathfrak{m}/\mathfrak{m}^2$ có cơ sở $x, y$, nên cận là $\dim A \le 2$. Đây không phải là đẳng thức, vì $\dim A = 1$.
:::

::: answer chk:hsam-parameters
1. Với mọi cặp số như vậy. Trong $A/(x^a, z^b)$, các lớp của $x$ và $z$ là lũy linh, và $y^2 = xz$, nên $y$ cũng lũy linh.
2. Cả ba, từng phần tử một, vì $\dim A = 1$. Các thương là $k[y]/(y^2)$ theo $x$, $k[x]/(x^2)$ theo $y$ và $k[x]/(x^3)$ theo $y - x$. Với $y$, lưu ý rằng $1 + x$ khả nghịch.
3. Cặp $x + y, z$. Thương là $k[x]/(x^2)$, và số chiều là $2$.
:::

::: answer chk:hsam-multiplicity
1. Các cấp là $2$, $3$ và $1$.
2. Ta có $e((x), A) = \ell(k[y]/(y^2)) = 2$ và $e((y), A) = \ell(k[x]/(x^3)) = 3$. Đường thẳng $x = 0$ là tổng quát, còn $y = 0$ là nón tiếp xúc.
3. Ta có $\sum_{i < n}(3i + 1) = (3n^2 - n)/2$. Hệ số cao nhất là $3/2$, nên $e(A) = 2! \cdot 3/2 = 3$.
:::

## Bài tập

::: solution exr:hsam-plane
Các đơn thức $x^ay^b$ với $a + b = n$ được cho bởi $a = 0, \dots, n$. Vậy $H(n) = n + 1$ với mọi $n \ge 0$, $P = n + 1$, và chuỗi là $1/(1 - t)^2$. Môđun $(x, y)$ có cùng các thành phần trừ ở bậc $0$, nơi nó bằng không. Vậy hàm của nó là $0, 2, 3, 4, \dots$, đa thức của nó lại là $n + 1$, và chuỗi của nó là $1/(1 - t)^2 - 1 = (2t - t^2)/(1 - t)^2$.
:::

::: solution exr:hsam-two-lines
Hàm là $1, 2, 2, \dots$, và $1 + 2t/(1 - t) = (1 + t)/(1 - t)$. Đa thức Hilbert là $2$. Hai hàm chỉ khác nhau tại $n = 0$.
:::

::: solution exr:hsam-extra-point
Một đơn thức $x^ay^b$ nằm ngoài $(x^2, xy)$ khi $a = 0$, hoặc $a = 1$ và $b = 0$. Vậy bậc $1$ có $x$ và $y$, và mọi bậc $n$ khác có $y^n$. Với hàm thứ hai, ta để lại thêm $xy$. Các đơn thức nằm ngoài $(x^2, xy^2)$ là các $y^n$, $x$ và $xy$. Điều này cho $1, 2, 2, 1, 1, \dots$.
:::

::: solution exr:hsam-cone
Phép nhân với $f = xz - y^2$ trên $k[x, y, z]$ là đơn ánh và nâng bậc lên $2$ đơn vị. Vậy $H(n) = \binom{n + 2}{2} - \binom{n}{2} = 2n + 1$.

Với $(y^2)$, phép đệ quy bắt đầu bằng tử số $1$ của iđêan không, và $(0 : y^2) = 0$. Vậy $N = 1 - t^2$, và chuỗi là $(1 - t^2)/(1 - t)^3 = (1 + t)/(1 - t)^2$, với các hệ số $(n + 1) + n$. Xét một thứ tự đơn thức có $y^2 > xz$, chẳng hạn thứ tự từ điển với $y$ đứng đầu. Khi đó đơn thức cao nhất của $gf$ là đơn thức cao nhất của $g$ nhân với $y^2$. Vậy các đơn thức cao nhất của $(f)$ sinh ra $(y^2)$. Theo lập luận đứng sau @alg:hsam-monomial, các đơn thức nằm ngoài $(y^2)$ cho một cơ sở của cả hai thương.
:::

::: solution exr:hsam-node-cusp
1. Trên đường cong nút, $y^2 = x^2(1 + x)$, và trên đường cong lùi, $y^2 = x \cdot x^2$. Trong cả hai trường hợp, $y^2 \in (x^2)$. Vậy một đơn thức $x^{n - j}y^j$ với $j \ge 2$ nằm trong $(x^{n - j + 2}y^{j - 2})$. Lặp lại điều này cho đến khi số mũ của $y$ là $0$ hoặc $1$.
2. Đặt $B = k[x]_{(x)}$. Vành $C = B[y]/(y^2 - g(x))$ với $g = x^2 + x^3$ hoặc $g = x^3$ là tự do trên $B$ với cơ sở $1, y$. Nó nguyên trên $B$, nên mỗi iđêan tối đại của nó nằm trên iđêan tối đại của $B$ (@prop:intx-field) và chứa $x$. Vì $C/xC = k[y]/(y^2)$, chỉ có một iđêan như vậy. Vậy $C$ là vành địa phương, và $C = A$. Theo phần 1, $\mathfrak{m}^n = x^nB \oplus x^{n - 1}yB$ với $n \ge 1$. Do đó $\mathfrak{m}^n/\mathfrak{m}^{n + 1} \cong B/xB \oplus B/xB$, có độ dài $2$. Cùng với $\ell(A/\mathfrak{m}) = 1$, tổng là $1 + 2(n - 1) = 2n - 1$.
:::

::: solution exr:hsam-independent
1. Nếu $\deg F > \deg G$, thì $F(n)/G(n) \to \infty$, mâu thuẫn với $F(n) \le G(n)$ với $n$ đủ lớn. Cho $M \ne 0$. Với $\mathfrak{m}^N \subseteq \mathfrak{q} \subseteq \mathfrak{m}$, các độ dài cho $\chi_{\mathfrak{m}, M}(n) \le \chi_{\mathfrak{q}, M}(n) \le \chi_{\mathfrak{m}, M}(Nn)$ với $n$ đủ lớn. Theo bổ đề Nakayama, các đa thức này dương với $n$ đủ lớn, nên hệ số cao nhất của chúng dương. Phép thế $Nn$ không làm đổi bậc, nên cả ba bậc trùng nhau. Với $M = 0$, cả ba đa thức đều là $0$.
2. Ta có $\mathfrak{m}^3 = (x^3, x^2y, xy^2, y^3) \subseteq \mathfrak{q}$, và $xy \notin \mathfrak{q}$. Vậy $N = 3$.
3. Vành $k[x, y]$ là tự do trên $k[x^2, y^2]$ với cơ sở $1, x, y, xy$. Vậy $\ell(A/\mathfrak{q}^n) = 4\binom{n + 1}{2} = 2n(n + 1)$. Ở đây $\chi_{\mathfrak{m}, A} = \binom{n + 1}{2}$. Các hệ số cao nhất là $2$ và $1/2$, và chúng khác nhau, dù các bậc trùng nhau.
:::

::: solution exr:hsam-d-le-delta
Các tích của $i$ phần tử lấy trong $r$ phần tử sinh sinh ra $\mathfrak{q}^i$. Có $\binom{i + r - 1}{r - 1}$ tích như vậy nếu $r \ge 1$, nên $\mathfrak{q}^i/\mathfrak{q}^{i + 1}$ là một thương của tổng của ngần ấy bản sao của $A/\mathfrak{q}$. Lấy tổng theo $i < n$, ta được $\ell(A/\mathfrak{q}^n) \le \ell(A/\mathfrak{q})\binom{n + r - 1}{r}$. Vế phải có bậc $r$ theo $n$, nên $d(A) \le r$. Nếu $r = 0$, thì $\mathfrak{q} = 0$ và độ dài là $\ell(A)$ với mọi $n \ge 1$, nên $d(A) = 0$. Với $r = \delta(A)$, đây chính là khẳng định. Việc $\chi_{\mathfrak{q}, A}$ là một đa thức vẫn đến từ @thm:hsam-samuel.
:::

::: solution exr:hsam-cone-parameters
1. Ta có $\dim A = 2$, và $A/(x, z) = k[y]/(y^2)$ có độ dài $2$. Vậy $(x, z)$ là một iđêan định nghĩa với hai phần tử sinh. Nhưng $A/(x, y) = k[z]_{(z)}$ có độ dài vô hạn.
2. Iđêan $\mathfrak{m}^2$ được sinh bởi các tích của hai trong các phần tử $x, y, z$. Trừ $y^2$, tất cả đều có một nhân tử thuộc $\{x, z\}$, và $y^2 = xz \in \mathfrak{q}\mathfrak{m}$. Vậy $\mathfrak{m}^2 = \mathfrak{q}\mathfrak{m}$, và nhân với $\mathfrak{m}^{n - 1}$ cho $\mathfrak{m}^{n + 1} = \mathfrak{q}\mathfrak{m}^n$. Do đó $\mathfrak{m}^{n + 1} = \mathfrak{q}^n\mathfrak{m} \subseteq \mathfrak{q}^n \subseteq \mathfrak{m}^n$. Các độ dài cho $n^2 \le \chi_{\mathfrak{q}, A}(n) \le (n + 1)^2$ với $n$ đủ lớn, nên hệ số cao nhất là $1$ và $e(\mathfrak{q}, A) = 2 = e(A)$.
:::

::: solution exr:hsam-powers
Với $n$ đủ lớn, $\chi_{\mathfrak{q}^a, M}(n) = \ell(M/\mathfrak{q}^{an}M) = \chi_{\mathfrak{q}, M}(an)$. Hệ số của $n^d$ ở vế phải là $a^d$ nhân với hệ số đó của $\chi_{\mathfrak{q}, M}$. Nếu $\mathfrak{m}^N \subseteq \mathfrak{q}$, thì phần 3 của @prop:hsam-multiplicity-rules cho $e(\mathfrak{q}, A) \le e(\mathfrak{m}^N, A) = N^d e(A)$.
:::

::: solution exr:hsam-hilbert
Với $r = 0$, hàm bằng $0$ với $n$ đủ lớn. Cho $r \ge 1$, cho $x$ là phần tử sinh cuối cùng, và cho $K$ và $L$ là hạt nhân và đối hạt nhân của $x$ trên $M$. Chúng là các môđun phân bậc hữu hạn sinh trên $S/xS$, vành được sinh bởi $r - 1$ phần tử. Theo giả thiết quy nạp, $H_K$ và $H_L$ là các đa thức có bậc nhiều nhất $r - 2$ với $n$ đủ lớn, hoặc bằng không. Theo @eq:hsam-difference, $H_M(n + 1) - H_M(n)$ cũng vậy. Bây giờ @lem:hsam-difference cho thấy $H_M$ là một đa thức với $n$ đủ lớn, có bậc nhiều nhất $r - 1$.

Bậc $1$ của $x$ làm cho vế trái là hiệu của hai giá trị kề nhau. Nếu $x$ có bậc $s$, ta chỉ kiểm soát được $H_M(n + s) - H_M(n)$. Với $k[x, y]$ có các bậc $1$ và $2$, các đơn thức $x^{n - 2b}y^b$ cho $H(n) = \lfloor n/2 \rfloor + 1$. Đó là $(n + 2)/2$ với $n$ chẵn và $(n + 1)/2$ với $n$ lẻ, một đa thức khác nhau trên mỗi lớp modulo $2$.
:::

::: solution exr:hsam-dim-le-d
Cho $\mathfrak{p}$ là một iđêan nguyên tố khác không của miền nguyên $A$ với $d(A) = 1$, và cho $0 \ne x \in \mathfrak{p}$. Theo @cor:hsam-drop, $d(A/xA) \le 0$. Vậy $\ell(A/(\mathfrak{m}^n + xA))$ là hằng với $n$ đủ lớn. Khi đó hai lũy thừa kề nhau của iđêan tối đại của $A/xA$ trùng nhau, và theo bổ đề Nakayama chúng bằng $0$. Vậy $\mathfrak{m}^n \subseteq xA \subseteq \mathfrak{p}$ với một $n$ nào đó, và $\mathfrak{p} = \mathfrak{m}$.

Bước tổng quát là bước trong bài: một xích $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_l$ của $A$ cho một xích có độ dài $l - 1$ trong $C = A/(\mathfrak{p}_0 + xA)$ với $x \in \mathfrak{p}_1 \setminus \mathfrak{p}_0$, và $d(C) \le d(A) - 1$.

Trong chính $A$, phần tử $x$ có thể là một ước của không, và khi đó sự tăng trưởng không nhất thiết giảm. Cho $A$ là vành địa phương của $k[x, y, z]/(xy, xz)$ tại gốc tọa độ, $\mathfrak{p}_0 = (y, z)$ và $\mathfrak{p}_1 = \mathfrak{m}$. Phần tử $x$ nằm trong $\mathfrak{p}_1$ và không nằm trong $\mathfrak{p}_0$. Nhưng $d(A) = 2$, và $A/xA = k[y, z]_{(y, z)}$ cũng có $d = 2$. Trong $A/\mathfrak{p}_0 = k[x]_{(x)}$, sự tăng trưởng giảm từ $1$ xuống $0$.
:::

::: solution exr:hsam-dimension
Hai mệnh đề cho $\dim A \le d(A) \le \delta(A)$. Đặt $d = \dim A = \operatorname{ht}(\mathfrak{m})$. Theo @thm:kpit-converse, $\mathfrak{m}$ là tối tiểu trên một iđêan $\mathfrak{q}$ với $d$ phần tử sinh. Khi đó nó là iđêan nguyên tố duy nhất chứa $\mathfrak{q}$, nên $\operatorname{rad}(\mathfrak{q}) = \mathfrak{m}$ và $\delta(A) \le d$. Trái lại, @thm:kpit-height chỉ cho lại $\dim A \le \delta(A)$, và đó không phải là bất đẳng thức còn thiếu.

Với phần thứ hai, cho $\mathfrak{p}$ là tối tiểu trên $I = (a_1, \dots, a_n)$ trong $B$. Trong vành địa phương Noether $B_{\mathfrak{p}}$, các iđêan nguyên tố chứa $IB_{\mathfrak{p}}$ tương ứng với các iđêan nguyên tố của $B$ nằm giữa $I$ và $\mathfrak{p}$ (@thm:lclz-prime-correspondence). Chỉ còn lại $\mathfrak{p}$, nên $IB_{\mathfrak{p}}$ là một iđêan định nghĩa. Do đó $\operatorname{ht}(\mathfrak{p}) = \dim B_{\mathfrak{p}} \le \delta(B_{\mathfrak{p}}) \le n$, trong đó @prop:lclz-height cho đẳng thức. Điều này chỉ dùng $\dim \le d \le \delta$ từ @sec:hsam-three, chứ không dùng @thm:kpit-converse. Vậy đây là một chứng minh mới của định lý độ cao, và không có vòng luẩn quẩn nào.
:::

::: solution exr:hsam-order
Đối hạt nhân của $f \colon R \to R/\mathfrak{M}^n$ là $R/(fR + \mathfrak{M}^n) = A/\mathfrak{m}^n$. Hạt nhân gồm các $g$ với $fg \in \mathfrak{M}^n$. Các cấp cộng lại, nên điều này có nghĩa là $\operatorname{ord}(g) \ge n - s$ hoặc $g = 0$, tức là $g \in \mathfrak{M}^{n - s}$. Đó là dãy khớp cần tìm. Vành $R/\mathfrak{M}^n$ có cơ sở là các đơn thức bậc nhỏ hơn $n$, nên độ dài của nó là $\binom{n + 1}{2}$. Theo tính cộng tính, $\ell(A/\mathfrak{m}^n) = \binom{n + 1}{2} - \binom{n - s + 1}{2} = sn - \binom{s}{2}$ với $n \ge s$. Bậc là $1 = \dim A$, và $e(A) = 1! \cdot s$.
:::

::: solution exr:hsam-associativity
Cho $0 = M_0 \subsetneq \dots \subsetneq M_s = M$ với $M_i/M_{i - 1} \cong A/\mathfrak{p}_i$. Theo phần 2 của @prop:hsam-multiplicity-rules, $e(\mathfrak{q}, M) = \sum_i e(\mathfrak{q}, A/\mathfrak{p}_i)$. Theo phần 1 và @cor:hsam-module-dimension, chỉ các $i$ với $\dim A/\mathfrak{p}_i = d$ có đóng góp.

Cho $\mathfrak{p}$ là một iđêan nguyên tố với $\dim A/\mathfrak{p} = d$. Nó là một iđêan nguyên tố tối tiểu, và chỉ có hữu hạn iđêan như vậy. Địa phương hóa xích tại $\mathfrak{p}$. Thương $(A/\mathfrak{p}_i)_{\mathfrak{p}}$ bằng không trừ khi $\mathfrak{p}_i \subseteq \mathfrak{p}$, tức là trừ khi $\mathfrak{p}_i = \mathfrak{p}$. Trong trường hợp đó, nó là trường thặng dư của $A_{\mathfrak{p}}$, có độ dài $1$. Vậy $\ell_{A_{\mathfrak{p}}}(M_{\mathfrak{p}})$ là số các $i$ với $\mathfrak{p}_i = \mathfrak{p}$, và từ đó suy ra công thức.

Với $k[x, y]/(x^2y)$, các iđêan nguyên tố là $(x)$ và $(y)$, với các độ dài $2$ và $1$, và cả hai thương đều có bội $1$. Tổng là $3$, bằng cấp của $x^2y$.
:::

::: solution exr:hsam-samuel-theory
Hướng dẫn. Một ví dụ là tham số $x$ trên đường cong nút, với $e((x), A) = \ell(k[y]/(y^2)) = 2$. Với một đường cong phẳng $f = 0$ có cấp $s$ trên một trường vô hạn, chọn $a \in k$ với $f_s(1, a) \ne 0$. Điều này làm được: $f_s(1, T)$ là một đa thức khác không, vì $f_s$ là một dạng khác không, nên nó có hữu hạn nghiệm. Với $u = y - ax$, thương $A/(u)$ có độ dài $s$. Đặc biệt, $u$ không chia hết $f$ trong $R$, và $u$ sinh ra một iđêan nguyên tố của $R$. Nếu $uh \in fR$, viết $uh = fg$. Khi đó $u$ là một ước của $g$, và $h \in fR$. Vậy $u$ là một phần tử không là ước của không trên $A$, và @eq:hsam-one-parameter cho $e((u), A) = s = e(A)$. Kết quả của Samuel cho một vành địa phương Noether tổng quát với trường thặng dư vô hạn cho một hệ tham số sinh ra một iđêan có cùng bội với $\mathfrak{m}$.
:::

::: solution exr:hsam-serre
Hướng dẫn cho $d = 1$. Phức Koszul của $x$ trên $M$ là $x \colon M \to M$, nên $H_0 = M/xM$ và $H_1 = \{u \in M : xu = 0\}$. Các phép nhân $x^n \colon M \to M$ có các hạt nhân $K_n$ tăng dần, nên từ một lúc nào đó chúng là hằng, $K_n = K$ với $n \ge N$. Trên $M' = M/K$, phần tử $x$ không là ước của không, nên $\ell(M'/x^nM') = n\,\ell(M'/xM')$ và $e((x), M') = \ell(M'/xM')$. Điều này cũng đúng với $M' = 0$. Môđun $K$ bị triệt tiêu bởi $x^N$, nên nó có độ dài hữu hạn và $e((x), K) = 0$. Dãy $0 \to H_1 \to K \to K \to K/xK \to 0$ cho $\ell(K/xK) = \ell(H_1)$. Nếu $xu \in K$ thì $u \in K$, nên $K \cap xM = xK$ và $0 \to K/xK \to M/xM \to M'/xM' \to 0$ là khớp. Vậy $\ell(H_0) - \ell(H_1) = \ell(M'/xM') = e((x), M)$. Trong chứng minh tổng quát, bổ đề Artin-Rees tham gia khi phức Koszul được lọc bởi các lũy thừa của $\mathfrak{q}$ và các độ dài được so sánh với $n$ đủ lớn.
:::

::: solution exr:hsam-compute
Các giá trị là $1, 4, 7, 10, 13, 16, 19$ với $n = 0, \dots, 6$. Chẳng hạn, với $n = 2$, có $10$ đơn thức và ba định thức con là độc lập, nên còn lại $7$. Với $n = 3$, có $20$ đơn thức và $12$ tích, có hạng $10$. Hai quan hệ giữa các tích đến từ việc khai triển theo một hàng lặp lại của ma trận. Bài kiểm thử `TestTwistedCubic` trong `examples/A7/hilbert` làm phần đại số tuyến tính trên trường có $101$ phần tử, và `TestFunctionAndSeries` chạy cả hai thuật toán trên $(y^2, yz, z^2)$.
:::

::: solution exr:hsam-lean
Phát biểu này có trong thư viện, cho đa thức `Polynomial.hilbertPoly p d`.

```lean
import Mathlib

example (F : Type*) [Field F] [CharZero F] (p : Polynomial F) (d : ℕ) :
    ∃! h : Polynomial F, ∃ N : ℕ, ∀ n > N,
      PowerSeries.coeff n (p * PowerSeries.invOneSubPow F d : PowerSeries F)
        = h.eval (n : F) := by
  exact Polynomial.existsUnique_hilbertPoly p d
```
:::
