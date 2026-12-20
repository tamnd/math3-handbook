---
title: "Lời giải"
source: content/C4-optimization/05-linear-programming/solutions.md
source_hash: "e61d4bc2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lpsx-programs
Cực đại hóa $x_1 - x_2$ là cực tiểu hóa $-x_1 + x_2$. Viết $x_1 = u - v$ với $u, v \ge 0$, cộng một biến bù $s_1$ vào ràng buộc thứ nhất và trừ một biến thặng dư $s_2$ ở ràng buộc thứ hai. Với các biến $(u, v, x_2, s_1, s_2)$,
$$ A = \begin{pmatrix} 1 & -1 & 1 & 1 & 0 \\ 1 & -1 & -1 & 0 & -1 \end{pmatrix} , \qquad b = \begin{pmatrix} 2 \\ -1 \end{pmatrix} , \qquad c = (-1, 1, 1, 0, 0) . $$
Có thể nhân hàng thứ hai với $-1$ để có $b \ge 0$, như pha một cần. Điểm tối ưu là $x = (2, 0)$, với giá trị $2$.
:::

::: answer chk:lpsx-geometry
Với $x_1 = s_3 = 0$, phương trình thứ ba cho $3x_2 = 6$, nên $x_2 = 2$. Khi đó $s_1 = 2 - 4 = -2$ và $s_2 = 2 - 3 = -1$. Nghiệm cơ sở này không chấp nhận được. Đó là điểm $(0, 2)$, nơi đường thẳng thứ ba cắt trục $x_1 = 0$, và nó thiếu $2$ so với nhu cầu thứ nhất và $1$ so với nhu cầu thứ hai.
:::

::: answer chk:lpsx-simplex
Tại $(6, 0)$ cơ sở là $x_1, s_1, s_2$, và chỉ nhu cầu thứ ba là chặt. Các nhân tử là nghiệm của $A_B^{\mathsf T} y = c_B = (3, 0, 0)$, nên $y = (0, 0, 3)$. Chi phí rút gọn của $x_2$ là $5 - \langle (1, 1, 3), y \rangle = 5 - 9 = -4$, và của $s_3$ là $0 - \langle -e_3, y \rangle = 3$. Vậy $x_2$ là ứng viên duy nhất, và nó vào cơ sở như trước.
:::

::: answer chk:lpsx-degeneracy
Các phương trình là $x + s_1 = 1$, $y + s_2 = 1$ và $x + y + s_3 = 2$. Tại $(1, 1)$ cả ba biến bù đều bằng $0$, nên một cơ sở ứng với góc này chứa $x$, $y$ và một biến bù. Ba cơ sở $\{x, y, s_1\}$, $\{x, y, s_2\}$ và $\{x, y, s_3\}$ có các định thức $-1$, $-1$ và $1$, nên cả ba đều khả nghịch. Trong mỗi cơ sở, biến bù cơ sở bằng $0$, nên mỗi nghiệm cơ sở chấp nhận được đều suy biến.
:::

::: answer chk:lpsx-start
Hàng của $a_2$ trong bảng cuối là $w^{\mathsf T}$ nhân với các hàng ban đầu, với $w^{\mathsf T}$ là một hàng của $A_B^{-1}$. Các phần tử $0$ của nó trong các cột của $A$ nói rằng $w^{\mathsf T} A = 0$, với $w \ne 0$. Vậy các hàng của $A$ phụ thuộc tuyến tính, và hàng $i$ với $w_i \ne 0$ là một tổ hợp của các hàng khác. Vì $P$ khác rỗng, phương trình $i$ là thừa. Phương pháp xóa hàng đó và biến $a_2$, rồi tiếp tục với $m - 1$ hàng.
:::

