---
title: "Lời giải"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/solutions.md
source_hash: "d66896a0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pldy-opening
1. Chẳng hạn $w = (2, 2, 1)$. Các tập $\{1\}$ và $\{2\}$ cùng có trọng số lớn nhất là 2.
2. Các ràng buộc $x_2 \ge 0$, $x_3 \ge 0$, $x_1 + x_2 \le 1$ và $x_1 + x_3 \le 1$ trở thành đẳng thức. Ba ràng buộc đầu độc lập, nên $(1, 0, 0)$ là một góc.
3. Giá trị là 2. Mỗi đỉnh nằm trong ba trong sáu cặp. Vậy tổng của sáu ràng buộc là $3(x_1 + x_2 + x_3 + x_4) \le 6$. Điểm có mọi tọa độ bằng $1/2$ có giá trị 2.
:::

::: answer chk:pldy-polytope
1. Các vectơ là $(1, 1, 0)$, $(1, 0, 1)$ và $(0, 1, 1)$. Hệ là $x_1 + x_2 + x_3 = 2$ và $x_1, x_2, x_3 \le 1$. Để kiểm tra, đặt $z_i = 1 - x_i$. Khi đó $z \ge 0$ và $z_1 + z_2 + z_3 = 1$, nên $z$ là một tổ hợp lồi của các vectơ đơn vị, và $x$ là một tổ hợp lồi của ba vectơ đã cho.
2. Các chi phí với $c_{12} + c_{34} = c_{13} + c_{24} = c_{14} + c_{23}$. Chẳng hạn, các chi phí $1, 2, 3, 4, 5, 6$ của các con đường $12, 13, 14, 23, 24, 34$ cho mỗi cặp ghép chi phí 7.
3. Theo phần 1 của @prop:pldy-linear-over-hull, giá trị nhỏ nhất của $cx$ trên $P_{\mathcal{F}}$ là số nhỏ nhất trong các số $c(F)$, và số này ít nhất bằng 5.
:::

::: answer chk:pldy-duality
1. Bài toán đối ngẫu là cực tiểu hóa $3y_1 + 4y_2$ với $y_1 \le 0$ và $y_2$ tự do, với ràng buộc $y_1 + y_2 \ge 1$ và $2y_1 \le -1$. Bài toán gốc có nghiệm chấp nhận được, chẳng hạn $x = (4, 0)$. Nghiệm tối ưu của nó là $x = (4, -1/2)$ với giá trị $9/2$, và $y = (-1/2, 3/2)$ có cùng giá trị.
2. Lấy $y = (2, -1)$. Khi đó $yA = (2 - 2, \ 6 - 5) = (0, 1) \ge 0$ và $yb = 4 - 5 = -1 < 0$. Vậy không có nghiệm $x \ge 0$. Nghiệm duy nhất của các phương trình là $(5, -1)$.
3. Cả ba tọa độ của $x$ đều dương. Vậy ba ràng buộc đối ngẫu là các phương trình: $y_{12} + y_{13} = y_{12} + y_{23} = y_{13} + y_{23} = 1$. Nghiệm duy nhất của chúng là $(1/2, 1/2, 1/2)$.
:::

::: answer chk:pldy-faces
1. Bất đẳng thức $x_1 \le 1$. Một hàng $c$ có giá trị lớn nhất hữu hạn trên dải khi và chỉ khi $c_2 = 0$, vì $x_2$ có thể có giá trị bất kỳ.
2. Có 8 góc, 12 cạnh, 6 mặt vuông, hình lập phương và $\emptyset$, tất cả là 28 mặt. Một tập hàng cho mặt rỗng khi và chỉ khi nó chứa $-x_j \le 0$ và $x_j \le 1$ với cùng một $j$.
3. Tập này là một không gian con afin. Trên tập này, một hàm tuyến tính bị chặn trên thì là hằng. Vậy chỉ có hai mặt là chính tập đó và $\emptyset$.
:::

::: answer chk:pldy-facets
1. $P$ có các góc $(0, 0)$, $(1, 0)$, $(1, 1)$ và $(0, 2)$. Các mặt tối đa đến từ $x_1 \ge 0$, $x_2 \ge 0$, $x_1 \le 1$ và $x_1 + x_2 \le 2$. Hàng $x_1 + 2x_2 \le 4$ là hàng thừa: nó bằng hai lần $x_1 + x_2 \le 2$ cộng với $-x_1 \le 0$. Nó chỉ chặt tại góc $(0, 2)$.
2. Với $0 < k < n$, số chiều là $n - 1$. Mọi điểm đều thỏa mãn $x_1 + \dots + x_n = k$. Các hiệu $e_i - e_j$ của các vectơ liên thuộc của hai tập chấp nhận được chỉ khác nhau ở một phép đổi phần tử sinh ra một không gian có số chiều $n - 1$. Với $k = 0$ chỉ có một điểm, và số chiều là 0.
3. Lấy $n$ điểm, gồm $0$ và các $e_u$ với $u \ne v$. Chúng nằm trong $P$, độc lập afin, và thỏa mãn $x_v = 0$.
:::

