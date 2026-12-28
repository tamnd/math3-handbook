---
title: "Bài tập"
source: content/F9-forcing/06-independence-of-ch/exercises.md
source_hash: "0dc46deb"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $M$ là một mô hình bắc cầu đếm được của ZFC.

::: exercise exr:cnch-chain {level=1}
Tìm một hệ Δ gồm ba thành viên trong số các tập $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$, $\{4, 5\}$, $\{5, 6\}$, $\{6, 7\}$, $\{7, 8\}$. Lõi của nó có thể khác rỗng không? Một hệ Δ trong họ này có thể có bao nhiêu thành viên?
:::

::: exercise exr:cnch-countable-family {level=1}
1. Chỉ ra rằng trong họ $\{0\}, \{0, 1\}, \{0, 1, 2\}, \dots$ không có hệ Δ nào gồm ba thành viên, và do đó không có hệ Δ vô hạn nào.
2. Cho $n \in \omega$, và cho $(A_i)_{i \in I}$ là một họ vô hạn các tập có nhiều nhất là $n$ phần tử. Chỉ ra rằng có một tập vô hạn $J \subseteq I$ sao cho $(A_i)_{i \in J}$ là một hệ Δ. Chứng minh của bạn dùng chặn $n$ ở đâu?
:::

::: exercise exr:cnch-collapse-antichain {level=1}
Tìm một phản xích có lực lượng $\aleph_1$ trong $\operatorname{Fn}(\omega, \omega_1)$. Sau đó tìm một phản xích *tối đại* có lực lượng này mà trong đó mỗi điều kiện có đúng hai phần tử. Vì sao không có phản xích nào có lực lượng $\aleph_2$?
:::

::: exercise exr:cnch-aleph-three {level=1}
Giả sử GCH đúng trong $M$, và cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\omega_3^M \times \omega, 2)$ đối với $M$. Giá trị của $2^{\aleph_0}$ trong $M[G]$ là bao nhiêu? Trong $M[G]$, có bao nhiêu số thực thuộc $M$, và có bao nhiêu số thực không thuộc $M$?
:::

::: exercise exr:cnch-power-omega-one {level=2}
Giả sử GCH đúng trong $M$, và cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\omega_2^M \times \omega, 2)$ đối với $M$. Chỉ ra rằng $2^{\aleph_1} = \aleph_2$ đúng trong $M[G]$. Vậy trong $M[G]$, hai tập $\omega$ và $\omega_1$ có số tập con bằng nhau. Giá trị của $2^{\aleph_2}$ trong $M[G]$ là bao nhiêu?
:::

::: exercise exr:cnch-aleph-omega-rows {level=2}
Cho $\kappa$ là một bản số vô hạn của $M$, và cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\kappa \times \omega, 2)$ đối với $M$. Không có giả thiết nào khác.

1. Chỉ ra rằng $2^{\aleph_0}$ của $M[G]$ là bản số mà $M$ gọi là $\kappa^{\aleph_0}$.
2. Cho $2^{\aleph_0} = \aleph_{\omega + 5}$ trong $M$, và đặt $\kappa = \omega_\omega^M$. Giá trị của $2^{\aleph_0}$ trong $M[G]$ là bao nhiêu?
:::

::: exercise exr:cnch-perfect-set {level=2}
Cho $c$ là một số thực Cohen trên $M$. Một cây $T \subseteq 2^{< \omega}$ là *hoàn hảo* nếu nó khác rỗng và mỗi phần tử của $T$ có hai mở rộng không tương thích trong $T$. Chỉ ra rằng $M[c]$ chứa một cây hoàn hảo $T$ sao cho mỗi $x \in [T]$ là một số thực Cohen trên $M$.
:::

::: exercise exr:cnch-null-sets {level=2}
Cho $c$ là một số thực Cohen trên $M$.

1. Chỉ ra rằng $c$ không thuộc tập đóng nào có độ đo không và có mã trong $M$: nếu $T \in M$ là một cây và $[T]$ có độ đo không, thì $c \notin [T]$.
2. Tìm một tập $H$ có độ đo không với $c \in H$ và có mã trong $M$. Mã này là một dãy thuộc $M$, và mỗi số hạng của nó là một dãy các từ hữu hạn $s$. Nó cho biết những tập $N_s$ nào phủ $H$.
:::