::: answer chk:lpsx-duality
Điểm $x = (1, 2)$ cho các vế trái $4$, $3$ và $7$, nên nó chấp nhận được, và chỉ ràng buộc thứ ba là lỏng. Điểm $y = (1, 1, 0)$ có mọi thành phần $\ge 0$ và cho $A^{\mathsf T} y = (2 + 1, 1 + 1) = (3, 2) = c$, nên nó chấp nhận được và cả hai ràng buộc đối ngẫu đều chặt. Điều kiện bù được thỏa: $y_3 = 0$ ở ràng buộc lỏng, và $x_1, x_2 > 0$ đi với các ràng buộc đối ngẫu chặt. Vậy cả hai đều tối ưu, với giá trị $7$. Cơ sở $x_1, x_2, s_3$ không suy biến, nên @prop:lpsx-shadow-prices cho chi phí $7 + 0.1 \cdot 1 = 7.1$ với nhu cầu $3.1$. Kết quả này chính xác: điểm $(0.9, 2.2)$ có chi phí $7.1$.
:::

::: answer chk:lpsx-applications
Trò chơi không có điểm yên ngựa trong các chiến lược thuần túy: các cực tiểu theo hàng là $-1$ và $-1$, và các cực đại theo cột là $2$ và $1$. Với $y = (y_1, y_2)$, các khoản trả đối với hai cột là $2y_1 - y_2$ và $-y_1 + y_2$. Chúng bằng nhau khi $y = (\frac25, \frac35)$, với giá trị $\frac15$. Tương tự, $Px$ có các thành phần bằng nhau khi $x = (\frac25, \frac35)$, với giá trị $\frac15$. Khi đó $\min_j (P^{\mathsf T} y)_j = \frac15 = \max_i (Px)_i$, nên cả hai đều tối ưu theo @eq:lpsx-minimax, và giá trị là $\frac15$.
:::

::: answer chk:lpsx-link-c3
Ma trận eta là ma trận đơn vị với cột $3$ thay bằng $d$:
$$ E = \begin{pmatrix} 1 & 0 & 3 \\ 0 & 1 & 5 \\ 0 & 0 & 2 \end{pmatrix} . $$
Hai cột đầu của $A_B E$ là các cột của $x_1$ và $s_1$. Cột thứ ba là $3(2, 1, 1) + 5(-1, 0, 0) + 2(0, -1, 0) = (1, 1, 3)$, cột của $x_2$.
:::

## Bài tập

::: solution exr:lpsx-standard-form
Cực tiểu hóa $-2x_1 + x_2 - x_3$. Tách biến tự do thành $x_2 = x_2^+ - x_2^-$, trừ một biến thặng dư $s_1$ ở ràng buộc thứ nhất và cộng một biến bù $s_2$ ở ràng buộc thứ hai. Với các biến $(x_1, x_2^+, x_2^-, x_3, s_1, s_2)$,
$$ A = \begin{pmatrix} 1 & 1 & -1 & 0 & -1 & 0 \\ 1 & 0 & 0 & -1 & 0 & 1 \\ 0 & 1 & -1 & 1 & 0 & 0 \end{pmatrix} , \qquad b = \begin{pmatrix} 1 \\ 4 \\ 3 \end{pmatrix} , \qquad c = (-2, 1, -1, -1, 0, 0) . $$
Ở đây $s_1$ là biến thặng dư, $s_2$ là biến bù, và $x_2^+, x_2^-$ là các biến tách. Giá trị cực đại của bài toán ban đầu bằng trừ giá trị cực tiểu của bài toán này.
:::

::: solution exr:lpsx-basic-solutions
Sáu cơ sở cho các điểm $(x_1, x_2, s_1, s_2, s_3)$ sau.

