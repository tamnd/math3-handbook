---
title: "Không nén được bằng ánh xạ tuyến tính"
source: content/G16-symplectic-geometry/01-linear-algebra/08-slin-nonsqueezing.md
source_hash: "6d376aa3"
translator: agent
reviewed_by: ""
---

Ta quay lại câu hỏi của @sec:slin-opening. Một ánh xạ tuyến tính giữ nguyên $\omega_0$ có thể đặt hình cầu đơn vị vào trong một hình trụ $Z(R)$ với $R < 1$ hay không? Câu trả lời là không, và nó cho một cách đo độ lớn của các tập, là một diện tích.

Một ánh xạ symplectic afin là một ánh xạ $z \mapsto Pz + b$ với $P \in \operatorname{Sp}(2n)$ và $b \in \mathbb{R}^{2n}$.

## Hai hàng của một ma trận symplectic

::: theorem thm:slin-nonsqueezing (Định lý không nén được (non-squeezing), dạng tuyến tính) {lean="none: planned for the Lean file of this chapter"}
Nếu một ánh xạ symplectic afin của $\mathbb{R}^{2n}$ đưa hình cầu $B^{2n}(r)$ vào trong hình trụ $Z(R)$, thì $r \le R$.
:::

::: proof
Cho ánh xạ là $z \mapsto Pz + b$. Cho $u$ và $v$ là các hàng của $P$ ứng với các tọa độ $q_1$ và $p_1$. Các tọa độ $q_1$ và $p_1$ của $Pz + b$ là $\langle u, z \rangle + b_q$ và $\langle v, z \rangle + b_p$. Theo @eq:slin-matrix-tests, các hàng của $P$ lập thành một cơ sở symplectic, nên $\omega_0(u, v) = 1$. Khi đó
$$ 1 = \omega_0(u, v) = \langle J_0u, v \rangle \le |u|\,|v| , $$
và một trong hai hàng có độ dài ít nhất là $1$. Giả sử $|u| \ge 1$; trường hợp kia tương tự. Cho $0 < s < r$. Các điểm $su/|u|$ và $-su/|u|$ nằm trong hình cầu, và tọa độ $q_1$ của các ảnh của chúng là $b_q + s|u|$ và $b_q - s|u|$. Một trong hai số này có giá trị tuyệt đối ít nhất là $s|u| \ge s$. Ảnh nằm trong $Z(R)$, nên $s < R$. Điều này đúng với mọi $s < r$, và do đó $r \le R$.
:::

Chứng minh chỉ cần $|\omega_0(u, v)| = 1$, nên nó cũng đúng cho các ánh xạ với $P^*\omega_0 = -\omega_0$. Phát biểu tiếp theo đo toàn bộ hình chiếu.