::: answer chk:pldy-integral
1. Tập đa diện này là một đường thẳng, mặt cực tiểu của chính nó. Theo @lem:pldy-integer-farkas, phương trình $4x_1 + 6x_2 = b$ có một nghiệm nguyên khi và chỉ khi $b$ là một số nguyên chẵn. Số 0 cũng là số chẵn.
2. Lấy $c = (0, 1)$. Giá trị lớn nhất là $1/2$.
3. Không. Mặt cực tiểu là đường thẳng $x_1 + x_2 = 3/2$, và đường này không có điểm nguyên. Một điểm nguyên của nửa mặt phẳng có $x_1 + x_2 \le 1$, nên bao nguyên là nửa mặt phẳng $x_1 + x_2 \le 1$.
:::

::: answer chk:pldy-tdi
1. Hệ thứ nhất không phải là TDI: với $c = 1$, nghiệm đối ngẫu duy nhất là $y = 1/2$. Hệ thứ hai là TDI, với $y = c$ cho mỗi số nguyên $c \ge 0$. Hai hệ có cùng tập nghiệm.
2. Các số là $z = (5, 4, 4)$, nên $y = (1, 0, 4)$. Giá trị là $1 \cdot 2 + 0 \cdot 3 + 4 \cdot 7 = 30$. Điểm $x = (2, 0, 5)$ chấp nhận được và có giá trị $10 + 0 + 20 = 30$.
3. Nói chung là không khi ta nhân với 2, như câu hỏi 1 cho thấy. Khi ta thêm một bất đẳng thức hợp lệ, hệ mới vẫn là TDI: một nghiệm đối ngẫu nguyên cũ, với hệ số nhân 0 cho hàng mới, vẫn tối ưu.
:::

::: answer chk:pldy-separation
1. Với hình lập phương, hãy xét từng tọa độ. Nếu $y_j > 1$, trả về hàng $e_j$, và nếu $y_j < 0$, trả về hàng $-e_j$. Nếu không xảy ra trường hợp nào, thì $y$ nằm trong hình lập phương. Với quả cầu, hãy tính $|y|$. Nếu $|y| > 1$, trả về hàng $c = y^{\mathsf{T}}$: với $|x| \le 1$ ta có $cx \le |y| < |y|^2 = cy$.
2. Ở đây $n = 2$, $M = I$ và $cMc^{\mathsf{T}} = 1$. Vậy $z' = (0, -1/3)$, và $M'$ là ma trận đường chéo với các phần tử $4/3$ và $\frac{4}{3}(1 - \frac{2}{3}) = \frac{4}{9}$.
3. Khi đó $z \in K$, và phương pháp dừng lại với $z$. Để cực đại hóa, hãy ghi lại $z$ cùng giá trị của nó, rồi làm bước tiếp theo với hàng $-c$, bước này giữ lại nửa có $cx \ge cz$.
:::

::: answer chk:pldy-computing
1. Từ phương trình của $s_3$ ta được $s_2 = \frac{4}{3} - \frac{1}{3} s_1 + \frac{5}{3} s_3$. Thay vào: $x_1 = \frac{5}{3} + \frac{1}{3} s_1 - \frac{2}{3} s_3$ và $x_2 = \frac{7}{3} - \frac{1}{3} s_1 - \frac{1}{3} s_3$. Hàm mục tiêu là $\frac{31}{3} - \frac{1}{3} s_1 - \frac{7}{3} s_3$.
2. Phương pháp đơn hình đối ngẫu cần một cơ sở có các hệ số nhiều nhất bằng 0, và một bài toán không bị chặn không có cơ sở nào như thế. Phương pháp đơn hình sẽ trả về một hướng mà theo đó hàm mục tiêu tăng mãi, và không có điểm $x$ nào để đưa cho thủ tục.
3. Các hàng $x_1 + x_2 \le 4$ và $x_2 \le 2$ với các hệ số nhân 2 và 1. Tổng của chúng là $2x_1 + 3x_2 \le 8 + 2 = 10$.
:::

## Bài tập

