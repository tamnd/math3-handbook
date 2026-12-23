---
title: "Thuật toán Dehn"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/04-hypg-dehn.md
source_hash: "9444b6c5"
translator: agent
reviewed_by: ""
---

Để chứng tỏ một từ $w$ bằng $1$ trong một nhóm $G = \langle S \mid R \rangle$, ta được phép chèn và xóa các từ quan hệ, và trong quá trình đó từ này có thể dài ra nhiều. Dehn tìm ra những nhóm trong đó luôn có một bước làm cho mỗi từ $w$ như vậy ngắn đi.

Một hoán vị vòng quanh của một từ $xy$ là từ $yx$. Ta viết $R^{\pm}$ cho tập hữu hạn gồm mọi hoán vị vòng quanh của các từ $r$ và $r^{-1}$ với $r \in R$.

::: definition def:hypg-dehn-presentation (Phép trình bày Dehn)
Cho $S$ là một tập phần tử sinh hữu hạn của $G$, và cho $R$ là một tập hữu hạn các từ bằng $1$ trong $G$. Xét các từ rút gọn $w$ khác rỗng và bằng $1$ trong $G$. Ta gọi $\langle S \mid R \rangle$ là một **phép trình bày Dehn** của $G$ nếu mỗi từ như vậy có một đoạn $u$ sao cho $uv \in R^{\pm}$ với một từ $v$ thỏa mãn $\ell(v) < \ell(u)$.
:::

Trong một từ $w = xuy$ như vậy, ta có thể thay $u$ bằng $v^{-1}$. Từ mới ngắn hơn và có cùng giá trị trong $G$.

::: algorithm alg:hypg-dehn-algorithm (Thuật toán Dehn)
Đầu vào: một từ $w$ theo các chữ cái $S^{\pm 1}$ và một phép trình bày Dehn. Đầu ra: một từ có cùng giá trị, và từ này rỗng khi và chỉ khi $w = 1$ trong $G$.

1. Xóa các đoạn $ss^{-1}$ và $s^{-1}s$ cho đến khi $w$ là từ rút gọn.
2. Tìm một đoạn $u$ của $w$ với $uv \in R^{\pm}$ và $\ell(v) < \ell(u)$. Nếu không có đoạn nào, trả về $w$.
3. Thay $u$ bằng $v^{-1}$ và quay lại bước 1.
:::

Mỗi vòng lặp làm $w$ ngắn đi, nên thuật toán dừng. Nếu từ cuối cùng khác rỗng thì nó khác $1$ trong $G$, theo định nghĩa.