| cơ sở | điểm | đường thẳng | nhu cầu không đáp ứng |
| --- | --- | --- | --- |
| $x_1, x_2, s_2$ | $(\frac65, \frac85, 0, -\frac15, 0)$ | $s_1 = 0$, $s_3 = 0$ | thứ hai, thiếu $\frac15$ |
| $x_1, s_1, s_3$ | $(3, 0, 2, 0, -3)$ | $x_2 = 0$, $s_2 = 0$ | thứ ba, thiếu $3$ |
| $x_1, s_2, s_3$ | $(2, 0, 0, -1, -4)$ | $x_2 = 0$, $s_1 = 0$ | thứ hai và thứ ba |
| $x_2, s_1, s_2$ | $(0, 2, -2, -1, 0)$ | $x_1 = 0$, $s_3 = 0$ | thứ nhất và thứ hai |
| $x_2, s_1, s_3$ | $(0, 3, -1, 0, 3)$ | $x_1 = 0$, $s_2 = 0$ | thứ nhất, thiếu $1$ |
| $s_1, s_2, s_3$ | $(0, 0, -4, -3, -6)$ | $x_1 = 0$, $x_2 = 0$ | cả ba |

Hai biến phi cơ sở bằng $0$, nên mỗi điểm nằm trên hai trong năm đường thẳng. Năm đường thẳng cắt nhau tại $\binom52 = 10$ điểm, và bốn điểm còn lại là các góc của miền.
:::

::: solution exr:lpsx-dual-max
Dưới dạng cực tiểu hóa, bài toán là "cực tiểu hóa $-x_1 - x_2$ với ràng buộc $-x_1 - 2x_2 \ge -4$, $-3x_1 - x_2 \ge -6$, $x \ge 0$". Bảng cho "cực đại hóa $-4u_1 - 6u_2$ với ràng buộc $-u_1 - 3u_2 \le -1$, $-2u_1 - u_2 \le -1$, $u \ge 0$". Viết gọn lại, bài toán đối ngẫu là
$$ \text{cực tiểu hóa } 4y_1 + 6y_2 \quad \text{với ràng buộc} \quad y_1 + 3y_2 \ge 1 , \quad 2y_1 + y_2 \ge 1 , \quad y \ge 0 . $$
Điểm tối ưu của bài toán gốc là góc nơi cả hai ràng buộc đều chặt, $x = (\frac85, \frac65)$, với giá trị $\frac{14}5$. Cả hai $x_j > 0$, nên cả hai ràng buộc đối ngẫu đều chặt: $y_1 + 3y_2 = 1$ và $2y_1 + y_2 = 1$. Điều này cho $y = (\frac25, \frac15) \ge 0$, với giá trị $\frac85 + \frac65 = \frac{14}5$.
:::

::: solution exr:lpsx-transport-small
Đặt $x_{11} = t$. Bốn phương trình cho $x_{12} = 10 - t$, $x_{21} = 12 - t$ và $x_{22} = 3 + t$, và $x \ge 0$ nghĩa là $0 \le t \le 10$. Chi phí là
$$ 2t + 4(10 - t) + 3(12 - t) + (3 + t) = 79 - 4t , $$
nên phương án tốt nhất là $t = 10$: $x_{11} = 10$, $x_{12} = 0$, $x_{21} = 2$, $x_{22} = 13$, với chi phí $39$. Lấy $w = (0, -1)$ và $v = (2, 0)$. Khi đó $v_1 - w_1 = 2 = c_{11}$, $v_1 - w_2 = 3 = c_{21}$ và $v_2 - w_2 = 1 = c_{22}$ trên ba tuyến đường được dùng, và $v_2 - w_1 = 0 \le 4$. Vậy các giá này chấp nhận được và thỏa điều kiện của @prop:lpsx-transport-dual, và phương án là tối ưu. Giá trị đối ngẫu là $12 \cdot 2 + 13 \cdot 0 - (10 \cdot 0 - 15) = 39$.
:::

