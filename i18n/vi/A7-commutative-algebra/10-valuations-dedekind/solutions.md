---
title: "Lời giải"
source: content/A7-commutative-algebra/10-valuations-dedekind/solutions.md
source_hash: "eb966c74"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dede-opening
1. Số $\sqrt{-5}$ không nằm trong iđêan nào trong $P$, $Q$, $Q'$, nên cột của nó là $(0, 0, 0)$. Với $1 + 2\sqrt{-5}$, các đồng dư thức cho thấy nó nằm trong $Q'$ và không nằm trong $P$ hay $Q$. Ngoài ra $(1 + 2\sqrt{-5})(1 - 2\sqrt{-5}) = 21 = 3 \cdot 7$. Số mũ của $21$ tại $Q'$ là $1$, vì $7$ khả nghịch trong $A_{Q'}$. Vậy cột là $(0, 0, 1)$.
2. Đó là $PQQ' = 3P$. Nó không phải là iđêan chính: nếu $3P = (\alpha)$, thì $P = (\alpha/3)$ sẽ là iđêan chính.
3. Trong $A_Q$, các số $2$ và $1 - \sqrt{-5}$ khả nghịch, vì cả hai đều không nằm trong $Q$. Vậy $3 = (1 + \sqrt{-5})(1 - \sqrt{-5})/2$ là một bội của $1 + \sqrt{-5}$, và chỉ cần phần tử sinh thứ hai của $Q$.
:::

::: answer chk:dede-valuation
1. Ta có $v(y/x) = (-1, 1) < 0$, nên $y/x \notin V$. Ta có $v(x/y) = (1, -1) > 0$, nên $x/y$ thuộc vành và không khả nghịch. Ta có $v(x + y) = (0, 1)$, nên $(x + y)/y$ có giá trị $0$ và khả nghịch.
2. Ta có $v_2(12/5) = 2$ và $v_2(3/4) = -2$. Hai giá trị khác nhau, nên tổng có giá trị $-2$. Thật vậy, tổng là $63/20$.
3. Không. Nó không chứa $2/3$ và cũng không chứa $3/2$.
:::

::: answer chk:dede-dvr
1. Tất cả trừ $18$. Các giá trị là $1$, $1$, $2$, $1$ và $1$.
2. Phần tử $x^2 + x^5 = x^2(1 + x^3)$ có giá trị $2$ và $x^3$ có giá trị $3$, nên $n = 2$.
3. Iđêan $(\pi)^n$ chứa $\pi^n$, và phần tử này khác $0$ trong một miền nguyên.
:::

::: answer chk:dede-dedekind
1. Vành $\mathbb{Q}$ là một trường, và $\mathbb{Z}[1/6]$ là một miền iđêan chính, nên cả hai là miền Dedekind. Vành $\mathbb{Z}[\sqrt 6]$ là miền Dedekind, vì $6 \equiv 2 \pmod 4$. Vành $\mathbb{Z}[\sqrt 5]$ không đóng nguyên, vì $5 \equiv 1 \pmod 4$. Vành $\mathbb{Z}[x]$ có xích $0 \subset (2) \subset (2, x)$ các iđêan nguyên tố, nên số chiều của nó ít nhất là $2$.
2. Ta có $10 = 2 \cdot 5$ và $5 = -(\sqrt{-5})^2$. Tại $P$, số $5$ khả nghịch và $v_P(2) = 2$, nên $v_P(10) = 2$. Tại $(\sqrt{-5})$, số $2$ khả nghịch và $5$ có giá trị $2$, nên giá trị cần tìm cũng là $2$.
3. Nó là một miền nguyên, nó là vành Noether theo @prop:lclz-noetherian, và nó đóng nguyên theo @prop:intx-normal-local. Các iđêan nguyên tố của nó tương ứng với các iđêan nguyên tố của $A$ với cùng quan hệ bao hàm, nên số chiều của nó không quá $1$. Nó có thể là một trường.
:::

::: answer chk:dede-fractional
1. Từ $QQ' = (3)$, ta được $Q^{-1} = \tfrac13 Q'$.
2. Ta có $\tfrac{12}{5}\mathbb{Z} = (2)^2(3)(5)^{-1}$.
3. Nếu $\beta x$ và $\beta y$ là đa thức, viết $\beta = f/g$ ở dạng tối giản. Khi đó $g$ chia hết $x$ và $y$, nên $g$ là một hằng số. Do đó $I^{-1} = k[x, y]$, và $II^{-1} = I \ne k[x, y]$. Vậy $I$ không khả nghịch.
:::

