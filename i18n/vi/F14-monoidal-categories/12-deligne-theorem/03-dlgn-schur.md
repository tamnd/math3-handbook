---
title: "Hàm tử Schur"
source: content/F14-monoidal-categories/12-deligne-theorem/03-dlgn-schur.md
source_hash: "018685b2"
translator: agent
reviewed_by: ""
---

Bình phương $X \otimes X$ tách thành hai phần, mỗi phần ứng với một biểu diễn bất khả quy của $S_2$. Với $X^{\otimes 3}$, nhóm là $S_3$, với các biểu diễn bất khả quy có số chiều 1, 2, 1. Ta được những phần nào, và chúng có số chiều bao nhiêu nếu $\dim X = \frac{1}{2}$?

Trong mục này $K$ có đặc số 0. Cho $\mathcal{C}$ là một phạm trù monoidal đối xứng, tuyến tính trên $K$, có các tổng trực tiếp hữu hạn, và trong đó mỗi lũy đẳng chẻ ra. Ta mở rộng tuyến tính $w \mapsto P_w$ thành một đồng cấu đại số $P \colon K[S_n] \to \operatorname{End}(X^{\otimes n})$.

Cho $\lambda \vdash n$ là một phân hoạch của $n$. [[specht-module|Môđun Specht]] $S^\lambda$ có một cơ sở mà trong đó $S_n$ tác động bằng các ma trận số nguyên (@cor:ytab-dimension). Vậy môđun này được định nghĩa trên $K$. Số chiều của nó là số $f^\lambda$ các bảng chuẩn. Các tác động trên tất cả các $S^\lambda$ cho ta một đồng cấu đại số
$$ K[S_n] \to \prod_{\lambda \vdash n} \operatorname{End}_K(S^\lambda) . $$ {#eq:dlgn-group-algebra}
Đây là một đẳng cấu. Với $K = \mathbb{C}$, đó là @cor:artw-closed kết hợp với @thm:ytab-irreducible. Một ma trận số hữu tỉ khả nghịch trên $\mathbb{C}$ thì khả nghịch trên $\mathbb{Q}$, nên khẳng định này đúng với $K = \mathbb{Q}$, và do đó đúng với mỗi trường $K \supseteq \mathbb{Q}$.

Quy tắc rẽ nhánh (@thm:ytab-branching) được chứng minh trong A8 trên $\mathbb{C}$, và quy tắc này cũng đúng trên $K$. Trên $\mathbb{Q}$, thu hẹp của $S^\lambda$ về $S_{n - 1}$ là một tổng của các $S^\mu$ nào đó, theo đẳng cấu ở trên cho $n - 1$. Trên $\mathbb{C}$, ta thấy những $\mu$ nào xuất hiện và xuất hiện bao nhiêu lần. Với $n = 1$, quy tắc này nói rằng thu hẹp của $S^{(1)}$ là $S^\varnothing = K$.

Chọn một cơ sở của mỗi $S^\lambda$, và gọi $E^\lambda_{ij} \in K[S_n]$ là phần tử tác động lên $S^\lambda$ như ma trận đơn vị cơ sở có hệ số 1 ở hàng $i$ và cột $j$. Trên $S^\mu$ với $\mu \neq \lambda$, phần tử này tác động như $0$. Khi đó $e_\lambda = E^\lambda_{11}$ là một lũy đẳng.

::: definition def:dlgn-schur-functor (Hàm tử Schur)
Cho $\lambda \vdash n$. **Hàm tử Schur** (Schur functor) $S_\lambda \colon \mathcal{C} \to \mathcal{C}$ gửi $X$ tới ảnh $S_\lambda(X)$ của lũy đẳng $P(e_\lambda)$ trên $X^{\otimes n}$. Hàm tử này gửi $f \colon X \to Y$ tới thu hẹp của $f^{\otimes n}$, trong đó $f^{\otimes n}$ giao hoán với mọi $P_w$. Với phân hoạch rỗng, $S_\varnothing(X) = I$.
:::

Với $\lambda = (n)$, lũy đẳng này là $\frac{1}{n!} \sum_w w$, và $S_\lambda(X)$ là lũy thừa đối xứng. Với $\lambda = (1^n)$, lũy đẳng này là $\frac{1}{n!} \sum_w \operatorname{sgn}(w) w$, và ta được lũy thừa ngoài $\Lambda^n X$ của @eq:tnag-antisymmetrizer. Một cơ sở khác của $S^\lambda$ cho ta một lũy đẳng $a e_\lambda a^{-1}$ với $a$ khả nghịch trong $K[S_n]$, và $P(a)$ là một đẳng cấu giữa hai ảnh.

Một hàm tử $F$ monoidal mạnh, đối xứng và $K$-tuyến tính bảo toàn phép dựng này: $F(S_\lambda(X)) \cong S_\lambda(F(X))$.

::: theorem thm:dlgn-schur-decomposition (Lũy thừa tensor tách thành các hàm tử Schur)
Cho $K$ có đặc số 0, cho $\mathcal{C}$ như trên, và cho $X$ là một vật. Khi đó
$$ X^{\otimes n} \cong \bigoplus_{\lambda \vdash n} S^\lambda \otimes S_\lambda(X) , $$ {#eq:dlgn-schur-decomposition}
trong đó $S^\lambda \otimes Y$ là tổng trực tiếp của $f^\lambda$ bản sao của $Y$. Đẳng cấu này tương thích với $S_n$: ở vế phải, $w$ tác động bằng ma trận của nó trên $S^\lambda$.
:::

::: proof
Các ma trận đơn vị cơ sở thỏa mãn $E^\lambda_{ij} E^\mu_{kl} = \delta_{\lambda \mu} \delta_{jk} E^\lambda_{il}$ và $\sum_{\lambda, i} E^\lambda_{ii} = 1$. Vậy các $P(E^\lambda_{ii})$ là các lũy đẳng trực giao có tổng bằng 1, và $X^{\otimes n}$ là tổng trực tiếp của các ảnh của chúng. Gọi $\iota \colon S_\lambda(X) \to X^{\otimes n}$ và $\pi$ là cách chẻ của $P(e_\lambda)$, tức là $\iota \pi = P(E^\lambda_{11})$ và $\pi \iota = 1$. Đặt
$$ \iota_i = P(E^\lambda_{i1}) \circ \iota , \qquad \pi_i = \pi \circ P(E^\lambda_{1i}) . $$
Khi đó $\pi_i \iota_i = \pi P(E^\lambda_{11}) \iota = 1$ và $\iota_i \pi_i = P(E^\lambda_{i1} E^\lambda_{11} E^\lambda_{1i}) = P(E^\lambda_{ii})$. Vậy ảnh của $P(E^\lambda_{ii})$ là một bản sao của $S_\lambda(X)$, với mỗi $i = 1, \dots, f^\lambda$.

Cho $w \in S_n$ tác động lên $S^\lambda$ bằng ma trận $(w_{ij})$. Khi đó $w E^\lambda_{j1} = \sum_i w_{ij} E^\lambda_{i1}$ và $P_w \circ \iota_j = \sum_i w_{ij} \, \iota_i$. Đây chính là khẳng định về tác động.
:::

::: example ex:dlgn-odd-line (Những hàm tử Schur triệt tiêu đường thẳng lẻ)
Trên $L^{\otimes n}$, mỗi $w$ tác động như $\operatorname{sgn}(w)$. Vậy $P(e_\lambda)$ là giá trị của $e_\lambda$ dưới đặc trưng dấu. Giá trị này là $1$ với $\lambda = (1^n)$ và là $0$ với mọi $\lambda$ khác. Với một đường thẳng bậc chẵn, chỉ có $\lambda = (n)$ cho ta một vật khác $0$.
:::

## Công thức số chiều

Gọi $(i, j)$ là ô ở hàng $i$ và cột $j$ của biểu đồ của $\lambda$. *Nội dung* của ô này là $c(i, j) = j - i$, và [[hook-length|độ dài móc]] $h(i, j)$ của ô này là tổng số các ô gồm chính ô này (tính một lần), các ô bên phải nó trong cùng hàng và các ô bên dưới nó trong cùng cột (@fig:dlgn-contents).

::: figure fig:dlgn-contents {fig=f14-dlgn-contents width=0.85}
Biểu đồ của $\lambda = (4, 2, 1)$. Bên trái: các nội dung, không đổi trên mỗi đường chéo, với đường chéo chính được tô đậm. Bên phải: các độ dài móc, với móc của ô đầu tiên được tô đậm. Số chiều của $S_\lambda(X)$ là tích của các số $t + c$ ở bên trái, chia cho tích của các số ở bên phải, tích này là $6 \cdot 4 \cdot 2 \cdot 3 = 144$.
:::

::: theorem thm:dlgn-dimension (Số chiều của một hàm tử Schur)
Cho $K$ có đặc số 0. Cho $\mathcal{C}$ là một phạm trù đóng compact, đồng thời là một phạm trù monoidal tuyến tính trên $K$, có các tổng trực tiếp hữu hạn, trong đó mỗi lũy đẳng chẻ ra và $\operatorname{End}(I) = K$. Với mỗi vật $X$ có $\dim X = t$ và mỗi phân hoạch $\lambda$, ta có
$$ \dim S_\lambda(X) = \prod_{(i, j) \in \lambda} \frac{t + c(i, j)}{h(i, j)} . $$ {#eq:dlgn-dimension}
:::

*Kế hoạch của chứng minh.* Số chiều này là vết của một lũy đẳng, và @prop:dlgn-cycles tính vết ấy trong đại số nhóm. Ở đó, số chiều bằng $f^\lambda / n!$ nhân với vô hướng mà qua đó $\sum_w t^{\operatorname{cyc}(w)} w$ tác động lên $S^\lambda$. Theo @lem:dlgn-product, phần tử này là một tích của các $t + J_i$. Ta tìm vô hướng ấy theo từng ô một, bằng cách thu hẹp từ $S_n$ về $S_{n - 1}$.

::: lemma lem:dlgn-contents (Phép chuyển vị và nội dung)
Cho $\lambda \vdash n$ với $n \geq 1$, và gọi $T_n$ là tổng của mọi phép chuyển vị của $S_n$. Phần tử này tác động lên $S^\lambda$ như vô hướng $\sum_{(i, j) \in \lambda} c(i, j)$. Nếu $S^\mu$ là một hạng tử trực tiếp của thu hẹp của $S^\lambda$ về $S_{n - 1}$ thì $J_n$ tác động lên $S^\mu$ như vô hướng bằng nội dung của ô thuộc $\lambda$ mà không thuộc $\mu$.
:::

::: proof
*Bước 1.* Phần tử $T_n$ giao hoán với $S_n$. Theo @eq:dlgn-group-algebra, $\operatorname{End}_{S_n}(S^\lambda) = K$, nên $T_n$ tác động như một vô hướng $c_\lambda$. Để tìm vô hướng này, ta lấy một bảng $T$ có hình dạng $\lambda$ và polytabloid $e_T = \sum_{q \in C_T} \operatorname{sgn}(q) \{q T\}$ của nó (@def:ytab-polytabloid), trong đó $C_T$ và $R_T$ là nhóm cột và nhóm hàng. Hệ số của $\{T\}$ trong $e_T$ là $1$. Vậy $c_\lambda$ là tổng, lấy trên các phép chuyển vị $\tau$, của hệ số của $\{T\}$ trong $\tau e_T = \sum_q \operatorname{sgn}(q) \{\tau q T\}$. Ta có $\{\tau q T\} = \{T\}$ khi và chỉ khi $r = \tau q$ thuộc $R_T$. Vì $R_T \cap C_T = 1$, với mỗi $\tau$ có nhiều nhất một $q$ như thế. Cho $\tau = (a \ \ b)$.

- Nếu $a$ và $b$ nằm trên cùng một hàng của $T$ thì $q = 1$ dùng được. Hệ số là $1$.
- Nếu $a$ và $b$ nằm trên cùng một cột thì $q = \tau$ dùng được. Hệ số là $-1$.
- Trong trường hợp còn lại không có $q$ nào như thế, và hệ số là $0$. Giả sử $\tau = q r^{-1}$. Ở đây $r^{-1}$ giữ mỗi số ở trong hàng của nó và $q$ giữ mỗi số ở trong cột của nó. Giả sử $a$ nằm ở hàng $i$ và $b$ nằm ở cột $j$. Khi đó $x = r^{-1}(a)$ nằm ở hàng $i$, và cũng nằm ở cột $j$, vì $q(x) = b$. Vậy $x \neq a$ và $x \neq b$, nên $\tau(x) = x$. Số $r^{-1}(x)$ nằm ở hàng $i$, và nằm ở cột $j$, vì $q$ gửi số này tới $x$. Vậy $r^{-1}(x) = x = r^{-1}(a)$. Điều này mâu thuẫn với $x \neq a$.

Vậy $c_\lambda$ là số cặp nằm trên cùng một hàng trừ đi số cặp nằm trên cùng một cột. Ô $(i, j)$ có $j - 1$ ô ở bên trái nó và $i - 1$ ô ở bên trên nó. Do đó $c_\lambda = \sum ((j - 1) - (i - 1)) = \sum c(i, j)$.

*Bước 2.* Trong $K[S_n]$ ta có $J_n = T_n - T_{n - 1}$, với $T_0 = T_1 = 0$. Theo bước 1, $T_n$ tác động lên $S^\mu \subseteq S^\lambda$ như $c_\lambda$, và $T_{n - 1}$ tác động như $c_\mu$. Theo quy tắc rẽ nhánh, $\mu$ là $\lambda$ bỏ đi một ô, và $c_\lambda - c_\mu$ là nội dung của ô này. Với $n = 1$, cả hai đều là $0$.
:::

*Chứng minh @thm:dlgn-dimension.* Đặt $z = \sum_w t^{\operatorname{cyc}(w)} w \in K[S_n]$. Phần tử này giao hoán với $S_n$, vì các hoán vị liên hợp với nhau có cùng số chu trình.

*Bước 1: từ phạm trù đến đại số nhóm.* Với $\iota$ và $\pi$ như trên, $\dim S_\lambda(X) = \operatorname{tr}(\pi \iota) = \operatorname{tr}(\iota \pi) = \operatorname{tr}(P(e_\lambda))$. Viết $e_\lambda = \sum_w e(w) \, w$. Theo @prop:dlgn-cycles,
$$ \dim S_\lambda(X) = \sum_w e(w) \, t^{\operatorname{cyc}(w)} . $$
Vì $\operatorname{cyc}(w^{-1}) = \operatorname{cyc}(w)$, tổng này là hệ số của $1 \in S_n$ trong tích $e_\lambda z$.

*Bước 2: hệ số của 1.* Với $w \neq 1$, phép nhân với $w$ trên $K[S_n]$ không giữ nguyên phần tử cơ sở nào. Vậy với mỗi $a \in K[S_n]$, vết của phép nhân với $a$ trên $K[S_n]$ bằng $n!$ lần hệ số của 1. Theo @eq:dlgn-group-algebra, $K[S_n]$ là tổng của các $S^\mu$, mỗi $S^\mu$ có $f^\mu$ bản sao. Phần tử $e_\lambda z$ tác động như $0$ trên $S^\mu$ với $\mu \neq \lambda$. Giả sử $z$ tác động lên $S^\lambda$ như vô hướng $z_\lambda$. Khi đó $e_\lambda z$ tác động lên $S^\lambda$ như $z_\lambda E^\lambda_{11}$, với vết $z_\lambda$. Vậy
$$ \dim S_\lambda(X) = \frac{f^\lambda}{n!} \, z_\lambda = \frac{z_\lambda}{\prod_{(i, j) \in \lambda} h(i, j)} , $$
theo công thức độ dài móc (@thm:ytab-hook-length).

*Bước 3: vô hướng.* Ta chứng minh $z_\lambda = \prod_{(i, j) \in \lambda} (t + c(i, j))$ bằng quy nạp theo $n$. Với $n = 0$, cả hai vế đều là $1$. Với $n > 0$, lấy một hạng tử trực tiếp $S^\mu$ của thu hẹp của $S^\lambda$ về $S_{n - 1}$. Theo @lem:dlgn-product, $z = z' (t + J_n)$, trong đó $z'$ là phần tử $z$ ứng với $S_{n - 1}$. Theo @lem:dlgn-contents, $t + J_n$ tác động lên $S^\mu$ như $t + c$, với $c$ là nội dung của ô mà $\mu$ không có. Theo giả thiết quy nạp, $z'$ tác động lên $S^\mu$ như tích của các $t + c(i, j)$ lấy trên các ô của $\mu$.

::: example ex:dlgn-three-factors (Ba nhân tử)
Với $n = 3$, các hình dạng là $(3)$, $(2, 1)$ và $(1^3)$, với các nội dung lần lượt là $0, 1, 2$, rồi $0, 1, -1$, rồi $0, -1, -2$. Tích của các độ dài móc là $6$, $3$ và $6$. Từ đó ta được

| $t$ | $\frac{1}{6} t(t + 1)(t + 2)$ | $\frac{1}{3} t(t + 1)(t - 1)$ | $\frac{1}{6} t(t - 1)(t - 2)$ |
|---|---|---|---|
| $2$ | $4$ | $2$ | $0$ |
| $-1$ | $0$ | $0$ | $-1$ |
| $\frac{1}{2}$ | $\frac{5}{16}$ | $-\frac{1}{8}$ | $\frac{1}{16}$ |

Trong mỗi dòng, số thứ nhất, hai lần số thứ hai và số thứ ba có tổng bằng $t^3$, đúng như @eq:dlgn-schur-decomposition đòi hỏi. Với $t = \frac{1}{2}$, tổng này là $\frac{5}{16} - \frac{4}{16} + \frac{1}{16} = \frac{1}{8}$.
:::

## Những hàm tử Schur nào cho ta $0$?

::: corollary cor:dlgn-rows (Hàm tử Schur của một không gian vectơ)
Cho $K$ có đặc số 0. Khi đó $S_\lambda(K^d) \neq 0$ khi và chỉ khi $\lambda$ có nhiều nhất $d$ hàng.
:::

::: proof
Số chiều của không gian $S_\lambda(K^d)$ là một số tự nhiên, và $K$ có đặc số 0. Vậy không gian này là $0$ khi và chỉ khi @eq:dlgn-dimension cho ta $0$ với $t = d$, tức là khi và chỉ khi có một ô với nội dung $-d$. Ô đầu tiên ở hàng $d + 1$ có nội dung này. Nếu $\lambda$ có nhiều nhất $d$ hàng thì $j - i \geq 1 - d$ với mỗi ô.
:::

Đối với một siêu không gian, chỉ biết số chiều là không đủ. Cho $V$ có $p$ vectơ cơ sở chẵn và $q$ vectơ cơ sở lẻ. Ta nói rằng $V$ có *số chiều $p|q$*. Với $p|q = 1|1$, ta có $t = 0$, và @eq:dlgn-dimension cho ta $0$ với mỗi $\lambda \neq \varnothing$. Nhưng $V \otimes V \neq 0$. Câu trả lời đã được biết, và ta phát biểu nó không kèm chứng minh: $S_\lambda(V) \neq 0$ khi và chỉ khi $\lambda$ không chứa ô $(p + 1, q + 1)$ [@berelleregev1987], xem thêm [@deligne2002, Hệ quả 1.9]. Vậy hình dạng của $\lambda$ nằm trọn trong hợp của $p$ hàng và $q$ cột, như trong @fig:dlgn-hook-shape. Với $q = 0$, đây là @cor:dlgn-rows, và với $p|q = 0|1$, đây là @ex:dlgn-odd-line.

::: figure fig:dlgn-hook-shape {fig=f14-dlgn-hook-shape width=0.85}
Quy tắc với $p|q = 2|1$. Miền tô đậm có hai hàng vô hạn và một cột vô hạn. Biểu đồ $(5, 3, 1, 1)$ ở bên trái nằm trọn trong miền này, nên hàm tử Schur của nó không triệt tiêu siêu không gian có số chiều $2|1$. Biểu đồ $(4, 2, 2)$ ở bên phải chứa ô được đánh dấu $(3, 2)$, và hàm tử Schur của nó triệt tiêu siêu không gian này.
:::

::: check chk:dlgn-schur
1. Tính $\dim S_\lambda(X)$ với $\lambda = (2, 2)$. Với những $t$ nào thì số chiều này bằng $0$?
2. Phần tử $J_3$ tác động lên cơ sở $e_{12|3}, e_{13|2}$ của $S^{(2, 1)}$ như thế nào? Trước hết hãy tìm các giá trị riêng của phần tử này bằng @lem:dlgn-contents.
3. Những hàm tử Schur nào với $\lvert \lambda \rvert \leq 4$ triệt tiêu một siêu không gian có số chiều $1|1$?
:::
