---
title: "Lời giải"
source: content/A7-commutative-algebra/08-completion-artin-rees/solutions.md
source_hash: "39e95e4f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:acmp-opening
1. Theo @eq:acmp-four-squares, $182^2 + 1 = 53 \cdot 625$. Vậy $(182 + 625s)^2 + 1 \equiv 625(53 + 364s) \pmod{5^5}$. Ta cần $53 + 364s \equiv 3 + 4s \equiv 0 \pmod 5$, nên $s = 3$, và nghiệm là $182 + 1875 = 2057$.
2. Các bình phương modulo $4$ là $0$ và $1$, còn $-1 \equiv 3$. Với $p = 2$, bắt đầu với $1^2 + 1 = 2$. Hệ số $2x$ của $s$ bằng $0$ modulo $2$, nên phương trình cho $s$ là $1 + 0 \cdot s \equiv 0 \pmod 2$, phương trình này vô nghiệm.
3. Không. Nếu $x^2 = 5$, thì $x \equiv 0 \pmod 5$, nên $x^2 \equiv 0 \pmod{25}$, nhưng $5 \not\equiv 0 \pmod{25}$.
:::

::: answer chk:acmp-topology
1. Các hiệu là $28$, $31$ và $81 = 3^4$. Hai hiệu đầu không chia hết cho $3$, nên $80$ là gần nhất.
2. $2 \cdot M_0 = (2)$ không chứa trong $M_1 = (4)$.
3. Vì $x + I^2 = \{x\}$, mọi tập con đều mở. Tôpô này là rời rạc.
:::

::: answer chk:acmp-completion
1. Các chữ số là $2, 3, 1$, nên các thành phần là $2$, $2 + 3 \cdot 5 = 17$ và $17 + 25 = 42$. Kiểm tra: $3 \cdot 2 = 6 \equiv 1 \pmod 5$, $3 \cdot 17 = 51 \equiv 1 \pmod{25}$ và $3 \cdot 42 = 126 \equiv 1 \pmod{125}$.
2. $1 + x + 2x^3$. Thật vậy, $(1 + 2x + x^2)(1 + x + 2x^3) \equiv 1 + 3x + 3x^2 + 3x^3 \equiv 1 \pmod{x^4}$ trên $\mathbb{F}_3$.
3. Theo $(x^2)$, đầy đủ hóa là $k[[x]]$. Các thương $k[x]/(x^{2n})$ là các tầng cách một tầng của tháp ứng với $(x)$, và một dãy tương thích được xác định khi biết các thành phần cách một. Theo $(1)$, đầy đủ hóa là $0$.
:::

::: answer chk:acmp-artin-rees
1. $40 = 2^3 \cdot 5$, nên $c = 3$ với $I = (2)$ và $c = 1$ với $I = (5)$.
2. Các hạng tử bậc thấp nhất $y^2$ có bậc $2$, nên $N \cap I^5 = I^3N$ theo @ex:acmp-artin-rees.
3. Đó là các đa thức $\sum_n a_n t^n$ với $x^n \mid a_n$. Với $z = xt$, vành này là $k[x][z] = k[x, z]$, một vành đa thức hai biến, vì $x$ và $xt$ độc lập đại số.
:::

::: answer chk:acmp-exact
1. $2^n(\mathbb{Z}/12) = 4\mathbb{Z}/12$ với $n \ge 2$, nên đầy đủ hóa là $\mathbb{Z}/4$. Ngoài ra $\mathbb{Z}_2 \otimes \mathbb{Z}/12 \cong \mathbb{Z}_2/12\mathbb{Z}_2 = \mathbb{Z}_2/4\mathbb{Z}_2 \cong \mathbb{Z}/4$, vì $3$ khả nghịch trong $\mathbb{Z}_2$.
2. Theo $(5)$: $0 \to \mathbb{Z}_5 \xrightarrow{5} \mathbb{Z}_5 \to \mathbb{Z}/5 \to 0$. Theo $(3)$: $0 \to \mathbb{Z}_3 \xrightarrow{5} \mathbb{Z}_3 \to 0 \to 0$, vì $3^n(\mathbb{Z}/5) = \mathbb{Z}/5$. Ở đây $5$ khả nghịch trong $\mathbb{Z}_3$.
3. Ở bổ đề Artin-Rees, bổ đề cho thấy bộ lọc $(N \cap I^nM)$ là ổn định.
:::

