---
title: "Khi J đến từ các tọa độ"
source: content/G16-symplectic-geometry/09-holomorphic-curves/03-jhol-integrable.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Cấu trúc $J_0$ là hằng trong các tọa độ của $\mathbb{C}^n$. Trên một đa tạp, một cấu trúc $J$ được cho tại mỗi điểm, và ta có thể hỏi liệu có các tọa độ nào làm cho nó thành hằng hay không. Mêtric có một câu hỏi tương tự, và ở đó câu trả lời là độ cong. Ở đây câu trả lời cũng là một tensor, và nó chỉ dùng các đạo hàm cấp một của $J$.

## Bản đồ phức

Một ánh xạ giữa các tập mở của $\mathbb{C}^n$ là *chỉnh hình* nếu nó trơn và đạo hàm của nó tại mỗi điểm giao hoán với $J_0$. Một *đa tạp phức* là một đa tạp với một tập bản đồ gồm các bản đồ vào $\mathbb{C}^n$ mà các phép đổi bản đồ là chỉnh hình. Các bản đồ này là các *bản đồ phức* của nó. Trong mỗi bản đồ đó ta có cấu trúc hằng $J_0$. Đạo hàm của một phép đổi bản đồ giao hoán với $J_0$, nên các cấu trúc này ghép lại với nhau thành một cấu trúc hầu phức trên $M$. Ta nói rằng $J$ *đến từ các bản đồ phức*, hay nó *khả tích*.

Với các trường vectơ $X$ và $Y$, móc $[X, Y]$ là trường vectơ của G4. Xem như một phép đạo hàm, nó là $f \mapsto X(Yf) - Y(Xf)$, nên $[fX, Y] = f[X, Y] - (Yf)X$.