::: answer chk:dede-class-group
1. Iđêan $PQ = (1 + \sqrt{-5})$ là iđêan chính. Iđêan $PQQ' = 3P$ thì không. Trong nhóm lớp, ba nhân tử thuộc lớp của $P$ cho lớp của $P$.
2. Lớp của $Q$ có cấp $2$, nên $Q^2$ là iđêan chính. Chuẩn của nó là $9$. Số $2 - \sqrt{-5}$ có chuẩn $9$ và nằm trong $Q$, vì $2 \equiv -1 \pmod 3$. Nó không nằm trong $Q'$, vì $2 \not\equiv 1 \pmod 3$. Vậy $(2 - \sqrt{-5})$ là một tích các iđêan nguyên tố có chuẩn chia hết $9$ và không chia hết cho $Q'$, nên nó bằng $Q^2$.
3. Lưới $\mathbb{Z}[i]$ có diện tích $1$, nên $N(J) \le 2/\sqrt 3 < 2$. Do đó $J = \mathbb{Z}[i]$ trong mọi lớp, và nhóm lớp là tầm thường.
:::

::: answer chk:dede-modules
1. Không. Nó đẳng cấu với $R^2 \oplus PQQ'$, và $PQQ' = 3P$ không phải là iđêan chính.
2. Hai, là $R^5$ và $R^4 \oplus P$, mỗi lớp cho một.
3. Theo phần 3 của định lý với $n = m = 2$, ta có $J' = \lambda J$ với một $\lambda \in K$ khác không nào đó. Phép nhân với $\lambda$ là một đẳng cấu $J \to J'$.
:::

## Bài tập

::: solution exr:dede-p-squared
Iđêan $P^2$ được sinh bởi $4$, $2(1 + \sqrt{-5})$ và $(1 + \sqrt{-5})^2 = 2(-2 + \sqrt{-5})$. Cả ba đều nằm trong $(2)$. Hiệu của hai phần tử sau là $6$, và $6 - 4 = 2$, nên $2 \in P^2$. Do đó $P^2 = (2)$. Nhân với $\tfrac12$, ta được $P \cdot \tfrac12 P = A$, nên $P^{-1} = \tfrac12 P$. Iđêan phân này được sinh bởi $1$ và $\tfrac12(1 + \sqrt{-5})$.
:::

::: solution exr:dede-z-p
Cho $\alpha = p^na/b$ và $\beta = p^mc/d$, trong đó $p$ không chia hết số nào trong $a, b, c, d$. Theo sự phân tích duy nhất, $n$ chỉ phụ thuộc vào $\alpha$. Ta có $\alpha\beta = p^{n + m}ac/(bd)$ và $p \nmid ac$, $p \nmid bd$, nên $v_p(\alpha\beta) = n + m$. Nếu $n \le m$ và $\alpha + \beta \ne 0$, thì $\alpha + \beta = p^n(ad + p^{m - n}bc)/(bd)$. Tử số trong ngoặc là một số nguyên, nên giá trị ít nhất là $n$. Nhóm giá trị là $\mathbb{Z}$, vì $v_p(p) = 1$.

Một phân số tối giản có $v_p \ge 0$ đúng khi $p$ không chia hết mẫu số của nó. Vậy vành của $v_p$ là $\mathbb{Z}_{(p)}$, và $p$ là một phần tử đơn trị hóa vì $v_p(p) = 1$. Theo @lem:dede-powers, các iđêan là $0$ và $(p^n)$ với $n \ge 0$.
:::

::: solution exr:dede-power-series
Cho $f = \sum a_nx^n$ với $a_0 \ne 0$. Ta tìm $g = \sum b_nx^n$ với $fg = 1$. Điều này nghĩa là $a_0b_0 = 1$ và $a_0b_n = -(a_1b_{n-1} + \dots + a_nb_0)$ với $n \ge 1$. Vì $a_0$ khả nghịch trong $k$, các phương trình này lần lượt xác định $b_0, b_1, \dots$.

Một chuỗi khác không là $x^nu$, trong đó $n$ là số mũ nhỏ nhất có hệ số khác không và $u(0) \ne 0$. Một thương của hai chuỗi như vậy là $x^{n - m}u/w$, và $u/w$ khả nghịch. Đặt $v(x^nu) = n$ với $n \in \mathbb{Z}$. Khi đó $v$ cộng tính. Nếu $n \le m$, thì $x^nu + x^mw = x^n(u + x^{m - n}w)$ có giá trị ít nhất là $n$, khi nó khác $0$. Vậy $v$ là một định giá rời rạc. Vành của nó gồm $0$ và các $x^nu$ với $n \ge 0$, tức là $k[[x]]$.
:::