::: answer chk:acmp-noetherian
1. $50 = 2 \cdot 5^2$, nên $\operatorname{in}(50)$ là lớp của $50$ trong $(25)/(125)$, tức $2x^2$ trong $\mathbb{F}_5[x]$. Với $f = y^2 - x^2 - x^3$, dạng đầu là $y^2 - x^2$.
2. Với $\mathfrak{a} = (x)$, ta có $\operatorname{in}(x) = x$ ở bậc $1$, và $x \cdot x = 0$. Vậy $\operatorname{in}(x)^2 = 0$.
3. Đầy đủ hóa đó là $k[[x, y]]/(xy)$, theo @ex:acmp-quotient. Nó là Noether theo @thm:acmp-noetherian. Nó không phải miền nguyên, vì $xy = 0$ với $x, y \neq 0$.
:::

::: answer chk:acmp-krull-intersection
1. $I^n = (4)$ với $n \ge 2$, nên giao là $(4) = \{0, 4, 8\}$. Ta cần $r \in (2)$ với $4(1 - r) \equiv 0 \pmod{12}$, chẳng hạn $r = 4$.
2. $M \cong k[x]/(x^3) \times k[x]/(x - 1)$. Trên nhân tử thứ nhất $x$ lũy linh, còn trên nhân tử thứ hai $x$ tác động như $1$. Vậy giao là nhân tử thứ hai, tức môđun con sinh bởi $x^3$.
3. Theo phần 3 của @cor:acmp-embeds, $J_1 = J_1\hat{A} \cap A = J_2\hat{A} \cap A = J_2$.
:::

::: answer chk:acmp-hensel
1. $6$ và $11$. Cả hai đều bằng $1$ modulo $5$, và $x^2 - 6$ và $x^2 - 11$ có nghiệm đơn $1$. Các bình phương modulo $5$ là $0, 1, 4$, nên $2$ không là bình phương.
2. $f(1) = -5$ và $f'(1) = 3$, với $3 \cdot 17 = 51 \equiv 1 \pmod{25}$. Vậy nghiệm là $1 + 5 \cdot 17 = 86 \equiv 11 \pmod{25}$. Kiểm tra: $11^3 = 1331 = 53 \cdot 25 + 6$.
3. Bốn nghiệm. Modulo $5$, cả $1, 2, 3, 4$ đều là nghiệm, và tại đó $4x^3 \not\equiv 0$, nên mỗi nghiệm nâng lên thành đúng một nghiệm. Mọi nghiệm đều rút gọn về một trong các số này, nên không có nghiệm nào khác. Đó là $1$, $i$, $-i$ và $-1$, với $i \equiv 2$ là nghiệm của $x^2 + 1$.
:::

## Bài tập

::: solution exr:acmp-roots
Modulo $5$ các nghiệm là $2$ và $3$, modulo $25$ là $7$ và $18$, và modulo $125$ là $57$ và $68$. Một nghiệm modulo $5^{n+1}$ rút gọn thành một nghiệm modulo $5^n$. Ngược lại, giả sử $x^2 + 1 = 5^nc$ với $n \ge 1$. Khi đó $(x + 5^ns)^2 + 1 \equiv 5^n(c + 2xs) \pmod{5^{n+1}}$, và $2x$ nguyên tố cùng nhau với $5$. Vậy có đúng một $s$ modulo $5$ thỏa mãn, và mỗi nghiệm có đúng một nút con. Cây có hai đường đi, $2, 7, 57$ và $3, 18, 68$.
:::

::: solution exr:acmp-geometric
Trong $(1 - x)(1 + x + x^2 + \cdots)$, hạng tử hằng là $1$, và với $n \ge 1$ hệ số của $x^n$ là $1 - 1 = 0$. Vậy nghịch đảo là $\sum x^n$. Tương tự, $(1 - 2x)\sum 2^nx^n = 1$, vì hệ số của $x^n$ là $2^n - 2 \cdot 2^{n-1} = 0$.
:::

::: solution exr:acmp-six
Mọi phần tử khác không của $(6^n)$ có giá trị tuyệt đối ít nhất là $6^n$. Do đó một $a$ khác không với $|a| < 6^n$ không nằm trong $(6^n)$, và giao bằng $0$. Theo định lý: $\mathbb{Z}$ là một miền nguyên Noether và $(6) \neq \mathbb{Z}$, nên áp dụng được phần 3.
:::