::: solution exr:pldy-path
Các tập độc lập là $\emptyset$, $\{1\}$, $\{2\}$, $\{3\}$ và $\{1, 3\}$. Hệ là $x \ge 0$, $x_1 + x_2 \le 1$, $x_2 + x_3 \le 1$. Cả năm vectơ liên thuộc đều thỏa mãn hệ này.

Bây giờ cho $x$ là một nghiệm. Khi đó $0 \le x_2 \le 1$, còn $x_1$ và $x_3$ nằm giữa 0 và $1 - x_2$. Nếu $x_2 = 1$, thì $x = (0, 1, 0)$. Nếu không, $(x_1, x_3) = (1 - x_2)(u, v)$ với một điểm $(u, v)$ của hình vuông $[0, 1]^2$, nên
$$ x = x_2\, (0, 1, 0) + (1 - x_2)\, (u, 0, v) . $$
Điểm $(u, 0, v)$ là một tổ hợp lồi của $(0, 0, 0)$, $(1, 0, 0)$, $(0, 0, 1)$ và $(1, 0, 1)$. Vậy hệ này đúng. Đa diện lồi là một hình chóp có đáy vuông, với năm góc và năm mặt tối đa.
:::

::: solution exr:pldy-route-dual
*Đối ngẫu yếu.* Cho $A = v_0, v_1, \dots, v_k = G$ là một đường đi. Khi đó $\pi_G - \pi_A = \sum_{i=1}^{k} (\pi_{v_i} - \pi_{v_{i-1}}) \le \sum_{i=1}^{k} \ell_{v_{i-1} v_i}$, và đây là độ dài của đường đi.

*Các nghiệm tối ưu.* Lấy $\pi_v$ là khoảng cách từ A: $\pi_A = 0$, $\pi_B = \pi_H = 5$, $\pi_C = 6$, $\pi_E = 9$, $\pi_D = \pi_F = 11$, $\pi_G = 15$. Các hiệu dọc theo các con đường AB, AC, AH, BC, BE, BH, CD, CF, DE, DG, EH, FG là $5, 6, 5, 1, 4, 0, 5, 5, 2, 4, 4, 4$. Mỗi hiệu nhiều nhất bằng độ dài con đường của nó. Vậy không đường đi nào ngắn hơn 15. Đường đi A, C, D, G có độ dài $6 + 5 + 4 = 15$.
:::

::: solution exr:pldy-prism
Các góc là $(u, h)$, trong đó $u$ là một trong $(0, 0), (1, 0), (0, 1)$ và $h$ là 0 hoặc 1. Vậy có 6 góc. Có 9 cạnh: 3 cạnh trong tam giác với $x_3 = 0$, 3 cạnh trong tam giác với $x_3 = 1$, và 3 cạnh đứng. Có 5 mặt tối đa, mỗi hàng một mặt: 2 tam giác và 3 hình chữ nhật. Cùng với chính hình lăng trụ và $\emptyset$, ta có $6 + 9 + 5 + 1 + 1 = 22$ mặt.

Theo @thm:pldy-faces, không còn mặt nào khác: các hàng cho $x_3$ có các cách chọn “không hàng nào”, “$x_3 = 0$” và “$x_3 = 1$”, còn ba hàng của tam giác cho 7 mặt khác rỗng của tam giác. Điều này cho $3 \cdot 7 = 21$ mặt khác rỗng.
:::

::: solution exr:pldy-triangle-facet
Các góc của $P$ là $0, e_1, e_2, e_3$. Một mặt là bao lồi của các góc nằm trong nó.

- $x_1 + x_2 + x_3 \le 1$ chặt tại $e_1, e_2, e_3$. Mặt này là một tam giác có số chiều 2, một mặt tối đa.
- $x_1 + x_2 \le 1$ chặt tại $e_1, e_2$. Mặt này là một cạnh có số chiều 1.
- $x_1 \le 1$ chỉ chặt tại $e_1$. Số chiều là 0.
- $-x_3 \le 0$ chặt tại $0, e_1, e_2$. Số chiều là 2, nên đây là một mặt tối đa.
- $x_1 + 2x_2 \le 3$ không chặt ở đâu cả, vì giá trị lớn nhất là 2. Mặt này rỗng, có số chiều $-1$.
:::

::: solution exr:pldy-intersection
Cho $F = \{x \in P : cx = \delta\}$ và $G = \{x \in P : dx = \varepsilon\}$ với các bất đẳng thức hợp lệ $cx \le \delta$ và $dx \le \varepsilon$. Tổng $(c + d)x \le \delta + \varepsilon$ hợp lệ với $P$. Với $x \in P$, dấu bằng xảy ra trong tổng khi và chỉ khi nó xảy ra trong cả hai bất đẳng thức, vì không vế trái nào vượt quá được vế phải của mình. Vậy tổng xác định mặt $F \cap G$. Mặt này có thể rỗng, và khi đó tổng xác định mặt rỗng.
:::

