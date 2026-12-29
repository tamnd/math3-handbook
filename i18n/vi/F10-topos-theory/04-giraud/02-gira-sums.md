---
title: "Các tổng"
source: content/F10-topos-theory/04-giraud/02-gira-sums.md
source_hash: "3c9dfb3e"
translator: agent
reviewed_by: ""
---

Trong các tập hợp, một ánh xạ $f \colon Y \to X_1 \sqcup X_2$ chia $Y$ thành hai phần $f^{-1}(X_1)$ và $f^{-1}(X_2)$, và $Y$ là tổng của chúng. Mục này phát biểu tính chất ấy cho một phạm trù bất kỳ có các tích thớ, và chứng minh nó cho các bó.

## Đối tích rời và ổn định

::: definition def:gira-disjoint (Đối tích rời và ổn định) {lean="none: Mathlib có phần thứ nhất dưới tên CategoryTheory.Limits.CoproductDisjoint, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một phạm trù có các tích thớ. Cho $(X_i)_{i \in I}$ là một họ các vật có một đối tích $X = \coprod_i X_i$ với các phép nhúng $\iota_i \colon X_i \to X$.

1. Đối tích là một **đối tích rời** nếu mỗi $\iota_i$ là một đơn cấu, và với mọi $i \neq j$ tích thớ của $\iota_i$ và $\iota_j$ là một vật đầu.
2. Đối tích là *ổn định qua kéo lùi* nếu điều sau đúng với mỗi ánh xạ $f \colon Y \to X$. Cho $Y_i = Y \times_X X_i$ là kéo lùi của $\iota_i$ theo $f$. Khi đó các phép chiếu $Y_i \to Y$ làm $Y$ thành một đối tích của họ $(Y_i)_{i \in I}$.

Phạm trù $\mathcal{E}$ có *các đối tích nhỏ rời và ổn định* nếu mỗi họ được đánh chỉ số bởi một tập có một đối tích với cả hai tính chất.
:::

Họ rỗng là một họ được đánh chỉ số bởi một tập. Đối tích của nó là một vật đầu $0$. Với họ này, phần 2 nói rằng mỗi vật $Y$ có một ánh xạ $Y \to 0$ thì là vật đầu. Một vật đầu có tính chất này được gọi là *ngặt*. Vậy mỗi ánh xạ $Y \to 0$ vào một vật đầu ngặt là một đẳng cấu, vì khi đó $Y$ và $0$ đều là vật đầu.

Trong $\mathsf{Set}$ đối tích là hợp rời. Các phép nhúng là đơn ánh, và hai phép nhúng khác nhau có tích thớ rỗng. Với $f \colon Y \to X$, kéo lùi $Y_i$ là $f^{-1}(X_i)$, và các tập này tạo thành một phân hoạch của $Y$. Vật đầu $\varnothing$ là ngặt, vì ánh xạ duy nhất vào $\varnothing$ có nguồn là $\varnothing$. @fig:gira-split cho thấy một ánh xạ vào một tổng của hai tập hợp.

::: figure fig:gira-split {fig=f10-gira-split width=0.85}
Một ánh xạ $f$ từ một tập $Y$ có bảy điểm vào tổng $X_1 \sqcup X_2$. Hai phần $f^{-1}(X_1)$ và $f^{-1}(X_2)$ của $Y$ được tô bóng. Mỗi điểm của $Y$ nằm trong đúng một phần. Chương trình kiểm tra rằng các phần là kéo lùi của hai phép nhúng theo $f$ và rằng chúng tạo thành một phân hoạch của $Y$.
:::

::: example ex:gira-ab-sum (Một tổng các nhóm abel không chia nguồn)
Trong $\mathsf{Ab}$ đối tích của $\mathbb{Z}$ với chính nó là $\mathbb{Z} \oplus \mathbb{Z}$, với $\iota_1(m) = (m, 0)$ và $\iota_2(n) = (0, n)$. Các phép nhúng là đơn cấu, và tích thớ của chúng là nhóm không, là vật đầu. Vậy đối tích này là rời.

Nó không ổn định. Cho $\delta(n) = (n, n)$ là đường chéo $\mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}$. Kéo lùi của $\iota_1$ theo $\delta$ là nhóm con gồm các $n$ sao cho $(n, n)$ nằm trong ảnh của $\iota_1$, và nhóm con này là $\{0\}$. Điều tương tự đúng cho $\iota_2$. Đối tích của hai kéo lùi là $0 \oplus 0 = 0$, và nó không phải là $\mathbb{Z}$. Vật đầu $0$ cũng không ngặt, vì ánh xạ $\mathbb{Z} \to 0$ không phải là một đẳng cấu.
:::

## Các tổng của các bó

