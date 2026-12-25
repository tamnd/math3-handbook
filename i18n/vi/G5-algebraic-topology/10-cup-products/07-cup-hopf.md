---
title: "Bất biến Hopf"
source: content/G5-algebraic-topology/10-cup-products/07-cup-hopf.md
source_hash: "9f4d3471"
translator: agent
reviewed_by: ""
---

Đồng điều của $S^3$ và $S^2$ nằm ở các bậc khác nhau, nên nó không thể cho biết một ánh xạ $S^3 \to S^2$ có đồng luân không hay không. Hopf đã tìm ra một ánh xạ như vậy không đồng luân không, cùng một số nguyên phát hiện ra điều đó. Mục này định nghĩa số nguyên ấy bằng một bình phương cup và tính nó cho ánh xạ Hopf $h$.

## Định nghĩa

Cho $n \ge 2$ và cho $f \colon S^{2n-1} \to S^n$ là một ánh xạ. Hãy dán một ô $2n$ chiều vào $S^n$ bằng $f$, và đặt $C_f = S^n \cup_f e^{2n}$. Đây là một phức CW với một ô ở mỗi số chiều $0$, $n$ và $2n$. Các ánh xạ biên tế bào của nó bằng $0$, vì $n \ge 2$, nên $H^k(C_f) \cong \mathbb{Z}$ với $k = 0, n, 2n$ và $H^k(C_f) = 0$ trong các trường hợp khác. Cho $a$ sinh ra $H^n(C_f)$ và $b$ sinh ra $H^{2n}(C_f)$.