::: definition def:jhol-nijenhuis (Tensor Nijenhuis) {lean="none: Mathlib has no almost complex structures on manifolds"}
Cho $J$ là một cấu trúc hầu phức trên $M$. **Tensor Nijenhuis** của nó là ánh xạ
$$ N_J(X, Y) = [JX, JY] - J[JX, Y] - J[X, JY] - [X, Y] $$ {#eq:jhol-nijenhuis}
trên các cặp trường vectơ $X$, $Y$.
:::

::: proposition prop:jhol-nijenhuis (Các tính chất của tensor Nijenhuis) {lean="none: Mathlib has no almost complex structures on manifolds"}
1. Giá trị của $N_J(X, Y)$ tại một điểm chỉ phụ thuộc vào các giá trị của $X$ và $Y$ tại điểm này. Ánh xạ là song tuyến tính, và $N_J(Y, X) = -N_J(X, Y)$.
2. Nếu $J$ đến từ các bản đồ phức thì $N_J = 0$.
3. Nếu $M$ có số chiều $2$ thì $N_J = 0$.
:::

::: proof
*Phần 1.* Móc là phản đối xứng. Phép đổi chỗ $X$ và $Y$ đổi chỗ hai số hạng ở giữa, nên $N_J(Y, X) = -N_J(X, Y)$. Ánh xạ cộng tính theo từng đối số. Cho $f$ là một hàm. Khi đó
$$ N_J(fX, Y) = f\,N_J(X, Y) - (JYf)\,JX + (Yf)\,J^2X + (JYf)\,JX + (Yf)\,X . $$ {#eq:jhol-tensorial}
Bốn số hạng thêm đến từ bốn móc theo thứ tự này, và chúng triệt tiêu nhau vì $J^2X = -X$. Vậy $N_J(fX, Y) = fN_J(X, Y)$, và theo tính phản đối xứng, điều tương tự đúng với $Y$. Ở gần một điểm $x$, viết $X = \sum_i a_iE_i$ và $Y = \sum_j b_jE_j$ trong một khung địa phương. Khi đó $N_J(X, Y) = \sum_{i,j} a_ib_jN_J(E_i, E_j)$, và tại $x$ chỉ các số $a_i(x)$ và $b_j(x)$ là quan trọng. Ta có thể thay đổi các trường ở xa $x$ bằng một hàm bằng $1$ ở gần $x$, nên một khung địa phương là đủ.

*Phần 2.* Trong một bản đồ phức, các trường tọa độ có ma trận hằng $J_0$. Vậy $\partial_i$ và $J\partial_i$ có hệ số hằng, và mọi móc của các trường như vậy bằng $0$. Theo phần 1, tensor bằng $0$.

*Phần 3.* Cho $X(x) \ne 0$. Khi đó $X$ và $JX$ là một cơ sở của mặt phẳng $T_xM$, và theo phần 1 chỉ cần tính
$$ N_J(X, JX) = [JX, -X] - J[JX, JX] - J[X, -X] - [X, JX] = [X, JX] - [X, JX] = 0 . $$
:::

Chiều đảo của phần 2 đúng. Nếu $J$ trơn và $N_J = 0$ thì $J$ đến từ các bản đồ phức. Đây là định lý của Newlander và Nirenberg [@newlandernirenberg1957]. Nó *được phát biểu* ở đây, như trong [@wendl2010, Theorem 2.4]. Cùng với phần 3, suy ra rằng mỗi cấu trúc hầu phức trên một mặt đều đến từ các bản đồ phức.

::: example ex:jhol-not-integrable (Một cấu trúc không có bản đồ phức)
Trên $\mathbb{R}^4$ với các tọa độ $(t, x, y, z)$, lấy khung
$$ E_1 = \partial_t , \quad E_2 = \partial_x , \quad E_3 = \partial_y + x\,\partial_z , \quad E_4 = \partial_z . $$ {#eq:jhol-kt-frame}
Móc duy nhất của hai trong số chúng mà khác $0$ là $[E_2, E_3] = E_4$, không kể thứ tự. Định nghĩa $J$ bởi $JE_1 = E_2$ và $JE_3 = E_4$, nên $JE_2 = -E_1$ và $JE_4 = -E_3$. Theo tọa độ, $J\partial_t = \partial_x$ và
$$ J\partial_y = x\,\partial_y + (1 + x^2)\,\partial_z , \qquad J\partial_z = -\partial_y - x\,\partial_z . $$
Ta tính $N_J(E_1, E_3) = [E_2, E_4] - J[E_2, E_3] - J[E_1, E_4] - [E_1, E_3] = -JE_4 = E_3$. Giá trị này khác $0$, nên không có bản đồ phức nào ở gần bất kỳ điểm nào.

Các dạng của đa tạp Kodaira-Thurston $M_{\mathrm{KT}}$ (@eq:darb-kt-forms) là khung đối ngẫu: $e_j(E_k)$ bằng $1$ với $j = k$ và bằng $0$ trong trường hợp còn lại. Vậy các $E_k$ và $J$ chuyển xuống $M_{\mathrm{KT}}$. Với $\omega = e_1 \wedge e_2 + e_3 \wedge e_4$, ta có $\omega(E_j, JE_k) = 1$ với $j = k$ và bằng $0$ trong trường hợp còn lại. Vậy $J$ tương thích với dạng symplectic của $M_{\mathrm{KT}}$, và nó không khả tích.
:::

## Đa tạp Kähler

::: definition def:jhol-kahler (Đa tạp Kähler) {lean="none: Mathlib has no Kähler manifolds"}
Một **đa tạp Kähler** là một đa tạp phức $M$ với một dạng symplectic $\omega$ tương thích với cấu trúc hầu phức của các bản đồ phức. Khi đó dạng $\omega$ là một *dạng Kähler*.
:::

Vậy một đa tạp Kähler có ba cấu trúc khớp với nhau: các tọa độ phức, một dạng symplectic và mêtric $g_J$. Không gian $\mathbb{C}^n$ với $\omega_0$ là một đa tạp Kähler, và thương $\mathbb{C}^n/\Lambda$ theo một dàn $\Lambda$ cũng vậy.

::: proposition prop:jhol-kahler-examples (Không gian xạ ảnh và các đa tạp con của nó) {lean="none: Mathlib has no Kähler manifolds"}
1. Không gian $\mathbb{C}P^n$ với $\omega_{\mathrm{FS}}$ là một đa tạp Kähler.
2. Cho $M$ là một đa tạp Kähler, và cho $Q$ là một đa tạp con phức, tức là một đa tạp con nhúng với một cấu trúc phức sao cho phép bao hàm là chỉnh hình. Khi đó $Q$ với hạn chế của $\omega$ là một đa tạp Kähler.
:::

::: proof
*Phần 1.* Cho $\pi$ là phép chiếu của mặt cầu đơn vị $S^{2n + 1}$ lên $\mathbb{C}P^n$, và cho $z \in S^{2n + 1}$. Cho $H_z$ là tập các vectơ $v \in \mathbb{C}^{n + 1}$ trực giao với $z$ và với $iz$. Đây là một không gian con phức. Ánh xạ $\pi$ là hạn chế của phép chiếu chỉnh hình $\mathbb{C}^{n + 1} \setminus \{0\} \to \mathbb{C}P^n$, và hạt nhân của đạo hàm của phép chiếu đó tại $z$ là $\mathbb{C}z$. Vậy $d\pi_z \colon H_z \to T\mathbb{C}P^n$ là một đẳng cấu giao hoán với $i$. Theo @prop:darb-fubini-study, nó kéo lùi $\omega_{\mathrm{FS}}$ thành $\omega_0$ trên $H_z$. Ở đó $\omega_0(v, iw) = \langle v, w\rangle$ là một tích trong.

*Phần 2.* Không gian tiếp xúc $T_xQ$ là một không gian con của $T_xM$ với $J(T_xQ) = T_xQ$. Hạn chế của $\omega$ là đóng, và $\omega(v, Jw)$ là một tích trong trên $T_xQ$, vì nó là hạn chế của một tích trong. Nói riêng, dạng hạn chế không suy biến.
:::

Vậy mỗi đường cong $z_1^d + z_2^d + z_3^d = 0$ của @ex:darb-curves là một đa tạp Kähler. Điều này cho nhiều đa tạp symplectic đóng, và ta có thể hỏi liệu còn có những đa tạp khác hay không. Một định lý của lý thuyết Hodge cho một phép thử. *Số Betti $b_1$ của một đa tạp Kähler đóng liên thông là chẵn.* Điều này *được phát biểu*, và nó đúng với mọi số Betti có chỉ số lẻ [@cannasdasilva2001, Lecture 17]. Theo @prop:darb-kodaira-thurston, $M_{\mathrm{KT}}$ có $b_1 = 3$. Vậy nó hoàn toàn không có dạng Kähler: không dạng symplectic nào trên nó tương thích với một cấu trúc khả tích. Đây là nhận xét của Thurston [@thurston1976].

Vì vậy một dạng symplectic, một cấu trúc phức và một mêtric có độ mạnh khác nhau. Mỗi đa tạp symplectic có một $J$ tương thích, theo @thm:jhol-compatible. Không phải lúc nào cũng chọn được một cấu trúc khả tích.

Ta cũng có thể bắt đầu với $J$ và hỏi về dạng. Trong số chiều $4$, Donaldson hỏi: nếu một cấu trúc $J$ trên một đa tạp đóng bị thuần hóa bởi một dạng symplectic nào đó, thì nó có cũng tương thích với một dạng symplectic nào đó không? Một bản thảo đề ngày 6 tháng 10 năm 2026 tuyên bố một chứng minh rằng câu trả lời là có [@openai2026cb]. Ta chưa kiểm tra nó, và nó chưa được bình duyệt khi ta viết những dòng này.

::: check chk:jhol-integrable
1. Tính $N_J(E_2, E_3)$ cho cấu trúc của @ex:jhol-not-integrable.
2. Tích của hai đa tạp Kähler có phải là một đa tạp Kähler không?
3. $S^1 \times S^3$ có thể là một đa tạp Kähler không?
:::