::: solution exr:dede-which
- Vành $\mathbb{Q}$ là một vành định giá của chính nó và là một miền Dedekind. Nó không phải là một DVR, vì một DVR không phải là trường.
- Vành $\mathbb{Z}_{(5)}$ có cả ba tính chất.
- Vành $\mathbb{Z}[1/5]$ là một miền iđêan chính, nên nó là miền Dedekind. Nó không chứa $2/3$ và cũng không chứa $3/2$, nên nó không phải là vành định giá và không phải là DVR.
- Vành $\mathbb{Z}[\sqrt{-3}]$ không đóng nguyên, vì $-3 \equiv 1 \pmod 4$. Vậy nó không có tính chất nào trong ba tính chất này.
- Vành $k[x, y]$ không chứa $x/y$ và cũng không chứa $y/x$, nên nó không phải là vành định giá và không phải là DVR. Nó có số chiều ít nhất là $2$, nên nó không phải là miền Dedekind.
- Vành của @ex:dede-lex là một vành định giá. Nó không phải là vành Noether, nên nó không phải là DVR và cũng không phải là miền Dedekind.
:::

::: solution exr:dede-intersection
Vì $0$ nguyên trên $A$, ta có $\alpha \ne 0$.

1. Giả sử $\alpha^{-1}$ khả nghịch trong $A[\alpha^{-1}]$. Khi đó $\alpha \in A[\alpha^{-1}]$, nên $\alpha = c_0 + c_1\alpha^{-1} + \dots + c_n\alpha^{-n}$ với $c_i \in A$. Nhân với $\alpha^n$, ta được $\alpha^{n + 1} - c_0\alpha^n - \dots - c_n = 0$, nên $\alpha$ nguyên trên $A$, mâu thuẫn.
2. Theo phần 1, có một iđêan tối đại $\mathfrak{n}$ của $B = A[\alpha^{-1}]$ chứa $\alpha^{-1}$. Áp dụng @thm:dede-existence cho vành địa phương $B_{\mathfrak{n}} \subseteq K$. Vành định giá $V$ chứa $A$, và iđêan tối đại của nó chứa $\alpha^{-1}$. Nếu $\alpha$ nằm trong $V$, thì $\alpha^{-1}$ sẽ khả nghịch trong $V$, điều này sai.
:::

