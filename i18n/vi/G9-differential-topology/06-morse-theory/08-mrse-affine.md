---
title: "Các đa tạp afin"
source: content/G9-differential-topology/06-morse-theory/08-mrse-affine.md
source_hash: "d48550e6"
translator: agent
reviewed_by: ""
---

Một đa tạp afin phức có số chiều phức $n$ có số chiều thực $2n$. Đồng điều của nó dừng ở một nửa số này. Lý do là một dòng đại số tuyến tính về chỉ số của bình phương khoảng cách.

## Các đa tạp con cho bởi đa thức

Cho $V \subseteq \mathbb{C}^N$ là tập không điểm chung của hữu hạn đa thức $g_1, \dots, g_r$ với hệ số phức. Ta gọi $V$ là một *đa tạp afin không kỳ dị có số chiều $n$* nếu mỗi $z \in V$ có tính chất sau. Trong các đa thức đó có $N - n$ đa thức mà các đạo hàm tại $z$ độc lập tuyến tính trên $\mathbb{C}$, và ở gần $z$ tập $V$ là tập không điểm chung của các đa thức này.

Theo @thm:sie-regular-level-set, $V$ là một đa tạp con của $\mathbb{C}^N = \mathbb{R}^{2N}$ có số chiều thực $2n$, và là một tập con đóng. Đạo hàm của một đa thức tại $z$ là một ánh xạ tuyến tính phức. Vậy mỗi không gian tiếp xúc $T_zV$, là hạt nhân chung của $N - n$ ánh xạ như thế, là một không gian con phức của $\mathbb{C}^N$ có số chiều phức $n$. Trường hợp đơn giản nhất là một đa thức duy nhất $g$ có đạo hàm khác $0$ tại mọi điểm của $V$. Khi đó $n = N - 1$, và $V$ là một *siêu mặt afin không kỳ dị*.

Với $p \in \mathbb{C}^N$, đặt $L_p(z) = |z - p|^2$. Theo @cor:mrse-proper, $L_p$ là một hàm Morse riêng trên $V$ với hầu hết mọi $p$.

## Chỉ số không vượt quá một nửa số chiều

::: proposition prop:mrse-half-index (Chỉ số của bình phương khoảng cách) {lean="none: Mathlib không có hàm Morse"}
Cho $V$ là một đa tạp afin không kỳ dị có số chiều $n$. Khi đó mỗi điểm tới hạn không suy biến của $L_p$ trên $V$ có chỉ số $\lambda \leq n$.
:::

::: proof
Gọi $z_0$ là điểm tới hạn. Các phép tịnh tiến và các ánh xạ unita của $\mathbb{C}^N$ giữ nguyên khoảng cách, và chúng biến không gian con phức thành không gian con phức. Vậy ta có thể giả sử $z_0 = \mathbf{0}$ và $T_{z_0}V = \mathbb{C}^n \times \{ \mathbf{0} \}$. Theo định lý hàm ẩn, ở gần $\mathbf{0}$ tập $V$ là đồ thị $\{ (w, g(w)) \}$ của một ánh xạ trơn $g$ từ một lân cận của $\mathbf{0}$ trong $\mathbb{C}^n$ vào $\mathbb{C}^{N-n}$, với $g(\mathbf{0}) = \mathbf{0}$ và $dg_{\mathbf{0}} = 0$.