::: proposition prop:hypg-dehn-area (Phép trình bày Dehn và diện tích)
Cho $\langle S \mid R \rangle$ là một phép trình bày Dehn của $G$. Khi đó nó là một phép trình bày của $G$, và ta có
$$ \operatorname{Area}(w) \leq \ell(w) \qquad \text{với mỗi từ } w \text{ bằng } 1 \text{ trong } G . $$ {#eq:hypg-linear}
:::

::: proof
Trong nhóm tự do $F(S)$, ta có $xuy = x(uv)x^{-1} \cdot xv^{-1}y$. Vậy mỗi phép thay tách ra một liên hợp của một từ quan hệ hoặc của nghịch đảo của nó, vì một hoán vị vòng quanh là một liên hợp. Có không quá $\ell(w)$ phép thay cho đến khi từ trở thành rỗng. Vậy $w$ là một tích của không quá $\ell(w)$ liên hợp như thế.
:::

Một phép trình bày hữu hạn thỏa mãn một **bất đẳng thức đẳng chu tuyến tính** nếu có một hằng số $K$ với $\operatorname{Area}(w) \leq K \, \ell(w)$ cho mọi từ $w$ bằng $1$ trong $G$. Trong mặt phẳng, bất đẳng thức đẳng chu chặn một diện tích bởi bình phương của độ dài đường biên. Nhóm $\mathbb{Z}^2$ chỉ có cận yếu hơn này (@prop:wmet-area-square).

## Mỗi nhóm hyperbolic có một phép trình bày Dehn

::: theorem thm:hypg-dehn (Phép trình bày Dehn của các nhóm hyperbolic)
Cho $G$ là $\delta$-hyperbolic đối với tập phần tử sinh hữu hạn $S$, và cho $k > 8\delta + 1$ là một số nguyên. Cho $R$ là tập mọi từ rút gọn vòng quanh khác rỗng, có độ dài nhỏ hơn $2k$ và bằng $1$ trong $G$. Khi đó $\langle S \mid R \rangle$ là một phép trình bày Dehn của $G$. Nói riêng, $G$ có trình bày hữu hạn, và hàm Dehn của nó tăng không quá tuyến tính.
:::

::: proof
Một từ $u$ là từ trắc địa nếu $\ell(u)$ là độ dài của phần tử $u$ của $G$. Cho $w$ là một từ rút gọn khác rỗng và bằng $1$ trong $G$.

*Có một đoạn của $w$ với không quá $k$ chữ cái không phải là từ trắc địa.* Giả sử mọi đoạn như thế đều là từ trắc địa. Đường đi của $w$ trong đồ thị Cayley là một ánh xạ $c \colon [0, \ell(w)] \to \mathrm{Cay}(G, S)$. Nếu $|s - t| \leq k - 1$, thì $s$ và $t$ nằm trong một khoảng có độ dài không quá $k$ với hai đầu nguyên, hoặc trong cả khoảng xác định nếu $\ell(w) < k$. Trên khoảng đó, $c$ là một đường trắc địa. Vậy $c$ là một đường trắc địa $(k-1)$-địa phương với $k - 1 > 8\delta$. Theo @thm:hypg-local-geodesic, hai đầu của nó khác nhau, nên $w \neq 1$ trong $G$, mâu thuẫn.

*Đoạn này cho một từ quan hệ.* Cho $u$ là một đoạn ngắn nhất của $w$ không phải là từ trắc địa, và cho $v$ là một từ trắc địa với $u = v$ trong $G$. Khi đó $\ell(v) < \ell(u) \leq k$, nên $uv^{-1}$ có ít hơn $2k$ chữ cái, và nó bằng $1$ trong $G$. Từ này rút gọn vòng quanh. Thật vậy, $u$ và $v$ là các từ rút gọn. Nếu cả hai kết thúc bằng cùng một chữ cái, ta có thể giản ước nó, và $u$ bỏ chữ cái cuối sẽ là một đoạn ngắn hơn không phải là từ trắc địa. Điều tương tự đúng với các chữ cái đầu. Nếu $v$ rỗng và $u = su's^{-1}$, thì $u'$ khác rỗng và $u' = 1$ trong $G$, lại mâu thuẫn. Vậy $uv^{-1} \in R$. Câu cuối của định lý là @prop:hypg-dehn-area.
:::

*Thời gian.* Một bước chuyển một chữ cái, hoặc tra một từ có không quá $k$ chữ cái trong một bảng cố định. Bảng có các từ $u$ với không quá $k$ chữ cái không phải là từ trắc địa, mỗi từ kèm theo một từ trắc địa $v$ có cùng giá trị. Dùng hai ngăn xếp. Lúc đầu, ngăn xếp phải chứa $w$, với chữ cái đầu ở trên cùng, và ngăn xếp trái rỗng. Chuyển một chữ cái từ phải sang trái. Nếu $1, 2, \dots$ hoặc $k$ chữ cái cuối ở bên trái tạo thành một từ $u$ của bảng, thì lấy $u$ ra và đặt $v$ lên ngăn xếp phải. Khi kết thúc, ngăn xếp phải rỗng, và mọi đoạn có không quá $k$ chữ cái ở bên trái đều là từ trắc địa. Theo chứng minh ở trên, ngăn xếp trái rỗng khi và chỉ khi $w = 1$ trong $G$.

Đặt $n = \ell(w)$. Có không quá $n$ phép thay, và mỗi phép thay đặt không quá $k - 1$ chữ cái trở lại ngăn xếp phải. Vậy không quá $n + (k - 1)n = kn$ chữ cái được chuyển từ phải sang trái, với không quá $k$ phép tra bảng sau mỗi lần chuyển. Do đó số bước cho bài toán từ không quá một hằng số nhân với $n$.

Ngược lại, một nhóm có trình bày hữu hạn thỏa mãn một bất đẳng thức đẳng chu tuyến tính là nhóm hyperbolic [@gromov1987; @bridsonhaefliger1999, Chapter III.H]. Chỉ cần hàm Dehn tăng chậm hơn $n^2$ là điều này đã đúng [@papasoglu1995]. Ta không chứng minh hai định lý này, và cũng không dùng chúng.

## Một từ quan hệ cho một mặt

Với một nhóm mặt, một từ quan hệ là đủ. Cho $G = \langle a, b, c, d \mid r \rangle$ với $r = [a, b][c, d]$. Đây là nhóm $\pi_1(M_2)$. Lấy hình tám cạnh $P$, các đỉnh $v_0, \dots, v_7$ của nó, các phép dời hình $t_k$ và nhóm $\Gamma$ của @thm:qiso-octagon với giống $2$.

::: lemma lem:hypg-tiling-graph (Các cạnh của cách lát)
Có các phần tử sinh $a, b, c, d$ của $\Gamma$ sao cho $g \mapsto gv_0$ là một đẳng cấu đồ thị. Nó đi từ đồ thị Cayley của $\Gamma$ với $\{ a, b, c, d \}$ đến đồ thị gồm các đỉnh và các cạnh của các hình tám cạnh $\gamma P$. Tại mỗi đỉnh có tám cạnh và tám hình tám cạnh. Các cạnh của mỗi hình tám cạnh, đọc theo chiều dương từ một đỉnh thích hợp, cho từ $[a, b][c, d]$.
:::

::: proof
Mọi đỉnh của các hình tám cạnh nằm trong một quỹ đạo của $\Gamma$, và $\Gamma$ tác động tự do. Vậy $g \mapsto gv_0$ là một song ánh từ $\Gamma$ đến tập các đỉnh. Viết $v_k = h_kv_0$ với $h_k \in \Gamma$, $h_0 = 1$, và đặt $x_k = h_k^{-1}h_{k+1}$, với các chỉ số theo modulo $8$. Phép dời hình $t_k$ ánh xạ cạnh $j(k)$ đến cạnh $k$ theo chiều ngược lại, nên với $j = j(k)$ ta có $t_kh_{j+1} = h_k$ và $t_kh_j = h_{k+1}$. Vậy $x_k = h_{j+1}^{-1}h_j = x_{j(k)}^{-1}$. Với $a = x_0$, $b = x_1$, $c = x_4$, $d = x_5$, ta được $x_2 = a^{-1}$, $x_3 = b^{-1}$, $x_6 = c^{-1}$, $x_7 = d^{-1}$. Tích $x_0x_1 \cdots x_7 = h_0^{-1}h_0$ là $1$, nên $[a, b][c, d] = 1$ trong $\Gamma$.

Cạnh $k$ của $\gamma P$ đi từ $gv_0$ đến $gx_kv_0$ với $g = \gamma h_k$. Vậy với một $g$ cho trước, có tám cạnh bắt đầu tại $gv_0$ khi đọc mỗi hình tám cạnh theo chiều dương, mỗi $k$ cho một cạnh. Mỗi cạnh tại $gv_0$ là một trong số đó, vì nó bắt đầu ở đó đối với một trong hai hình tám cạnh của nó. Tám cạnh này có các hướng khác nhau, nên các $x_k$ là tám phần tử khác nhau. Mỗi $h_k$ là một tích của các phần tử $x_i$, và $t_k = h_kh_{j+1}^{-1}$. Vậy $a, b, c, d$ sinh ra $\Gamma$.
:::

::: lemma lem:hypg-surface-dehn (Thuật toán Dehn cho giống 2)
Cho $w$ là một từ rút gọn theo $a^{\pm1}, b^{\pm1}, c^{\pm1}, d^{\pm1}$, khác rỗng và bằng $1$ trong $G$ hoặc trong $\Gamma$. Khi đó $w$ có một đoạn gồm ít nhất $6$ chữ cái mà cũng là một đoạn của một hoán vị vòng quanh của $r$ hoặc $r^{-1}$. Vậy $\langle a, b, c, d \mid r \rangle$ là một phép trình bày Dehn của $G$ và của $\Gamma$, và $G \cong \Gamma$. Mỗi từ $w$ bằng $1$ trong $G$ có $\operatorname{Area}(w) \leq \frac14 \ell(w)$.
:::

::: proof
Vì $r = 1$ trong $\Gamma$, một từ bằng $1$ trong $G$ cũng bằng $1$ trong $\Gamma$. Vậy giả sử $w = 1$ trong $\Gamma$. Theo @lem:hypg-tiling-graph, $w$ cho một đường đi khép kín trong đồ thị của cách lát. Đường đi này không bao giờ quay lại ngay trên cạnh mà nó vừa đi qua. Hãy dừng ở đỉnh đầu tiên mà đường đi gặp lần thứ hai. Phần giữa hai lần gặp là một đa giác khép kín $p$ không tự cắt. Cho $B$ là số cạnh của nó. Theo định lý Jordan (@thm:exc-jordan-brouwer), nó bao quanh một miền compact $D$. Các cạnh của cách lát chỉ có thể cắt $p$ tại các đỉnh, nên $D$ là một hợp của $F \geq 1$ hình tám cạnh (@fig:hypg-dehn). Nếu $F = 1$, thì cả $8$ chữ cái của một hoán vị vòng quanh của $r^{\pm1}$ có mặt trong $w$. Giả sử $F \geq 2$.

*Đếm các góc.* Với một đỉnh $v$ trên $p$, cho $d(v)$ là số hình tám cạnh của $D$ tại $v$. Góc của $D$ tại $v$ là $d(v)\frac{\pi}{4}$. Một đa giác trong mặt phẳng có thể được cắt bằng các đường chéo thành $B - 2$ tam giác. Điều này cũng đúng trong mặt phẳng hyperbolic, vì ánh xạ $z \mapsto \frac{2z}{1 + |z|^2}$ của đĩa chuyển các đường thẳng thành các dây cung thẳng. Vậy $D$ có diện tích $(B - 2)\pi - \sum_v d(v)\frac{\pi}{4}$ (@prop:ccs-hyperbolic-area). Nhưng $D$ gồm $F$ hình tám cạnh có diện tích $4\pi$ (@ex:qiso-octagon-numbers). Do đó ta có
$$ \sum_{v \in p} \bigl( 4 - d(v) \bigr) = 8 + 16F . $$ {#eq:hypg-angles}

*Các dãy.* Với một hình tám cạnh $f$ trong $D$, cho $e(f)$ là số cạnh của nó nằm trên $p$. Chúng tạo thành $\rho(f)$ dãy gồm các cạnh liên tiếp của $f$. Vì $F \geq 2$, ta có $e(f) \leq 7$. Mỗi cạnh của $p$ thuộc một hình tám cạnh trong $D$, nên $\sum_f e(f) = B$. Một đỉnh $v$ trên $p$ có $d(v) = 1$ khi và chỉ khi nó nằm bên trong một dãy, nên có $\sum_f (e(f) - \rho(f))$ đỉnh như thế. Mọi đỉnh khác có $d(v) \geq 2$. Vậy vế trái của @eq:hypg-angles không quá $2B + \sum_f (e(f) - \rho(f))$, và ta có
$$ \sum_f \bigl( 3e(f) - \rho(f) - 16 \bigr) \geq 8 . $$
Một số hạng chỉ dương khi $e(f) = 7$, với giá trị $4$, và khi $e(f) = 6$ và $\rho(f) = 1$, với giá trị $1$. Vậy ít nhất hai hình tám cạnh có một dãy gồm ít nhất $6$ cạnh. Đỉnh mà $p$ bắt đầu và kết thúc nằm bên trong không quá một trong hai dãy này. Dãy còn lại là một đoạn của $w$ với ít nhất $6$ chữ cái.

*Các hệ quả.* Nếu $uv$ là một hoán vị vòng quanh của $r^{\pm1}$ với $\ell(u) \geq 6$, thì $\ell(v) \leq 2$. Vậy ta có một phép trình bày Dehn của $G$ và của $\Gamma$, và $G \cong \Gamma$ theo @prop:hypg-dehn-area. Một phép thay làm từ ngắn đi ít nhất $4$ chữ cái, nên có không quá $\frac14 \ell(w)$ phép thay.
:::

::: figure fig:hypg-dehn {fig=g17-hypg-dehn width=1.0}
(a) Một đường đi khép kín trong đồ thị của cách lát bằng các hình tám cạnh. Nó bao quanh ba hình tám cạnh, và mỗi hình trong hai hình phía ngoài có $7$ trong $8$ cạnh của nó nằm trên đường đi. (b) Cạnh thứ tám của hình tám cạnh bên phải thay cho $7$ cạnh này, nên đường đi chuyển qua hình tám cạnh đó.
:::

Phép đếm này dùng được cho mỗi giống $g \geq 2$ và cho một dãy gồm ít nhất $4g - 2$ trong $4g$ chữ cái. Với giống $1$, phép đếm này không thể dùng được, vì $\mathbb{Z}^2$ không hyperbolic. Trong một hình chữ nhật lớn, không hình vuông nào có hơn hai trong bốn cạnh của nó nằm trên biên.

::: example ex:hypg-dehn-run (Một từ có độ dài 16)
Cho $w = c\,a\,b\,a^{-1}b^{-1}d^{-1}a\,b\,a^{-1}b^{-1}c\,d\,d\,c^{-1}d^{-1}c^{-1}$. Hệ thức nói rằng $[a, b]\,c\,d\,c^{-1}d^{-1} = 1$, nên $d^{-1}[a, b]\,c\,d = c$. Các chữ cái từ thứ $6$ đến thứ $12$ của $w$ là vế trái. Ta thay chúng bằng $c$ và được $c\,[a, b]\,c\,d\,c^{-1}d^{-1}c^{-1}$, một từ có độ dài $10$. Các chữ cái từ thứ $2$ đến thứ $9$ của nó là $r$, và còn lại $cc^{-1}$. Vậy $w = 1$, sau hai phép thay. Hoán tử $aca^{-1}c^{-1}$ không có đoạn nào với $6$ chữ cái, nên $a$ và $c$ không giao hoán.
:::

::: check chk:hypg-dehn
1. Phép trình bày $\langle a, b \mid [a, b] \rangle$ có tính chất trong @def:hypg-dehn-presentation không? Hãy thử $w = [a^2, b^2]$.
2. Những từ nào có độ dài không quá $5$ bằng $1$ trong $\pi_1(M_2)$?
3. Định nghĩa chỉ đòi hỏi các từ của $R$ bằng $1$ trong $G$. Vì sao @prop:hypg-dehn-area cho một phép trình bày?
:::
