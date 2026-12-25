---
title: "Các tính chất của cấu xạ"
source: content/G13-schemes/05-properties-of-morphisms/02-mph-permanence.md
source_hash: "84f61445"
translator: agent
reviewed_by: ""
---

## Ba câu hỏi cho một tính chất

Cho $f : X \to S$ là một cấu xạ. Với một tập mở $V \subseteq S$, ta viết $f^{-1}(V) \to V$ cho thu hẹp của $f$. Nó là phép đổi cơ sở của $f$ sang $V$ (@lem:fpr-open). Cho $\mathbf{P}$ là một tính chất của các cấu xạ. Ta đặt ba câu hỏi.

1. Tính chất $\mathbf{P}$ có *mang tính địa phương trên đích* không? Điều này có nghĩa là: với mỗi phủ mở $S = \bigcup_i V_i$, cấu xạ $f$ có $\mathbf{P}$ khi và chỉ khi mọi $f^{-1}(V_i) \to V_i$ đều có $\mathbf{P}$.
2. Tính chất $\mathbf{P}$ có *được bảo toàn khi lấy hợp thành* không? Nếu $f : X \to Y$ và $g : Y \to S$ có $\mathbf{P}$ thì $g \circ f$ phải có $\mathbf{P}$.
3. Tính chất $\mathbf{P}$ có được bảo toàn khi đổi cơ sở, như trong @sec:fpr-base-change, không?

Trong @fig:mph-permanence ta thấy hai câu hỏi cuối.

::: figure fig:mph-permanence {fig=g13-mph-permanence width=0.95}
Các câu hỏi 2 và 3 dưới dạng biểu đồ. Trái: hai cấu xạ có tính chất $\mathbf{P}$, và hợp thành. Phải: một cấu xạ có tính chất $\mathbf{P}$, và phép đổi cơ sở của nó sang $S'$. Các mũi tên nét đứt là những mũi tên cũng phải có $\mathbf{P}$.
:::

Với tính chất “toàn ánh”, cả ba câu trả lời đều là có (@exr:fpr-surjective cho câu thứ ba). Tính chất “đơn ánh” mang tính địa phương trên đích và được bảo toàn khi lấy hợp thành, nhưng nó không được bảo toàn khi đổi cơ sở (@exr:fpr-universally-injective).

Nếu một tính chất được bảo toàn khi lấy hợp thành và khi đổi cơ sở thì nó được bảo toàn khi lấy tích. Nghĩa là khi $X \to X'$ và $Y \to Y'$ có nó thì $X \times_S Y \to X' \times_S Y'$ cũng có nó (@exr:fpr-pasting).

## Từ một phủ afin đến mọi tập mở afin

Nhiều tính chất của $f : X \to Y$ là các điều kiện về các tập $f^{-1}(V)$ với mọi tập mở afin $V$ của $Y$. Ta muốn kiểm tra chúng trên một phủ afin. Với các vành, đây là @lem:schm-communication. Lập luận đó cũng dùng được cho một điều kiện về các tập mở.

::: lemma lem:mph-communication (Liên lạc trên đích) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $Y$ là một lược đồ và $\mathbf{Q}$ là một điều kiện về các tập mở afin của $Y$, với hai tính chất.

1. *Xuống.* Nếu $V$ thỏa mãn $\mathbf{Q}$ thì $V_a$ thỏa mãn $\mathbf{Q}$ với mọi $a \in \mathcal{O}_Y(V)$.
2. *Lên.* Cho $a_1, \dots, a_n$ sinh ra iđêan $\mathcal{O}_Y(V)$. Nếu mọi $V_{a_i}$ đều thỏa mãn $\mathbf{Q}$ thì $V$ thỏa mãn $\mathbf{Q}$.

Nếu $Y$ có một phủ gồm các tập mở afin $V_i$ thỏa mãn $\mathbf{Q}$ thì mọi tập mở afin của $Y$ đều thỏa mãn $\mathbf{Q}$.
:::

::: proof
Cho $V$ là afin và $y \in V$. Chọn $i$ với $y \in V_i$. Theo phần 3 của @prop:schm-basis có một tập mở $W$ chứa $y$ là tập mở cơ bản của $V$ và của $V_i$. Theo điều kiện *Xuống* cho $V_i$, tập $W$ thỏa mãn $\mathbf{Q}$. Vậy $V$ được phủ bởi các tập mở cơ bản $V_a$ thỏa mãn $\mathbf{Q}$. Hữu hạn tập trong số đó phủ $V$, và khi đó các hàm $a$ của chúng sinh ra iđêan $\mathcal{O}_Y(V)$. Bây giờ ta dùng điều kiện *Lên*.
:::