::: solution exr:pldy-integral-faces
Cho $P$ là nguyên và cho $F$ là một mặt. Nếu $F$ rỗng, thì nó là nguyên. Nếu không, theo phần 2 của @thm:pldy-faces, các mặt của $F$ là các mặt của $P$ nằm trong $F$. Vậy một mặt cực tiểu của $F$ là một mặt cực tiểu của $P$, và nó chứa một điểm nguyên. Do đó $F$ là nguyên.

Câu trả lời cho câu hỏi là không. Tam giác có các góc $(0, 0)$, $(2, 0)$ và $(0, 1/2)$ không phải là nguyên. Mặt tối đa của nó giữa $(0, 0)$ và $(2, 0)$ thì là nguyên.
:::

::: solution exr:pldy-no-corner
1. Ba hàng của $A$ là $(1, -1, 0)$, $(0, 1, -1)$ và $(-1, 0, 1)$. Tổng của chúng bằng 0 và hai trong số chúng độc lập, nên $\operatorname{rank} A = 2 < 3$. Theo @thm:pldy-faces, không có góc nào, và các mặt cực tiểu là các đường thẳng theo hướng $(1, 1, 1)$. Ba hàng không thể cùng chặt, vì khi đó tổng của chúng sẽ cho $0 = 3$. Nếu hai hàng đầu chặt, thì $x_3 - x_1 = -2 \le 1$ đúng. Vậy các mặt cực tiểu được cho bởi hai hàng chặt:
$$ (2, 1, 0) + t(1, 1, 1), \qquad (0, 2, 1) + t(1, 1, 1), \qquad (1, 0, 2) + t(1, 1, 1) \qquad (t \in \mathbb{R}) . $$
Mỗi đường thẳng chứa một điểm nguyên, nên $P$ là nguyên.
2. Cho $P = \{x : Ax \le b\}$ khác rỗng. Nếu nó không có góc, thì $\operatorname{rank} A < n$, và có $u \ne 0$ với $Au = 0$. Với $x \in P$, đường thẳng $x + tu$ nằm trong $P$. Ngược lại, cho đường thẳng $x + tu$, $u \ne 0$, nằm trong $P$. Khi đó $a_i x + t\, a_i u \le b_i$ với mọi $t$, nên $a_i u = 0$ với mỗi hàng. Do đó $\operatorname{rank} A < n$, và $P$ không có góc.
:::

::: solution exr:pldy-sum
1. Cho $P = \operatorname{conv} S$ và $Q = \operatorname{conv} T$ với các tập hữu hạn $S$ và $T$. Tập $P + Q$ lồi và chứa $S + T$. Ngược lại, cho $p = \sum_s \lambda_s s$ và $q = \sum_t \mu_t t$ là các tổ hợp lồi. Khi đó $p + q = \sum_{s, t} \lambda_s \mu_t (s + t)$ là một tổ hợp lồi của các điểm của $S + T$. Vậy $P + Q = \operatorname{conv}(S + T)$ là một đa diện lồi.

   Cho $v = p + q$ là một góc. Nếu $p$ là trung điểm của $p_1, p_2 \in P$, thì $v$ là trung điểm của $p_1 + q$ và $p_2 + q$. Vậy $p_1 + q = p_2 + q$ và $p_1 = p_2$. Do đó $p$ là một góc của $P$, và tương tự, $q$ là một góc của $Q$. Giả sử ta cũng có $v = p' + q'$. Khi đó $v$ là trung điểm của $p + q'$ và $p' + q$, và hai điểm này nằm trong $P + Q$. Vậy $p + q' = v = p + q$, và $q' = q$, $p' = p$.
2. Tổng là $\{x : 0 \le x_1 \le 2, \ 0 \le x_2 \le 2, \ x_1 + x_2 \le 3\}$. Các góc của nó là $(0, 0)$, $(2, 0)$, $(2, 1)$, $(1, 2)$ và $(0, 2)$. Tổng của hai góc $(1, 1) = (1, 1) + (0, 0)$ không phải là một góc.
:::

::: solution exr:pldy-tdi-equation
Cho $P = \{x : Ax \le b\}$, và gọi $P'$ là tập các $x \in P$ với $a_1 x = b_1$. Hệ mới là $Ax \le b$, $-a_1 x \le -b_1$. Cho $c$ là một hàng nguyên mà $\omega = \max \{cx : x \in P'\}$ hữu hạn. Khi đó $P'$ và $P$ khác rỗng.