::: proposition prop:slin-shadow (Diện tích của hình chiếu) {lean="none: Mathlib has no statement on the area of a projected ball"}
Cho $P \in \operatorname{Sp}(2n)$ với các hàng $u$ và $v$ ứng với $q_1$ và $p_1$. Hình chiếu của $P(B^{2n}(r))$ lên mặt phẳng của $q_1$ và $p_1$ là phần trong của một hình elip có diện tích
$$ \pi r^2\sqrt{|u|^2|v|^2 - \langle u, v \rangle^2} \ \ge\ \pi r^2 . $$ {#eq:slin-shadow}
Đẳng thức xảy ra khi và chỉ khi mặt phẳng sinh bởi $u$ và $v$ là một đường thẳng phức, tức là khi và chỉ khi $J_0$ biến nó thành chính nó.
:::

::: proof
Hình chiếu là ảnh của hình cầu qua $z \mapsto (\langle u, z \rangle, \langle v, z \rangle)$. Ánh xạ này bằng không trên phần bù trực giao của mặt phẳng $F$ của $u$ và $v$. Vậy ảnh này là ảnh của đĩa bán kính $r$ trong $F$. Ánh xạ từ $F$ đến $\mathbb{R}^2$ nhân các diện tích với căn bậc hai của định thức của ma trận các tích $\langle u, u \rangle$, $\langle u, v \rangle$, $\langle v, v \rangle$. Đây là công thức của diện tích.

Cho $w = v - \frac{\langle u, v \rangle}{|u|^2}u$ là phần của $v$ trực giao với $u$. Khi đó $|u|^2|v|^2 - \langle u, v \rangle^2 = |u|^2|w|^2$, và
$$ 1 = \omega_0(u, v) = \omega_0(u, w) = \langle J_0u, w \rangle \le |u|\,|w| . $$
Đẳng thức xảy ra khi và chỉ khi $w$ là một bội dương của $J_0u$. Trong trường hợp này $F$ được sinh bởi $u$ và $J_0u$. Ngược lại, nếu $J_0$ biến $F$ thành chính nó, thì $J_0u \in F$ trực giao với $u$, nên $w$ là một bội của $J_0u$, và nó là một bội dương vì $\langle J_0u, w \rangle = 1$.
:::

::: example ex:slin-shadows (Các ánh xạ của phần mở đầu)
Với ánh xạ thứ nhất của @ex:slin-three-maps, các hàng sinh ra mặt phẳng của $q_1$ và $p_1$, và diện tích là $\pi$. Với ánh xạ của @ex:slin-shear, các hàng là $u = (1, 0, 0, 1)$ và $v = (0, 0, 1, 0)$ theo thứ tự $(q_1, q_2, p_1, p_2)$. Vậy $|u|^2 = 2$, $|v|^2 = 1$ và $\langle u, v \rangle = 0$, và diện tích là $\pi\sqrt2 = 4.443$.
:::

::: pitfall
Mệnh đề này sai với các mặt phẳng khác. Ánh xạ $\operatorname{diag}(\frac13, 3, \frac13, 3)$ có hình chiếu với diện tích $\pi/9 = .349$ lên mặt phẳng của $q_1$ và $q_2$. Các hàng ứng với $q_1$ và $q_2$ thỏa mãn $\omega_0(u, v) = 0$, và bất đẳng thức không nói lên điều gì.
:::

## Bề rộng tuyến tính

Hình cầu lớn đến đâu thì nằm vừa trong một tập, nếu ta được phép dời nó bằng các ánh xạ symplectic afin?

::: definition def:slin-linear-width (Bề rộng symplectic tuyến tính) {lean="none: Mathlib has no symplectic width"}
**Bề rộng symplectic tuyến tính** của một tập $A \subseteq \mathbb{R}^{2n}$ là
$$ w_L(A) = \sup\{ \pi r^2 : \text{có một ánh xạ symplectic afin đưa } B^{2n}(r) \text{ vào trong } A \} . $$ {#eq:slin-width}
Nó là $0$ nếu không hình cầu nào nằm vừa, và nó có thể là $\infty$.
:::

Định nghĩa cho ngay ba quy tắc. Nếu $A \subseteq A'$, thì $w_L(A) \le w_L(A')$. Một ánh xạ symplectic afin $\Phi$ cho $w_L(\Phi(A)) = w_L(A)$. Nếu $c > 0$, thì $w_L(cA) = c^2w_L(A)$, vì $z \mapsto cP(z/c) + cb$ cũng là symplectic afin. Theo @thm:slin-nonsqueezing
$$ w_L(B^{2n}(r)) = \pi r^2 = w_L(Z(r)) , $$ {#eq:slin-width-ball}
vì một hình cầu nằm trong $B^{2n}(r)$ cũng nằm trong $Z(r)$. Hình trụ có thể tích vô hạn nhưng có bề rộng hữu hạn. Tập $\{ |q_1| < 1 \}$ có bề rộng $\infty$: ánh xạ $q_1 \mapsto q_1/r$, $p_1 \mapsto rp_1$ đặt $B^{2n}(r)$ vào trong nó với mỗi $r$.

::: theorem thm:slin-width-ellipsoid (Bề rộng của một ellipsoid) {lean="none: rests on the theorem of Williamson"}
Cho $E = \{ z : Q(z - c) < 1 \}$ với một dạng xác định dương $Q$ và một tâm $c$, và cho $r_1$ là số nhỏ nhất của $Q$ trong @thm:slin-williamson. Khi đó $w_L(E) = \pi r_1^2$.
:::

::: proof
Một phép tịnh tiến và một ánh xạ trong $\operatorname{Sp}(2n)$ đưa $E$ về tập $\sum_j |z_j|^2/r_j^2 < 1$ và giữ nguyên bề rộng. Vì $r_1 \le r_j$, tập này chứa $B^{2n}(r_1)$. Nó nằm trong $Z(r_1)$, vì $|z_1|^2/r_1^2 < 1$ trên đó. Quy tắc thứ nhất và @eq:slin-width-ball cho khẳng định.
:::

Các ellipsoid của @ex:slin-half-axes với các bán trục $1, 2, 3, 4$ có các bề rộng $2\pi$ và $3\pi$, mặc dù chúng có cùng thể tích. Và $r_1$ là bán kính của hình cầu lớn nhất nằm vừa trong đó. Chương 11 tìm các độ lớn như vậy cho mọi ánh xạ symplectic trơn.

::: check chk:slin-nonsqueezing
1. Tìm diện tích hình chiếu của hình cầu đơn vị qua $q' = q + 3p$, $p' = p$ trong $\mathbb{R}^2$, và giải thích kết quả.
2. Hình cầu lớn nhất đặt vừa vào $E(3\pi, 5\pi, 5\pi)$ bằng một ánh xạ symplectic afin có bán kính bao nhiêu?
3. Tìm $w_L$ của tập $\{ q_1^2 + q_2^2 < 1 \}$ trong $\mathbb{R}^4$.
:::