## Cấu xạ tựa compact và cấu xạ tựa tách

::: definition def:mph-quasi-compact (Cấu xạ tựa compact)
Một cấu xạ $f : X \to Y$ là một **cấu xạ tựa compact** nếu $f^{-1}(V)$ là tựa compact với mỗi tập mở afin $V$ của $Y$. Nó là một *cấu xạ tựa tách* nếu mỗi $f^{-1}(V)$ là một lược đồ tựa tách (@def:schm-qcqs).
:::

::: lean def:mph-quasi-compact
:::

Đây là điều kiện mà @prop:fpr-image cần. Nếu $X$ là một lược đồ Noether thì mỗi tập con của $X$ đều tựa compact, nên mỗi cấu xạ từ $X$ đều tựa compact và tựa tách. Vậy các điều kiện này chỉ có thể không đúng ở bên ngoài thế giới Noether hoặc với các hợp vô hạn.

::: example ex:mph-quasi-compact (Hai cấu xạ không tựa compact)
1. Cho $X$ là hợp rời của vô hạn bản sao của $\operatorname{Spec} k$. Khi đó $X \to \operatorname{Spec} k$ không tựa compact. Nó tựa tách, vì một tập con mở tựa compact của $X$ là hữu hạn.
2. Cho $Y = \operatorname{Spec} k[x_1, x_2, \dots]$ với vô hạn biến, và cho $U$ là tập mở gồm các điểm mà tại đó một $x_i$ nào đó khác không. Phép bao hàm $U \to Y$ không tựa compact. Nghịch ảnh của $Y$ là $U$, và không có số hữu hạn nào các tập $D(x_i)$ phủ $U$: điểm với $x_{n + 1} = 1$ và mọi tọa độ khác bằng $0$ không nằm trong $D(x_1) \cup \dots \cup D(x_n)$.
:::

## Cấu xạ afin

::: definition def:mph-affine (Cấu xạ afin)
Một cấu xạ $f : X \to Y$ là một **cấu xạ afin** nếu $f^{-1}(V)$ là afin với mỗi tập mở afin $V$ của $Y$.
:::

::: lean def:mph-affine
:::

Mỗi cấu xạ $\operatorname{Spec} B \to \operatorname{Spec} A$ là afin, vì nghịch ảnh của một tập mở afin $V$ là lược đồ afin $\operatorname{Spec} B \times_{\operatorname{Spec} A} V$ (@lem:fpr-affine). Các phép nhúng đóng là afin theo @cor:fpr-closed-pieces. Phép chiếu $\mathbb{A}^n_S \to S$ là afin.

Phép bao hàm của mặt phẳng bỏ đi gốc tọa độ vào mặt phẳng không phải là afin. Nghịch ảnh của cả mặt phẳng là mặt phẳng bỏ đi gốc tọa độ, và nó không phải là afin (@prop:aff-punctured).