::: exercise exr:cnch-ch-stays {level=2}
Cho $c$ là một số thực Cohen trên $M$. Chỉ ra rằng $2^{\aleph_0}$ là cùng một bản số trong $M$ và trong $M[c]$. Vậy nếu CH đúng trong $M$, thì CH đúng trong $M[c]$. Trong trường hợp này, chỉ ra rằng $M[c]$ có một tập số thực có lực lượng $2^{\aleph_0}$ và có độ đo không, chứa mọi số thực của $M$.
:::

::: exercise exr:cnch-stationary {level=2}
Cho $\mathbb{P}$ có ccc trong $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$.

1. Cho $C \in M[G]$ là một tập club trong $\omega_1$. Chỉ ra rằng có một tập club $D \in M$ trong $\omega_1$ với $D \subseteq C$.
2. Cho $S \in M$ là một tập con dừng của $\omega_1$ trong $M$. Chỉ ra rằng $S$ là một tập dừng trong $M[G]$.
:::

::: exercise exr:cnch-diamond {level=2}
Đặt $\mathbb{P} = \operatorname{Fn}(\omega_1, 2, \omega_1)^M$, cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$, và đặt $g = \bigcup G$. Với $\alpha < \omega_1$, đặt $A_\alpha = \{\xi < \alpha : g(\alpha + \xi) = 1\}$. Chỉ ra rằng $(A_\alpha : \alpha < \omega_1)$ là một dãy kim cương trong $M[G]$. Vậy $\Diamond$ đúng trong $M[G]$, và theo @thm:gchl-suslin-tree có một cây Suslin trong $M[G]$.
:::

::: exercise exr:cnch-no-list {level=2}
Cho $N$ và $A = \{a_n : n \in \omega\}$ như trong @sec:cnch-symmetric.

1. Chỉ ra trực tiếp rằng tên $\dot{\ell}$ trong @ex:cnch-list-name không có giá. Vì sao điều này chưa chứng minh được rằng danh sách $n \mapsto a_n$ không thuộc $N$?
2. Chỉ ra rằng $A \in N$, và mỗi hàm $f: \omega \to A$ thuộc $N$ có tập giá trị hữu hạn.
3. Chỉ ra rằng trong $N$, tập $A$ không là hợp của một dãy $(F_n)_{n \in \omega}$ các tập hữu hạn.
:::

::: exercise exr:cnch-continuity {level=3}
Chỉ ra rằng trong $N$ có một điểm $b \in \mathbb{R}$ và một hàm $f: \mathbb{R} \to \mathbb{R}$ với hai tính chất sau: $f(x_n) \to f(b)$ với mỗi dãy có $x_n \to b$, và $f$ không liên tục tại $b$. Người ta thường chứng minh rằng điều này không thể xảy ra. Chứng minh đó dùng tiên đề chọn ở đâu?
:::

::: exercise exr:cnch-one-real {level=3}
Cho $\kappa$ là một bản số vô hạn của $M$, và cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\kappa \times \omega, 2)$ đối với $M$. Chỉ ra rằng mỗi $x \subseteq \omega$ thuộc $M[G]$ đều thuộc $M[c]$ với một số thực Cohen $c \in M[G]$ nào đó trên $M$.
:::

::: exercise exr:cnch-aleph-omega-one {level=3}
Giả sử GCH đúng trong $M$, và đặt $\kappa = \omega_{\omega_1}^M$, tức là cận trên nhỏ nhất của các $\omega_\alpha^M$ với $\alpha < \omega_1^M$.

1. Chỉ ra trong $M$ rằng $\kappa^{\aleph_0} = \kappa$. Đừng dùng @prop:cof-gch-powers cho $\kappa$. Hãy tự hỏi tập giá trị của một hàm $\omega \to \kappa$ có thể nằm ở đâu.
2. Từ đó suy ra rằng nếu ZF phi mâu thuẫn, thì ZFC cùng với $2^{\aleph_0} = \aleph_{\omega_1}$ phi mâu thuẫn. Vậy continuum có thể là một bản số kỳ dị.
3. Chỉ ra rằng $2^{\aleph_1} = \aleph_{\omega_1 + 1}$ đúng trong $M[G]$, với $G$ generic trên $\operatorname{Fn}(\kappa \times \omega, 2)$.
:::

