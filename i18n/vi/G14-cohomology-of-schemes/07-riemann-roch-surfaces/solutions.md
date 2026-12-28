---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/solutions.md
source_hash: "d44d4295"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rrsf-opening

1. Ta có $1 = H \cdot L = L^2 + Q \cdot L = -1 + Q \cdot L$, nên $L \cdot Q = 2$. Một đường conic có $H \cdot Q = 2$, nên $2 = L \cdot Q + Q^2$ và $Q^2 = 0$. Đường conic này di chuyển được: hãy quay mặt phẳng quanh đường thẳng $L$. Hai đường conic như vậy không gặp nhau.
2. Ta có $1 = H \cdot L = L^2 + M \cdot L = L^2 + 1$, nên $L^2 = 0$. Đường thẳng này thuộc một trong hai họ đường thẳng trên mặt bậc hai.
3. Ta có $1 = H \cdot L = L^2 + (d - 1)$, nên $L^2 = 2 - d$.
:::

::: answer chk:rrsf-intersection

1. Ta có $\dim_k k[x, y]/(y, y - x^3) = \dim_k k[x]/(x^3) = 3 = 1 \cdot 3$. Hai đường cong không có điểm chung nào khác, kể cả ở vô cực: từ $y = 0$ và $yz^2 = x^3$ suy ra $x^3 = 0$.
2. Số $C^2$ là bậc của một bó tầm thường, nên nó bằng $0$. Một ví dụ là một thớ $F$ trên mặt bậc hai.
3. Ta có $\chi(\mathcal{O}) - 2\chi(\mathcal{O}(-1)) + \chi(\mathcal{O}(-2)) = 1 - 0 + 0 = 1$.
:::

::: answer chk:rrsf-riemann-roch

1. Ở đây $K \sim 0$ và $\chi(\mathcal{O}_X) = 2$. Vậy $\chi(D) = \frac{1}{2}D^2 + 2$ là một số nguyên, và $D^2$ là số chẵn. Nếu $D^2 \geq -2$ thì $h^0(D) + h^0(-D) \geq \chi(D) \geq 1$.
2. Ta có $p_a = 1 \cdot 2 = 2$, và bậc là $(2, 3) \cdot (1, 1) = 5$.
3. Điều kiện là $(d - 1)(d - 2) = 0$, nên điều này đúng với các đường thẳng và với mọi ước bậc $2$. Trong số đó có một cặp đường thẳng và một đường thẳng kép.
:::

::: answer chk:rrsf-factorial

1. Phần tử đó là $y^2 - x^3$, nếu $x = t^2$ và $y = t^3$. Hạt nhân của $k[x, y] \to k[t]$ được sinh bởi đa thức bất khả quy này.
2. Ở bước đầu tiên. Iđêan tối đại cần ba phần tử sinh, nên $\kappa$ không có giải thức độ dài $2$ nào với hai phần tử sinh ở giữa, và không có gì làm cho $\operatorname{Tor}_2$ bằng không.
3. Ta có $C = D$, theo phần 3 của @cor:rrsf-divisors. Vậy $C^2 < 0$.
:::

::: answer chk:rrsf-blow-up

1. Giống là $6 - 3 = 3$, và bình phương là $25 - 9 = 16$.
2. Điểm này có bội $1$ trên $E$, nên bình phương là $-1 - 1 = -2$.
3. Ta có $E_1 \cdot (L - E_1 - E_j) = 1$ với năm chỉ số $j \neq 1$. Và $E_1 \cdot (2L - \sum_j E_j + E_i)$ bằng $1$ với năm chỉ số $i \neq 1$ và bằng $0$ với $i = 1$. Các lớp $E_i$ khác và các lớp $L - E_i - E_j$ khác cho $0$. Vậy có mười lớp.
:::

::: answer chk:rrsf-index

1. Với $D = \mathcal{O}(a, b)$, tích là $a + b = 0$. Vậy $D = \mathcal{O}(a, -a)$ và $D^2 = -2a^2$.
2. Không. Ta có $C \cdot H > 0$ theo @cor:rrsf-positive, dù $C^2$ bằng bao nhiêu.
3. Nếu $D \cdot D' = 0$ thì phần 3 của @cor:rrsf-hodge-inequality với $M = D$ cho ta $D'^2 \leq 0$.
:::

::: answer chk:rrsf-nakai-moishezon

1. Cho $D_0$ là một ước có lớp sinh ra $\operatorname{Num} X$, với dấu được chọn sao cho $D_0 \cdot H > 0$ với một ước dồi dào $H$. Khi đó $H \equiv mD_0$ với $m > 0$, nên $D_0^2 > 0$ và $D_0 \cdot C > 0$ với mỗi đường cong $C$. Nếu $D \equiv nD_0$ có $D \cdot C > 0$ với một đường cong thì $n > 0$, và $D$ thỏa mãn tiêu chuẩn.
2. Ta có $L \cdot E = 0$, mặc dù $L^2 = 1 > 0$. Cấu xạ này là phép nổ $X_1 \to \mathbb{P}^2_k$, và nó biến $E$ thành một điểm.
3. Ở phần đầu. Điều kiện này cho một lũy thừa $\mathcal{L}^m$ có một lát cắt, theo định lý Riemann-Roch.
:::

::: answer chk:rrsf-weil