::: definition def:cup-hopf-invariant (Bất biến Hopf) {lean="none: định nghĩa dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Ta gọi **bất biến Hopf** của $f$ là số nguyên $H(f)$ với
$$ a \smile a = H(f) \, b . $$ {#eq:cup-hopf}
:::

Đổi dấu của $b$ biến $H(f)$ thành $- H(f)$, nên $H(f)$ được xác định sai khác một dấu. Nếu $f$ và $f'$ đồng luân, thì $C_f$ và $C_{f'}$ tương đương đồng luân qua một ánh xạ là ánh xạ đồng nhất trên $S^n$ [@hatcher2002, Proposition 0.18], nên $| H(f) | = | H(f') |$.

::: proposition prop:cup-hopf-basic (Các tính chất đầu tiên) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $n \ge 2$ và $f \colon S^{2n-1} \to S^n$.

1. Nếu $n$ lẻ, thì $H(f) = 0$.
2. Nếu $f$ đồng luân không, thì $H(f) = 0$.
:::

::: proof
1. Theo @thm:cup-commutative, $a \smile a = (-1)^{n^2} a \smile a = - a \smile a$. Vậy $2 H(f) b = 0$, và $H^{2n}(C_f) \cong \mathbb{Z}$ không có phần tử cấp $2$.
2. Theo @prop:htpy-nullhomotopic-extends, $f$ mở rộng thành một ánh xạ $F \colon D^{2n} \to S^n$. Ánh xạ đồng nhất trên $S^n$ và $F$ trên ô cho một ánh xạ $r \colon C_f \to S^n$, liên tục theo @lem:cw-topology, với $r i = 1$ cho phép nhúng $i \colon S^n \to C_f$. Theo dãy của cặp $(C_f, S^n)$, $i^*$ là một đẳng cấu ở bậc $n$, nên $a = \pm r^* u$ với một phần tử sinh $u$ của $H^n(S^n)$. Khi đó $a \smile a = r^*(u \smile u) = 0$, vì $H^{2n}(S^n) = 0$.
:::

Vậy một ánh xạ với $H(f) \ne 0$ không đồng luân không. Với $n$ lẻ, bất biến này không cho thông tin gì.

## Ánh xạ Hopf

Cho $S^3 = \{ (z_1, z_2) \in \mathbb{C}^2 : |z_1|^2 + |z_2|^2 = 1 \}$, và đồng nhất $\mathbb{C}P^1$ với $S^2$ (@prop:cw-projective). Ánh xạ Hopf là
$$ h \colon S^3 \to \mathbb{C}P^1 , \qquad h(z_1, z_2) = [z_1 : z_2] . $$ {#eq:cup-hopf-map}
Thớ của $h$ trên một điểm là đường tròn $\{ (\lambda z_1, \lambda z_2) : |\lambda| = 1 \}$. Hai thớ bất kỳ là hai đường tròn móc vào nhau trong $S^3$, như @fig:cup-hopf-linking cho thấy sau một phép chiếu nổi xuống $\mathbb{R}^3$.

::: figure fig:cup-hopf-linking {fig=g5-cup-hopf-linking width=0.85}
Các thớ của $h \colon S^3 \to S^2$, vẽ trong $\mathbb{R}^3$ bằng phép chiếu nổi từ một điểm của $S^3$. Mỗi thớ là một đường tròn, thớ đi qua điểm ở vô cực là trục thẳng đứng, và hai thớ bất kỳ móc vào nhau một lần.
:::

::: theorem thm:cup-hopf-map (Ánh xạ Hopf) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Không gian $C_h$ là $\mathbb{C}P^2$, và $H(h) = \pm 1$. Vậy $h$ không đồng luân không.
:::

::: proof
Theo phần 2 của @prop:cw-projective, $\mathbb{C}P^2$ là $\mathbb{C}P^1$ với một ô $4$ chiều được dán bằng ánh xạ thương $S^3 \to \mathbb{C}P^1$, chính là $h$. Ánh xạ đặc trưng của nó gửi $w \in D^4 \subseteq \mathbb{C}^2$ tới $[w_1 : w_2 : \sqrt{1 - |w|^2}]$. Vậy $C_h = \mathbb{C}P^2$. Theo @thm:cup-projective, $\alpha \smile \alpha$ sinh ra $H^4(\mathbb{C}P^2)$ với phần tử sinh $\alpha$ của $H^2$. Vậy $H(h) = \pm 1$, và $h$ không đồng luân không theo @prop:cup-hopf-basic.
:::

Mỗi ánh xạ $S^3 \to S^2$ cảm sinh $0$ trên mọi nhóm $\tilde{H}_k$, nên đồng điều không thể phát hiện ra $h$. Bất biến ban đầu của Hopf là số móc nối của các nghịch ảnh của hai điểm, và số này bằng $1$ với $h$ (@exr:cup-hopf1931).

## Định lý Adams

Cùng cách dựng đó với các quaternion cho một ánh xạ $S^7 \to S^4$ mà không gian $C_f$ của nó là mặt phẳng xạ ảnh quaternion, và các octonion cho một ánh xạ $S^{15} \to S^8$. Cả hai đều có bất biến Hopf $\pm 1$. Với mỗi $n$ chẵn có một ánh xạ với bất biến Hopf $2$ [@hatcher2002, Section 4.B]. Bất biến $1$ thì hiếm: Adams đã chứng minh rằng nếu $f \colon S^{2n-1} \to S^n$ có $H(f) = \pm 1$, thì $n = 2$, $4$ hoặc $8$ [@adams1960]. Chứng minh của ông dùng các phép toán trên đối đồng điều mịn hơn tích cup. Một phép nhân $\mathbb{R}^m \times \mathbb{R}^m \to \mathbb{R}^m$ song tuyến tính và không có ước của không cho, với $m \ge 2$, một ánh xạ $S^{2m-1} \to S^m$ có bất biến Hopf $\pm 1$, theo một cách dựng của Hopf. Vậy định lý Adams kéo theo rằng những phép nhân như vậy chỉ tồn tại với $m = 1, 2, 4, 8$, như với $\mathbb{R}$, $\mathbb{C}$, $\mathbb{H}$ và $\mathbb{O}$.

::: check chk:cup-hopf
1. Vì sao @def:cup-hopf-invariant cần $n \ge 2$? Hãy mô tả $C_f$ với một ánh xạ $f \colon S^1 \to S^1$ bậc $d$.
2. Hãy chứng tỏ rằng thớ của $h$ qua $(1, 0)$ là đường tròn $\{ (\lambda, 0) : |\lambda| = 1 \}$, và tìm thớ qua $(0, 1)$.
3. Hãy dùng @prop:cup-hopf-basic để chứng tỏ rằng mỗi ánh xạ $S^5 \to S^3$ có bất biến Hopf $0$.
:::