::: proposition prop:gira-sums (Các tổng của các bó) {lean="none: Mathlib có trường hợp hữu hạn dưới dạng một thể hiện của CategoryTheory.FinitaryExtensive trong tệp Sites/LeftExact, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site. Khi đó $\mathsf{Sh}(\mathcal{C}, J)$ có các đối tích nhỏ rời và ổn định. Nói riêng, vật đầu của nó là ngặt.
:::

::: proof
Cho $(F_i)_{i \in I}$ là một họ các bó được đánh chỉ số bởi một tập. Cho $P$ là đối tích của họ này trong $\mathsf{PSh}(\mathcal{C})$, với các phép nhúng $\iota_i$. Theo phần 2 của @prop:shfs-limits-colimits, $\mathbf{a} P$ là đối tích trong các bó, với các phép nhúng $\mathbf{a} \iota_i$, sai khác các đẳng cấu $\mathbf{a} F_i \cong F_i$ của @thm:shfs-sheafification.

*Tính rời.* Tại mỗi giai đoạn, $P(c)$ là hợp rời của các tập $F_i(c)$. Vậy mỗi $\iota_i$ là đơn ánh, và với $i \neq j$ tích thớ của $\iota_i$ và $\iota_j$ là tiền bó rỗng $0$. Hàm tử $\mathbf{a}$ bảo toàn các tích thớ theo @thm:shfs-sheafification. Một ánh xạ $m$ là một đơn cấu khi và chỉ khi hai phép chiếu của tích thớ của $m$ với chính nó bằng nhau, nên $\mathbf{a}$ cũng bảo toàn các đơn cấu. Do đó mỗi $\mathbf{a} \iota_i$ là một đơn cấu. Tích thớ của $\mathbf{a} \iota_i$ và $\mathbf{a} \iota_j$ là $\mathbf{a} 0$. Đây là bó đầu, vì liên hợp trái $\mathbf{a}$ bảo toàn các đối giới hạn (@thm:adj-preserves-limits), và vật đầu là đối giới hạn của biểu đồ rỗng.

*Tính ổn định.* Đây là phần 3 của @prop:shfs-limits-colimits, áp dụng cho đối nón đối tích. Họ rỗng cũng là một họ nhỏ, nên bó đầu là ngặt.
:::

Chứng minh chỉ dùng việc $\mathbf{a}$ tồn tại và bảo toàn các giới hạn hữu hạn.

## Một ánh xạ vào một tổng chia nguồn của nó

Cho $\mathcal{E}$ có các đối tích rời và ổn định, và cho $f \colon Y \to X = X_1 \sqcup X_2$. Khi đó $Y$ là tổng của $Y_1 = Y \times_X X_1$ và $Y_2 = Y \times_X X_2$ theo tính ổn định. Hai phần gặp nhau trong một vật đầu. Tích thớ $Y_1 \times_Y Y_2$ có một ánh xạ đến tích thớ của $\iota_1$ và $\iota_2$, là vật đầu, nên $Y_1 \times_Y Y_2$ là vật đầu vì $0$ là ngặt. Vậy $Y$ chia thành hai phần rời nhau, như trong các tập hợp. Bổ đề sau tính một tích thớ của hai tổng, và các mục sau dùng nó nhiều lần.

::: lemma lem:gira-sum-pullback (Tích thớ của hai tổng) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ có các tích thớ và các đối tích nhỏ ổn định. Cho $a_i \colon A_i \to X$ với $i \in I$ và $b_j \colon B_j \to X$ với $j \in J$ là các ánh xạ, với các ánh xạ cảm sinh $a \colon \coprod_i A_i \to X$ và $b \colon \coprod_j B_j \to X$. Khi đó tích thớ của $a$ và $b$ là đối tích của các vật $A_i \times_X B_j$ với $(i, j) \in I \times J$.
:::

::: proof
Cho $Q$ là tích thớ của $a$ và $b$, với phép chiếu $p \colon Q \to \coprod_i A_i$. Áp dụng tính ổn định cho $p$, ta có $Q$ là đối tích của các vật $Q_i = Q \times_{\coprod A} A_i$. Theo @prop:lim-pasting, $Q_i$ là tích thớ của $a_i$ và $b$. Phép chiếu $Q_i \to \coprod_j B_j$ và tính ổn định một lần nữa làm $Q_i$ thành đối tích của các vật $Q_i \times_{\coprod B} B_j$. Lại theo @prop:lim-pasting, mỗi vật này là tích thớ $A_i \times_X B_j$ của $a_i$ và $b_j$. Một đối tích của các đối tích là một đối tích trên các cặp $(i, j)$.
:::

::: check chk:gira-sums
1. Trong $\mathsf{Set}$, cho $f \colon \{1, 2, 3, 4\} \to \{a\} \sqcup \{b, c\}$ gửi $1, 2$ đến $a$ và $3, 4$ đến $c$. Tìm hai phần của nguồn.
2. Trong $\mathsf{Ab}$, tìm kéo lùi của $\iota_1$ theo ánh xạ $\mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}$, $n \mapsto (2n, 0)$. Ánh xạ này có chia nguồn của nó không?
3. Trên một không gian $X$, mô tả bó đầu, và giải thích vì sao một bó $F$ có một ánh xạ $F \to 0$ thì có $F(U) = \varnothing$ với mỗi tập mở khác rỗng $U$.
:::