::: solution exr:lpsx-phase-one-example
Pha một cực tiểu hóa $a_1 + a_2 = 5 - 2x_1 - 3x_3$. Các chi phí rút gọn là $-2$, $0$ và $-3$, nên $x_3$ vào cơ sở. Các tỉ số là $4$ và $\frac12$, và $a_2$ ra khỏi cơ sở. Bây giờ $a_1 = \frac72 - \frac12 x_1 - \frac32 x_2 + \frac12 a_2$, và tổng bằng $\frac72$ tại điểm $(0, 0, \frac12)$. Chi phí rút gọn của $x_2$ là $-\frac32$, âm nhất, nên $x_2$ vào cơ sở, và $a_1$ ra khỏi cơ sở tại $x_2 = \frac73$. Điểm là $(0, \frac73, \frac53)$, và tổng bằng $0$.

Ở pha hai, cơ sở $x_2, x_3$ cho $x_2 = \frac73 - \frac13 x_1$ và $x_3 = \frac53 - \frac23 x_1$, và chi phí là $\frac{19}3 - \frac13 x_1$. Vậy $x_1$ vào cơ sở. Các tỉ số là $7$ và $\frac52$, và $x_3$ ra khỏi cơ sở. Điểm là $(\frac52, \frac32, 0)$, với chi phí $\frac{11}2$. Trên tập chấp nhận được, $x_3 = t$ cho chi phí $\frac{11}2 + \frac12 t$, nên điểm này tối ưu. Các nhân tử là $y = (\frac32, -\frac12)$, và $\langle b, y \rangle = 6 - \frac12 = \frac{11}2$.
:::

::: solution exr:lpsx-rps
Với các hàng và các cột theo thứ tự búa, bao, kéo,
$$ P = \begin{pmatrix} 0 & -1 & 2 \\ 1 & 0 & -1 \\ -2 & 1 & 0 \end{pmatrix} . $$
Ma trận này phản đối xứng, nên giá trị là $0$, như với trò chơi thông thường. Các phương trình $P^{\mathsf T} y = 0$ nói rằng $y_2 = 2y_3$ và $y_1 = y_3$, nên $y = (\frac14, \frac12, \frac14)$. Khi đó $\min_j (P^{\mathsf T} y)_j = 0$, và $x = y$ cho $\max_i (Px)_i = 0$ vì $Px = -P^{\mathsf T} y = 0$. Theo @eq:lpsx-minimax cả hai chiến lược đều tối ưu. Người chơi hàng ra bao một nửa số lần. Chiến lược này là duy nhất: nếu $y'$ tối ưu, thì $P^{\mathsf T} y' \ge 0$ và $\langle P^{\mathsf T} y', x \rangle = \langle y', Px \rangle = 0$ với $x > 0$, nên $P^{\mathsf T} y' = 0$.
:::

::: solution exr:lpsx-complementary-check
Điểm này chấp nhận được: các vế trái là $2 + 2 = 4$ và $4 + 1 = 5$, và chi phí là $16$. Vì $x_1, x_3 > 0$, một $y$ tối ưu phải làm chặt ràng buộc đối ngẫu thứ nhất và thứ ba: $y_1 + 2y_2 = 5$ và $2y_1 + y_2 = 6$. Vậy $y = (\frac73, \frac43)$. Mọi thành phần của nó $\ge 0$, và ràng buộc đối ngẫu thứ hai là $y_1 + y_2 = \frac{11}3 \le 4$. Vậy $y$ chấp nhận được đối với bài toán đối ngẫu. Cả hai ràng buộc của bài toán gốc đều chặt, nên điều kiện bù được thỏa, và $x$ và $y$ là tối ưu. Kiểm tra: $4 \cdot \frac73 + 5 \cdot \frac43 = \frac{48}3 = 16$.
:::

::: solution exr:lpsx-beale-pivots
Các hàng chi phí rút gọn $(\bar c_1, \dots, \bar c_7)$ như sau.

| cơ sở | chi phí rút gọn |
| --- | --- |
| $x_1, x_2, x_3$ | $(0, 0, 0, -\frac34, 20, -\frac12, 6)$ |
| $x_4, x_2, x_3$ | $(3, 0, 0, 0, -4, -\frac72, 33)$ |
| $x_4, x_5, x_3$ | $(1, 1, 0, 0, 0, -2, 18)$ |
| $x_6, x_5, x_3$ | $(-2, 3, 0, \frac14, 0, 0, -3)$ |