::: solution exr:acmp-kx
Gửi $f = \sum a_nx^n$ đến dãy các phần cắt cụt $f_m = \sum_{n < m} a_nx^n$ trong $k[x]/(x^m)$. Dãy này tương thích. Các hệ số bậc nhỏ hơn $m$ của $f + g$ và $fg$ là các hệ số của $f_m + g_m$ và $f_mg_m$, nên đây là một đồng cấu vành. Nó là đơn ánh, vì $f_{n+1}$ cho thấy $a_n$. Nó là toàn ánh: trong một dãy tương thích, đại diện bậc nhỏ hơn $m + 1$ mở rộng đại diện bậc nhỏ hơn $m$ thêm một hạng tử $a_mx^m$, và $\sum a_mx^m$ được gửi đến dãy đó.

Cho $f$ nằm ngoài $(x)$, tức $a_0 \neq 0$. Phương trình $fg = 1$ nói rằng $b_0 = a_0^{-1}$ và $a_0b_n = -\sum_{i=1}^{n} a_ib_{n-i}$ với các hệ số $b_n$ của $g$, và điều này xác định các hệ số đó. Vậy $f$ khả nghịch. Mọi $f$ khác không đều có dạng $x^nv$ với $n$ là chỉ số nhỏ nhất mà $a_n \neq 0$ và $v$ khả nghịch. Nếu $J \neq 0$ là một iđêan và $n$ là số mũ nhỏ nhất như vậy trong $J$, thì $x^n \in J$, và mọi phần tử của $J$ đều là bội của $x^n$. Vậy $J = (x^n)$.
:::

::: solution exr:acmp-rees-noetherian
1. Vì $A$ là Noether, $I = (a_1, \dots, a_s)$. Mỗi phần tử của $I^nt^n$ là một tổng các tích của $n$ phần tử trong số các $a_it$, với hệ số trong $A$. Vậy $x_i \mapsto a_it$ ánh xạ $A[x_1, \dots, x_s]$ lên $A[It]$. Vành đa thức là Noether theo định lý cơ sở Hilbert, và các thương của nó cũng vậy.
2. Ánh xạ $\varphi : k[x, y, u, v] \to A[It]$ với $u \mapsto xt$ và $v \mapsto yt$ là toàn ánh, vì $I = (x, y)$. Nó gửi $xv - yu$ thành $xyt - yxt = 0$. Theo modulo $xv - yu$, ta có thể thay mỗi tích $xv$ bởi $yu$, và quá trình này dừng, vì số mũ của $x$ giảm. Vậy mỗi lớp là một tổ hợp của các đơn thức $x^ay^bu^c$ và các đơn thức $y^bu^cv^d$ với $d \ge 1$. Ảnh của chúng là
$$ x^{a+c}y^bt^c \qquad \text{và} \qquad x^cy^{b+d}t^{c+d} . $$
Ở loại thứ nhất, số mũ của $x$ ít nhất bằng số mũ của $t$, còn ở loại thứ hai thì nhỏ hơn. Trong mỗi loại, có thể đọc ra các số mũ $a, b, c$ hoặc $b, c, d$. Vậy các ảnh này là những đơn thức khác nhau, và chúng độc lập tuyến tính. Do đó một tổ hợp có ảnh bằng $0$ thì bằng $0$, và hạt nhân là $(xv - yu)$.
:::

::: solution exr:acmp-z-six
Theo định lý phần dư Trung Hoa (A4, @thm:rcrt-crt), $\mathbb{Z}/6^n \cong \mathbb{Z}/2^n \times \mathbb{Z}/3^n$, và các đẳng cấu này giao hoán với các phép rút gọn. Vậy giới hạn là $\varprojlim \mathbb{Z}/2^n \times \varprojlim \mathbb{Z}/3^n = \mathbb{Z}_2 \times \mathbb{Z}_3$. Các lũy đẳng là $(0, 0)$, $(1, 1)$, $(1, 0)$ và $(0, 1)$. Phần tử $(1, 0)$ bằng $1$ modulo $4$ và bằng $0$ modulo $9$, nên nó bằng $9$ modulo $36$. Vì $9 = 3 + 1 \cdot 6$, các chữ số của nó là $3, 1$. Phần tử $(0, 1)$ là $1 - 9 \equiv 28 = 4 + 4 \cdot 6$, với các chữ số $4, 4$. Kiểm tra: $9^2 = 81 = 2 \cdot 36 + 9$ và $28^2 = 784 = 21 \cdot 36 + 28$.
:::

