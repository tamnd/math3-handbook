---
title: "Bài tập"
source: content/F10-topos-theory/09-cohen-topos/exercises.md
source_hash: "43d8eb9e"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $\gamma = g(\hat{b})$ là một tập generic của topos Cohen của $B$, như trong @sec:cotp-generic, trừ khi bài tập nói khác.

::: exercise exr:cotp-first-three {level=1}
Tìm các điều kiện cưỡng bức $\hat{0} \in \gamma \wedge \hat{1} \in \gamma \wedge \hat{2} \in \gamma$, và các điều kiện cưỡng bức phủ định của nó.
:::

::: exercise exr:cotp-common-part {level=1}
Hãy nêu hai điều kiện không tương thích mà trùng nhau trên một phần chung khác rỗng. Chứng minh rằng hai điều kiện là tương thích khi và chỉ khi hợp của chúng là một hàm.
:::

::: exercise exr:cotp-two-element {level=1}
Đặt $2 = \{0, 1\}$, và gọi $P$ là một tập sắp thứ tự bộ phận khác rỗng. Chứng minh rằng $\hat{2} \cong \Omega$ trong $\mathsf{Sh}_{\neg\neg}(P)$.
:::

::: exercise exr:cotp-equality-truth {level=1}
Với $m, n \in \mathbb{N}$, hãy tìm tập các điều kiện cưỡng bức $\hat{m} = \hat{n}$. Với phần tử $x$ của @ex:cotp-glued, hãy tìm các điều kiện cưỡng bức $x = \hat{3}$.
:::

::: exercise exr:cotp-squares {level=2}
Chứng minh rằng mỗi điều kiện cưỡng bức $\forall m \; \exists n \; (m < n \wedge n \cdot n \in \gamma)$, nên $\gamma$ chứa vô hạn số chính phương. Ở đây $<$ và $\cdot$ được chuyển sang qua $L$.
:::

::: exercise exr:cotp-differs {level=2}
Lấy $A \subseteq \mathbb{N}$. Chứng minh rằng mỗi điều kiện cưỡng bức “có vô hạn $n$ với $n \in \gamma \Leftrightarrow \neg (n \in \hat{A})$”, tức là $\forall m \; \exists n \; \bigl( m < n \wedge (n \in \gamma \Leftrightarrow \neg (n \in \hat{A})) \bigr)$.
:::

::: exercise exr:cotp-seventeen {level=2}
Chứng minh rằng trong $17$ điều kiện, mỗi điều kiện có bốn vị trí, có hai điều kiện tương thích. Hãy nêu $16$ điều kiện, mỗi điều kiện có bốn vị trí, đôi một không tương thích.
:::

::: exercise exr:cotp-no-epi-reals {level=2}
Chứng minh rằng trong topos Cohen không có ánh xạ $\hat{\mathbb{N}} \to \hat{\mathbb{R}}$ nào là một toàn cấu.
:::

::: exercise exr:cotp-no-atom {level=2}
Chứng minh rằng đại số Boole $\operatorname{Sub}(1)$ của topos Cohen không có nguyên tử. Suy ra rằng không có siêu lọc nào của $\operatorname{Sub}(1)$ được sinh bởi một phần tử.
:::

::: exercise exr:cotp-principal {level=2}
Gọi $I$ là một tập, $i_0 \in I$, và $\mathcal{E} = \mathsf{Set}^I$. Gọi $\mathcal{F}$ là siêu lọc của các tập con của $I$ chứa $i_0$. Chứng minh rằng $\mathcal{E}_{\mathcal{F}}$ tương đương với $\mathsf{Set}$.
:::

::: exercise exr:cotp-keep-omega1 {level=3}
Trong topos làm sụp, chứng minh rằng không có ánh xạ $\hat{\mathbb{N}} \to \hat{\omega}_1$ nào là một toàn cấu. Vậy phép làm sụp giữ $\omega_1$ không đếm được theo nghĩa này.
:::

::: exercise exr:cotp-collapse-omega1 {level=3}
Gọi $Q = \operatorname{Fn}(\mathbb{N}, \omega_1)$ là tập các hàm bộ phận hữu hạn từ $\mathbb{N}$ vào $\omega_1$, sắp thứ tự theo phép bao hàm ngược. Chứng minh rằng trong $\mathsf{Sh}_{\neg\neg}(Q)$ có một toàn cấu $\hat{\mathbb{N}} \to \hat{\omega}_1$.
:::

::: exercise exr:cotp-not-boolean-quotient {level=3}
Gọi $\mathcal{E}$ là topos của các tập có một ánh xạ vào chính nó, tức là các tiền bó trên vị nhóm $\mathbb{N}$. Chứng minh rằng $\operatorname{Sub}(1) = \{0, 1\}$, nên $\{1\}$ là một siêu lọc, và rằng $\mathcal{E}_{\{1\}}$ không có đủ phần tử toàn cục. Giả thiết nào của @thm:cotp-well-pointed không thỏa mãn?
:::

::: exercise exr:cotp-lean-antichain {level=3 lean=true}
Trong Lean với Mathlib, hãy mô hình hóa một điều kiện trên một kiểu hữu hạn `α` như một cặp gồm một `Finset α` và một hàm `α → Bool`. Chứng minh phần 1 của @lem:cotp-ccc: một tập hữu hạn các điều kiện đôi một không tương thích, mỗi điều kiện có đúng `n` vị trí, có nhiều nhất `2 ^ n` phần tử.
:::

::: exercise exr:cotp-symmetry {level=4 source=bell2005}
Lấy $b_1 \neq b_2$ trong $B$, và gọi $\phi(u, v)$ là một công thức với $u, v \colon P\hat{\mathbb{N}}$ mà các ký hiệu khác của nó là các ánh xạ $L(f)$ và các vật con $L(R)$. Chứng minh rằng không điều kiện nào cưỡng bức $\forall u \, \bigl( \phi(u, g(\hat{b}_1)) \Leftrightarrow u = g(\hat{b}_2) \bigr)$. Vậy $g(\hat{b}_2)$ không định nghĩa được từ $g(\hat{b}_1)$. Hãy làm theo bốn bước.

1. Cố định $m$, và gọi $\pi$ là phép đổi giá trị tại $(b_2, m)$ của mỗi điều kiện xác định tại đó. Chứng minh rằng $\pi$ là một tự đẳng cấu của tập sắp thứ tự bộ phận Cohen với $\pi \pi = 1$.
2. Chứng minh rằng $F \mapsto F \pi$ là một tự đẳng cấu $\pi^*$ của phạm trù $\mathsf{Sh}_{\neg\neg}(P)$. Gọi $\phi^*$ là công thức dùng các ảnh qua $\pi^*$ của các ký hiệu của $\phi$. Chứng minh rằng $p \Vdash \phi(x)$ khi và chỉ khi $\pi p \Vdash \phi^*(x)$.
3. Chứng minh rằng $\pi^*$ giữ nguyên các bó hằng cùng các ánh xạ $L(f)$ và các vật con $L(R)$ của chúng, và giữ nguyên $g(\hat{b})$ với $b \neq b_2$. Chứng minh rằng nó thay $g(\hat{b}_2)$ bằng một $\gamma'$ với $p \Vdash \hat{m} \in \gamma'$ khi và chỉ khi $p(b_2, m) = 0$.
4. Giả sử rằng $q$ cưỡng bức câu đó, và lấy $m$ sao cho $(b_2, m)$ nằm ngoài miền xác định của $q$. Hãy suy ra một mâu thuẫn tại $q \cup \{ (b_2, m) \mapsto 1 \}$.
:::