1. Trên $C \times C$ ta có $K \equiv 0$, và $\Gamma_f \cong C$ có giống $1$. Vậy $0 = \Gamma_f^2$ theo công thức liên hợp.
2. Với $x = 0$, phương trình là $y^2 + y = 0$, có hai nghiệm trong $\mathbb{F}_4$. Với ba giá trị $x$ còn lại, ta có $x^3 = 1$, và $y^2 + y + 1 = 0$ có hai nghiệm là hai phần tử nằm ngoài $\mathbb{F}_2$. Cùng với điểm ở vô cực, có $9$ điểm. Vì $4 + 1 + 2 \cdot 2 = 9$ nên đạt được cận.
3. Trong Bước 2, điều kiện $q \geq 2$ làm cho $\sigma(t)^q$ triệt tiêu với bội ít nhất $2$, và điều kiện này cũng cho ta $\Gamma \neq \Delta$. Định lý chỉ số được dùng trong Bước 3 thông qua @prop:rrsf-castelnuovo-severi.
4. Với $q = 17$, ta có $N \geq 18 - 4\sqrt{17} = 1.50\dots$, nên có ít nhất $2$ điểm. Với $q = 13$, số $14 - 4\sqrt{13}$ là âm, và từ cận này không suy ra được rằng có điểm.
:::

::: answer chk:rrsf-invariants

1. Không. Với mặt phẳng, $K^2 = 9$, còn $K^2 = 8(1 - g)$ là số chẵn.
2. Từ @eq:rrsf-space-euler, $e = 3(9 - 12 + 6) = 9$. Từ mặt phẳng, $e = 3 + 6 = 9$.
3. Ở đây $p_g = 1$, $\chi(\mathcal{O}_X) = 2$ và $K^2 = 0$, nên $e(X) = 24$. Khi đó $\chi(\Omega_X) = 4 - 24 = -20$. Một bó tự do địa phương hạng $2$ có định thức tầm thường đẳng cấu với bó đối ngẫu của nó, nên theo tính đối ngẫu, $h^2(\Omega_X) = h^0(\Omega_X) = 0$. Do đó $h^1(X, \Omega_X) = 20$.
:::

## Bài tập

::: solution exr:rrsf-quadric

1. Ta có $C \cdot D = 2 \cdot 4 + 3 \cdot 1 = 11$, $C^2 = 12$ và $D^2 = 8$.
2. Với $p_a = (a - 1)(b - 1)$, ta được $2$, $0$ và, với kiểu $(3, 7)$, số $12 = 2 + 0 + 11 - 1$. Trong trường hợp tổng quát, $(C + D) \cdot (C + D + K) = C \cdot (C + K) + D \cdot (D + K) + 2C \cdot D$. Vậy $2p_a(C + D) - 2 = 2p_a(C) - 2 + 2p_a(D) - 2 + 2C \cdot D$.
:::

::: solution exr:rrsf-canonical

1. Ta có $K_{\widetilde{X}}^2 = K^2 - r$, bằng cách dùng @prop:rrsf-birational $r$ lần.
2. Ta có $9 - r = 8 - s$, nên $s = r - 1$.
3. Lấy $F = L - E_1$, $G = L - E_2$ và $E = L - E_1 - E_2$. Chẳng hạn, $F \cdot G = 1$ và $F \cdot E = 1 - 1 = 0$. Và $-2F - 2G + E = -3L + E_1 + E_2 \sim K$. Đây là lớp chính tắc của mặt bậc hai được nổ tại một điểm.
:::

::: solution exr:rrsf-sextic

1. Đường cong này có $p_a = 10$. Theo @cor:rrsf-multiplicity, giống là $10 - 3 - n = 7 - n$, và bình phương là $36 - 9 - 4n = 27 - 4n$.
2. Giống không âm, nên $n \leq 7$.
:::

::: solution exr:rrsf-fibre

1. Khẳng định thứ nhất là @eq:rrsf-fibres với $\mathfrak{a} = P$: bậc của $F \to T$ bằng $0$ trên mỗi thành phần của $F$. Theo công thức liên hợp, $K \cdot F = 2g - 2$.
2. Ta có $0 = F \cdot A = A^2 + A \cdot B$, và với $B$ cũng như vậy. Do đó $A^2 = B^2 = -A \cdot B < 0$.
3. Ta có $m^2A^2 = F^2 = 0$, nên $A^2 = 0$. Theo công thức liên hợp, $2p_a(F) - 2 = K \cdot F = mK \cdot A = m(2p_a(A) - 2)$.
:::

::: solution exr:rrsf-generated

