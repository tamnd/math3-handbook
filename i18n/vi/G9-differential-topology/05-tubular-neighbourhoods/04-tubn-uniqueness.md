---
title: "Tính duy nhất"
source: content/G9-differential-topology/05-tubular-neighbourhoods/04-tubn-uniqueness.md
source_hash: "27bfaf29"
translator: agent
reviewed_by: ""
---

Bạn có thể vẽ một ống của một đường cong với các đoạn pháp tuyến thẳng, với các đoạn bị uốn cong, dày hoặc mỏng. Mục này chứng tỏ rằng khi $S$ compact, mọi lựa chọn đều như nhau sai khác một phép đẳng luân của không gian bao quanh giữ cố định $S$.

## Đạo hàm pháp

Cho $S$ là một đa tạp con compact của $M$, cả hai không có biên, và cho $e \colon \nu_S \to M$ là một ống như trong @sec:tubn-tubes. Với $(z, v) \in \nu_S$, gọi $A_e(z, v)$ là phần pháp của đạo hàm của $t \mapsto e(z, tv)$ tại $t = 0$, tức là hình chiếu vuông góc của đạo hàm này lên thớ của $\nu_S$ trên $z$. Ánh xạ $A_e \colon \nu_S \to \nu_S$ tuyến tính trên các thớ. Nó là một đẳng cấu phân thớ: $de$ tại $(z, \mathbf{0})$ là một đẳng cấu và là ánh xạ đồng nhất trên $T_zS$, nên nó cảm sinh một đẳng cấu trên $T_zM / T_zS$. Ta gọi $A_e$ là *đạo hàm pháp* của $e$. Với các ống của @thm:tubn-tubular, đạo hàm pháp là ánh xạ đồng nhất.

## Dưới kính hiển vi

Hãy nhìn $S$ qua một kính hiển vi. Nếu bạn phóng to một lân cận nhỏ của một điểm của $S$ ngày càng nhiều thì các thớ cong trông như thẳng, như trong @fig:tubn-microscope. Phép phóng to $1/t$ lần là một phép đẳng luân, và tại $t = 0$ hình vẽ là tuyến tính.

::: figure fig:tubn-microscope {fig=g9-tubn-microscope width=1.0}
Ảnh của các thớ và của các đường song song với $S$ qua một ánh xạ $f$ với $f(z, \mathbf{0}) = z$, nhìn ở ba tỉ lệ. (a) Ánh xạ $f_1 = f$. (b) Ánh xạ $f_t$ với $t = 1/3$, tức là phần của $f$ ở gần $S$, được phóng to ba lần theo hướng pháp tuyến. (c) Giới hạn $f_0$ tuyến tính trên mỗi thớ.
:::

