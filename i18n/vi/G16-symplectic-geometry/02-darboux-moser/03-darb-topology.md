---
title: "Tôpô phải cho phép điều gì"
source: content/G16-symplectic-geometry/02-darboux-moser/03-darb-topology.md
source_hash: "abeef112"
translator: agent
reviewed_by: ""
---

Mỗi đa tạp đều có một mêtric. Không phải đa tạp nào cũng có một dạng symplectic. Số chiều phải chẵn, và phải có một định hướng. Trên một đa tạp đóng còn có thêm một điều kiện, và nó đến từ định lý Stokes.

## Các lũy thừa của lớp

::: theorem thm:darb-cohomology (Các lũy thừa của lớp của dạng) {lean="none: the statement uses de Rham cohomology of manifolds, which Mathlib does not have"}
Cho $(M, \omega)$ là một đa tạp symplectic đóng có số chiều $2n$. Khi đó $\omega^k$ không khớp với $k = 0, 1, \dots, n$. Vậy $[\omega]^k \ne 0$ trong $H^{2k}(M)$, và $b_{2k}(M) \ge 1$.
:::

::: proof
Với $k = 0$, dạng $\omega^0$ là hàm hằng $1$, khác $0$ vì $M$ khác rỗng. Cho $1 \le k \le n$ và giả sử $\omega^k = d\beta$. Vì $d\omega = 0$,
$$ d(\beta \wedge \omega^{n-k}) = d\beta \wedge \omega^{n-k} = \omega^n . $$
Vậy $\int_M \omega^n = 0$ theo @prop:stk-exact-zero. Nhưng $\omega^n$ là một dạng thể tích dương đối với định hướng mà nó xác định, nên tích phân của nó dương (@thm:stk-integral-well-defined). Đây là một mâu thuẫn.
:::

::: corollary cor:darb-no-sphere (Các đa tạp không có dạng symplectic) {lean="none: the statement uses symplectic forms on manifolds, which Mathlib does not have"}
1. Dạng symplectic của một đa tạp đóng có số chiều dương không bao giờ khớp.
2. Với $n \ge 1$, mặt cầu $S^{2n}$ chỉ có dạng symplectic khi $n = 1$.
3. Tích $S^1 \times S^3$ không có dạng symplectic nào.
4. Một đa tạp symplectic khớp, chẳng hạn $\mathbb{R}^{2n}$ hoặc $T^*Q$, không chứa đa tạp con symplectic đóng nào có số chiều dương.
:::

::: proof
Phần 1 là trường hợp $k = 1$ của @thm:darb-cohomology. Với phần 2, dạng diện tích của $S^2$ là symplectic, và $H^2(S^{2n}) = 0$ với $n \ge 2$ theo @thm:drc-spheres. Với phần 3, viết $S^1 = I \cup I'$ với hai cung mở mà giao của chúng gồm hai cung. Cho $U = I \times S^3$ và $V = I' \times S^3$. Các tập $U$ và $V$ tương đương đồng luân với $S^3$, và $U \cap V$ tương đương đồng luân với hai bản sao của $S^3$. Dãy của @thm:drc-mayer-vietoris chứa
$$ H^1(U \cap V) \to H^2(S^1 \times S^3) \to H^2(U) \oplus H^2(V) . $$
Các nhóm ở hai đầu bằng $0$ theo @thm:drc-spheres và @thm:drc-homotopy-invariance, nên nhóm ở giữa bằng $0$. Với phần 4, hạn chế của $d\beta$ trên một đa tạp con lại khớp, và phần 1 áp dụng được.
:::

::: example ex:darb-s2xs2 (Hai mặt cầu)
Cho $\sigma$ là dạng diện tích của mặt cầu đơn vị, và cho $A$ và $B$ là các lớp của $\frac{1}{4\pi}\pi_1^*\sigma$ và $\frac{1}{4\pi}\pi_2^*\sigma$ trên $M = S^2 \times S^2$. Ta khẳng định rằng $A$ và $B$ là một cơ sở của $H^2(M)$. Chúng độc lập: trên $S^2 \times \{ y \}$ các tích phân của $A$ và $B$ là $1$ và $0$, và trên $\{ x \} \times S^2$ chúng là $0$ và $1$.