1. Bó $\mathcal{O}(L)$ là kéo lùi của bó $\mathcal{O}(1)$, vốn được sinh bởi các lát cắt toàn cục. Hai đường thẳng khác nhau đi qua $P_1$ có các biến đổi ngặt trên $X_1$ rời nhau, vì chúng gặp $E_1$ tại các điểm khác nhau. Cả hai đều thuộc lớp $L - E_1$. Vậy $\mathcal{O}(L - E_1)$ trên $X_1$ có hai lát cắt không có không điểm chung. Trên $X_r$, hãy lấy kéo lùi.
2. Các lớp này là $2L + (L - E_1)$, $L + (L - E_1) + (L - E_2)$ và $(L - E_1) + (L - E_2) + (L - E_3)$. Một tích tensor của các bó được sinh bởi các lát cắt toàn cục cũng được sinh bởi các lát cắt toàn cục.
3. Biến đổi ngặt $M$ của đường thẳng này có lớp $L - E_1 - E_2 - E_3$ và có tích $3 - 3 = 0$ với bó đã cho. Trên $M$, bó này được sinh bởi các lát cắt toàn cục và có bậc $0$. Vậy nó tầm thường (@cor:rrcv-sections), các lát cắt của nó trên $M$ là hằng, và $M$ biến thành một điểm. Không có đường cong $C$ nào khác như vậy. Ba số $C \cdot (L - E_i)$ không âm, vì các bó này được sinh bởi các lát cắt toàn cục. Nếu $C$ biến thành một điểm thì tổng của chúng bằng $0$, nên mỗi số đều bằng $0$. Ta được $C \neq E_i$, vì $E_i \cdot (L - E_i) = 1$. Và ảnh của $C$ nằm trên một đường thẳng đi qua $P_i$ với mỗi $i$, nên ảnh đó là đường thẳng đã cho.
:::

::: solution exr:rrsf-degree-genus

1. Với kiểu $(a, b)$, ta có $d = a + b$ và $g = (a - 1)(b - 1) = \frac{1}{4}\bigl((d - 2)^2 - (a - b)^2\bigr)$.
2. Cho $d > 1$. Nếu $a = 0$ thì $C$ là một hợp của $b = d$ thớ và không liên thông. Vậy $a, b \geq 1$. Với $d = 6$, các kiểu $(1, 5)$, $(2, 4)$, $(3, 3)$ lần lượt cho $0, 3, 4$. Với $d = 7$, các kiểu $(1, 6)$, $(2, 5)$, $(3, 4)$ lần lượt cho $0, 4, 6$. Việc đổi chỗ $a$ và $b$ không cho điều gì mới.
3. Lấy kiểu $(2, g + 1)$. Lớp này là hữu hiệu, bậc của nó là $g + 3$ và $p_a = 1 \cdot g$.
:::

::: solution exr:rrsf-pencil

1. Ta có $M^2 = 2 - d$ theo @ex:rrsf-adjunction. Vậy $(H - M)^2 = d - 2 + (2 - d) = 0$ và $(H - M) \cdot M = 1 - (2 - d) = d - 1$. Với $K \sim (d - 4)H$ và $(H - M) \cdot H = d - 1$, ta được $2p_a - 2 = (d - 4)(d - 1)$, nên $p_a = \frac{(d - 2)(d - 3)}{2}$. Đây là giống số học của một đường cong phẳng bậc $d - 1$.
2. Mặt phẳng $l_1 = 0$ cắt $X$ theo $l_1 = l_2q_2 = 0$, nên $C_1$ là $l_1 = q_2 = 0$, và $C_2$ là $l_2 = q_1 = 0$. Tại một điểm chung, $l_1, l_2, q_1, q_2$ đều triệt tiêu. Khi đó mọi đạo hàm của $l_1q_1 + l_2q_2$ triệt tiêu ở đó, và $X$ không trơn.
3. Các ước $C_1$ và $C_2$ là các không điểm của hai lát cắt $s_1, s_2$ của $\mathcal{O}_X(H - M)$. Hai lát cắt này không có không điểm chung, nên chúng cho ta một cấu xạ đến $\mathbb{P}^1_k$ (@thm:lbd-maps). Các thớ của nó là các ước mà các mặt phẳng $\lambda l_1 + \mu l_2 = 0$ cắt ra trên $X$ ngoài $M$. Trên $M$, bậc là $(H - M) \cdot M = d - 1$.
:::

::: solution exr:rrsf-rigid
Cho $D$ là một ước hữu hiệu với $D \equiv \sum_i n_iC_i$. Viết $D = \sum_i a_iC_i + D'$, trong đó $D' \geq 0$ không chứa $C_i$ nào. Khi đó $D' \equiv P - N$ với $P = \sum_{n_i > a_i} (n_i - a_i)C_i$ và $N = \sum_{n_i < a_i} (a_i - n_i)C_i$. Các ước $P$, $N$ và $D'$ là hữu hiệu và không có thành phần chung. Vậy

$$ 0 \leq D' \cdot P = P^2 - N \cdot P \leq P^2 . $$

Dạng này là xác định âm, nên $P = 0$. Do đó $D' + N \equiv 0$. Đây là một ước hữu hiệu, nên nó bằng $0$ theo @cor:rrsf-positive. Từ đó $D' = 0$ và $a_i = n_i$ với mọi $i$.

Hai lát cắt của $\mathcal{O}_X(D)$ có cùng ước thì chỉ khác nhau một hằng số (@cor:sfin-functions), nên $h^0 = 1$. Với $m = 1$, ta được: nếu $C^2 < 0$ thì $nC$ là ước hữu hiệu duy nhất trong lớp của nó với mỗi $n \geq 0$. Đường cong này và các bội của nó không di chuyển được.
:::

::: solution exr:rrsf-roots

