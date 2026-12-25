---
title: "Các đường cong gặp chính mình"
source: content/G9-differential-topology/03-intersection-mod-2/04-mint-self.md
source_hash: "6c126449"
translator: agent
reviewed_by: ""
---

Hãy đẩy nhẹ một đường cong sang một bên. Trong mặt phẳng, đường cong đã đẩy không gặp đường cong ban đầu. Trong dải Möbius, nó không thể tránh được đường cong ban đầu. Số $S \cdot S$ đo điều này, và trong mặt phẳng xạ ảnh, số này là $1$ với một đường thẳng.

## Lát cắt và tự giao

Một lát cắt liên tục $s$ của một phân thớ vectơ $E \to B$ là một ánh xạ vào $E$, và ta có thể đếm những lần nó gặp lát cắt không $B_0 \subset E$. Một không điểm $b$ của $s$ là *không suy biến* nếu $s$ trơn ở gần $b$ và, trong một khung địa phương, các thành phần của $s$ có đạo hàm khả nghịch tại $b$. Điều này nói rằng $s$ hoành với $B_0$ tại $b$.

::: lemma lem:mint-sections (Các không điểm của lát cắt) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $B$ là một đa tạp compact không có biên, và cho $E \to B$ là một phân thớ vectơ trơn có hạng là $\dim B$.

1. Số $I_2(s, B_0)$ là như nhau với mọi lát cắt liên tục $s$ của $E$. Nếu mọi không điểm của $s$ đều không suy biến, số này là tính chẵn lẻ của số các không điểm. Nếu có một lát cắt không có không điểm nào, số này là $0$.
2. Cho $S$ là một đa tạp con compact không có biên của một đa tạp $N$ không có biên, với $\dim N = 2 \dim S$. Khi đó $S \cdot S$ là con số trong phần 1 ứng với phân thớ pháp $\nu_S$.
:::

::: proof
1. Lát cắt không là một tập con đóng của $E$ và là một đa tạp con có số chiều $\dim B$, và $\dim E = 2 \dim B$. Đồng luân $(b, t) \mapsto (1 - t)s(b)$ nối $s$ với lát cắt không, nên mọi lát cắt đều đồng luân với nhau. Bây giờ dùng @thm:mint-homotopy, và đếm với chính $s$.

2. Theo @lem:trnv-compact-tube, có $c > 0$ và một vi phôi $e$ từ tập các vectơ của $\nu_S$ ngắn hơn $c$ lên một lân cận của $S$, và $e$ là ánh xạ đồng nhất trên $S$. Áp dụng @thm:trnv-homotopy cho các ánh xạ vào tập các vectơ này, ta thấy lát cắt không $s_0$ đồng luân với một ánh xạ $g$ hoành với lát cắt không. Khi đó $e \circ g$ đồng luân với $e \circ s_0$, tức là phép bao hàm của $S$. Ánh xạ $e \circ g$ hoành với $S$, và các điểm của nó trên $S$ là các điểm của $g$ trên lát cắt không. Vậy cả hai con số đều là tính chẵn lẻ của số các điểm này.
:::

## Đường cong một phía

::: definition def:mint-one-sided (Đường cong một phía và hai phía) {lean="none: Mathlib không có phân thớ pháp của một đa tạp con"}
Cho $C$ là một đa tạp con compact liên thông có số chiều $1$, không có biên, trong một mặt $N$ không có biên. Nếu phân thớ pháp $\nu_C$ tầm thường thì $C$ là một *đường cong hai phía*. Nếu không, $C$ là một **đường cong một phía**.
:::

::: proposition prop:mint-one-sided (Một con số quyết định) {lean="none: Mathlib không có phân thớ pháp của một đa tạp con"}
Cho $C \subset N$ như trong @def:mint-one-sided.

1. Nếu $C$ là đường cong hai phía thì $C \cdot C = 0$, và một lân cận của $C$ vi phôi với $S^1 \times \mathbb{R}$, trong đó $C$ ứng với $S^1 \times \{0\}$.
2. Nếu $C$ là đường cong một phía thì $C \cdot C = 1$, và một lân cận của $C$ vi phôi với dải Möbius mở $E_1$ trong @ex:vbd-mobius-band, trong đó $C$ ứng với lát cắt không.
3. Trong một mặt định hướng được, mọi đường cong như vậy đều là đường cong hai phía.
:::