::: solution exr:acmp-nilpotent
Giả sử $I^m = 0$. Với $n \ge m$ ta có $M/I^nM = M$, và các ánh xạ giữa các thương này là ánh xạ đồng nhất. Một dãy tương thích có $x_n = x_m$ với $n \ge m$, và với $n < m$ thì $x_n$ là lớp của $x_m$. Vậy $x \mapsto (x \bmod I^nM)_n$ là song ánh. Trong một vành địa phương Artin, iđêan tối đại là iđêan nguyên tố duy nhất, nên nó là căn của $0$. Một lũy thừa nào đó của nó bằng $0$ (@prop:nart-radical-power, vì một vành Artin là Noether). Vậy vành đó đầy đủ $\mathfrak{m}$-adic.
:::

::: solution exr:acmp-local
1. Ánh xạ $\hat{A} \to A/\mathfrak{m}$, $(a_n) \mapsto a_1$, là toàn ánh với hạt nhân $\hat{\mathfrak{m}}$, một iđêan tối đại. Nếu $a_1 \neq 0$, thì không $a_n$ nào nằm trong $\mathfrak{m}/\mathfrak{m}^n$. Một iđêan nguyên tố của $A/\mathfrak{m}^n$ đến từ một iđêan nguyên tố của $A$ chứa $\mathfrak{m}^n$, nên nó chứa và do đó bằng $\mathfrak{m}$. Vậy $A/\mathfrak{m}^n$ là vành địa phương, và $a_n$ khả nghịch. Rút gọn của $a_{n+1}^{-1}$ là một nghịch đảo của $a_n$, nên nó là $a_n^{-1}$. Do đó $(a_n^{-1})$ nằm trong $\hat{A}$, và $(a_n)$ khả nghịch. Vậy $\hat{\mathfrak{m}}$ là iđêan tối đại duy nhất. Hợp thành $A \to \hat{A} \to A/\mathfrak{m}$ là ánh xạ thương, nên $A/\mathfrak{m} \to \hat{A}/\hat{\mathfrak{m}}$ là một đẳng cấu. Nếu $\mathfrak{m}$ hữu hạn sinh, thì @prop:acmp-complete cho $\hat{\mathfrak{m}} = \mathfrak{m}\hat{A}$ và tính đầy đủ của $\hat{A}$ theo iđêan này.
2. Ánh xạ $\mathbb{Z}/p^n \to \mathbb{Z}_{(p)}/p^n\mathbb{Z}_{(p)}$ là đơn ánh: nếu $a = p^nb/s$ với $p \nmid s$, thì $p^n \mid sa$, nên $p^n \mid a$. Nó là toàn ánh: cho $b/s$, chọn $s'$ với $ss' \equiv 1 \pmod{p^n}$; khi đó $b/s - bs' = b(1 - ss')/s \in p^n\mathbb{Z}_{(p)}$. Các đẳng cấu này tương thích, nên các giới hạn trùng nhau.
:::

::: solution exr:acmp-radical
1. Tổng $b = \sum_{n \ge 0} (-a)^n$ có các số hạng trong $I^n$, nên nó tồn tại trong $A$. Theo modulo $I^n$ ta có $(1 + a)b \equiv (1 + a)\sum_{j < n} (-a)^j = 1 - (-a)^n \equiv 1$. Vậy $(1 + a)b - 1 \in \bigcap I^n = 0$. Với $a \in I$ và $x \in A$, phần tử $1 - xa$ khả nghịch, nên $a$ nằm trong căn Jacobson (A6, @thm:jrad-characterizations).
2. Nếu $ab = 1 + c$ với $c \in I$, thì $ab$ khả nghịch theo phần 1, và do đó $a$ cũng vậy. Ngược lại, đồng cấu vành $A \to A/I$ gửi phần tử khả nghịch thành phần tử khả nghịch.
3. $1/6 = 1 - 5 + 25 - 125 + \cdots$. Modulo $125$ nó bằng $21$, và $6 \cdot 21 = 126$. Vì $21 = 1 + 4 \cdot 5 + 0 \cdot 25$, các chữ số là $1, 4, 0$.
:::

::: solution exr:acmp-zp-power-series
Ánh xạ $\varphi$ gửi $\sum a_nx^n$ đến tổng hội tụ $\sum a_np^n$.