1. Cho $D = aL - \sum b_iE_i$. Các điều kiện là $\sum b_i^2 = a^2 + 2$ và $\sum b_i = 3a$. Theo bất đẳng thức Cauchy-Schwarz, $9a^2 \leq 6(a^2 + 2)$, nên $|a| \leq 2$. Với $a = 0$, có đúng một $b_i$ bằng $1$ và đúng một $b_i$ bằng $-1$: đó là $30$ lớp $E_i - E_j$. Với $a = 1$, cả hai tổng đều là $3$, nên ba số $b_i$ là $1$ và các số còn lại là $0$: có $20$ lớp. Với $a = 2$, cả hai tổng đều là $6$, và mọi $b_i$ là $1$: có một lớp. Các lớp với $a < 0$ là các lớp đối của những lớp trên. Tổng cộng có $30 + 2 \cdot 20 + 2 \cdot 1 = 72$ lớp.
2. Ta có $s_D(x) \cdot s_D(y) = x \cdot y + 2(x \cdot D)(y \cdot D) + (x \cdot D)(y \cdot D)D^2 = x \cdot y$. Ta có $s_D(D) = -D$, nên $s_D \circ s_D$ là ánh xạ đồng nhất. Và $s_D(K) = K$ vì $K \cdot D = 0$. Các nghiệm của $x^2 = -1$ và $x \cdot K = -1$ chính là $27$ lớp này, và $s_D$ bảo toàn các phương trình đó.
3. Ta có $E_i \cdot D = 1$, nên $E_i \mapsto E_i + D = 2L - \sum_j E_j + E_i$, và sáu lớp này lại biến thành các lớp $E_i$. Tích của $L - E_i - E_j$ với $D$ là $2 - 2 = 0$, nên $15$ lớp này không đổi. Hai bộ sáu lớp này được gọi là một bộ sáu kép.
:::

::: solution exr:rrsf-meeting-lines

1. Đặt $D = \sum_i M_i$. Hai đường thẳng khác nhau gặp nhau thì có tích $1$, và $M_i^2 = 2 - d$. Vậy $D^2 = m(2 - d) + m(m - 1) = m(m + 1 - d)$ và $D \cdot H = m$. Theo @cor:rrsf-hodge-inequality, $m^2 \geq d \cdot m(m + 1 - d)$. Bất đẳng thức này chính là $m(d - 1) \leq d(d - 1)$, nên $m \leq d$.
2. Với $m = d$, đẳng thức xảy ra, nên $dD \equiv dH$. Nhóm $\operatorname{Num} X$ không có phần xoắn, do đó $D \equiv H$.
3. Có nhiều nhất ba đường thẳng như vậy. Nếu có ba đường thì $M_1 + M_2 + M_3 \equiv H$ theo phần 2. Trên một mặt bậc ba, tương đương số và tương đương tuyến tính trùng nhau (@thm:cubs-six-points, @ex:rrsf-neron-severi). Vì $H^1(\mathbb{P}^3_k, \mathcal{O}(-2)) = 0$ (@thm:cpsp-cohomology), mỗi lát cắt của $\mathcal{O}_X(1)$ đến từ một dạng tuyến tính. Vậy mỗi ước hữu hiệu trong lớp của $H$ được cắt ra bởi một mặt phẳng, và ba đường thẳng này là một thiết diện phẳng.
:::

::: solution exr:rrsf-trivial-canonical

1. Theo @thm:smo-adjunction, $\omega_C \cong \mathcal{O}_X(K + C)|_C \cong \mathcal{O}_X(C)|_C$, và bậc của nó là $C^2 = 2g - 2$. Dãy $0 \to \mathcal{O}_X \to \mathcal{O}_X(C) \to \omega_C \to 0$ cùng với $H^1(X, \mathcal{O}_X) = 0$ cho ta $h^0(\mathcal{O}_X(C)) = 1 + h^0(\omega_C) = 1 + g$.
2. Ở đây $\mathcal{O}_X(C)|_C \cong \omega_C \cong \mathcal{O}_C$. Gọi $s$ là lát cắt có ước $C$. Lát cắt $1$ của $\mathcal{O}_C$ nâng lên thành một lát cắt $t$ của $\mathcal{O}_X(C)$, vì $H^1(X, \mathcal{O}_X) = 0$. Khi đó $s$ và $t$ không có không điểm chung. Cấu xạ $(s : t)$ có thớ $s = 0$, và thớ này là $C$.
:::

::: solution exr:rrsf-rational-point

1. Ta có $N \geq q + 1 - 2\sqrt{q} = (\sqrt{q} - 1)^2 > 0$.
2. Bất đẳng thức $q + 1 - 4\sqrt{q} > 0$ đúng khi và chỉ khi $\sqrt{q} > 2 + \sqrt{3}$, tức là $q > 13.9\dots$. Các lũy thừa của số nguyên tố từ $16$ trở đi thỏa mãn điều này.
3. Với $x \in \mathbb{F}_3$, ta có $x^3 = x$, nên vế phải là $-1$, và số này không là bình phương trong $\mathbb{F}_3$. Ở vô cực, đặt $u = 1/x$ và $v = y/x^3$. Khi đó $v^2 = -(1 - u^2)^2 - u^6$, và $u = 0$ cho ta $v^2 = -1$. Vậy không có điểm nào có giá trị trong $\mathbb{F}_3$. Vế phải $f$ có $f' = 2(x^3 - x)$. Tại một không điểm chung của $f$ và $f'$, ta sẽ có $f = -1$, nên $f$ có sáu nghiệm đơn. Nói riêng, $f$ không là một bình phương trên $k$, và đường cong là nguyên hình học. Cấu xạ $x$ đến $\mathbb{P}^1$ có bậc $2$ và rẽ nhánh tại sáu điểm với $y = 0$. Theo @thm:rrcv-hurwitz, $2g - 2 = -4 + 6$, nên $g = 2$.
:::