::: proof
Đường cong này vi phôi với $S^1$. Vậy ta có thể lấy $\gamma \colon \mathbb{R} \to C$ là một tham số hóa có chu kỳ $2\pi$. Chọn một mêtric, và một vectơ đơn vị $\mathbf{n}(0)$ của $\nu_C$ tại $\gamma(0)$. Mỗi thớ của $\nu_C$ có hai vectơ đơn vị. Vậy có đúng một cách kéo dài trơn $\mathbf{n}(t)$ dọc theo $\gamma$, và $\mathbf{n}(t + 2\pi) = \pm\mathbf{n}(t)$, và dấu này là như nhau với mọi $t$.

Nếu dấu là $+$ thì $\mathbf{n}$ là một lát cắt của $\nu_C$ không có không điểm. Vậy $\nu_C$ tầm thường, và $C \cdot C = 0$ theo @lem:mint-sections.

Nếu dấu là $-$ thì $[t, v] \mapsto v\,\mathbf{n}(t)$ là một đẳng cấu $E_1 \to \nu_C$. Công thức
$$ s(\gamma(t)) = \cos (t / 2)\,\mathbf{n}(t) $$ {#eq:mint-half-angle}
xác định một lát cắt, vì cả hai nhân tử đều đổi dấu khi $t$ tăng thêm $2\pi$. Trên $C$, lát cắt này có một không điểm, tại $t = \pi$, và ở đó đạo hàm của $\cos (t/2)$ là $-\frac12$. Vậy $C \cdot C = 1$, và $\nu_C$ không tầm thường, vì một phân thớ tầm thường có một lát cắt không có không điểm.

Lân cận trong các phần 1 và 2 là lân cận trong @lem:trnv-compact-tube, sau phép giãn $v \mapsto v / \sqrt{1 - |v|^2/c^2}$ biến tập các vectơ ngắn thành tập mọi vectơ. Với phần 3, $E_1$ không định hướng được theo @prop:stk-mobius, còn một tập con mở của một đa tạp định hướng được thì định hướng được.
:::

@fig:mint-mobius (a) và (b) cho thấy hai trường hợp của dấu.

::: figure fig:mint-mobius {fig=g9-mint-mobius width=0.9}
Các cạnh có cùng dấu hiệu được dán với nhau sao cho các mũi tên khớp nhau. (a) Một dải Möbius, lõi $C$ của nó và đường cong nhận được khi đẩy $C$ theo @eq:mint-half-angle. Chúng gặp nhau một lần. (b) Một hình vành khăn: ở đây đường cong đã đẩy không gặp lõi. (c) Chai Klein $K$, được cắt mở ra. Các đường cong một phía $A$ và $A'$ rời nhau, và $B$ là đường cong hai phía.
:::

::: example ex:mint-klein (Chai Klein)
Cho $K = \mathbb{R}^2/G$ là chai Klein trong @ex:covr-klein, trong đó $G$ sinh bởi $a(x, y) = (x + 1, y)$ và $b(x, y) = (-x, y + 1)$. Gọi $A$ là ảnh của đường thẳng $x = 0$. Nó khép kín sau một bước của $b$, và $b$ biến hướng pháp tuyến $(1, 0)$ thành $(-1, 0)$. Vậy $A$ là đường cong một phía và $A \cdot A = 1$. Đường thẳng $x = \frac12$ được $ab$ biến thành chính nó, và $ab$ cũng đảo ngược hướng pháp tuyến. Vậy ảnh $A'$ của đường thẳng này cũng là đường cong một phía, và $A'$ không gặp $A$. Ảnh $B$ của đường thẳng $y = 0$ khép kín sau một bước của $a$, và $a$ giữ nguyên hướng $(0, 1)$. Vậy $B$ là đường cong hai phía và $B \cdot B = 0$. Các đường cong $A$ và $B$ gặp nhau tại một điểm, nên $A \cdot B = 1$. Xem @fig:mint-mobius (c).
:::

## Các không gian xạ ảnh

::: proposition prop:mint-projective (Các không gian con tuyến tính) {lean="none: Mathlib không có cấu trúc trơn trên không gian xạ ảnh thực"}
Cho $V$ và $W$ là các không gian con tuyến tính của $\mathbb{R}^{n+1}$ với $\dim V + \dim W = n + 2$. Khi đó $P(V) \cdot P(W) = 1$ trong $\mathbb{R}P^n$.
:::

::: proof
*Giao là một đường thẳng.* Cho $V \cap W = \mathbb{R}\mathbf{u}$. Khi đó $V + W = \mathbb{R}^{n+1}$, và $P(V)$ và $P(W)$ chỉ gặp nhau tại điểm $\ell = \mathbb{R}\mathbf{u}$. Không gian tiếp xúc của $\mathbb{R}P^n$ tại $\ell$ đẳng cấu với $\mathbb{R}^{n+1}/\ell$, trong đó $V/\ell$ và $W/\ell$ ứng với hai đa tạp con. Hai không gian này sinh ra toàn bộ không gian tiếp xúc đó, nên số giao là $1$.

*Trường hợp tổng quát.* Cho $\mathbf{u}, \mathbf{v}_1, \dots, \mathbf{v}_j$ là một cơ sở của $V \cap W$, và bổ sung $\mathbf{v}_{j+1}, \dots, \mathbf{v}_k$ để được một cơ sở của $V$. Khi đó $\dim (V + W) = n + 1 - j$. Cho $\mathbf{w}_1, \dots, \mathbf{w}_j$ là một cơ sở của một phần bù tuyến tính của $V + W$. Với $0 \leq t \leq 1$, cho $A_t \colon V \to \mathbb{R}^{n+1}$ là ánh xạ tuyến tính với
$$ A_t\mathbf{v}_i = (1 - t)\mathbf{v}_i + t\mathbf{w}_i \quad (i \leq j) , \qquad A_t\mathbf{u} = \mathbf{u} , \quad A_t\mathbf{v}_i = \mathbf{v}_i \quad (i > j) . $$
Cho $t > 0$. Nếu $A_t$ đưa một vectơ của $V$ vào $V + W$ thì các hệ số của vectơ đó ứng với $\mathbf{v}_1, \dots, \mathbf{v}_j$ bằng $0$, và $A_t$ giữ nguyên vectơ đó. Vậy $A_t$ đơn ánh, và $A_1(V) \cap W = \mathbb{R}\mathbf{u}$. Do đó $A_t$ cho một đồng luân của các ánh xạ $P(V) \to \mathbb{R}P^n$ từ phép bao hàm đến một vi phôi lên $P(A_1 V)$, và ta áp dụng trường hợp thứ nhất.
:::

Vậy một đường thẳng $L$ trong $\mathbb{R}P^2$ có $L \cdot L = 1$. Nó là đường cong một phía, và mọi đường cong đóng đồng luân với nó đều gặp nó. Nhưng $\mathbb{R}P^2 \setminus L$ là mặt phẳng afin, và mặt phẳng này liên thông. Nói chung, một đường cong một phía không bao giờ chia cắt một mặt liên thông (@exr:mint-core-complement).

::: proposition prop:mint-bezout (Định lý Bézout modulo 2) {lean="none: Mathlib không có số giao của các siêu mặt xạ ảnh"}
Cho $p_1, \dots, p_n$ là các đa thức thực thuần nhất theo các biến $x_0, \dots, x_n$, có bậc $d_1, \dots, d_n \geq 1$. Giả sử tại mỗi không điểm chung trong $\mathbb{R}P^n$, các gradient của $p_1, \dots, p_n$ độc lập tuyến tính. Khi đó số không điểm chung trong $\mathbb{R}P^n$ là hữu hạn, và số này đồng dư với $d_1 d_2 \cdots d_n$ modulo $2$.
:::

::: proof
Gọi $L_d$ là phân thớ đường trên $\mathbb{R}P^n$ nhận được từ $S^n \times \mathbb{R}$ khi ta đồng nhất $(\mathbf{x}, v)$ với $(-\mathbf{x}, (-1)^d v)$. Một đa thức thuần nhất $p$ bậc $d$ có $p(-\mathbf{x}) = (-1)^d p(\mathbf{x})$, nên $[\mathbf{x}] \mapsto [\mathbf{x}, p(\mathbf{x})]$ là một lát cắt của $L_d$. Do đó $p_1, \dots, p_n$ cho một lát cắt $s$ của $E = L_{d_1} \oplus \dots \oplus L_{d_n}$, phân thớ này có hạng $n$. Các không điểm của $s$ là các không điểm chung. Tại một không điểm $\mathbf{x} \in S^n$, công thức Euler cho $\mathbf{x} \cdot \nabla p_i(\mathbf{x}) = d_i p_i(\mathbf{x}) = 0$. Vậy các gradient độc lập này nằm trong không gian tiếp xúc của $S^n$, và không điểm này không suy biến. Các không điểm như vậy là cô lập, và $\mathbb{R}P^n$ compact, nên số các không điểm là hữu hạn.

Theo @lem:mint-sections, ta có thể đếm với một lát cắt khác. Thay $p_i$ bằng $x_i$ nếu $d_i$ lẻ, và bằng hằng số $1$ nếu $d_i$ chẵn. Nếu có một $d_i$ chẵn thì không có không điểm nào. Nếu mọi $d_i$ đều lẻ thì không điểm duy nhất là $x_1 = \dots = x_n = 0$, tức là một điểm, và nó không suy biến.
:::

::: example ex:mint-cubic-conic (Một đường bậc ba và một đường cônic)
Các đường cong $y = x^3$ và $x^2 + y^2 = 1$ có các phương trình thuần nhất $yz^2 = x^3$ và $x^2 + y^2 = z^2$. Ở vô cực, tức là khi $z = 0$, chúng không có điểm chung, vì khi đó $x = 0$ rồi $y = 0$. Trong mặt phẳng, $u = x^2$ thỏa mãn $u + u^3 = 1$. Vế trái tăng, nên có một nghiệm, $u \approx 0.6823$, và có hai điểm $\pm(0.8260, 0.5636)$. Tại các điểm này, $2x + 6x^2y = 2x(1 + 3x^4) \neq 0$ là định thức của các gradient. Vậy số giao điểm là $2 \equiv 3 \cdot 2$. Trong $6$ nghiệm, $4$ nghiệm còn lại là nghiệm phức. @fig:mint-projective (c) cho thấy hai điểm này.
:::

::: figure fig:mint-projective {fig=g9-mint-projective width=1.0}
Mặt phẳng xạ ảnh, biểu diễn bằng một đĩa có các điểm biên xuyên tâm đối được dán với nhau. (a) Hai đường thẳng gặp nhau một lần. (b) Một đường thẳng và một đường cong nhận được khi đẩy và uốn đường thẳng đó gặp nhau ba lần. (c) Đường bậc ba $y = x^3$ và đường tròn bán kính $1$ gặp nhau hai lần.
:::

::: example ex:mint-diagonal (Các điểm bất động)
Cho $M$ là một đa tạp compact không có biên, $\Delta \subset M \times M$ là đường chéo, và $f \colon M \to M$ đồng luân với ánh xạ đồng nhất. Ánh xạ $x \mapsto (x, f(x))$ đồng luân với phép bao hàm của $\Delta$. Nó hoành với $\Delta$ khi và chỉ khi $\operatorname{id} - df_x$ khả nghịch tại mỗi điểm bất động $x$. Khi đó số điểm bất động đồng dư với $\Delta \cdot \Delta$ modulo $2$.

Với $S^2$, một phép quay khác ánh xạ đồng nhất có $2$ điểm bất động như vậy, nên $\Delta \cdot \Delta = 0$. Với $\mathbb{R}P^2$, lấy ánh xạ của ma trận $\operatorname{diag}(1, 2, 3)$. Nó đồng luân với ánh xạ đồng nhất qua $\operatorname{diag}(1, 1 + t, 1 + 2t)$. Các điểm bất động của nó là ba trục tọa độ. Trong các tọa độ $y/x$ và $z/x$ ở gần trục thứ nhất, nó là $\operatorname{diag}(2, 3)$, và tại hai trục còn lại, nó là $\operatorname{diag}(\frac12, \frac32)$ và $\operatorname{diag}(\frac13, \frac23)$. Không có giá trị riêng nào bằng $1$, nên $\Delta \cdot \Delta = 1$. Do đó mọi ánh xạ $\mathbb{R}P^2 \to \mathbb{R}P^2$ đồng luân với ánh xạ đồng nhất đều có một điểm bất động.
:::

::: check chk:mint-self
1. Một đường tròn trong $\mathbb{R}P^2$ là biên của một đĩa. Nó có phải là đường cong một phía không?
2. Hai đường cong bậc ba thực trong $\mathbb{R}P^2$ gặp nhau một cách hoành. Chúng có thể không có điểm chung nào không?
3. Trong dải Möbius $E_1$, hãy tìm một đường cong hai phía không gặp lõi và không phải là biên của một đĩa.
:::