Còn phải chứng minh $b_2(M) \le 2$. Phủ nhân tử thứ nhất bằng hai đĩa mở mà giao của chúng là một hình vành khăn. Điều này cho $U$ và $V$, cả hai tương đương đồng luân với $S^2$, và $U \cap V$ tương đương đồng luân với $S^1 \times S^2$. Theo dãy Mayer-Vietoris, $b_2(M)$ nhiều nhất là $b_1(S^1 \times S^2)$ cộng với số chiều của hạt nhân của $H^2(U) \oplus H^2(V) \to H^2(U \cap V)$. Hạt nhân có số chiều $1$, vì $\sigma$ có tích phân khác không trên một mặt cầu trong $U \cap V$. Cùng dãy đó, dùng với hai cung của $S^1$, cho $b_1(S^1 \times S^2) = 1$, vì $H^1(S^2) = 0$ và các không gian đều liên thông trừ giao, vốn có hai phần. Vậy $b_2(M) = 2$.

Vì $\sigma \wedge \sigma = 0$, ta có $A^2 = B^2 = 0$, và
$$ (xA + yB)^2 = 2xy\,AB , \quad \int_M AB = 1 . $$
Vậy các lớp có bình phương $0$ là các bội của $A$ và các bội của $B$. Dạng $\frac{1}{4\pi}(a\sigma \oplus b\sigma)$ có lớp $aA + bB$. Hai nhân tử có các diện tích $a$ và $b$, và với $a, b > 0$ dạng này là symplectic. Thể tích $\int \omega^2/2$ của nó là $ab$. Trong @exr:darb-s2xs2-areas, hai đường thẳng gồm các lớp có bình phương $0$ cho thấy $a$ và $b$ là các bất biến, sai khác thứ tự. Vậy với các thể tích bằng nhau, các dạng vẫn có thể khác nhau.
:::

Điều kiện của định lý không phải là điều kiện đủ. Cho $M$ là tổng liên thông của ba bản sao của $\mathbb{C}P^2$. Nó là một $4$-đa tạp đóng có một lớp $a$ với $a^2 > 0$. Nó không có dạng symplectic nào. Sự kiện này được phát biểu ở đây mà không chứng minh. Taubes đã chứng tỏ nó bằng các phương trình của Seiberg và Witten [@taubes1994], và [@cannasdasilva2001, Lecture 17] cho biết bối cảnh. Các phương pháp của chương này không đủ cho việc đó.

Khi không có tính compact thì không có điều kiện như thế trên lớp: dạng của $\mathbb{R}^{2n}$ là khớp.

## Đa tạp của Kodaira và Thurston

Một đa tạp con phức của $\mathbb{C}P^n$ có một dạng symplectic, và tôpô của nó là đặc biệt. Một đa tạp symplectic đóng có thể thuộc một loại khác. Ví dụ đầu tiên là một thương của $\mathbb{R}^4$.