::: lemma lem:tubn-microscope (Kính hiển vi) {lean="none: Mathlib không có phân thớ pháp của một đa tạp con"}
Cho $c > 0$, và cho $f$ là một phép nhúng trơn từ tập mở $D_{2c}\nu_S = \{ |v| < 2c \}$ vào $\nu_S$, sao cho $f(z, \mathbf{0}) = (z, \mathbf{0})$ với mọi $z \in S$. Đặt $m_t(z, v) = (z, tv)$. Các ánh xạ
$$ f_t = m_{1/t} \circ f \circ m_t \quad (0 < t \leq 1) , \qquad f_0(z, v) = (z, A_f(z, v)) $$ {#eq:tubn-microscope}
tạo thành một ánh xạ trơn trên $D_{2c}\nu_S \times [0, 1]$. Ở đây $A_f$ là đạo hàm pháp của $f$, được định nghĩa từ đạo hàm dọc theo $S$, như đối với các ống. Mỗi $f_t$ là một phép nhúng trơn và là ánh xạ đồng nhất trên $S$.
:::

::: proof
Với $t > 0$, ánh xạ $f_t$ trơn theo mọi biến, và nó là một phép nhúng vì là hợp của các phép nhúng. Ánh xạ $f_0$ là một đẳng cấu phân thớ. Tính trơn tại $t = 0$ là một câu hỏi địa phương. Cho $z_0 \in S$. Chọn một lân cận $V$ của $z_0$ trong $S$ có tọa độ và một tầm thường hóa của $\nu_S$ trên $V$, và gọi $x_0$ là tọa độ của $z_0$. Ở đó $f(x, y) = (p(x, y), q(x, y))$ với $x$ ở gần $x_0$ và $y \in \mathbb{R}^k$ nhỏ, trong đó $p(x, \mathbf{0}) = x$ và $q(x, \mathbf{0}) = \mathbf{0}$. Theo định lý cơ bản của giải tích,
$$ q(x, y) = \int_0^1 \frac{d}{ds} q(x, sy) \, ds = B(x, y) \, y , \qquad B(x, y) = \int_0^1 \frac{\partial q}{\partial y}(x, sy) \, ds . $$ {#eq:tubn-hadamard}
Ma trận $B$ trơn theo $(x, y)$. Trong mỗi tầm thường hóa, ánh xạ $m_{1/t}$ nhân tọa độ trên thớ với $1/t$, nên với $t > 0$
$$ f_t(x, y) = \Bigl( p(x, ty) , \ \tfrac1t \, q(x, ty) \Bigr) = \bigl( p(x, ty) , \ B(x, ty) \, y \bigr) . $$ {#eq:tubn-smooth-at-zero}
Vế phải trơn theo $(x, y, t)$, kể cả tại $t = 0$, với $x$ ở gần $x_0$ và $ty$ nhỏ. Khi $t = 0$, vế phải là $(x, B(x, \mathbf{0}) y)$. Vì $B(x, \mathbf{0}) = \frac{\partial q}{\partial y}(x, \mathbf{0})$, đây là $f_0$.
:::

## Định lý

::: theorem thm:tubn-uniqueness (Tính duy nhất của các ống) {lean="none: Mathlib không có lân cận ống"}
Cho $S \subseteq M$ là một đa tạp con compact, cả hai không có biên, và cho $e_0, e_1 \colon \nu_S \to M$ là hai ống của $S$. Đặt $A = A_{e_1}^{-1} \circ A_{e_0}$. Với mỗi $c > 0$ có một phép đẳng luân $\Phi$ của không gian bao quanh $M$ có giá compact sao cho $\Phi_t(z) = z$ với mọi $z \in S$ và mọi $t$, và
$$ \Phi_1 \circ e_0 = e_1 \circ A \qquad \text{trên } \overline{D}_c\nu_S . $$ {#eq:tubn-uniqueness}
:::

::: proof
Mọi phép đẳng luân dưới đây là các ánh xạ trên đa tạp compact có biên $\overline{D}_c\nu_S$, và chúng là ánh xạ đồng nhất trên $S$.

*Bước 1: vào trong ống kia.* Vì $S$ compact, có một $r \in (0, 1)$ với $e_0(D_{2rc}\nu_S) \subseteq e_1(\nu_S)$. Các ánh xạ $e_0 \circ m_s$ với $s$ đi từ $1$ đến $r$ là một phép đẳng luân từ $e_0$ đến $e_0 \circ m_r$.

*Bước 2: kính hiển vi.* Ánh xạ $f = e_1^{-1} \circ e_0 \circ m_r$ là một phép nhúng từ $D_{2c}\nu_S$ vào $\nu_S$. Theo @lem:tubn-microscope, các ánh xạ $e_1 \circ f_t$ với $t$ đi từ $1$ đến $0$ là một phép đẳng luân từ $e_0 \circ m_r$ đến $e_1 \circ f_0$. Theo quy tắc dây chuyền, $A_f = A_{e_1}^{-1} \circ A_{e_0} \circ m_r = A \circ m_r$.

*Bước 3: trở lại kích thước cũ.* Các ánh xạ $e_1 \circ A \circ m_s$ với $s$ đi từ $r$ đến $1$ là một phép đẳng luân từ $e_1 \circ f_0$ đến $e_1 \circ A$.

Vậy hai phép nhúng $e_0$ và $e_1 \circ A$ của $\overline{D}_c\nu_S$ đẳng luân với nhau, qua một phép đẳng luân $F$ là ánh xạ đồng nhất trên $S$. @thm:tubn-isotopy-extension cho $\Phi$ với $\Phi_t \circ F_0 = F_t$. Tại $t = 1$ đây là @eq:tubn-uniqueness, và với $z \in S$ hệ thức này nói rằng $\Phi_t(z) = z$.
:::

Đẳng cấu $A$ là cần thiết. Hãy quay mọi vectơ pháp tuyến của một đường thẳng trong $\mathbb{R}^3$ một góc tăng dần dọc theo đường thẳng. Kết quả lại là một ống, với một đạo hàm pháp khác trên $S$. Nói chung, một phép đẳng luân giữ cố định $S$ không thể khử được sự quay này: trên một đường tròn trong $\mathbb{R}^3$, số vòng quay trọn vẹn không đổi.

Khi $S$ là một điểm trong $M = \mathbb{R}^n$ và $c = 1$, định lý nói rằng có thể di chuyển một quả cầu nhúng đến phần tuyến tính của nó. @sec:tubn-discs bắt đầu từ điều này.

## Ống đóng xem như tập hợp

Tập $e(\overline{D}_c\nu_S)$ không phụ thuộc vào cách chọn $e$ và $c$, sai khác một phép đẳng luân của không gian bao quanh.

::: corollary cor:tubn-closed-tubes (Các ống đóng là duy nhất) {lean="none: Mathlib không có lân cận ống"}
Cho $e_0$ và $e_1$ là hai ống của đa tạp con compact $S$ của $M$, và cho $c, c' > 0$. Có một phép đẳng luân $\Phi$ của không gian bao quanh có giá compact, giữ cố định các điểm của $S$, với $\Phi_1(e_0(\overline{D}_c\nu_S)) = e_1(\overline{D}_{c'}\nu_S)$. Vậy các đa tạp $e(\overline{D}_c\nu_S)$ và $M \setminus e(D_c\nu_S)$ không phụ thuộc vào $e$ và $c$, sai khác một vi phôi.
:::

::: proof
Theo định lý, ta có thể bắt đầu từ $e_1 \circ A$. Trên mỗi thớ đặt $B = (A^{\mathsf T}A)^{-1/2}$, với căn bậc hai xác định dương. Ánh xạ này trơn theo $z$, vì căn bậc hai là một ánh xạ trơn trên tập các ma trận xác định dương, là ánh xạ ngược của vi phôi địa phương $X \mapsto X^2$. Với $0 \leq s \leq 1$, ánh xạ $(1 - s) I + s B$ xác định dương, nên $A_s = A \, ((1 - s) I + s B)$ khả nghịch. Các ánh xạ $e_1 \circ A_s$ trên $\overline{D}_c\nu_S$ là một phép đẳng luân từ $e_1 \circ A$ đến $e_1 \circ O$ với $O = A (A^{\mathsf T}A)^{-1/2}$. Ánh xạ $O$ này bảo toàn độ dài, vì $O^{\mathsf T}O = I$. Vậy $O$ biến $\overline{D}_c\nu_S$ thành chính nó. Một phép đẳng luân cuối cùng $e_1 \circ O \circ m_s$ với $s$ đi từ $1$ đến $c'/c$ thay đổi bán kính. Hãy mở rộng các phép đẳng luân này bằng @thm:tubn-isotopy-extension.
:::

::: example ex:tubn-knot-exterior (Phần ngoài của một nút)
Cho $C \subset \mathbb{R}^3$ là một nút, tức là ảnh của một phép nhúng trơn của $S^1$. Ống đóng $T$ của nó vi phôi với $S^1 \times D^2$, vì $\nu_C$ định hướng được và do đó tầm thường (@exr:vbd-tube-curve). Theo @cor:tubn-closed-tubes, đa tạp $\mathbb{R}^3 \setminus \operatorname{int} T$ chỉ phụ thuộc vào $C$. Đó là *phần ngoài* của nút, một đa tạp có biên là một mặt xuyến. Theo @cor:tubn-complements, các nút đẳng luân với nhau có các phần ngoài vi phôi với nhau.

Tập $T$ được xác định, nhưng một vi phôi $T \cong S^1 \times D^2$ thì không. Các ống $e \circ A_j$, trong đó $A_j$ là phép quay thớ tại góc $\varphi$ một góc $j\varphi$, khác nhau với các số nguyên $j$ khác nhau. Việc chọn $j$ này là một *khung pháp* của nút. Trong @sec:tubn-gluing lựa chọn này có ảnh hưởng: những cách dán khác nhau dọc theo $\partial T$ cho những đa tạp khác nhau.
:::

::: check chk:tubn-uniqueness
1. Hãy tính $f_t$ và $f_0$ của $f(z, y) = (z + y^2, \, y + zy^2)$ ở gần $S = \{ y = 0 \}$ trong mặt phẳng.
2. Tại sao chứng minh của @thm:tubn-uniqueness cần Bước 1?
3. Cho $S$ là một điểm. Khi đó $\nu_S$ là gì, và @cor:tubn-closed-tubes nói gì?
4. Chứng minh dùng giả thiết $S$ compact ở chỗ nào? Hãy nêu hai chỗ.
:::