1. Một số nguyên $p$-adic với các chữ số $c_n$ là $\varphi(\sum c_nx^n)$.
2. Đặt $S_n = a_0 + a_1p + \dots + a_np^n$. Khi đó $S_n \equiv \varphi(f) = 0$ modulo $p^{n+1}\mathbb{Z}_p$. Một số nguyên có lớp trong $\mathbb{Z}/p^{n+1}$ bằng $0$ thì chia hết cho $p^{n+1}$, nên $g_n = -S_n/p^{n+1}$ là một số nguyên. Đặt $g = \sum g_nx^n$. Hạng tử hằng của $(x - p)g$ là $-pg_0 = S_0 = a_0$. Với $n \ge 1$, hệ số của $x^n$ là
$$ g_{n-1} - pg_n = \frac{-S_{n-1} + S_n}{p^n} = a_n . $$
Vậy $f = (x - p)g$. Hạt nhân của $\varphi$ là $(x - p)$, và $\varphi$ là toàn ánh.
:::

::: solution exr:acmp-artin-rees
1. Giả sử $m_1, \dots, m_q$ sinh ra $M$. Khi đó $I^nMt^n$ gồm các tổng $\sum_i a_im_it^n$ với $a_i \in I^n$, và $a_im_it^n = (a_it^n)m_i$. Vậy $m_1, \dots, m_q$, ở bậc $0$, sinh ra $M^*$.
2. Nếu $m \in N \cap I^nM$ và $a \in I^i$, thì $am \in N \cap I^{n+i}M$, nên $N^*$ là một môđun con của $M^*$. Theo @prop:acmp-rees-noetherian, $A[It]$ là Noether, nên $N^*$ hữu hạn sinh. Mỗi thành phần của một phần tử của $N^*$ đều nằm trong $N^*$, nên hữu hạn thành phần của các phần tử sinh sinh ra $N^*$.
3. Gọi $y_jt^{d_j}$ là các phần tử sinh, với $d_j \le c$ và $y_j \in N \cap I^{d_j}M$. Cho $n \ge c$ và $y \in N \cap I^nM$. So sánh các hạng tử bậc $n$ trong $yt^n = \sum_j b_j \cdot y_jt^{d_j}$. Ta có thể lấy $b_j = a_jt^{n - d_j}$ với $a_j \in I^{n-d_j} = I^{n-c}I^{c-d_j}$. Vì $I^{c-d_j}y_j \subseteq N \cap I^cM$, ta được $y = \sum a_jy_j \in I^{n-c}(N \cap I^cM)$. Chiều bao hàm còn lại suy ra từ $I^{n-c}I^cM = I^nM$.
4. Với $N = (y)$: $x^n \mid yg$ khi và chỉ khi $x^n \mid g$. Vậy $N \cap I^n = I^nN$, và $c = 0$. Với $N = (xy)$ và $n \ge 1$: $N \cap I^n = (x^ny) = I^{n-1}N$. Vậy $c = 1$ thỏa mãn, còn $c = 0$ thì không, vì $N \cap I = N \neq IN$. Với $N = (x^2, y)$: $N \cap I = (x^2, xy)$, vì $xg \in (x^2, y)$ khi và chỉ khi $g \in (x, y)$, và $N \cap I^n = (x^n)$ với $n \ge 2$. Vậy $c = 2$ thỏa mãn, nhưng $c = 1$ thì không, vì $I(N \cap I) = (x^3, x^2y) \neq (x^2)$.
:::

::: solution exr:acmp-exact
1. Với $L = M/N$ ta có $I^nL = (I^nM + N)/N$. Vậy $M/I^nM \to L/I^nL = M/(I^nM + N)$ là toàn ánh với hạt nhân $(I^nM + N)/I^nM \cong N/(N \cap I^nM)$. Với bổ đề, $\varprojlim P_n$ là hạt nhân, vì một dãy $(q_n)$ có ảnh $0$ khi và chỉ khi mỗi $q_n$ có ảnh $0$. Cho $(r_n)$ tương thích. Giả sử $q_0, \dots, q_n$ tương thích và nằm trên $r_0, \dots, r_n$. Lấy $q'$ nằm trên $r_{n+1}$. Ảnh của nó trong $Q_n$ và $q_n$ đều nằm trên $r_n$, nên $q_n$ trừ đi ảnh này là ảnh của một $p \in P_n$ nào đó. Chọn $p' \in P_{n+1}$ nằm trên $p$, và đặt $q_{n+1} = q' + p'$. Phần tử này nằm trên $r_{n+1}$ và có ảnh là $q_n$.
2. Các ánh xạ $N/(N \cap I^{n+1}M) \to N/(N \cap I^nM)$ là toàn ánh, nên bổ đề cho một dãy khớp với số hạng đầu $\varprojlim N/(N \cap I^nM)$. Theo @eq:acmp-sandwich, $I^nN \subseteq N \cap I^nM$ và $N \cap I^{n+c}M \subseteq I^nN$. Vậy @lem:acmp-compare cho thấy số hạng đầu là $\hat{N}$.
3. Tháp thứ nhất có các phép bao hàm $p^{n+1}\mathbb{Z} \to p^n\mathbb{Z}$ làm ánh xạ, nên giới hạn của nó là $\bigcap p^n\mathbb{Z} = 0$. Tháp thứ hai là hằng, với giới hạn $\mathbb{Z}$. Tháp thứ ba có giới hạn $\mathbb{Z}_p$. Ánh xạ $\mathbb{Z} \to \mathbb{Z}_p$ không là toàn ánh. Chẳng hạn, ảnh của nó không chứa $1/(1 - p)$ nếu $p \neq 2$, và không chứa $1/3$ nếu $p = 2$. Điều kiện không được thỏa mãn là $P_{n+1} \to P_n$ toàn ánh.
:::