Trong mỗi phép thử tỉ số, giá trị nhỏ nhất là $0$, ở một hàng có $x_{B(i)} = 0$, nên mỗi phép xoay đều suy biến. Điểm vẫn ở $(0, 0, 1, 0, 0, 0, 0)$, và chi phí vẫn bằng $0$. Tại cơ sở $x_6, x_5, x_3$ có hai chi phí rút gọn âm. Quy tắc Dantzig đưa $x_7$ vào, với $-3$, và tiếp tục xoay vòng. Quy tắc Bland đưa $x_1$ vào, với chỉ số nhỏ hơn, và $x_5$ ra khỏi cơ sở. Từ đó quy tắc Bland đạt giá trị tối ưu $-\frac54$ sau tổng cộng sáu phép xoay.
:::

::: solution exr:lpsx-unique-dual
Cho $x$ là nghiệm cơ sở chấp nhận được của $B$, với $x_{B(i)} > 0$ với mọi $i$, và cho $y'$ là một nghiệm đối ngẫu tối ưu bất kỳ. Theo điều kiện bù (@prop:lpsx-complementary-slackness), $x_j > 0$ buộc $(c - A^{\mathsf T} y')_j = 0$. Vậy $A_B^{\mathsf T} y' = c_B$, và $y' = A_B^{-\mathsf T} c_B = y$ vì $A_B$ khả nghịch. Về ví dụ, cực tiểu hóa $x_1$ với ràng buộc $x_1 + x_2 = 0$, $x \ge 0$. Điểm chấp nhận được duy nhất là $0$, và cơ sở $x_2$ là tối ưu và suy biến. Bài toán đối ngẫu là "cực đại hóa $0 \cdot y$ với ràng buộc $y \le 1$, $y \le 0$", và mọi $y \le 0$ đều tối ưu, chẳng hạn $y = 0$ và $y = -1$.
:::