::: solution exr:rrsf-count

1. Có $42$ cặp.

   | $N$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ |
   |---|---|---|---|---|---|---|---|---|---|---|---|
   | số cặp | $1$ | $4$ | $3$ | $6$ | $4$ | $6$ | $4$ | $6$ | $3$ | $4$ | $1$ |

   Cận là $|N - 8| \leq 5.29\dots$, và mỗi giá trị từ $3$ đến $13$ đều xuất hiện. Với gói Go của @sec:rrsf-weil, chương trình là một vòng lặp qua `Points(7, b, a, 0, 1)`.
2. Các cặp với $4a^3 + 27b^2 = 0$ ứng với các đa thức $(x - c)^2(x + 2c)$, trong đó $a = -3c^2$ và $b = 2c^3$. Chúng khác nhau với bảy giá trị $c$, nên còn lại $49 - 7 = 42$ cặp. Đặt $f(x) = x^3 + ax + b$. Khi đó $x^3 + ax - b = -f(-x)$. Vì $-1$ không là bình phương modulo $7$, các phương trình $y^2 = f(x)$ và $y^2 = -f(x)$ có tổng cộng hai nghiệm với mỗi $x$. Vậy $N(a, b) + N(a, -b) = 2 \cdot 7 + 2 = 16$.
:::

::: solution exr:rrsf-lean

```lean
import Mathlib.Algebra.Module.Hom
import Mathlib.Tactic.Linarith

theorem index_inequality {V : Type*} [AddCommGroup V] (B : V →+ V →+ ℤ)
    (symm : ∀ x y, B x y = B y x) (h : V) (pos : 0 < B h h)
    (index : ∀ y, B y h = 0 → B y y ≤ 0) (x : V) :
    B x x * B h h ≤ B x h ^ 2 := by
  have orth : B (B h h • x - B x h • h) h = 0 := by
    simp only [map_sub, map_zsmul, AddMonoidHom.sub_apply, AddMonoidHom.smul_apply, smul_eq_mul]
    exact sub_eq_zero.2 (mul_comm _ _)
  have key := index _ orth
  simp only [map_sub, map_zsmul, AddMonoidHom.sub_apply, AddMonoidHom.smul_apply, smul_eq_mul,
    symm h x] at key
  have bound : B h h * (B x x * B h h - B x h ^ 2) ≤ 0 := by linarith
  have := nonpos_of_mul_nonpos_right bound pos
  linarith
```
:::

::: solution exr:rrsf-del-pezzo
Ta có $D \sim -K$ và $D^2 = 9 - r > 0$. Nếu $C$ là biến đổi ngặt của một đường thẳng đi qua ít nhất ba trong số các điểm thì $D \cdot C \leq 3 - 3 = 0$. Nếu cả sáu điểm nằm trên một đường conic bất khả quy có biến đổi ngặt $C$ thì $D \cdot C = 6 - 6 = 0$. Một đường conic không bất khả quy có nhiều nhất hai đường thẳng, và một trong hai đường đó chứa ba trong sáu điểm nằm trên đường conic. Vậy các điều kiện này là cần.

Giả sử chúng được thỏa mãn, và cho $C$ là một đường cong trên $X_r$. Với $C = E_i$, ta có $D \cdot C = 1$. Trong trường hợp còn lại, $C \sim cL - \sum_i b_iE_i$ với $c \geq 1$ và $b_i = C \cdot E_i \geq 0$. Giả sử $m = K \cdot C = \sum_i b_i - 3c$ không nhỏ hơn $0$. Vì $p_a(C) \geq 0$, ta có $C^2 + m \geq -2$, nên $\sum_i b_i^2 = c^2 - C^2 \leq c^2 + 2 + m$. Với nhiều nhất sáu số $b_i$, bất đẳng thức Cauchy-Schwarz cho ta

$$ (3c + m)^2 \leq 6(c^2 + 2 + m) , \qquad \text{nên} \qquad 3c^2 + 6cm + m^2 - 6m \leq 12 . $$

Với $c \geq 3$, vế trái không nhỏ hơn $27 + 12m + m^2$, và đây là một mâu thuẫn. Với $c = 2$, vế trái là $12 + 6m + m^2$. Vậy $m = 0$, đẳng thức xảy ra, và cả sáu số $b_i$ đều bằng $1$. Khi đó $C$ đến từ một đường conic đi qua sáu điểm. Với $c = 1$, đường cong $C$ đến từ một đường thẳng, nên $b_i \leq 1$ và ít nhất ba số $b_i$ là $1$. Cả hai trường hợp đều bị loại trừ. Vậy $D \cdot C = -m > 0$ với mọi đường cong $C$, và ta áp dụng @thm:rrsf-nakai-moishezon.
:::

::: solution exr:rrsf-genus-bound