::: solution exr:acmp-krull
1. Lấy $c$ như trong @eq:acmp-artin-rees. Vì $N \subseteq I^nM$ với mọi $n$, ta có $N = N \cap I^{c+1}M = I(N \cap I^cM) = IN$.
2. $N$ hữu hạn sinh, vì $A$ là Noether. Với $N = (y_1, \dots, y_q)$ và $y_i = \sum_j p_{ij}y_j$, $p_{ij} \in I$, nhân các quan hệ với ma trận phụ hợp của $1 - (p_{ij})$. Định thức $\delta = \det(1 - (p_{ij}))$ triệt tiêu mọi $y_j$, và $\delta \equiv 1 \pmod I$. Vậy $r = 1 - \delta \in I$ thỏa mãn $(1 - r)N = 0$. Do đó mỗi $x \in N$ thỏa mãn $(1 - r)x = 0$. Ngược lại, nếu $x = ax$ với $a \in I$, thì $x = a^nx \in I^nM$ với mọi $n$, nên $x \in N$. Nếu $I$ nằm trong căn Jacobson, thì $1 - r$ khả nghịch, nên $N = 0$. Trong một vành địa phương, mọi iđêan $I \neq A$ đều nằm trong iđêan tối đại, chính là căn Jacobson. Nếu $A$ là một miền nguyên, $M = A$ và $I \neq A$, thì $1 - r \neq 0$, vì $1 \notin I$. Vậy $(1 - r)N = 0$ buộc $N = 0$.
3. Ở đây $x^2 = x$, nên $I^n = I$ với $n \ge 1$, và $N = I = (x)$. Phần tử $r = x$ thỏa mãn $(1 - x)x = 0$. Đầy đủ hóa là $\hat{A} = A/I = k$. Thực ra $A \cong k \times k$, và đầy đủ hóa chỉ giữ lại nhân tử mà tại đó $x = 0$.
:::