Dùng các tọa độ $(x, y, z, t)$ trên $\mathbb{R}^4$. Với các số nguyên $a, b, c, d$, cho
$$ \gamma_{a,b,c,d}(x, y, z, t) = (x + a,\; y + b,\; z + ay + c,\; t + d) . $$ {#eq:darb-kt-group}
Hai ánh xạ như thế hợp với nhau theo quy tắc
$$ \gamma_{a',b',c',d'} \circ \gamma_{a,b,c,d} = \gamma_{a+a',\, b+b',\, c+c'+a'b,\, d+d'} . $$ {#eq:darb-kt-product}
Vậy các ánh xạ này tạo thành một nhóm $\Gamma$. Nhóm này không giao hoán: $\gamma_{1,0,0,0} \circ \gamma_{0,1,0,0} = \gamma_{1,1,1,0}$, còn thứ tự kia cho $\gamma_{1,1,0,0}$. Thương $M_{\mathrm{KT}} = \mathbb{R}^4/\Gamma$ là **đa tạp Kodaira-Thurston**.

::: proposition prop:darb-kodaira-thurston (Đa tạp Kodaira-Thurston) {lean="none: Mathlib has no symplectic manifolds and no de Rham cohomology"}
$M_{\mathrm{KT}}$ là một đa tạp đóng liên thông có số chiều $4$. Các dạng
$$ e_1 = dt , \quad e_2 = dx , \quad e_3 = dy , \quad e_4 = dz - x\,dy $$ {#eq:darb-kt-forms}
của $\mathbb{R}^4$ đến từ các dạng trên $M_{\mathrm{KT}}$, và $de_4 = -e_2 \wedge e_3$. Dạng $\omega = e_1 \wedge e_2 + e_3 \wedge e_4$ là symplectic. Số Betti thứ nhất của $M_{\mathrm{KT}}$ là $3$.
:::

::: proof
*Thương.* Cho $p \in \mathbb{R}^4$, và cho $W$ là khối lập phương mở có tâm $p$ và cạnh $\frac12$. Nếu $\gamma_{a,b,c,d}(W)$ gặp $W$, thì các số nguyên $a$, $b$ và $d$ bằng $0$. Khi đó $\gamma_{0,0,c,0}$ là phép tịnh tiến theo $z$ một đoạn $c$, nên $c = 0$. Vậy phép chiếu $\pi \colon \mathbb{R}^4 \to M_{\mathrm{KT}}$ là đơn ánh trên $W$. Các ánh xạ ngược của những phép chiếu này là các bản đồ của $M_{\mathrm{KT}}$, và các phép đổi bản đồ, một cách địa phương, là các phần tử của $\Gamma$. Ta kiểm tra điều kiện cuối của @thm:smf-chart-lemma. Cho $p$ và $p'$ nằm trong các quỹ đạo khác nhau, và cho $K$ là một hình cầu đóng chứa cả hai trong phần trong của nó. Nếu $\gamma(K)$ gặp $K$, thì $a$, $b$ và $d$ bị chặn, và khi đó $c$ cũng bị chặn. Vậy điều này chỉ xảy ra với hữu hạn $\gamma$. Với mỗi ánh xạ trong số đó, $\gamma(p) \ne p'$, nên các khối lập phương nhỏ quanh $p$ và $p'$ có các quỹ đạo rời nhau. Vậy $M_{\mathrm{KT}}$ là một đa tạp trơn và $\pi$ là một vi phôi địa phương. Mỗi quỹ đạo gặp khối lập phương $[0, 1]^4$: chọn $a$, $b$ và $d$ trước, rồi chọn $c$. Vậy $M_{\mathrm{KT}} = \pi([0, 1]^4)$ là compact và liên thông.

*Các dạng.* Các ánh xạ của $\Gamma$ giữ nguyên $dt$, $dx$ và $dy$. Chúng gửi $dz - x\,dy$ tới $d(z + ay) - (x + a)\,dy = dz - x\,dy$. Vậy bốn dạng này đi xuống thương. Đạo hàm của dạng cuối là $-dx \wedge dy$. Dạng $\omega$ là đóng, vì
$$ d(e_3 \wedge e_4) = -e_3 \wedge de_4 = e_3 \wedge e_2 \wedge e_3 = 0 . $$
Thật ra $\omega = dt \wedge dx + dy \wedge dz$ trên $\mathbb{R}^4$, nên nó không suy biến.

*Số Betti.* Cho $\alpha$ là một $1$-dạng đóng trên $M_{\mathrm{KT}}$. Khi đó $\pi^*\alpha = df$ với một hàm $f$ trên $\mathbb{R}^4$ theo @thm:drc-poincare-lemma. Với $\gamma \in \Gamma$ ta có $d(f \circ \gamma) = \gamma^*\pi^*\alpha = df$, nên $f \circ \gamma - f$ là một hằng số $h(\gamma)$. Từ $f \circ \gamma' \circ \gamma - f = (f \circ \gamma' - f) \circ \gamma + (f \circ \gamma - f)$ ta thấy $h \colon \Gamma \to \mathbb{R}$ là một đồng cấu. Dạng $\alpha$ khớp khi và chỉ khi $h = 0$, vì khi đó $f$ đến từ một hàm trên $M_{\mathrm{KT}}$. Vậy $[\alpha] \mapsto h$ là một ánh xạ tuyến tính từ $H^1(M_{\mathrm{KT}})$ đến không gian các đồng cấu $\Gamma \to \mathbb{R}$, và nó đơn ánh. Theo @eq:darb-kt-product, $\gamma_{0,0,1,0}$ là hoán tử của $\gamma_{1,0,0,0}$ và $\gamma_{0,1,0,0}$, nên $h(\gamma_{0,0,1,0}) = 0$. Nhóm này được sinh bởi phần tử đó và ba phần tử khác, với $a = 1$, $b = 1$ hoặc $d = 1$ và các số không ở những chỗ còn lại. Vậy $h$ được cho bởi ba số. Các dạng $dx$, $dy$ và $dt$ cho các bộ ba $(1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$. Vậy số chiều là $3$.
:::

Biến $t$ là một nhân tử $S^1$ của $M_{\mathrm{KT}}$. @fig:darb-heisenberg cho thấy nhân tử kia, có số chiều $3$.

::: figure fig:darb-heisenberg {fig=g16-darb-heisenberg width=0.95}
Đa tạp Kodaira-Thurston bỏ đi nhân tử $t$. Các mặt đối diện của khối lập phương được dán với nhau. Các mặt $y = 0, 1$ và các mặt $z = 0, 1$ được dán bằng một phép tịnh tiến. Mặt $x = 0$ được dán với mặt $x = 1$ bởi $(y, z) \mapsto (y, z + y)$. Vậy một đường nằm ngang trên mặt bên trái đi tới một đường có hệ số góc $1$ trên mặt bên phải, lấy modulo $1$.
:::

::: example ex:darb-kt-group (Số Betti từ nhóm)
Theo @thm:covr-orbit, nhóm cơ bản của $M_{\mathrm{KT}}$ là $\Gamma$. Từ @eq:darb-kt-product, hoán tử của $\gamma_{a,b,c,d}$ và $\gamma_{a',b',c',d'}$ là $\gamma_{0,0,ab'-a'b,0}$. Vậy nhóm con hoán tử gồm các ánh xạ $\gamma_{0,0,c,0}$, và thương $\Gamma/[\Gamma, \Gamma]$ là $\mathbb{Z}^3$ với các tọa độ $a$, $b$ và $d$. Hạng của nó lại là $3$. Để so sánh, xuyến $T^4$ có nhóm $\mathbb{Z}^4$ và $b_1 = 4$. Một cách đếm khác là dùng các dạng bất biến. Trong các tổ hợp của $e_1, \dots, e_4$, các tổ hợp đóng là các tổ hợp không có $e_4$, và không tổ hợp nào khác $0$ là khớp.
:::

Chương 9 định nghĩa các đa tạp Kähler. Đó là các đa tạp phức có một dạng symplectic phù hợp với cấu trúc phức, và các đa tạp con phức của $\mathbb{C}P^n$ là các ví dụ. Chương đó phát biểu rằng $b_1$ là chẵn với một đa tạp Kähler đóng. Vậy $M_{\mathrm{KT}}$ không có dạng Kähler nào. Thurston tìm ra điều này năm 1976 [@thurston1976], và đó là đa tạp symplectic đóng đầu tiên mà người ta biết là không có dạng Kähler nào [@cannasdasilva2001, Lecture 17].

Còn nhiều đa tạp khác nữa. Mỗi nhóm có trình bày hữu hạn là nhóm cơ bản của một đa tạp symplectic đóng có số chiều $4$. Định lý này của Gompf [@gompf1995] được phát biểu ở đây mà không chứng minh. Nó nói rằng không danh sách nào xếp các $4$-đa tạp symplectic đóng theo nhóm của chúng có thể ngắn.

::: check chk:darb-topology
1. $S^2 \times S^4$ có thỏa mãn điều kiện $[\omega]^k \ne 0$ với một $2$-dạng đóng $\omega$ nào đó không? Dùng $b_2 = 1$.
2. Tính $\omega \wedge \omega$ với dạng của @prop:darb-kodaira-thurston.
3. Chứng minh của @thm:darb-cohomology dùng việc $M$ không có biên ở đâu?
:::