::: exercise exr:cnch-linear-order {level=4 source=halpernlevy1971}
Halpern và Lévy chứng minh rằng trong $N$ mỗi đại số Boole có một ideal nguyên tố. Chứng minh của họ dài, và ta không trình bày chứng minh đó ở đây. Trong ZF, định lý ideal nguyên tố kéo theo rằng mỗi tập có một thứ tự tuyến tính. Bài tập này chứng minh trực tiếp phát biểu cuối cùng cho $N$. Ta dùng các ký hiệu của @sec:cnch-symmetric. Với một tập hữu hạn $E \subseteq \omega$, cho $p \restriction E$ là phần của điều kiện $p$ ở các hàng thuộc $E$.

1. Cho $E$ là một giá của mọi tên trong $\bar{\tau}$. Chỉ ra rằng $p \Vdash_N \varphi(\bar{\tau})$ kéo theo $p \restriction E \Vdash_N \varphi(\bar{\tau})$.
2. Cho $x \in N$ là giá trị của một tên thuộc $\mathrm{HS}$ có giá $E_1$, và cũng là giá trị của một tên thuộc $\mathrm{HS}$ có giá $E_2$. Chỉ ra rằng $x$ là giá trị của một tên thuộc $\mathrm{HS}$ có giá $E_1 \cap E_2$. Vậy có một tập hữu hạn nhỏ nhất $e(x)$ là giá của một tên của $x$.
3. Cho $X \in N$. Tìm một số thứ tự $\alpha$ và một hàm $K \in N$ với hai tính chất. Các đối số của $K$ là các cặp $(s, \xi)$, trong đó $s$ là một dãy hữu hạn các phần tử khác nhau của $A$ và $\xi < \alpha$. Với mỗi $x \in X$ và mỗi giá $E$ của một tên của $x$, có một đối số $(s, \xi)$ với $K(s, \xi) = x$ sao cho các số hạng của $s$ là các hàng $a_n$ với $n \in E$.
4. Chỉ ra rằng trong $N$ có một đơn ánh từ $X$ vào $A^{< \omega} \times \alpha$, trong đó $A^{< \omega}$ là tập các dãy hữu hạn trong $A$. Từ đó suy ra rằng $X$ có một thứ tự tuyến tính trong $N$.
5. Vì sao điều này không mâu thuẫn với @thm:cnch-no-choice?
:::

::: exercise exr:cnch-largest {level=2 compute=true}
Dùng gói `examples/F9/cohen`, hoặc viết chương trình của riêng bạn.

1. Tìm số phần tử của một họ lớn nhất gồm các cặp mà không có hệ Δ nào gồm ba thành viên, trên $3, 4, 5, 6$ và $7$ điểm, và làm như vậy cho các bộ ba trên $4$, $5$ và $6$ điểm.
2. Với các bộ ba trên $6$ điểm, số này nhỏ hơn $20$. Giải thích vì sao. Sau đó kiểm tra họ gồm $20$ bộ ba trong @ex:cnch-twenty, và kiểm tra rằng mỗi bộ ba khác trên $12$ điểm của họ này tạo thành một hệ Δ cùng với hai thành viên của họ.
:::

::: exercise exr:cnch-lean {level=2 lean=true}
Chứng minh trong Lean bổ đề hệ Δ hữu hạn cho các cặp: nếu `F : Finset (Finset ℕ)` có ít nhất là bảy thành viên và mỗi thành viên có hai phần tử, thì `F` có ba thành viên khác nhau `A`, `B`, `C` với `A ∩ B = A ∩ C` và `A ∩ B = B ∩ C`. Hãy đi theo chứng minh ở đầu @sec:cnch-delta-system.
:::

## Cùng trao đổi

- *Giải thích cho một người bạn.* Một tập đếm được $M[G]$ chứa “$\aleph_2$ số thực”. Giải thích phát biểu này nói gì, mà không dùng từ “forcing”.
- CH bây giờ đã được giải quyết, còn để ngỏ, hay là một câu hỏi tồi? Hãy thu thập một lập luận cho mỗi câu trả lời.
- *Dạy lại.* Viết hai số khác nhau từ $1$ đến $6$ lên mỗi tấm thẻ, và không có hai thẻ nào giống nhau. Cần bao nhiêu thẻ để chắc chắn có ba thẻ có chung một số hoặc đôi một rời nhau? Hãy để cả nhóm tìm ra hai tam giác.
- Dự án: vẽ một bảng có $4$ hàng và $20$ cột. Điền vào bảng bằng cách tung đồng xu, và với mỗi cặp hàng, đánh dấu cột đầu tiên có sự khác nhau. Bạn cần bao nhiêu ô của bảng để thấy rằng mọi hàng đều khác nhau?