::: solution exr:dede-lex
1. Nhóm giá trị chứa $v(x) = (1, 0)$ và $v(y) = (0, 1)$, hai phần tử sinh ra $\mathbb{Z}^2$. Cho $h = f/g$ có giá trị $0$. Khi đó các hạng tử nhỏ nhất của $f$ và $g$ có cùng số mũ, với các hệ số $c$ và $c'$. Trong $c'f - cg$, các hạng tử này triệt tiêu nhau, nên $h - c/c' = (c'f - cg)/(c'g)$ là $0$ hoặc có giá trị dương. Các phần tử của $V$ có giá trị dương nằm trong $(y)$. Vậy mọi phần tử của $V$ đồng dư với một phần tử của $k$ modulo $(y)$, và $k \cap (y) = 0$.
2. Cho $f$ là một đa thức khác không với $v(f) = (i, j)$. Khi đó $f = x^if_1$, trong đó $f_1$ là một đa thức và $f_1(0, y) = \sum_l c_{il}y^l$ có cấp $j$ tại $y = 0$. Nói riêng, $f_1$ khả nghịch trong $W$. Vậy mỗi $h \ne 0$ trong $k(x, y)$ với $v(h) = (i, j)$ là $x^iu$ với $u \in W^\times$ và $u(0, y)$ có cấp $j$. Nếu $i < 0$, thì $h \notin W$ và $h \notin V$. Nếu $i > 0$, thì $h \in V$, và $h \in W$ với $h(0, y) = 0$. Nếu $i = 0$, thì $h \in W$ và $h(0, y)$ có cấp $j$. Nó nằm trong $k[y]_{(y)}$ đúng khi $j \ge 0$, và đây là điều kiện để $h \in V$.
3. Theo phần 2, $xW$ là hạt nhân của đồng cấu vành $V \to k[y]_{(y)}$, $h \mapsto h(0, y)$. Vậy nó là một iđêan nguyên tố của $V$, chính là $\mathfrak{p}$ của ví dụ. Một phần tử của $V$ nằm ngoài $\mathfrak{p}$ có giá trị dạng $(0, j)$, nên nó khả nghịch trong $W$. Do đó $V_{\mathfrak{p}} \subseteq W$. Ngược lại, cho $h \in W$ khác không, có giá trị $(i, j)$ và $i \ge 0$. Với $n$ lớn, giá trị $(i, j + n)$ của $y^nh$ ít nhất là $0$. Vậy $y^nh \in V$, và $y \notin \mathfrak{p}$ cho $h \in V_{\mathfrak{p}}$.
:::

::: solution exr:dede-three-splits
1. Iđêan $QQ'$ được sinh bởi $9$, $3(1 - \sqrt{-5})$, $3(1 + \sqrt{-5})$ và $6$, nên $QQ' \subseteq (3)$. Cả hai có chuẩn $9$ theo @lem:dede-norm, nên chúng bằng nhau. Tiếp theo, $1 + \sqrt{-5}$ nằm trong $P \cap Q$, và giao này là $PQ$ vì $P$ và $Q$ nguyên tố cùng nhau. Vậy $(1 + \sqrt{-5}) \subseteq PQ$, và cả hai có chuẩn $6$. Với $PQ'$, dùng $1 - \sqrt{-5} \in P \cap Q'$ theo cùng cách.
2. Vì $3^2 \equiv -5 \pmod 7$, @prop:dede-quadratic-primes cho $(7) = SS'$ với $S = (7, \sqrt{-5} - 3)$ và $S' = (7, \sqrt{-5} + 3)$. Vậy $(21) = QQ'SS'$, với bốn iđêan nguyên tố khác nhau có chuẩn $3, 3, 7, 7$. Cả bốn đều không phải là iđêan chính, vì $a^2 + 5b^2$ không bao giờ là $3$ hay $7$. Theo @prop:dede-class-z-sqrt-5, tích của hai iđêan bất kỳ trong số đó là iđêan chính. Vậy một nhân tử bất khả quy của $21$ sinh ra một tích của đúng hai trong bốn iđêan đó. Có ba cách ghép cặp chúng:
$$ QQ' \cdot SS', \qquad QS \cdot Q'S', \qquad QS' \cdot Q'S . $$
Cách thứ nhất là $3 \cdot 7$. Số $4 + \sqrt{-5}$ nằm trong $Q$, vì $4 \equiv 1 \pmod 3$. Nó nằm trong $S$, vì $4 + 3 = 7$. Nó có chuẩn $21$, nên $QS = (4 + \sqrt{-5})$. Số $1 + 2\sqrt{-5}$ nằm trong $Q'$, và nằm trong $S$ vì $1 + 2 \cdot 3 = 7$, và nó có chuẩn $21$. Vậy $Q'S = (1 + 2\sqrt{-5})$. Sai khác thứ tự và các phần tử khả nghịch, các cách phân tích là
$$ 21 = 3 \cdot 7 = (4 + \sqrt{-5})(4 - \sqrt{-5}) = (1 + 2\sqrt{-5})(1 - 2\sqrt{-5}) . $$
:::

::: solution exr:dede-two-generators
1. Một iđêan nguyên tố chứa $\mathfrak{p}^n$ thì chứa $\mathfrak{p}$, nên nó bằng $\mathfrak{p}$. Do đó $A/\mathfrak{p}^n$ là một vành địa phương, và các phần tử nằm ngoài $\mathfrak{p}/\mathfrak{p}^n$ khả nghịch. Vậy địa phương hóa tại $\mathfrak{p}$ không làm nó thay đổi, và $A/\mathfrak{p}^n \cong A_{\mathfrak{p}}/\mathfrak{p}^nA_{\mathfrak{p}}$. Đây là một vành thương của một DVR, mà ở đó mọi iđêan là iđêan chính.
2. Nếu $I = A$, vành thương là $0$. Nếu không, $I = \mathfrak{p}_1^{n_1} \cdots \mathfrak{p}_r^{n_r}$ với các iđêan nguyên tố khác nhau, và $A/I \cong \prod_i A/\mathfrak{p}_i^{n_i}$ theo định lý phần dư Trung Hoa. Một iđêan của một tích hữu hạn các vành là một tích các iđêan. Theo phần 1, các iđêan này có các phần tử sinh $c_i$, và $(c_1, \dots, c_r)$ sinh ra tích đó.
3. Cho $\alpha \in I$ khác không. Theo phần 2 cho iđêan $\alpha A$, iđêan $I/\alpha A$ của $A/\alpha A$ được sinh bởi lớp của một $\beta \in I$. Vậy $I = \alpha A + \beta A$.
:::

::: solution exr:dede-semilocal
Cho $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ là tất cả các iđêan nguyên tố khác không, và $I$ là một iđêan khác không. Theo phần 2 của @prop:dede-crt, có một $\alpha \in I$ khác không với $v_{\mathfrak{p}_i}(\alpha) = v_{\mathfrak{p}_i}(I)$ với mọi $i$. Theo @thm:dede-factorization, $\alpha A$ và $I$ bằng nhau, vì chúng có cùng các số mũ. Chứng minh này bao gồm các trường: khi đó $r = 0$, $I = A$, và $\alpha$ là một phần tử khác không bất kỳ.
:::

::: solution exr:dede-hyperelliptic
1. Cho $g$ là một nhân tử bất khả quy của $f$. Vì $g^2 \nmid f$, $f$ không phải là một bình phương trong $k(x)$. Vậy $y^2 - f$ bất khả quy trên $k(x)$, và $L = k(x)(\sqrt f)$ có bậc $2$. Mở rộng này tách được, vì đặc số khác $2$. Vành $B$ tự do trên $k[x]$ với cơ sở $1, y$, nên $y \mapsto \sqrt f$ đồng nhất $B$ với $k[x] + k[x]\sqrt f \subset L$. Phần tử $\sqrt f$ nguyên trên $k[x]$, nên cả $B$ cũng vậy.

   Ngược lại, cho $\alpha = a + b\sqrt f$ là nguyên, với $a, b \in k(x)$. Nếu $b = 0$, thì $a \in k[x]$, vì $k[x]$ đóng nguyên. Nếu $b \ne 0$, đa thức tối tiểu của $\alpha$ là $T^2 - 2aT + (a^2 - fb^2)$, và các hệ số của nó nằm trong $k[x]$ theo @lem:intx-minpoly. Vậy $a \in k[x]$, vì $2$ khả nghịch, và $fb^2 \in k[x]$. Nếu một $g$ bất khả quy chia hết mẫu số tối giản của $b$, thì $g^2$ sẽ chia hết $f$. Điều này bị loại trừ, nên $b \in k[x]$. Do đó $B$ là bao đóng nguyên, và nó là miền Dedekind theo @prop:dede-closure.
2. Đa thức $x + 1$ không phải là một bình phương trong $k(x)$. Vậy $y^2 - x^2(x + 1)$ bất khả quy trên $k(x)$, và như trên, vành này nhúng vào trường $k(x)(\sqrt{x + 1})$ qua $y \mapsto x\sqrt{x + 1}$. Vậy nó là một miền nguyên. Phần tử $t = y/x$ thỏa $t^2 = x + 1$, nên nó nguyên trên vành này. Nó không nằm trong vành, mà các phần tử của vành là $a + by$ với $a, b \in k[x]$, vì $1/x \notin k[x]$. Vậy vành này không đóng nguyên.
:::

::: solution exr:dede-dvr
1. *Từ 1 suy ra 6* theo định nghĩa. *Từ 6 suy ra 3*: iđêan $\mathfrak{m}$ hữu hạn sinh, nên nó là iđêan chính theo @prop:dede-valuation-local. *Từ 3 suy ra 5*: nếu $\mathfrak{m} = (\pi)$, lớp của $\pi$ sinh ra $\mathfrak{m}/\mathfrak{m}^2$, nên số chiều không quá $1$. Nó khác $0$, vì $\mathfrak{m} = \mathfrak{m}^2$ sẽ cho $\mathfrak{m} = 0$ theo bổ đề Nakayama. *Từ 5 suy ra 3*: cho lớp của $\pi$ sinh ra $\mathfrak{m}/\mathfrak{m}^2$. Khi đó $(\pi) + \mathfrak{m}^2 = \mathfrak{m}$, nên $(\pi) = \mathfrak{m}$ theo bổ đề Nakayama (A6, @thm:jrad-nakayama). Cùng với @thm:dede-dvr, cả sáu điều kiện là tương đương.
2. Lấy $a$ và $b$ như trong chứng minh của định lý, với $b \notin (a)$ và $b\mathfrak{m} \subseteq (a)$. Khi đó $b/a \in \mathfrak{m}^{-1}$ và $b/a \notin A$, nên $\mathfrak{m}^{-1} \ne A$. Cho $A$ đóng nguyên. Vì $1 \in \mathfrak{m}^{-1}$, ta có $\mathfrak{m} \subseteq \mathfrak{m}\mathfrak{m}^{-1} \subseteq A$, nên $\mathfrak{m}\mathfrak{m}^{-1}$ là $\mathfrak{m}$ hoặc $A$. Trong trường hợp thứ nhất, mỗi $\beta \in \mathfrak{m}^{-1}$ đưa môđun trung thành hữu hạn sinh $\mathfrak{m}$ vào chính nó. Khi đó $\beta$ nguyên trên $A$, nên $\beta \in A$. Từ đó $\mathfrak{m}^{-1} = A$, điều này sai. Vậy $\mathfrak{m}\mathfrak{m}^{-1} = A$.

   Cho $I$ là một iđêan khả nghịch của một miền nguyên địa phương. Khi đó $\alpha_1\beta_1 + \dots + \alpha_n\beta_n = 1$ với $\alpha_i \in I$ và $\beta_i \in I^{-1}$. Các phần tử không khả nghịch tạo thành một iđêan, nên một $u = \alpha_i\beta_i$ nào đó khả nghịch. Với $\alpha \in I$, ta được $\alpha = u^{-1}(\alpha\beta_i)\alpha_i \in (\alpha_i)$. Vậy $I = (\alpha_i)$.
:::

::: solution exr:dede-factorization
Nếu $A$ là một trường, thì $I = A$ và tích rỗng là tích duy nhất. Cho $A$ không phải là trường.

1. Nếu $I = A$, không iđêan nguyên tố nào chứa $I$. Nếu không, $I$ có một phân tích nguyên sơ tối tiểu (@prop:pdec-minimal-exists), nên có hữu hạn iđêan nguyên tố tối tiểu trên $I$ (@prop:pdec-isolated-minimal). Một iđêan nguyên tố chứa $I$ thì chứa một trong các iđêan này theo @prop:prsp-minimal-exist. Các iđêan nguyên tố trên $I$ đều khác không, nên chúng tối đại, và mỗi iđêan như vậy bằng một trong các iđêan tối tiểu đó.
2. Các số mũ tồn tại vì $A_{\mathfrak{p}}$ là một DVR. Nếu $I \not\subseteq \mathfrak{p}$, thì $IA_{\mathfrak{p}} = A_{\mathfrak{p}}$ và $n_{\mathfrak{p}} = 0$. Vậy tích $J = \prod_{\mathfrak{p}} \mathfrak{p}^{n_{\mathfrak{p}}}$ là hữu hạn. Cho $\mathfrak{m}$ là một iđêan tối đại. Với $\mathfrak{p} \ne \mathfrak{m}$, ta có $\mathfrak{p} \not\subseteq \mathfrak{m}$, nên $\mathfrak{p}A_{\mathfrak{m}} = A_{\mathfrak{m}}$. Do đó $JA_{\mathfrak{m}} = \mathfrak{m}^{n_{\mathfrak{m}}}A_{\mathfrak{m}} = IA_{\mathfrak{m}}$. Vậy các môđun $(I + J)/I$ và $(I + J)/J$ là $0$ tại mọi iđêan tối đại. Theo @prop:lclz-exact-local, chúng là $0$, và $I = I + J = J$.
3. Nếu $I = \prod_{\mathfrak{p}} \mathfrak{p}^{m_{\mathfrak{p}}}$, cùng phép tính đó cho $IA_{\mathfrak{p}} = \mathfrak{p}^{m_{\mathfrak{p}}}A_{\mathfrak{p}}$. Các lũy thừa khác nhau của iđêan tối đại của một DVR là khác nhau theo @lem:dede-powers, nên $m_{\mathfrak{p}} = n_{\mathfrak{p}}$.
:::

::: solution exr:dede-class-group
1. Trừ $\alpha$ đi một phần tử của $A$, ta có thể giả sử $\alpha = a + b\sqrt{-5}$ với $|a|, |b| \le \tfrac12$. Nếu $|b| \le \tfrac38$, lấy $t = 1$ và $\gamma = 0$, vì $N(\alpha) \le \tfrac14 + 5 \cdot \tfrac{9}{64} = \tfrac{61}{64}$. Nếu không, $\tfrac34 < |2b| \le 1$. Lấy $t = 2$. Trừ $2\alpha$ đi $\pm\sqrt{-5}$ và một số nguyên, ta còn lại $a' + b'\sqrt{-5}$ với $|a'| \le \tfrac12$ và $|b'| \le \tfrac14$, có chuẩn không quá $\tfrac14 + \tfrac{5}{16} = \tfrac{9}{16}$. Nếu lúc đầu đã trừ $\alpha$ đi $\varepsilon \in A$, cộng $t\varepsilon$ vào $\gamma$.
2. Cho $\delta \in I$. Chọn $t$ và $\gamma$ cho $\alpha = \delta/\beta$. Khi đó $t\delta - \gamma\beta$ nằm trong $I$, và chuẩn của nó nhỏ hơn $N(\beta)$. Vậy nó là $0$, và $t\delta \in \beta A$. Vì $t$ chia hết $2$, $2\delta \in \beta A$.
3. Theo phần 2, $J = 2\beta^{-1}I$ là một iđêan của $A$. Nó nằm trong lớp của $I$ và chứa $2\beta^{-1}\beta = 2$. Vậy $J$ chia hết $(2) = P^2$, và $J$ là $A$, $P$ hoặc $(2)$. Do đó mọi lớp là $[A]$ hoặc $[P]$. Iđêan $P$ không phải là iđêan chính, vì không phần tử nào có chuẩn $2$. Vậy cấp là $2$.
:::

::: solution exr:dede-sum
1. Với $x \in I$ và $y \in J$, cả $bx$ và $ay$ nằm trong $IJ$, nên ánh xạ đi vào $R \oplus IJ$. Ánh xạ $(u, w) \mapsto (au + w, bu - w)$ đi từ $R \oplus IJ$ đến $I \oplus J$. Hai ánh xạ này là nghịch đảo của nhau. Theo một chiều, $a(x + y) + bx - ay = (a + b)x = x$ và $b(x + y) - bx + ay = y$. Theo chiều kia, $(au + w) + (bu - w) = u$ và $b(au + w) - a(bu - w) = w$. Với $P$ và $Q$, lấy $a = -2$ và $b = 3$. Ánh xạ là $(x, y) \mapsto (x + y, 3x + 2y)$, từ $P \oplus Q$ đến $R \oplus (1 + \sqrt{-5})$.
2. Cho $I$ và $J$ là các iđêan phân khác không. Như trong chứng minh của @prop:dede-sum, thay $J$ bằng một bội nằm trong $R$ và thay $I$ bằng một bội $\lambda I \subseteq R$ nguyên tố cùng nhau với $J$. Khi đó phần 1 áp dụng được, và $I \oplus J \cong R \oplus \lambda IJ \cong R \oplus IJ$. Một môđun hữu hạn sinh không xoắn $M \ne 0$ là $I_1 \oplus \dots \oplus I_n$ theo @prop:dede-torsion-free, và áp dụng $n - 1$ lần cho $R^{n-1} \oplus I_1 \cdots I_n$.
3. Hạng có tính cộng tính, nên $M$ và $M'$ có cùng hạng $n$. Nếu $n = 0$, cả hai là $0$, còn nếu $N = 0$ thì không có gì phải chứng minh. Nếu không, $M \cong R^{n-1} \oplus J$, $M' \cong R^{n-1} \oplus J'$ và $N \cong R^{m-1} \oplus C$. Theo phần 2, $M \oplus N \cong R^{n + m - 1} \oplus JC$ và $M' \oplus N \cong R^{n + m - 1} \oplus J'C$. Theo phần 3 của @thm:dede-steinitz, $J'C = \lambda JC$ với một $\lambda \in K$ khác không nào đó. Nhân với $C^{-1}$, ta được $J' = \lambda J$, nên $M \cong M'$.
:::

::: solution exr:dede-kummer
1. Đa thức tối tiểu của $\zeta$ là $\Phi_{23} = 1 + x + \dots + x^{22}$, nên $A \cong \mathbb{Z}[x]/(\Phi_{23})$. Ta có $\Phi_{23}(2) = 2^{23} - 1 = 47 \cdot 178481$. Vậy $\zeta \mapsto 2$ xác định một ánh xạ từ $A$ lên $\mathbb{F}_{47}$, và $A/\mathfrak{q} \cong \mathbb{F}_{47}$.
2. Cho $F = \mathbb{Q}(\sqrt{-23})$, và cho $H$ là nhóm các tự đẳng cấu của $\mathbb{Q}(\zeta)$ cố định $F$. Với $\alpha \in A$, đặt $\beta = \prod_{\sigma \in H} \sigma(\alpha)$. Mỗi $\sigma(\alpha)$ nằm trong $A$, nên $\beta$ nguyên trên $\mathbb{Z}$, và $\beta$ được $H$ cố định, nên $\beta \in F$. Vì $-23 \equiv 1 \pmod 4$, @prop:intx-quadratic cho $\beta = (a + b\sqrt{-23})/2$ với $a, b \in \mathbb{Z}$. Chuẩn của $\alpha$ là tích của mọi liên hợp của nó. Chúng chia thành hai lớp kề của $H$, nên chuẩn là $\beta\bar\beta = (a^2 + 23b^2)/4$.
3. Giả sử $\mathfrak{q} = (\alpha)$. Vành $A$ tự do trên $\mathbb{Z}$ với cơ sở $1, \zeta, \dots, \zeta^{21}$. Chỉ số của $\alpha A$ là giá trị tuyệt đối của định thức của phép nhân với $\alpha$, tức là của chuẩn của $\alpha$. Vậy $a^2 + 23b^2 = 4 \cdot 47 = 188$. Khi đó $|b| \le 2$, và $a^2$ là $188$, $165$ hoặc $96$. Cả ba số này đều không phải là số chính phương. Vậy $\mathfrak{q}$ không phải là iđêan chính.
:::

::: solution exr:dede-pruefer
1. Cho $A$ là một miền Prüfer và $\mathfrak{p}$ là một iđêan nguyên tố. Cho $a, b \in A$ khác không, và $I = (a, b)$. Vì $II^{-1} = A$, có $\beta, \gamma \in I^{-1}$ với $a\beta + b\gamma = 1$. Cả bốn phần tử $a\beta$, $b\beta$, $a\gamma$, $b\gamma$ nằm trong $A$. Một trong hai phần tử $a\beta$, $b\gamma$ không nằm trong $\mathfrak{p}$. Nếu đó là $a\beta$, thì $b/a = (b\beta)/(a\beta) \in A_{\mathfrak{p}}$. Nếu không, $a/b = (a\gamma)/(b\gamma) \in A_{\mathfrak{p}}$. Vậy $A_{\mathfrak{p}}$ là một vành định giá.

   Ngược lại, cho mọi $A_{\mathfrak{p}}$ là vành định giá, và cho $I$ được sinh bởi các phần tử khác không $\alpha_1, \dots, \alpha_n$. Giả sử $II^{-1}$ nằm trong một iđêan tối đại $\mathfrak{m}$. Cho $v$ là định giá của $A_{\mathfrak{m}}$, và sắp các phần tử sinh sao cho $v(\alpha_1)$ là giá trị nhỏ nhất. Khi đó $\alpha_i/\alpha_1 = a_i/s$ với $a_i \in A$ và $s \in A \setminus \mathfrak{m}$. Vậy $s/\alpha_1 \in I^{-1}$ và $s \in II^{-1} \subseteq \mathfrak{m}$, mâu thuẫn.
2. Trong một miền nguyên Noether, mọi iđêan đều hữu hạn sinh, và mọi iđêan phân khác không là $\alpha I$ với $\alpha \in K^\times$ và $I$ là một iđêan khác không. Vậy miền này là miền Prüfer đúng khi mọi iđêan phân khác không đều khả nghịch, và đây là @thm:dede-invertible. Trong vành của @ex:dede-lex, mọi iđêan hữu hạn sinh là iđêan chính, nên mọi iđêan khác không như vậy đều khả nghịch. Vành này là một miền Prüfer, và nó không phải là vành Noether.
:::

::: solution exr:dede-compute
Theo @prop:dede-quadratic-primes, có một iđêan nguyên tố có chuẩn $p$ đúng khi $-5$ là một số chính phương modulo $p$. Các chương trình của @alg:dede-factor và @alg:dede-principal cho bảng này.

| $p$ | Các iđêan nguyên tố có chuẩn $p$ | Là iđêan chính | $p \bmod 20$ |
| --- | --- | --- | --- |
| 2 | $P$ | không | 2 |
| 3 | $Q$, $Q'$ | không | 3 |
| 5 | $(\sqrt{-5})$ | có | 5 |
| 7 | $(7, \sqrt{-5} \pm 3)$ | không | 7 |
| 11, 13, 17, 19 | không có | | 11, 13, 17, 19 |
| 23 | $(23, \sqrt{-5} \pm 8)$ | không | 3 |
| 29 | $(3 + 2\sqrt{-5})$, $(3 - 2\sqrt{-5})$ | có | 9 |

Với $p \ne 2, 5$, bảng gợi ý quy tắc sau. Có các iđêan nguyên tố có chuẩn $p$ khi $p \equiv 1, 3, 7, 9 \pmod{20}$, và chúng là iđêan chính khi $p \equiv 1, 9 \pmod{20}$. Một nửa của quy tắc này thì dễ: nếu $p = a^2 + 5b^2$, thì $p \equiv a^2 \pmod 5$, nên $p \equiv \pm 1 \pmod 5$. Ngoài ra $p$ lẻ, nên trong hai số $a$, $b$ có một số chẵn và một số lẻ, và $p \equiv a^2 + b^2 \equiv 1 \pmod 4$. Kết hợp lại, $p \equiv 1$ hoặc $9 \pmod{20}$. Số nguyên tố đầu tiên trong lớp của $1$ là $41 = 6^2 + 5$.
:::

::: solution exr:dede-lean
Chứng minh trong Mathlib là một instance. Nó ghép ba sự kiện: một miền iđêan chính là vành Noether, các iđêan nguyên tố khác không của nó là tối đại, và nó đóng nguyên. Sự kiện cuối đi qua sự phân tích duy nhất, như trong @ex:dede-dedekind.

```lean
import Mathlib

example (A : Type*) [CommRing A] [IsDomain A] [IsPrincipalIdealRing A] :
    IsDedekindDomain A := by
  exact IsPrincipalIdealRing.isDedekindDomain A
```
:::