Cho $(y, \mu)$ là một nghiệm đối ngẫu tối ưu của hệ mới, với hệ số nhân $\mu$ cho hàng cuối: $y \ge 0$, $\mu \ge 0$, $yA - \mu a_1 = c$ và $yb - \mu b_1 = \omega$. Lấy một số nguyên $N \ge \mu$ sao cho $N a_1$ là một vectơ nguyên, và đặt $c' = c + N a_1$. Các hệ số nhân $y$, với $N - \mu$ cộng thêm vào $y_1$, đều ít nhất bằng 0 và cho $c'$. Vậy với $x \in P$ ta có $c'x \le yb + (N - \mu) b_1 = \omega + N b_1$. Một điểm $x \in P'$ với $cx = \omega$ có $c'x = \omega + N b_1$. Vậy $\max \{c'x : x \in P\} = \omega + N b_1$.

Hệ cũ là TDI. Vậy có một vectơ nguyên $y' \ge 0$ với $y'A = c'$ và $y'b = \omega + N b_1$. Bây giờ $(y', N)$ là một vectơ nguyên chấp nhận được cho bài toán đối ngẫu của hệ mới, vì $y'A - N a_1 = c$. Giá trị của nó là $y'b - N b_1 = \omega$, nên nó tối ưu.
:::

::: solution exr:pldy-not-tdi
Tập đa diện là tam giác có các góc $(0, 0)$, $(3, 0)$ và $(0, 1)$, nên nó là nguyên. Cho $c = (0, 1)$. Giá trị lớn nhất là 1. Bài toán đối ngẫu đòi hỏi $y \ge 0$ với $-y_1 + y_3 = 0$ và $-y_2 + 3y_3 = 1$, và giá trị của nó là $3y_3$. Để có giá trị 1 thì phải có $y_3 = 1/3$. Vậy không nghiệm đối ngẫu tối ưu nào là vectơ nguyên.

Hãy thêm hàng $x_2 \le 1$. Đó là một hàng thừa. Ta thử các nón tại các góc bằng @prop:pldy-tdi-cones. Tại $(0, 0)$ các hàng chặt là $(-1, 0)$ và $(0, -1)$, và tại $(3, 0)$ chúng là $(0, -1)$ và $(1, 3)$. Cả hai cặp đều có định thức 1, nên các hệ số nhân của các vectơ nguyên là số nguyên. Tại $(0, 1)$ các hàng chặt là $(-1, 0)$, $(1, 3)$ và $(0, 1)$. Một vectơ nguyên $(p, q)$ của nón có $q \ge 0$ và $q \ge 3p$. Nếu $p \le 0$, nó là $-p\,(-1, 0) + q\,(0, 1)$. Nếu $p > 0$, nó là $p\,(1, 3) + (q - 3p)(0, 1)$. Vậy hệ mới là TDI.
:::

::: solution exr:pldy-hilbert
1. Tập các tổng với $0 \le \lambda_i \le 1$ bị chặn, nên $H$ hữu hạn. Cho $z$ là một điểm nguyên của nón, $z = \sum_i \lambda_i d_i$ với $\lambda_i \ge 0$. Khi đó
$$ z = \sum_i \lfloor \lambda_i \rfloor d_i + h, \qquad h = \sum_i (\lambda_i - \lfloor \lambda_i \rfloor) d_i . $$
Tổng thứ nhất là một vectơ nguyên, nên $h$ cũng là một vectơ nguyên, và $h \in H$. Các vectơ $d_i$ cũng nằm trong $H$. Vậy $z$ là một tổng như ta muốn.
2. Một điểm $\lambda (1, 0) + \mu (1, 3)$ là điểm nguyên khi $3\mu$ và $\lambda + \mu$ là số nguyên. Từ đó $H = \{(0, 0), (1, 0), (1, 1), (1, 2), (1, 3), (2, 3)\}$. Không cần vectơ $(2, 3) = (1, 0) + (1, 3)$ và vectơ không. Cần cả bốn vectơ còn lại: một tổng của hai vectơ nguyên khác không của nón có tọa độ thứ nhất ít nhất bằng 2.
:::

::: solution exr:pldy-ellipsoid-volume
Cho $|u| \le 1$ và $a = u_1$ với $0 \le a \le 1$. Khi đó $u_2^2 + \dots + u_n^2 \le 1 - a^2$. Vậy $u \in E_t$ suy ra từ
$$ \frac{(a - t)^2}{(1 - t)^2} + \frac{(1 - a^2)(1 - 2t)}{(1 - t)^2} = \frac{(1 - t)^2 - 2t\, a (1 - a)}{(1 - t)^2} \le 1 . $$
Để kiểm tra đẳng thức, hãy khai triển tử số của vế trái: $a^2 - 2ta + t^2 + 1 - 2t - a^2 + 2ta^2 = (1 - t)^2 - 2ta(1 - a)$.

Thể tích tỉ lệ với $g(t) = (1 - t)\, s^{n-1} = (1 - t)^n (1 - 2t)^{-(n-1)/2}$. Ta có
$$ \frac{g'(t)}{g(t)} = -\frac{n}{1 - t} + \frac{n - 1}{1 - 2t} = \frac{(n + 1)t - 1}{(1 - t)(1 - 2t)} . $$
Biểu thức này âm khi $t < 1/(n+1)$ và dương khi $t > 1/(n+1)$. Vậy thể tích nhỏ nhất tại $t = 1/(n+1)$. Ở đó các bán trục là $n/(n+1)$ và $n/\sqrt{n^2 - 1}$, đúng là các bán trục của @lem:pldy-ellipsoid-step.
:::

::: solution exr:pldy-hermite
Thuật toán dùng ba loại bước trên các cột: đổi chỗ hai cột, đổi dấu một cột, lấy một cột trừ đi một bội nguyên của một cột khác. Mỗi bước nhân ma trận từ bên phải với một ma trận nguyên có nghịch đảo nguyên. Tích $U$ của các ma trận này cũng có nghịch đảo nguyên.

Hãy làm lần lượt với các hàng $i = 1, \dots, m$, và chỉ dùng các cột $i, \dots, n$ cho hàng $i$ cho đến bước cuối của hàng đó. Các hàng trước có phần tử 0 trong các cột này, nên chúng không thay đổi.

- Chừng nào hàng $i$ còn hai phần tử khác 0 trong các cột này, hãy lấy cột có giá trị tuyệt đối lớn hơn trừ đi một bội của cột kia, như trong thuật toán Euclid. Tổng các giá trị tuyệt đối giảm dần, nên việc này dừng lại.
- Khi đó còn một phần tử khác 0 trong các cột này. Nếu không, hàng $i$ là một tổ hợp của các hàng trước, vì các hàng này tạo thành một ma trận tam giác khả nghịch trong $i - 1$ cột đầu. Điều này không thể xảy ra, vì các hàng của $A$ độc lập.
- Đưa phần tử này về cột $i$ và làm cho nó dương.
- Trừ các bội của cột $i$ khỏi các cột $j < i$ để có $0 \le B_{ij} < B_{ii}$. Các hàng trước có phần tử 0 trong cột $i$, nên chúng không thay đổi.

Sau hàng $m$, ma trận có dạng $(B \mid 0)$.

Với ví dụ, chương trình trả về
$$ \begin{pmatrix} 4 & 6 & 10 \\ 3 & 5 & 9 \end{pmatrix} U = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}, \qquad U = \begin{pmatrix} 9 & -5 & -2 \\ -9 & 5 & 3 \\ 2 & -1 & -1 \end{pmatrix}, \qquad \det U = -1 . $$
Đặt $x = Uz$. Các phương trình trở thành $2z_1 = 2$ và $z_2 = 4$, còn $z_3 = k$ tự do. Vậy mọi nghiệm nguyên là $x = (-11 - 2k, \ 11 + 3k, \ -2 - k)$ với $k \in \mathbb{Z}$. Với $k = -3$, đây là $(-5, 2, 1)$, và quả thật $-20 + 12 + 10 = 2$ và $-15 + 10 + 9 = 4$.
:::

::: solution exr:pldy-tdi-system
Nếu $P$ rỗng, lấy hệ $0x \le -1$. Không giá trị lớn nhất nào hữu hạn, nên nó là TDI. Bây giờ cho $P = \{x : Cx \le d\}$ khác rỗng, với một ma trận nguyên $C$ và một cột hữu tỉ $d$. Với mỗi mặt cực tiểu $F$, gọi $I(F)$ là tập các hàng của $C$ chặt trên $F$, và chọn một điểm hữu tỉ $x_F \in F$. Gọi $H_F$ là tập hữu hạn của @exr:pldy-hilbert cho các vectơ $c_i$ với $i \in I(F)$, hoặc $\{0\}$ nếu $I(F) = \emptyset$. Hệ mới có các hàng
$$ ax \le a x_F \qquad \text{với mỗi mặt cực tiểu } F \text{ và mỗi } a \in H_F . $$

*Hệ này mô tả $P$.* Mỗi $a \in H_F$ là một tổ hợp không âm của các hàng chặt trên $F$. Vậy $ax \le a x_F$ đúng trên $P$, và dấu bằng xảy ra trên $F$. Ngược lại, cho $x$ thỏa mãn hệ mới, và cho $c_i x \le d_i$ là một hàng của hệ cũ. Giá trị lớn nhất của $c_i x$ trên $P$ hữu hạn, nên nó đạt được trên một mặt cực tiểu $F$ nào đó. Theo điều kiện bù, $c_i$ nằm trong $\operatorname{cone}\{c_j : j \in I(F)\}$. Vậy $c_i$ là một tổng của các phần tử của $H_F$ với các hệ số nhân nguyên không âm. Khi đó các hàng mới cho $c_i x \le c_i x_F \le d_i$.

*Hệ này là TDI.* Các mặt cực tiểu thuộc về tập $P$, nên chúng vẫn như cũ. Cho $F$ là một mặt cực tiểu, và cho $c$ là một vectơ nguyên trong nón của các hàng mới chặt trên $F$. Khi đó $cx$ lớn nhất trên $F$. Như trên, $c \in \operatorname{cone}\{c_j : j \in I(F)\}$, và $c$ là một tổng của các phần tử của $H_F$ với các hệ số nhân nguyên không âm. Các hàng này chặt trên $F$. Vậy điều kiện của @prop:pldy-tdi-cones được thỏa mãn.

*Vế phải.* Nếu $P$ là nguyên, hãy chọn mỗi $x_F$ là một điểm nguyên. Khi đó mọi $a x_F$ là số nguyên. Số này không phụ thuộc vào cách chọn, vì $a$ là hằng trên $F$. Ngược lại, nếu mọi vế phải là số nguyên, thì $P$ là nguyên theo @thm:pldy-tdi.
:::

::: solution exr:pldy-feasibility
*Một điểm của một tập đa diện khác rỗng.* Cho $Bx \le d$ là một hệ có $k$ hàng và có nghiệm. Với $i = 1, \dots, k$, hãy hỏi xem hệ có còn nghiệm không khi hàng $i$ trở thành một phương trình. Giữ nguyên các phương trình đã được cố định trước đó. Nếu có, hãy cố định hàng $i$ thành một phương trình. Một phương trình là hai bất đẳng thức, nên thuật toán trả lời được.

Gọi $I$ là tập các hàng được cố định lúc cuối, và gọi $F$ là tập nghiệm. Tập này khác rỗng. Một hàng $j \notin I$ không chặt tại điểm nào của $F$: không thể làm cho nó chặt ngay cả khi có ít phương trình hơn. Bây giờ cho $z$ là một nghiệm *bất kỳ* của các phương trình $B_I z = d_I$. Giả sử $z$ vi phạm một hàng nào đó. Hãy đi từ một điểm $x \in F$ đến $z$. Trên đường đi, các phương trình vẫn đúng, và tại điểm cuối cùng thỏa mãn mọi hàng có một hàng $j \notin I$ chặt. Điều này không thể xảy ra. Vậy $z$ là một nghiệm của hệ. Ta tìm nó bằng phép khử. Việc này cần $k$ lần gọi, sau một lần gọi để thử xem hệ có nghiệm không.

*Giá trị tối ưu.* Hãy xét hệ với các ẩn $x$ và $y$
$$ Ax \le b, \qquad y \ge 0, \qquad yA = c, \qquad yb \le cx . $$
Theo tính đối ngẫu, hệ này có nghiệm khi và chỉ khi giá trị lớn nhất hữu hạn, và khi đó $x$ là tối ưu trong mỗi nghiệm. Nó có $2m + 2n + 1$ bất đẳng thức, nên $2m + 2n + 2$ lần gọi là đủ để tìm một nghiệm. Nếu lần gọi đầu tiên cho biết không có nghiệm, thì thêm một lần gọi cho $Ax \le b$ sẽ quyết định: nếu hệ này không có nghiệm thì bài toán không có nghiệm chấp nhận được, còn nếu có thì bài toán không bị chặn. Mọi hệ đều có dữ liệu hữu tỉ.
:::

::: solution exr:pldy-polar
1. Nếu $cx \le 1$ và $dx \le 1$ trên $P$, thì $(\lambda c + (1 - \lambda) d) x \le 1$ với $0 \le \lambda \le 1$. Nếu $|c| \le 1/R$ và $x \in P$, thì $cx \le |c| |x| \le 1$. Nếu $c \in P^\circ$ và $c \ne 0$, thì điểm $x = r c^{\mathsf{T}} / |c|$ nằm trong $B(0, r) \subseteq P$, nên $cx = r|c| \le 1$.
2. Với một hàng $c$ cho trước, gọi thủ tục và nhận một điểm $x^* \in P$ có giá trị $cx^*$ lớn nhất. Nếu $cx^* \le 1$, thì $c \in P^\circ$. Nếu $cx^* > 1$, thì $dx^* \le 1 < cx^*$ với mọi $d \in P^\circ$. Vậy điểm $x^*$, xem như một hàm tuyến tính của các hàng, tách $c$ khỏi $P^\circ$.
3. $P$ đóng và lồi, và nó không chứa $(1 - \varepsilon) y$. Vậy có một hàng $c_0$ và một số $\beta$ với $c_0 x \le \beta < (1 - \varepsilon) c_0 y$ cho mọi $x \in P$. Vì $B(0, r) \subseteq P$ và $c_0 \ne 0$, $\beta > 0$, và ta có thể chia cho $\beta$. Vậy $c_0 \in P^\circ$ và $c_0 y > 1/(1 - \varepsilon)$. Đặt $\eta = \varepsilon/2$. Với mỗi hàng $d$ có $|d| \le 1/R$, đặt $c = (1 - \eta) c_0 + \eta d$. Theo phần 1, $c \in P^\circ$. Ngoài ra $dy \ge -|d||y| \ge -1$. Vậy
$$ cy > \frac{1 - \varepsilon/2}{1 - \varepsilon} - \frac{\varepsilon}{2} = 1 + \frac{\varepsilon/2}{1 - \varepsilon} - \frac{\varepsilon}{2} > 1 . $$
Các $c$ này tạo thành quả cầu có tâm $(1 - \eta) c_0$ và bán kính $\eta/R = \varepsilon/(2R)$, và quả cầu này nằm trong $K$.
4. $K$ lồi và nằm trong $B(0, 1/r)$. Một thủ tục tách của $K$ trước hết thử $cy \ge 1$. Nếu điều này sai, thì mọi $d \in K$ có $dy \ge 1 > cy$, và ta đã tách được. Nếu không, thủ tục dùng phần 2. Chạy @alg:pldy-ellipsoid-method trên $K$, bắt đầu từ $B(0, 1/r)$, với giới hạn $N = \lfloor 2n(n+1) \ln \frac{2R}{r\varepsilon} \rfloor$. Nếu nó tìm được một điểm $c \in K$, thì $cx \le 1 \le cy$ với mọi $x \in P$. Nếu không, thì $K$ không chứa quả cầu nào bán kính $\varepsilon/(2R)$, theo chứng minh của @thm:pldy-ellipsoid. Theo phần 3, $(1 - \varepsilon) y \in P$.

Với các đa diện lồi hữu tỉ, cuốn sách làm tiếp với một $\varepsilon$ nhỏ và với phép làm tròn, và được một câu trả lời chính xác.
:::

::: solution exr:pldy-c5
Có 11 tập độc lập: $\emptyset$, 5 tập một đỉnh và 5 cặp đỉnh không được nối với nhau. Vậy $P$ có 11 góc. Hàm `Facets` trả về 11 mặt tối đa: $x_v \ge 0$ cho 5 đỉnh, $x_u + x_v \le 1$ cho 5 cạnh, và
$$ x_1 + x_2 + x_3 + x_4 + x_5 \le 2 . $$
Mặt cuối cùng nói rằng chỉ chọn được nhiều nhất hai đỉnh của chu trình. Nó không suy ra được từ các cạnh: điểm có mọi tọa độ bằng $1/2$ thỏa mãn 10 hàng còn lại và có tổng $5/2$. Đây là giá trị lớn nhất khi không có hàng cuối, vì tổng của năm hàng của các cạnh là $2(x_1 + \dots + x_5) \le 5$. Phép thử `TestIndependentSetPolytopes` tính các số này.
:::

::: solution exr:pldy-lean-hull-min
Một tập hữu hạn khác rỗng có một điểm $s$ với giá trị $f$ nhỏ nhất. Tập mọi $x$ với $f(s) \le f(x)$ là một nửa không gian, nên nó lồi. Nó chứa $S$, nên nó chứa bao lồi của $S$.

```lean
import Mathlib

theorem linear_min_on_hull {V : Type*} [AddCommGroup V] [Module ℝ V]
    {S : Set V} (hS : S.Finite) (hne : S.Nonempty) (f : V →ₗ[ℝ] ℝ) :
    ∃ s ∈ S, ∀ x ∈ convexHull ℝ S, f s ≤ f x := by
  obtain ⟨s, hs, hmin⟩ := Set.exists_min_image S f hS hne
  refine ⟨s, hs, fun x hx => ?_⟩
  exact convexHull_min (fun y hy => hmin y hy)
    (convex_halfSpace_ge f.isLinear (f s)) hx
```
:::