1. Bậc là $d = C \cdot H$, và $H^2 = s$. Theo @cor:rrsf-hodge-inequality, $C^2 \leq d^2/s$. Bây giờ $2p_a(C) - 2 = C^2 + (s - 4)d$.
2. Với $C \sim mH$, ta có $d = 3m$ và $C^2 = 3m^2 = d^2/3$. Ngược lại, giả sử đẳng thức xảy ra. Khi đó $3C \equiv dH$. Cho $M$ là một đường thẳng trên $X$ (@thm:cubs-27). Từ $3C \cdot M = d$, ta được $d = 3m$, và $C \equiv mH$ vì $\operatorname{Num} X$ không có phần xoắn. Đặt $D = C - mH \equiv 0$. Khi đó $\chi(D) = \chi(\mathcal{O}_X) = 1$, và $h^0(K - D) = 0$ vì $(K - D) \cdot H = -3$. Vậy $h^0(D) \geq 1$. Một ước hữu hiệu với $D \cdot H = 0$ là $0$, nên $D \sim 0$.
3. Ta có $2p_a - 2 \leq \frac{25}{3} - 5 = 3.33\dots$, nên $p_a \leq 2$. Lớp $4L - 2E_1 - E_2 - \dots - E_6$ có bậc $12 - 2 - 5 = 5$, bình phương $16 - 4 - 5 = 7$ và $p_a = 1 + \frac{1}{2}(7 - 5) = 2$.
:::

::: solution exr:rrsf-two-maps

1. Gọi $D \subset C \times C'$ là ảnh, một đường cong. Cấu xạ $Y \to D$ là hữu hạn và song hữu tỉ, và $Y$ trơn, nên đó là chuẩn hóa, và $g \leq p_a(D)$ (@prop:rrcv-singular-genus). Thớ $F_2 = \{P\} \times C'$ có $D \cdot F_2 = n$, vì kéo lùi của $F_2$ lên $Y$ là $f^\ast P$. Tương tự, $D \cdot F_1 = n'$. Như trong chứng minh của @thm:rrsf-weil-bound, $K \equiv (2c - 2)F_2 + (2c' - 2)F_1$. Vậy cùng với @prop:rrsf-castelnuovo-severi, ta được
$$ 2g - 2 \leq D^2 + K \cdot D \leq 2nn' + (2c - 2)n + (2c' - 2)n' , $$
   và $g \leq 1 + nn' - n - n' + nc + n'c'$.