::: solution exr:lpsx-dominance
Gọi $v$ là giá trị của $P$ và $v'$ là giá trị của $P$ khi bỏ cột $k$. Một chiến lược của trò chơi nhỏ hơn là một chiến lược của trò chơi lớn hơn với $x_k = 0$, nên $v \le v'$. Ngược lại, cho $x$ tối ưu với $P$. Chuyển trọng số $x_k$ sang cột $j$: $x'$ mới có $(Px')_i = (Px)_i - x_k (P_{ik} - P_{ij}) \le (Px)_i$ với mọi $i$. Vậy $\max_i (Px')_i \le v$, và $x'$ là một chiến lược của trò chơi nhỏ hơn, điều này cho $v' \le v$.

Trong ví dụ, cột $(3, 2)$ trội hơn cột $(1, 0)$, nên cột thứ hai bị bỏ. Trò chơi $\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$ có các chiến lược tối ưu $y = (\frac23, \frac13)$ và $x = (\frac23, \frac13)$, với giá trị $\frac23$. Với trò chơi đầy đủ, $x = (\frac23, 0, \frac13)$ cho $Px = (\frac23, \frac23)$, và $P^{\mathsf T} y = (\frac23, \frac83, \frac23)$ có giá trị nhỏ nhất $\frac23$. Vậy giá trị là $\frac23$.
:::

::: solution exr:lpsx-support
1. Gọi $S$ là giá của $x$. Một quan hệ phụ thuộc tuyến tính $\sum_{j \in S} z_j A_j = 0$ với một $z_j \ne 0$ nào đó cho $Az = 0$ khi $z_j = 0$ với $j \notin S$.
2. Thay $z$ bằng $-z$ nếu cần, để $\langle c, z \rangle < 0$. Với $t \ge 0$, điểm $x + tz$ thỏa các phương trình, và vẫn $\ge 0$ với $t$ nhỏ, vì $x_j > 0$ ở mọi chỗ $z_j \ne 0$. Chi phí $\langle c, x \rangle + t \langle c, z \rangle$ của nó giảm. Nếu $z \ge 0$, thì $x + tz \in P$ với mọi $t \ge 0$, và $p^* = -\infty$. Trong trường hợp khác, đặt $t^* = \min \{ x_j / (-z_j) : z_j < 0 \}$. Điểm $x + t^* z$ nằm trong $P$, có chi phí thấp hơn, và có một thành phần $0$ mới ở vị trí đạt cực tiểu.
3. Bây giờ thay $z$ bằng $-z$ nếu cần, để $z$ có một thành phần âm. Cùng $t^*$ đó cho một điểm của $P$ có cùng chi phí và giá nhỏ hơn.
4. Nếu $p^*$ hữu hạn, trường hợp $z \ge 0$ của phần 2 không xảy ra. Lặp lại phần 2 và 3 chừng nào các cột của giá còn phụ thuộc. Giá co lại sau mỗi bước, nên quá trình dừng tại một điểm $x'$ có các cột của giá độc lập, với $\langle c, x' \rangle \le \langle c, x \rangle$. Theo @prop:lpsx-bfs-extreme, $x'$ là một nghiệm cơ sở chấp nhận được. Có hữu hạn nghiệm cơ sở chấp nhận được. Gọi $v$ là một nghiệm có chi phí nhỏ nhất. Khi đó $\langle c, v \rangle \le \langle c, x \rangle$ với mọi $x \in P$, nên $p^*$ đạt được tại $v$.
:::

::: solution exr:lpsx-farkas-from-duality
Bài toán "cực tiểu hóa $\langle 0, x \rangle$ với ràng buộc $Ax = b$, $x \ge 0$" có bài toán đối ngẫu "cực đại hóa $\langle b, y \rangle$ với ràng buộc $A^{\mathsf T} y \le 0$". Bài toán đối ngẫu chấp nhận được, với $y = 0$, nên các trường hợp 2 và 4 của @prop:lpsx-four-cases không xảy ra. Trong trường hợp 1 bài toán gốc chấp nhận được, nên $Ax = b$, $x \ge 0$ có nghiệm. Hơn nữa $d^* = 0$, nên không có $y$ nào có $A^{\mathsf T} y \le 0$ và $\langle b, y \rangle > 0$. Trong trường hợp 3 bài toán gốc không chấp nhận được, và bài toán đối ngẫu không bị chặn, nên có $y$ với $A^{\mathsf T} y \le 0$ và $\langle b, y \rangle > 0$. Khi đó $-y$ thỏa $A^{\mathsf T}(-y) \ge 0$ và $\langle b, -y \rangle < 0$. Đúng một trường hợp xảy ra, và đây là @thm:cvxs-farkas.

Chứng minh của @prop:lpsx-four-cases dùng @thm:lpsx-duality và đối ngẫu yếu. Chứng minh thứ hai của @thm:lpsx-duality dùng phương pháp hai pha với quy tắc Bland, là một dãy hữu hạn các phép xoay, mỗi phép xoay là một tính toán hữu hạn với các phép toán hữu tỉ. Vậy không có siêu phẳng tách, tập đóng hay giới hạn nào đi vào chứng minh.
:::

::: solution exr:lpsx-bland-reverse
Đánh số các biến theo thứ tự ngược lại: $x_j$ nhận chỉ số mới $n + 1 - j$. Bài toán và dãy các bảng đơn hình của phương pháp đơn hình không phụ thuộc vào tên các biến. Chỉ số lớn nhất theo thứ tự cũ là chỉ số nhỏ nhất theo thứ tự mới, ở cả hai chỗ. Vậy quy tắc của bài tập là quy tắc Bland cho bài toán với các cột theo thứ tự ngược lại, và nó không bao giờ xoay vòng theo @thm:lpsx-bland. Cùng lập luận đó đúng với mọi thứ tự cố định của các biến, nếu cả hai lựa chọn đều dùng thứ tự đó.
:::

::: solution exr:lpsx-kantorovich
1. Bài toán là
$$ \text{cực đại hóa } z \quad \text{với ràng buộc} \quad z - \sum_i a_i t_i \le 0 , \quad z + \sum_i b_i t_i \le \sum_i b_i , \quad t_i \le 1 , \quad t \ge 0 , $$
với $z$ tự do. Gán các nhân tử $\lambda$, $\mu$ và $\nu_i$, đều $\ge 0$, cho ba loại ràng buộc. Bài toán đối ngẫu cực tiểu hóa $\mu \sum_i b_i + \sum_i \nu_i$ với ràng buộc $\lambda + \mu = 1$, từ biến tự do $z$, và $-a_i \lambda + b_i \mu + \nu_i \ge 0$, từ $t_i \ge 0$. Với $\lambda, \mu$ cố định, $\nu_i$ tốt nhất là $\max(0, a_i \lambda - b_i \mu)$, và hàm mục tiêu trở thành $\sum_i \max(a_i \lambda, b_i \mu)$.
2. Theo điều kiện bù, $t_i > 0$ buộc $a_i \lambda - b_i \mu = \nu_i \ge 0$, và $t_i < 1$ buộc $\nu_i = 0$, nên $a_i \lambda \le b_i \mu$. Do đó $a_i \lambda > b_i \mu$ cho $t_i = 1$, và $a_i \lambda < b_i \mu$ cho $t_i = 0$. Một máy với $0 < t_i < 1$ có $a_i \lambda = b_i \mu$, nên tỉ số $a_i / b_i$ của nó bằng $\mu / \lambda$. Khi các tỉ số đôi một khác nhau, có nhiều nhất một máy chia thời gian trong ngày cho hai bộ phận. Trong ví dụ các tỉ số là $2$, $1$ và $\frac12$. Máy $1$ làm bộ phận thứ nhất và máy $3$ làm bộ phận thứ hai, và $t = (1, s, 0)$ cho $4 + 3s$ đơn vị bộ phận thứ nhất và $5 - 3s$ đơn vị bộ phận thứ hai. Chúng bằng nhau khi $s = \frac16$, và $z = \frac92$.
3. Máy $2$ chia thời gian trong ngày cho hai bộ phận, nên $3\lambda = 3\mu$, và $\lambda = \mu = \frac12$. Giá trị đối ngẫu là $\max(2, 1) + \max(\frac32, \frac32) + \max(\frac12, 1) = \frac92 = z$. Theo cách đọc như giá, một đơn vị mỗi bộ phận có giá trị bằng $\frac12$ một sản phẩm hoàn chỉnh. Mỗi máy có giá trị bằng giá trị lớn nhất nó làm ra được trong một ngày, và phương án chỉ cho một máy làm bộ phận mà ở đó giá trị của nó lớn nhất.
:::

::: solution exr:lpsx-hitchcock
1. Cột của $x_{ij}$ có phần tử $1$ ở hàng cung $i$ và ở hàng cầu $j$. Vậy tổng các hàng cung bằng tổng các hàng cầu, và hạng nhiều nhất là $p + q - 1$. Bỏ hàng cầu $q$. Các cột của $x_{1j}$ với $j < q$ và của $x_{iq}$ với mọi $i$ là $p + q - 1$ cột. Trên các hàng cầu $1, \dots, q - 1$, nhóm thứ nhất là ma trận đơn vị và nhóm thứ hai là $0$. Trên các hàng cung, nhóm thứ hai là ma trận đơn vị. Vậy các cột này tạo thành một ma trận tam giác khối với các khối đơn vị, và hạng là $p + q - 1$.
2. Giả sử các tuyến đường $T$ chứa một chu trình $i_1 j_1 i_2 j_2 \dots i_k j_k i_1$. Gán lần lượt các dấu $+1$ và $-1$ cho các cạnh của nó. Mỗi đỉnh của chu trình gặp hai cạnh của nó với dấu ngược nhau, nên tổng có dấu của các cột bằng $0$, và $T$ không là một cơ sở. Giả sử bây giờ $T$ là một cây khung, và $\sum_{e \in T} \alpha_e A_e = 0$. Một cây có ít nhất một cạnh có hai lá, nên nó có một lá khác đỉnh cầu $q$. Hàng của lá đó chỉ gặp cạnh của chính nó trong $T$, nên $\alpha_e = 0$ với cạnh đó. Bỏ cạnh đó đi và lặp lại. Vậy mọi $\alpha_e = 0$, và $T$ là một cơ sở. Một tập $p + q - 1$ cạnh trên $p + q$ đỉnh không có chu trình là một cây khung, nên các cơ sở chính là các cây khung.
3. Giải các biến cơ sở bằng cùng cách bóc lá đó. Tại một lá khác $q$, cạnh của nó là biến cơ sở duy nhất trong hàng của nó, nên giá trị là lượng cung hoặc nhu cầu của lá, một số nguyên. Trừ nó khỏi phương trình ở đầu kia của cạnh, và bỏ lá đi. Mỗi bước trừ các số nguyên, nên mọi biến cơ sở là một số nguyên.
:::

::: solution exr:lpsx-random-pivots
Chương trình của @fig:lpsx-pivots làm phép tính này với mười bài toán cho mỗi $m$, và phép kiểm Go `TestRandomPivots` chạy $20$ bài toán với $m = 20$ và quy tắc Bland. Với $20$ bài toán cho $m = 20$, từ một hạt giống khác, quy tắc Dantzig cần từ $2$ đến $9$ phép xoay, trung bình $4.75$, và quy tắc Bland từ $4$ đến $22$, trung bình $10.85$. Tại $m = 40$ các trung bình là $8.2$ và $25.4$. Số cơ sở là $\binom{40}{20} \approx 1.4 \cdot 10^{11}$ tại $m = 20$ và $\binom{80}{40} \approx 1.1 \cdot 10^{23}$ tại $m = 40$. Số phép xoay tăng chậm theo $m$, và quy tắc Dantzig cần ít phép xoay hơn quy tắc Bland.
:::

::: solution exr:lpsx-klee-minty-compute
Hàm `KleeMinty` của gói Go lập bài toán, và `TestKleeMinty` kiểm tra các số đếm. Quy tắc Dantzig cần $7, 15, 31, \dots, 1023$ phép xoay với $n = 3, \dots, 10$, tức là $2^n - 1$. Với $n = 3$ các giá trị dọc theo đường đi là $0$, $100$, $900$, $1000$, $9000$, $9100$, $9900$ và $10000$: đường đi qua cả $8$ đỉnh của khối lập phương. Quy tắc Bland cần $5, 9, 15, 25, 41, 67, 109$ và $177$ phép xoay, như @fig:lpsx-klee-minty cho thấy.
:::

::: solution exr:lpsx-lean-weak
Chứng minh theo @eq:lpsx-gap: chuyển $A$ sang phía bên kia của tích vô hướng, rồi so sánh các tổng từng số hạng một.

```lean
import Mathlib

theorem lp_weak_duality {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (b : Fin m → ℝ)
    (c x : Fin n → ℝ) (y : Fin m → ℝ) (hx : 0 ≤ x) (hAx : A.mulVec x = b)
    (hy : ∀ j, (A.transpose.mulVec y) j ≤ c j) :
    b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  calc b ⬝ᵥ y = y ⬝ᵥ A.mulVec x := by rw [hAx, dotProduct_comm]
    _ = A.transpose.mulVec y ⬝ᵥ x := by rw [Matrix.dotProduct_mulVec, Matrix.mulVec_transpose]
    _ ≤ c ⬝ᵥ x := Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_right (hy j) (hx j)
```
:::