::: solution exr:acmp-hensel
1. Do tính tuyến tính, chỉ cần xét $f = x^j$. Định lý nhị thức cho $(a + h)^j = a^j + ja^{j-1}h + h^2\sum_{i \ge 2} \binom{j}{i}a^{j-i}h^{i-2}$, và các hệ số nhị thức là số nguyên.
2. Dãy Newton $a_{n+1} = a_n - f(a_n)/f'(a_n)$ với $a_0 = a$ thỏa mãn $a_n \equiv a \pmod{\mathfrak{m}}$ và $f(a_n) \in \mathfrak{m}^{2^n}$, theo quy nạp. Thật vậy, $f'(a_n) \equiv f'(a)$ khả nghịch, bước nhảy $h$ nằm trong $\mathfrak{m}^{2^n}$, và phần 1 chỉ để lại $gh^2 \in \mathfrak{m}^{2^{n+1}}$. Do tính đầy đủ, dãy có một giới hạn $b$ với $b - a_n \in \mathfrak{m}^{2^n}$, và $f(b) \in \bigcap \mathfrak{m}^{2^n} = 0$. Nếu $b'$ là một nghiệm thứ hai với $b' \equiv b \pmod{\mathfrak{m}}$, thì với $h = b' - b$, phần 1 cho $0 = h(f'(b) + gh)$, trong đó biểu thức trong ngoặc khả nghịch. Vậy $h = 0$.
3. $f(3) = 7$ và $f'(3) = 6 \equiv -1 \pmod 7$. Vậy modulo $49$ nghiệm là $3 + 7 = 10$. Tiếp theo $f(10) = 98 = 2 \cdot 49$ và $f'(10) = 20 \equiv -1 \pmod 7$. Vậy modulo $343$ nghiệm là $10 + 2 \cdot 49 = 108$. Kiểm tra: $108^2 - 2 = 11662 = 34 \cdot 343$.
4. Một bình phương trong $\mathbb{Z}_p$ là một bình phương modulo $p$. Ngược lại, giả sử $a \equiv b^2 \pmod p$. Khi đó $p \nmid b$, và $f = x^2 - a$ thỏa mãn $f(b) \equiv 0$ và $f'(b) = 2b \not\equiv 0 \pmod p$, vì $p$ lẻ. Vậy $f$ có một nghiệm trong $\mathbb{Z}_p$. Với $p = 2$: $5 \equiv 1$ là một bình phương modulo $2$ và modulo $4$. Bình phương của các số lẻ bằng $1$ modulo $8$, và $5 \not\equiv 1 \pmod 8$, nên $5$ không là bình phương modulo $8$, do đó không là bình phương trong $\mathbb{Z}_2$.
:::

::: solution exr:acmp-cohen
1. Một số nguyên khác không có ảnh khác không trong $k$, nên nó nằm ngoài $\mathfrak{m}$ và khả nghịch trong $A$. Vậy $\mathbb{Q} \subseteq A$. Hợp của một dây chuyền các trường con là một trường con, nên theo bổ đề Zorn có một trường con tối đại $K$. Ánh xạ $K \to k$ là đơn ánh. Gọi $\bar{K}$ là ảnh của nó.
2. Giả sử $\bar{u} \in k$ siêu việt trên $\bar{K}$, và gọi $u \in A$ là một phần tử nâng của nó. Với một $P \in K[X]$ khác không, ảnh của $P(u)$ trong $k$ là $\bar{P}(\bar{u}) \neq 0$, nên $P(u)$ khả nghịch trong $A$. Khi đó $A$ chứa trường các thương của $K[u]$, một trường con lớn hơn $K$. Điều này mâu thuẫn với cách chọn $K$.
3. Cho $\bar{u} \in k$. Theo bước 2, nó có một đa thức tối tiểu $\bar{f}$ trên $\bar{K}$. Gọi $f \in K[X]$ là đa thức đơn khởi tương ứng với nó. Trong đặc số $0$, đa thức bất khả quy $\bar{f}$ là tách được, nên $\bar{f}'(\bar{u}) \neq 0$. Với một phần tử nâng $u$ của $\bar{u}$, điều này nghĩa là $f(u) \in \mathfrak{m}$ và $f'(u) \notin \mathfrak{m}$. Theo @prop:acmp-hensel, có một $b \in A$ với $f(b) = 0$ và $b \equiv u \pmod{\mathfrak{m}}$. Vì $f$ bất khả quy trên $K$, $K[X]/(f)$ là một trường, và nó ánh xạ đẳng cấu lên $K[b]$. Vậy $K[b]$ là một trường con của $A$ chứa $K$, và $K[b] = K$ theo tính tối đại. Khi đó $b \in K$ có ảnh là $\bar{u}$. Vậy $K \to k$ là một đẳng cấu.
4. Cho $F = \sum c_\alpha x^\alpha$ với $c_\alpha \in K$. Phần bậc $m$ nhận giá trị trong $\mathfrak{m}^m$ tại $x_i = a_i$, nên tổng của các giá trị này tồn tại trong vành đầy đủ $A$. Theo modulo $\mathfrak{m}^m$, chỉ các hạng tử bậc nhỏ hơn $m$ là đáng kể, nên ánh xạ bảo toàn tổng và tích. Về tính toàn ánh, cho $a \in A$. Vì $K \to A/\mathfrak{m}$ là toàn ánh, $A = K + \mathfrak{m}$. Một phần tử của $\mathfrak{m}^m$ là một tổng các tích $b\,a_1^{\alpha_1} \cdots a_n^{\alpha_n}$ với $b \in A$ và $\alpha_1 + \dots + \alpha_n = m$. Viết $b \in K + \mathfrak{m}$, ta thấy rằng phần tử đó bằng $G_m(a_1, \dots, a_n)$ modulo $\mathfrak{m}^{m+1}$ với một dạng $G_m$ bậc $m$ trên $K$. Bắt đầu với $a$, lần lượt chọn $G_0, G_1, \dots$ sao cho $a - \sum_{j \le m} G_j(a_1, \dots, a_n) \in \mathfrak{m}^{m+1}$. Khi đó $\sum G_j$ có ảnh là $a$, vì $\bigcap \mathfrak{m}^m = 0$. Với $J$ là hạt nhân và $K \cong k$, ta được $A \cong k[[x_1, \dots, x_n]]/J$.
:::

::: solution exr:acmp-rees
1. Nếu $I = (a_1, \dots, a_s)$, thì $S$ được sinh trên $A$ bởi $a_1t, \dots, a_st$ và $u$, nên nó là một thương của một vành đa thức trên $A$, và là Noether. Trong $A[t, t^{-1}]$, phần tử $u$ khả nghịch, nên nó không là ước của không trong vành con $S$. Các phần tử của $S$ là các tổng $\sum_i a_it^i$ theo các số nguyên $i$, với $a_i \in I^i$ và $I^i = A$ khi $i \le 0$. Một phần tử của $A$, ở bậc $0$, nằm trong $u^nS$ khi và chỉ khi nó có dạng $u^n \cdot at^n$ với $a \in I^n$. Vậy $u^nS \cap A = I^n$.
2. Từ $r = u^ns_n = u^{n+1}s_{n+1}$ ta được $s_n = us_{n+1}$, vì $u$ không là ước của không. Vậy $(s_n) \subseteq (s_{n+1})$. Dây chuyền này dừng, nên $s_{n+1} = bs_n$ với một $n$ và một $b \in S$ nào đó. Khi đó $s_n = ubs_n$, và $r = u^ns_n = ub\,u^ns_n = bur$.
3. Cho $r \in \bigcap I^n$. Theo bước 1, $r \in \bigcap u^nS$, nên theo bước 2, $r = bur$ với $b \in S$. Gọi $at$ là phần bậc $1$ của $b$, với $a \in I$. Phần bậc $0$ của $bur$ là $at \cdot u \cdot r = ar$. Vậy $r = ar$.
4. $B = JA[t, t^{-1}] \cap S$ là tập các tổng $\sum a_it^i$ với $a_i \in J \cap I^i$. Nó là một iđêan của $S$, nên nó hữu hạn sinh. Các thành phần của các phần tử của nó đều nằm trong nó, nên nó có các phần tử sinh thuần nhất $y_jt^{d_j}$, $j = 1, \dots, q$, với $y_j \in J \cap I^{d_j}$. Lấy $c \ge 0$ không nhỏ hơn mọi $d_j$. Với $n \ge c$ và $y \in J \cap I^n$, so sánh các phần bậc $n$ trong $yt^n = \sum b_jy_jt^{d_j}$. Ta được $y = \sum a_jy_j$ với $a_j \in I^{n - d_j}$. Với $d_j \ge 0$ ta có $I^{n-d_j} = I^{n-c}I^{c-d_j}$ và $I^{c-d_j}y_j \subseteq J \cap I^c$. Với $d_j < 0$ ta có $I^{n-d_j} \subseteq I^n = I^{n-c}I^c$ và $I^cy_j \subseteq J \cap I^c$. Vậy $J \cap I^n \subseteq I^{n-c}(J \cap I^c)$, và chiều bao hàm còn lại đúng vì $I^{n-c}I^c = I^n$.
:::

::: solution exr:acmp-compute
Các kết quả là $7$, $57$, $182$, $2057$ và $14557$. Các chữ số của $14557$ là $2, 1, 2, 1, 3, 4$, vì $14557 = 2 + 5 + 2 \cdot 25 + 125 + 3 \cdot 625 + 4 \cdot 3125$, và các kết quả ngắn hơn là các tổng riêng $7$, $57$, $182$ và $2057$. Với $n = 1000$, số $e$ lần lượt nhận các giá trị $1, 2, 4, \dots, 512, 1000$. Đó là mười bước của thuật toán, mỗi bước tính một lần giá trị của $f$ và $f'$.
:::

::: solution exr:acmp-lean
Mathlib có định lý này cho các vành địa phương.

```lean
import Mathlib

example (R : Type*) [CommRing R] [IsNoetherianRing R] [IsLocalRing R]
    (I : Ideal R) (h : I ≠ ⊤) : ⨅ n : ℕ, I ^ n = ⊥ :=
  I.iInf_pow_eq_bot_of_isLocalRing h
```
:::