Các không gian tiếp xúc của $V$ là các không gian con phức, nên $dg_w$ là tuyến tính phức với mỗi $w$. Do đó đạo hàm cấp hai $B(v, v') = D^2g_{\mathbf{0}}(v, v')$ là tuyến tính phức theo $v'$. Nó đối xứng, nên cũng tuyến tính phức theo $v$, và
$$ B(iv, iv) = -B(v, v) . $$ {#eq:mrse-minus}
Đạo hàm của $L_p$ tại $\mathbf{0}$ theo hướng $v \in \mathbb{C}^n$ là $-2\operatorname{Re}\langle v, p \rangle$, và nó bằng $0$. Vậy $p = (\mathbf{0}, p'')$, và trên đồ thị
$$ L_p = |w|^2 + |p''|^2 - 2\operatorname{Re}\langle g(w), p'' \rangle + |g(w)|^2 . $$
Số hạng cuối triệt tiêu đến cấp bốn. Vậy dạng Hesse của $L_p$ trên $V$ là
$$ H(v, v) = 2|v|^2 - 2 \operatorname{Re}\langle B(v, v), p'' \rangle , \qquad H(v, v) + H(iv, iv) = 4|v|^2 . $$ {#eq:mrse-half}
Cho $E \subseteq \mathbb{C}^n$ là một không gian con thực mà trên đó $H$ xác định âm. Nếu $v \in E$ và $iv \in E$ thì tổng trong @eq:mrse-half không vượt quá $0$, nên $v = \mathbf{0}$. Vậy $E \cap iE = \{ \mathbf{0} \}$. Do đó $2\dim_{\mathbb{R}} E \leq 2n$.
:::

Vậy một hướng mà theo đó $V$ cong về phía $p$ mạnh đến mức khoảng cách giảm có một hướng đi kèm, mà theo đó $V$ cong ra xa $p$. Với $n = 1$, điều này đã được biết trong lý thuyết mặt: một đường cong phức trong $\mathbb{C}^2$ là một mặt cực tiểu, và với mỗi vectơ pháp tuyến, hai độ cong chính của nó đối nhau. @fig:mrse-affine cho thấy một đường cong với một điểm cực tiểu và một điểm yên ngựa.

::: figure fig:mrse-affine {fig=g9-mrse-affine width=0.95}
Đường cong $z_1z_2 = 1$ trong $\mathbb{C}^2$ với $z_1 = e^{s + i\theta}$, là một mặt trụ với các tọa độ $\theta$ và $s$. (a) Các đường mức của $L_p$ với $p = (0.8, 0.3)$, có một điểm cực tiểu và một điểm yên ngựa. Hai cạnh $\theta = -\pi$ và $\theta = \pi$ được dán với nhau. (b) Các giá trị của $L_p$ dọc theo hai đường thẳng $\theta = 0$ và $\theta = \pi$.
:::

## Hữu hạn điểm tới hạn

Với $n \geq 1$, đa tạp $V$ không compact, nên một hàm Morse trên nó có thể có vô hạn điểm tới hạn. Ở đây điều này không thể xảy ra, vì mọi phương trình đều là phương trình đa thức.

::: lemma lem:mrse-finite (Các không điểm không suy biến của đa thức) {lean="none: Mathlib không có cận cho số không điểm không suy biến của một hệ vuông các đa thức"}
Cho $F \colon \mathbb{R}^m \to \mathbb{R}^m$ là một ánh xạ có các thành phần là đa thức. Khi đó chỉ có hữu hạn điểm $x$ với $F(x) = \mathbf{0}$ mà tại đó $dF_x$ khả nghịch.
:::

::: proof
*Một hệ thức cho mỗi tọa độ.* Cố định $i$, và cho $e \geq 1$ lớn hơn bậc của mọi đa thức $F_1, \dots, F_m$. Số các đơn thức bậc không vượt quá $d$ theo $m + 1$ biến $s_1, \dots, s_m, T$ là $\binom{d+m+1}{m+1}$. Khi thay $s = F(x)$ và $T = x_i$ vào các đơn thức này, ta được các đa thức theo $x_1, \dots, x_m$ có bậc không vượt quá $de$. Các đa thức có bậc như thế tạo thành một không gian có số chiều $\binom{de+m}{m}$. Khi $d$ đủ lớn, số thứ nhất lớn hơn, vì nó tăng với cỡ $d^{m+1}$ còn số thứ hai tăng với cỡ $d^m$. Vậy có một đa thức $P_i(s, T) \neq 0$ với $P_i(F(x), x_i) = 0$ với mọi $x$. Gọi $k_i$ là bậc của nó theo $T$, và gọi $a_i(s) \neq 0$ là hệ số của $T^{k_i}$.

*Phép đếm.* Với $s \in \mathbb{R}^m$ mà $a_i(s) \neq 0$ với mọi $i$, và với mỗi nghiệm $x$ của $F(x) = s$, tọa độ $x_i$ là một trong nhiều nhất $k_i$ không điểm của $P_i(s, T)$. Điều này đúng với mọi $i$. Vậy có nhiều nhất $C = k_1 \cdots k_m$ nghiệm.

Giả sử $F$ có $C + 1$ không điểm với đạo hàm khả nghịch. Theo định lý hàm ngược, các không điểm này có các lân cận rời nhau mà $F$ ánh xạ lên các lân cận của $\mathbf{0}$. Vậy với mỗi $s$ ở gần $\mathbf{0}$, phương trình $F(x) = s$ có ít nhất $C + 1$ nghiệm. Nhưng ở gần $\mathbf{0}$ có một $s$ với $a_1(s) \cdots a_m(s) \neq 0$, vì một đa thức khác $0$ không thể bằng $0$ tại mọi điểm của một tập mở khác rỗng. Đây là một mâu thuẫn.
:::

::: proposition prop:mrse-finite (Hữu hạn điểm tới hạn) {lean="none: Mathlib không có hàm Morse"}
Nếu $L_p$ là một hàm Morse trên đa tạp afin không kỳ dị $V$ thì nó chỉ có hữu hạn điểm tới hạn.
:::

::: proof
Chỉ có hữu hạn cách chọn $N - n$ đa thức trong các đa thức xác định $V$. Vậy chỉ cần chứng minh khẳng định cho các điểm tới hạn $z$ mà ở gần đó một cách chọn cố định, chẳng hạn $g_1, \dots, g_m$ với $m = N - n$, mô tả $V$. Với một đa thức $g$, gọi $\overline{\nabla g}$ là vectơ gồm các đạo hàm liên hợp $\overline{\partial g/\partial z_k}$. Vậy $dg_z(v) = \langle v, \overline{\nabla g}(z) \rangle$, với tích trong $\langle v, u \rangle = \sum v_k \bar{u}_k$. Xét các phương trình
$$ z - p - \sum_{j=1}^{m} \mu_j \overline{\nabla g_j}(z) = \mathbf{0} , \qquad g_1(z) = \dots = g_m(z) = 0 $$ {#eq:mrse-lagrange}
với $z \in \mathbb{C}^N$ và $\mu \in \mathbb{C}^m$. Các phần thực và phần ảo là $2N + 2m$ đa thức theo $2N + 2m$ biến thực.

Điểm $z \in V$ là điểm tới hạn khi và chỉ khi $z - p$ trực giao với $T_zV$, tức là khi $z - p$ là một tổ hợp của các vectơ $\overline{\nabla g_j}(z)$. Vậy $z$ thuộc đúng một nghiệm $(z, \mu)$ của @eq:mrse-lagrange. Ta chứng tỏ rằng đạo hàm của hệ khả nghịch tại nghiệm này. Khi đó @lem:mrse-finite kết thúc chứng minh.

Cho $(v, \nu)$ thuộc hạt nhân của đạo hàm. Các phương trình cuối cho $dg_j(v) = 0$, nên $v \in T_zV$. Lấy phần thực của tích trong của một vectơ $u \in T_zV$ với phương trình thứ nhất. Các số hạng chứa $\nu_j$ triệt tiêu, vì $dg_j(u) = 0$, và ta được
$$ \operatorname{Re}\Bigl( \langle u, v \rangle - \sum_j \bar{\mu}_j \, D^2g_j(u, v) \Bigr) = 0 \qquad \text{với mọi } u \in T_zV . $$
Vế trái là một nửa dạng Hesse của $L_p$ trên $V$. Để thấy điều này, cho $\gamma$ là một đường cong trong $V$ với $\gamma(0) = z$ và $\gamma'(0) = v$. Khi đó $(L_p \circ \gamma)''(0) = 2|v|^2 + 2\operatorname{Re}\langle \gamma''(0), z - p \rangle$. Ở đây $\langle \gamma''(0), z - p \rangle = \sum_j \bar\mu_j \, dg_j(\gamma''(0))$, và $dg_j(\gamma''(0)) = -D^2g_j(v, v)$, vì $g_j \circ \gamma = 0$. Dạng Hesse không suy biến, nên $v = \mathbf{0}$. Khi đó $\sum \nu_j \overline{\nabla g_j}(z) = \mathbf{0}$, và $\nu = \mathbf{0}$ vì các đạo hàm độc lập tuyến tính.
:::

## Định lý

::: theorem thm:mrse-affine-varieties (Định lý Andreotti-Frankel) {lean="none: Mathlib không có hàm Morse"}
Cho $V \subseteq \mathbb{C}^N$ là một đa tạp afin không kỳ dị có số chiều phức $n$. Khi đó $V$ tương đương đồng luân với một phức CW hữu hạn có số chiều không vượt quá $n$. Nói riêng, $H_k(V; \mathbb{Z}) = 0$ với $k > n$, và $H_n(V; \mathbb{Z})$ là một nhóm abel tự do có hạng hữu hạn.
:::

Đây là **định lý Andreotti-Frankel**.

::: proof
Chọn $p$ sao cho $L_p$ là một hàm Morse riêng trên $V$. Theo @prop:mrse-finite nó có hữu hạn điểm tới hạn, và theo @prop:mrse-half-index các chỉ số của chúng không vượt quá $n$. Vậy @thm:mrse-cw cho phức $K$. Các nhóm xích tế bào của $K$ trong các số chiều lớn hơn $n$ bằng $0$, và $H_n(K)$ là hạt nhân của $\partial_n$ trong một nhóm abel tự do có hạng hữu hạn.
:::

Cho $W$ là một đa tạp con phức đóng khác rỗng của $\mathbb{C}P^N$ cho bởi các đa thức thuần nhất, và gọi $n$ là số chiều phức của nó. Đa tạp này định hướng được, nên đồng điều của nó trong bậc cao nhất $2n$ khác $0$. Nhưng phần của $W$ nằm ngoài một siêu phẳng $P$ là một đa tạp afin. Khi đó định lý so sánh $W$ với $W \cap P$, và đây là định lý Lefschetz về lát cắt siêu phẳng (@exr:mrse-lefschetz).

::: example ex:mrse-cubic (Một đường cong bậc ba)
Cho $V$ là đường cong $w^2 = z^3 - z$ trong $\mathbb{C}^2$. Đạo hàm của $g = w^2 - z^3 + z$ là $(1 - 3z^2, 2w)$. Đạo hàm này chỉ triệt tiêu khi $w = 0$ và $z^2 = \frac13$, và các điểm như thế không nằm trên $V$. Vậy $V$ là một mặt trong $\mathbb{R}^4$, với $n = 1$.

Theo @thm:mrse-affine-varieties, $V$ tương đương đồng luân với một đồ thị. Để biết đó là đồ thị nào, ta dùng tọa độ $z$. Trên mỗi $z$ có hai điểm của $V$, trừ trên $0$ và $\pm 1$, nơi chỉ có một điểm. Mặt phẳng co rút về đoạn $[-1, 1]$, và các điểm của $V$ có thể đi theo chuyển động này. Phần của $V$ nằm trên đoạn này có $3$ đỉnh và $4$ cạnh: hai đường tròn gặp nhau tại điểm nằm trên $0$. Vậy $\chi(V) = -1$, $b_0 = 1$ và $b_1 = 2$.

Số điểm tới hạn của $L_p$ phụ thuộc vào $p$. Với $p = (0.2 + 0.1i, 0.3 + 0.4i)$, phương pháp Newton cho @eq:mrse-lagrange tìm được một điểm chỉ số $0$ và hai điểm chỉ số $1$. Với $p = (0.3 + 0.2i, 0.4 + 0.1i)$, nó tìm được hai điểm chỉ số $0$ và ba điểm chỉ số $1$. Trong cả hai trường hợp $c_0 - c_1 = -1$, đúng như @eq:mrse-euler đòi hỏi. Hàm thứ nhất là hoàn hảo, và hàm thứ hai thì không.
:::

::: pitfall pit:mrse-closed (Tập con mở)
Định lý cần một tập con đóng của $\mathbb{C}^N$ cho bởi các đa thức. Tập mở $\mathbb{C}^2 \setminus \{ \mathbf{0} \}$ là một đa tạp phức có số chiều phức $2$ với $H_3 \cong \mathbb{Z}$. Vậy nó không đẳng cấu với một đa tạp afin không kỳ dị nào. Bình phương khoảng cách đến một điểm không phải là hàm riêng trên tập này.
:::

::: check chk:mrse-affine
1. Mặt hyperboloid $V = \{ z_1^2 + z_2^2 + z_3^2 = 1 \} \subset \mathbb{C}^3$ tương đương đồng luân với $S^2$. Hãy đối chiếu điều này với @thm:mrse-affine-varieties. Hàm $|z|^2$ có các điểm tới hạn nào trên $V$?
2. Tại sao không có đa tạp đóng nào với số chiều dương là một đa tạp afin không kỳ dị?
3. Chứng minh của @prop:mrse-half-index dùng ở đâu điều kiện $dg_w$ là tuyến tính phức với mọi $w$, chứ không chỉ với $w = \mathbf{0}$?
:::