::: theorem thm:mph-affine-local (Một phủ afin là đủ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f : X \to Y$ là một cấu xạ và $Y = \bigcup_i V_i$ là một phủ gồm các tập mở afin.

1. Nếu mọi $f^{-1}(V_i)$ đều tựa compact thì $f$ tựa compact. Nếu mọi $f^{-1}(V_i)$ đều tựa tách thì $f$ tựa tách.
2. Nếu mọi $f^{-1}(V_i)$ đều là afin thì $f$ là afin.
:::

::: proof
Ta kiểm tra hai điều kiện của @lem:mph-communication. Cho $V = \operatorname{Spec} A$ là một tập mở afin của $Y$, đặt $W = f^{-1}(V)$, và với $a \in A$ đặt $a' = f^\flat(a) \in \Gamma(W, \mathcal{O}_X)$. Khi đó $f^{-1}(V_a) = W_{a'}$ theo @eq:aff-preimage. Nếu $U$ là một tập mở afin của $W$ thì $U \cap W_{a'}$ là một tập mở cơ bản của $U$. Vậy nó là afin và nói riêng là tựa compact.

*Tựa compact.* Nếu $W$ là một hợp hữu hạn của các tập mở afin $U_j$ thì $W_{a'}$ là hợp hữu hạn của các tập afin $U_j \cap W_{a'}$. Đây là điều kiện *Xuống*. Nếu $V$ là hợp của $V_{a_1}, \dots, V_{a_n}$ thì $W$ là hợp hữu hạn của các tập $W_{a_i'}$. Đây là điều kiện *Lên*.

*Tựa tách.* Một lược đồ con mở của một lược đồ tựa tách là tựa tách. Đây là điều kiện *Xuống*. Với điều kiện *Lên*, cho $W$ là hợp của các tập tựa tách $W_i = W_{a_i'}$, với $i = 1, \dots, n$. Cho $U$ và $U'$ là các tập mở tựa compact của $W$. Mỗi tập là một hợp hữu hạn của các tập mở afin, nên ta có thể lấy $U$ và $U'$ là afin. Khi đó $U \cap W_i$ và $U' \cap W_i$ là các tập mở tựa compact của $W_i$, nên $U \cap U' \cap W_i$ là tựa compact. Tập $U \cap U'$ là hợp của $n$ tập này.

*Afin.* Nếu $W = \operatorname{Spec} B$ thì $W_{a'} = \operatorname{Spec} B_{a'}$. Đây là điều kiện *Xuống*. Với điều kiện *Lên*, cho $a_1, \dots, a_n$ sinh ra iđêan $A$, và cho mọi $W_{a_i'}$ đều là afin. Từ $1 = \sum_i c_i a_i$ trong $A$ ta được $1 = \sum_i c_i' a_i'$ trong $\Gamma(W, \mathcal{O}_X)$. Vậy các hàm $a_i'$ sinh ra iđêan $\Gamma(W, \mathcal{O}_X)$, và các tập $W_{a_i'}$ là afin. Theo @thm:schm-affine-criterion lược đồ $W$ là afin.
:::

Vậy cả ba tính chất đều mang tính địa phương trên đích. Để thấy điều này, cho $Y = \bigcup_i V_i$ là một phủ mở bất kỳ sao cho mọi $f^{-1}(V_i) \to V_i$ đều có tính chất đó. Các tập mở afin nằm trong một $V_i$ nào đó phủ $Y$, và định lý áp dụng được.

::: proposition prop:mph-permanence (Hợp thành và đổi cơ sở)
Các tính chất tựa compact, tựa tách và afin được bảo toàn khi lấy hợp thành và khi đổi cơ sở.
:::

::: proof
*Hợp thành.* Cho $f : X \to Y$ và $g : Y \to S$ là các cấu xạ và $V \subseteq S$ là afin và mở. Nếu $f$ và $g$ là afin thì $g^{-1}(V)$ là afin, và $f^{-1}(g^{-1}(V))$ cũng vậy. Nếu $f$ và $g$ là tựa compact thì $g^{-1}(V)$ là một hợp hữu hạn của các tập mở afin $V_j$. Vậy $f^{-1}(g^{-1}(V))$ là hợp hữu hạn của các tập tựa compact $f^{-1}(V_j)$. Với các cấu xạ tựa tách, phần 2 của @exr:mph-quasi-compact-base-change xét cả hợp thành lẫn đổi cơ sở.

*Đổi cơ sở.* Cho $X \to S$ có tính chất đó và cho $S' \to S$ là một cấu xạ. Phủ $S'$ bằng các tập mở afin $T_i$ có ảnh nằm trong các tập mở afin $V_i$ của $S$. Nghịch ảnh của $T_i$ trong $X_{S'}$ là $X_i \times_{V_i} T_i$, trong đó $X_i$ là nghịch ảnh của $V_i$ trong $X$. Theo @thm:mph-affine-local, chỉ cần xét một $i$. Vậy cho $S = \operatorname{Spec} A$ và $S' = \operatorname{Spec} A'$. Nếu $X = \operatorname{Spec} B$ thì $X_{S'} = \operatorname{Spec}(B \otimes_A A')$ là afin. Trường hợp tựa compact là phần 1 của @exr:mph-quasi-compact-base-change.
:::

::: lean prop:mph-permanence
:::

::: check chk:mph-permanence
1. Chứng tỏ rằng tính chất “đơn ánh” được bảo toàn khi lấy hợp thành và mang tính địa phương trên đích. Tính chất “các thớ là các tập hữu hạn” có được bảo toàn khi lấy hợp thành không?
2. Phép chiếu $\mathbb{P}^1_{\mathbb{Z}} \to \operatorname{Spec}\mathbb{Z}$ có phải là một cấu xạ afin không? Nó có tựa compact không?
3. Cho $f : X \to Y$ là một cấu xạ afin. Chứng tỏ rằng $X$ là tựa compact nếu $Y$ là tựa compact.
4. Đường thẳng có hai gốc có một cấu xạ đến đường thẳng, là ánh xạ đồng nhất trên cả hai mảnh. Cấu xạ này có là afin không? Dùng @thm:mph-affine-local.
:::