2. Nếu $(f, f')$ là song hữu tỉ lên ảnh của nó thì $g \leq (2 - 1)(2 - 1) = 1$. Vậy $Y \to D$ có bậc $e \geq 2$. Bậc của $f$ là $2 = e\deg(D \to \mathbb{P}^1)$. Vậy $e = 2$, và cả hai phép chiếu $D \to \mathbb{P}^1$ là hữu hạn bậc $1$. Một cấu xạ hữu hạn song hữu tỉ lên một đường cong chuẩn tắc là một đẳng cấu. Vậy $D$ là đồ thị của một tự đẳng cấu $\alpha$, và $f' = \alpha \circ f$.
:::

::: solution exr:rrsf-zeta

1. Gọi $B_d$ là số các điểm đóng bậc $d$. Một ước hữu hiệu là một tổng các điểm đóng, nên $Z(T) = \prod_d (1 - T^d)^{-B_d}$. Một điểm đóng bậc $d$ cho $d$ điểm trên $\mathbb{F}_{q^n}$ nếu $d$ chia hết $n$, và không cho điểm nào trong trường hợp còn lại. Vậy $N_n = \sum_{d \mid n} dB_d$, và
$$ \log Z(T) = \sum_d B_d\sum_{j \geq 1} \frac{T^{dj}}{j} = \sum_{n \geq 1} \Bigl(\sum_{d \mid n} dB_d\Bigr)\frac{T^n}{n} . $$
   Các hệ số của $T$ và $T^2$ trong chuỗi mũ là $N_1$ và $\frac{1}{2}N_2 + \frac{1}{2}N_1^2$.
2. Theo cận Weil, $N_n > 0$ với mọi $n$ đủ lớn. Vậy với $n$ đủ lớn, có các điểm đóng mà các bậc của chúng lần lượt chia hết $n$ và $n + 1$. Các bậc này nguyên tố cùng nhau, và một tổ hợp nguyên của hai điểm đó có bậc $1$. Vậy với mỗi bậc, số các lớp có bậc đó bằng số các lớp bậc $0$. Số $h$ là hữu hạn: một lớp bậc $2$ có $\chi = 1$ theo @thm:rrcv-riemann-roch, nên nó chứa một ước hữu hiệu, và $A_2$ là hữu hạn.

   Một lớp với $h^0 = m$ chứa $\frac{q^m - 1}{q - 1}$ ước hữu hiệu. Trong bậc $2$, ta có $h^0 = 1 + h^0(K_C - D)$ với $\deg(K_C - D) = 0$. Số này là $2$ với lớp chính tắc và là $1$ với mọi lớp khác. Vậy $A_2 = h + q$. Trong bậc $n \geq 3$, ta có $h^0 = n - 1$.
3. Công thức $h\frac{q^{n-1} - 1}{q - 1}$ cho $0$ với $n = 1$ và cho $h$ với $n = 2$. Vậy
$$ Z(T) = 1 + N_1T + qT^2 + \sum_{n \geq 2} h\frac{q^{n-1} - 1}{q - 1}T^n = 1 + N_1T + qT^2 + \frac{hT^2}{(1 - T)(1 - qT)} . $$
   Hãy nhân với $1 - (q + 1)T + qT^2$. Hệ số của $T$ là $N_1 - q - 1$. Hệ số của $T^2$ là $q - (q + 1)N_1 + q + h$. Hệ số của $T^3$ là $qN_1 - (q + 1)q = qa$, và hệ số của $T^4$ là $q^2$. Theo phần 1 và phần 2, $h = \frac{1}{2}(N_1^2 + N_2) - q$. Vậy $N_1$ và $N_2$ xác định $Z(T)$, và phần 1 cho ta mọi $N_n$.
4. Ta có $h = \frac{1}{2}(16 + 10) - 3 = 10$, $a = 0$ và $b = 6 - 16 + 10 = 0$. Vậy $Z(T) = \frac{1 + 9T^4}{(1 - T)(1 - 3T)}$, và $N_n = 1 + 3^n + nc_n$ với các hệ số $c_n$ của $\log(1 + 9T^4) = 9T^4 - \dots$. Do đó $N_3 = 28$ và $N_4 = 82 + 36 = 118$. Một phép đếm trực tiếp bằng chương trình cho cùng các số này. Lưu ý rằng $118 = 81 + 1 + 4 \cdot 9$ là số lớn nhất mà cận cho phép.
:::

::: solution exr:rrsf-exceptional

1. Nếu $E$ là ngoại lệ thì $K \cdot E = -2 - E^2 = -1$. Ngược lại, giả sử $E^2 \leq -1$ và $K \cdot E \leq -1$. Khi đó $-2 \leq 2p_a(E) - 2 = E^2 + K \cdot E \leq -2$. Vậy cả hai số đều là $-1$ và $p_a(E) = 0$. Theo @prop:rrcv-singular-genus, mọi $\delta_P$ và giống của chuẩn hóa đều bằng $0$, nên $E$ trơn có giống $0$, và $E \cong \mathbb{P}^1_k$ (@prop:rrcv-genus-zero).
2. Cho $nK \sim D$ với $D$ hữu hiệu. Với một đường cong ngoại lệ $E$, ta có $D \cdot E = -n < 0$, nên $E$ là một thành phần của $D$ theo @prop:rrsf-local. Chỉ có hữu hạn thành phần.
   Cho $E \neq E'$ là các đường cong ngoại lệ với $l = E \cdot E' \geq 1$. Viết $D = aE + a'E' + D_0$, trong đó $D_0 \geq 0$ không chứa đường cong nào trong hai đường cong này. Khi đó $-n = D \cdot E \geq -a + a'l$, nên $a \geq n + a'l \geq n + a'$. Do tính đối xứng, $a' \geq n + a$. Đây là một mâu thuẫn, vì $n > 0$.
3. Trên $X_2$, đường cong $E_1$ và đường cong $M \sim L - E_1 - E_2$, biến đổi ngặt của đường thẳng $P_1P_2$, là ngoại lệ, và $E_1 \cdot M = 1$. Theo phần 2, không có bội $nK$ nào với $n \geq 1$ có lát cắt khác không ở đó.
:::

::: hint exr:rrsf-contraction
Trong phần 1, hãy dùng dãy $0 \to \mathcal{O}_X(H + (i - 1)E) \to \mathcal{O}_X(H + iE) \to \mathcal{O}_E(m - i) \to 0$. Trong phần 3, bó $M$ là tầm thường trên $X_A$, nên $H$ và $-mE$ trùng nhau ở đó, và $-E$ là dồi dào tương đối trên $\operatorname{Spec} A$.
:::

::: solution exr:rrsf-contraction

1. Một ước $H$ như vậy tồn tại theo @thm:sfin-serre. Ta có $(H + iE) \cdot E = m - i$ và $E \cong \mathbb{P}^1_k$, và điều này cho dãy trong gợi ý. Với $1 \leq i \leq m$, ta có $H^1(E, \mathcal{O}(m - i)) = 0$, nên khẳng định được suy ra khi đi từ $i - 1$ đến $i$. Gọi $s$ là lát cắt của $\mathcal{O}_X(E)$ có ước $E$. Các lát cắt $s^mt$ với $t \in H^0(\mathcal{O}_X(H))$ sinh ra $\mathcal{O}_X(M)$ bên ngoài $E$. Trên $E$, bó này là tầm thường. Vì $H^1(\mathcal{O}_X(H + (m - 1)E)) = 0$, lát cắt $1$ của $\mathcal{O}_E$ nâng lên được, và lát cắt nâng không có không điểm nào trên $E$.
2. Trên $E$, mọi lát cắt của $M$ đều là hằng, nên $\varphi(E)$ là một điểm $p$. Các lát cắt $s^mt$ triệt tiêu trên $E$, và tại mỗi điểm bên ngoài $E$ có một lát cắt trong số đó khác $0$. Vậy $\varphi^{-1}(p) = E$. Chọn các tọa độ sao cho $z_0, \dots, z_l$ ứng với một cơ sở của không gian các lát cắt $s^mt$, và gọi $U$ là tập mở mà ở đó một trong các tọa độ $z_0, \dots, z_l$ khác $0$. Khi đó $X \setminus E \to U \to \mathbb{P}^l_k$ là thu hẹp của phép nhúng đóng cho bởi $H$. Vậy cấu xạ hợp thành là một phép nhúng. Vì $U \to \mathbb{P}^l_k$ là tách, $X \setminus E \to U$ cũng là một phép nhúng (@prop:vlc-graph). Tập $\varphi(X)$ là đóng, và $\varphi(X \setminus E) = \varphi(X) \setminus \{p\}$ là đóng trong $\mathbb{P}^N_k \setminus \{p\}$. Một phép nhúng có ảnh đóng là một phép nhúng đóng.
3. *Lược đồ $Y$.* Bó $\varphi_\ast\mathcal{O}_X$ là mạch lạc (@thm:sfin-proper). Vậy $Y$ là hữu hạn trên $\mathbb{P}^N_k$, và nó là xạ ảnh (@prop:sfin-ample-finite). Cấu xạ $\varphi$ phân tích qua $f : X \to Y$ với $f_\ast\mathcal{O}_X = \mathcal{O}_Y$. Các vành của $Y$ là các vành gồm các hàm trên các tập mở của $X$, nên $Y$ là nguyên. Theo phần 2, $f$ là một đẳng cấu bên ngoài $p$. Nó là riêng, và ảnh của nó trù mật, nên $f$ là toàn ánh. Thớ của $Y$ trên $p$ là hữu hạn và là ảnh của $E$, nên nó là một điểm $y$, và $f^{-1}(y) = E$. Do đó $Y$ có số chiều $2$.

   *Tính triệt tiêu.* Bó $\mathcal{O}_X(M) = \varphi^\ast\mathcal{O}(1)$ là tầm thường trên $X_A$, vì nó đến từ $\operatorname{Spec} A$. Vậy $\mathcal{O}(H) \cong \mathcal{O}(-mE)$ trên $X_A$, và $m \geq 1$. Lược đồ $X_A$ là đóng trong một không gian xạ ảnh trên $A$, và thu hẹp của $\mathcal{O}(1)$ là $\mathcal{O}(H)$. Theo @thm:sfin-serre, áp dụng cho các bó $\mathcal{O}(-jE)$ với $0 \leq j < m$, ta được $H^1(X_A, \mathcal{O}(-nE)) = 0$ với mọi $n$ đủ lớn. Dãy
$$ 0 \to \mathcal{O}(-(n + 1)E) \to \mathcal{O}(-nE) \to \mathcal{O}_E(n) \to 0 $$
   và $H^1(\mathbb{P}^1_k, \mathcal{O}(n)) = 0$ với $n \geq 0$ cho phép hạ dần $n$, và ta được kết quả này đến tận $n = 0$. Từ $0 \to \mathcal{O} \to \mathcal{O}(E) \to \mathcal{O}_E(-1) \to 0$, ta cũng được $H^1(X_A, \mathcal{O}(E)) = 0$.

   *Hai phần tử sinh.* Ta có $H^0(X_A, \mathcal{O}) = A$ (@thm:cech-flat-base-change). Một hàm trong $A$ thuộc iđêan tối đại $\mathfrak{m}$ khi và chỉ khi nó bằng $0$ trên $E$, nên $H^0(X_A, \mathcal{O}(-E)) = \mathfrak{m}$. Vì $H^1(\mathcal{O}(-2E)) = 0$, có các phần tử $u, v \in \mathfrak{m}$ có ảnh là một cơ sở của $H^0(E, \mathcal{O}(1))$. Tập các không điểm chung của các lát cắt $u, v$ của $\mathcal{O}(-E)$ là đóng trong $X_A$ và không có điểm nào trên $E$. Ảnh của tập này trong $\operatorname{Spec} A$ là đóng và không chứa $y$, nên nó rỗng. Vậy $(u, v) : \mathcal{O}^2 \to \mathcal{O}(-E)$ là toàn ánh. Hạt nhân của nó là khả nghịch, và định thức cho thấy hạt nhân này là $\mathcal{O}(E)$. Vì $H^1(\mathcal{O}(E)) = 0$, ánh xạ $A^2 \to \mathfrak{m}$ là toàn ánh.
4. Vành $A$ có số chiều $2$, nên nó là chính quy. Bên ngoài $y$, lược đồ $Y$ là $X \setminus E$. Vậy $Y$ là chính quy, do đó trơn (@thm:smo-regular), và nó là một mặt. Cho $V = \operatorname{Spec} R$ là một lân cận afin của $y$ sao cho $u, v$ thuộc $R$, sinh ra iđêan của $y$ trong $R$, và sinh ra $\mathcal{O}(-E)$ trên $V$. Hai lát cắt này cho ta một cấu xạ $f^{-1}(V) \to \mathbb{P}^1_V$ vào lược đồ con đóng $u\,y_1 = v\,y_0$ với các tọa độ $y_0, y_1$, vì $uv = vu$. Theo @lem:rrsf-blow-up-equation, lược đồ con này là phép nổ của $V$ tại $y$: trên $V \setminus \{y\}$, cả hai đều là $V \setminus \{y\}$. Cấu xạ này trùng với ánh xạ đồng nhất bên ngoài $E$. Vậy ta được một cấu xạ $g : X \to \widetilde{Y}$ trên $Y$ đến phép nổ của $Y$ tại $y$. Trên $E$, nó là một đẳng cấu lên đường cong nằm phía trên $y$, vì các thu hẹp của $u, v$ là một cơ sở của $H^0(E, \mathcal{O}(1))$. Vậy $g$ là song ánh trên các điểm đóng, và nó là hữu hạn theo @lem:rrsf-finite-fibres. Nó là song hữu tỉ, và $\widetilde{Y}$ là chuẩn tắc, vì các vành địa phương của nó là các miền phân tích duy nhất (@thm:rrsf-factorial). Vậy $g$ là một đẳng cấu.
:::
