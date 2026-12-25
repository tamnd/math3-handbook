---
title: "Tích thớ tồn tại"
source: content/G13-schemes/04-fibre-products/03-fpr-existence.md
source_hash: "255f9be4"
translator: agent
reviewed_by: ""
---

## Trường hợp afin

Khi chuyển sang các vành, hình vuông tích thớ trở thành hình vuông đối tích thớ, và đối tích thớ của các vành giao hoán là tích tensor.

::: lemma lem:fpr-affine (Tích thớ của các lược đồ afin)
Cho $R \to A$ và $R \to B$ là các đồng cấu vành. Khi đó $\operatorname{Spec}(A \otimes_R B)$ là một tích thớ của $\operatorname{Spec} A$ và $\operatorname{Spec} B$ trên $\operatorname{Spec} R$. Các phép chiếu ứng với $a \mapsto a \otimes 1$ và $b \mapsto 1 \otimes b$.
:::

::: proof
Cho $T$ là một lược đồ và $\Gamma = \Gamma(T, \mathcal{O}_T)$. Theo @thm:aff-adjunction, một cặp cấu xạ $T \to \operatorname{Spec} A$ và $T \to \operatorname{Spec} B$ là một cặp đồng cấu $\alpha : A \to \Gamma$ và $\beta : B \to \Gamma$. Các cấu xạ khớp nhau trên $\operatorname{Spec} R$ khi và chỉ khi $\alpha$ và $\beta$ trùng nhau trên $R$. Theo phần 3 của @thm:tnsm-algebra, các cặp như vậy tương ứng với các đồng cấu $\gamma : A \otimes_R B \to \Gamma$ với $\gamma(a \otimes 1) = \alpha(a)$ và $\gamma(1 \otimes b) = \beta(b)$. Lại theo @thm:aff-adjunction, đây là các cấu xạ $T \to \operatorname{Spec}(A \otimes_R B)$ có các hợp thành như mong muốn.
:::

::: lean lem:fpr-affine
:::

Ở đây lược đồ thử $T$ là một lược đồ bất kỳ. Vậy lược đồ afin $\operatorname{Spec}(A \otimes_R B)$ có tính chất phổ dụng trong phạm trù tất cả các lược đồ. Bổ đề tiếp theo cắt các tích thớ thành từng mảnh.

::: lemma lem:fpr-open (Các mảnh mở của một tích thớ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Giả sử tích thớ $P = X \times_S Y$, với các phép chiếu $p$ và $q$, tồn tại. Cho $U \subseteq X$ và $V \subseteq Y$ là các lược đồ con mở. Khi đó lược đồ con mở $p^{-1}(U) \cap q^{-1}(V)$ của $P$, cùng với các thu hẹp của $p$ và $q$, là một tích thớ của $U$ và $V$ trên $S$. Nói riêng $p^{-1}(U) = U \times_S Y$.
:::

::: proof
Cho $a : T \to U$ và $b : T \to V$ là các cấu xạ khớp nhau trên $S$. Xem như các cấu xạ đến $X$ và $Y$, chúng cho đúng một $h : T \to P$ với $p \circ h = a$ và $q \circ h = b$. Ảnh của $h$ nằm trong $p^{-1}(U) \cap q^{-1}(V)$. Vậy $h$ cũng chính là một cấu xạ đến lược đồ con mở này (@sec:lrs-open).
:::

## Hai lần dán

::: theorem thm:fpr-existence (Tích thớ tồn tại)
Cho $f : X \to S$ và $g : Y \to S$ là các cấu xạ giữa các lược đồ.

1. Tích thớ $X \times_S Y$ tồn tại.
2. Cho $W = \operatorname{Spec} R$ là một tập mở afin của $S$. Cho $U = \operatorname{Spec} A$ và $V = \operatorname{Spec} B$ là các tập mở afin của $X$ và $Y$ với $f(U) \subseteq W$ và $g(V) \subseteq W$. Khi đó $p^{-1}(U) \cap q^{-1}(V)$ là tập mở afin $\operatorname{Spec}(A \otimes_R B)$ của $X \times_S Y$. Các tập có dạng này phủ $X \times_S Y$.
:::

::: proof
*Bước 1. Dán trên một phủ của $X$.* Cho $X = \bigcup_i X_i$ là một phủ mở mà mọi tích thớ $P_i = X_i \times_S Y$ tồn tại, với các phép chiếu $p_i$ và $q_i$. Ta chứng tỏ rằng $X \times_S Y$ tồn tại. Đặt $X_{ij} = X_i \cap X_j$ và $P_{ij} = p_i^{-1}(X_{ij})$, một lược đồ con mở của $P_i$.

*Các ánh xạ chuyển.* Theo @lem:fpr-open, cả $P_{ij}$ và $P_{ji}$ đều là các tích thớ của $X_{ij}$ và $Y$ trên $S$. Vậy có đúng một đẳng cấu $\varphi_{ij} : P_{ij} \to P_{ji}$ với
$$ p_j \circ \varphi_{ij} = p_i , \qquad q_j \circ \varphi_{ij} = q_i . $$ {#eq:fpr-transition}

*Điều kiện đối chu trình.* Đặt $X_{ijl} = X_i \cap X_j \cap X_l$. Khi đó $P_{ij} \cap P_{il} = p_i^{-1}(X_{ijl})$. Theo @eq:fpr-transition, đẳng cấu $\varphi_{ij}$ gửi tập này lên $p_j^{-1}(X_{ijl}) = P_{ji} \cap P_{jl}$. Trên $P_{ij} \cap P_{il}$ ta có hai cấu xạ đến $p_l^{-1}(X_{ijl})$, đó là $\varphi_{jl} \circ \varphi_{ij}$ và $\varphi_{il}$. Theo @eq:fpr-transition, cả hai có hợp thành $p_i$ với $p_l$ và hợp thành $q_i$ với $q_l$. Đích là một tích thớ của $X_{ijl}$ và $Y$, nên hai cấu xạ bằng nhau.

*Lược đồ được dán.* Theo @thm:schm-glue có một lược đồ $P$ cùng với các đẳng cấu $\psi_i$ từ $P_i$ đến các lược đồ con mở phủ $P$. Hơn nữa, $\psi_i(P_{ij}) = \psi_i(P_i) \cap \psi_j(P_j)$, và $\psi_i = \psi_j \circ \varphi_{ij}$ trên $P_{ij}$. Theo @eq:fpr-transition và phần 2 của định lý đó, các $p_i$ dán lại thành một cấu xạ $p : P \to X$, và các $q_i$ dán lại thành $q : P \to Y$. Ta có $f \circ p = g \circ q$, vì điều này đúng trên mỗi mảnh. Hơn nữa,
$$ p^{-1}(X_i) = \psi_i(P_i) . $$ {#eq:fpr-preimage}
Bao hàm $\supseteq$ đúng theo phép dựng. Ngược lại, cho $z = \psi_j(w)$ với $p(z) \in X_i$. Khi đó $p_j(w) \in X_{ij}$, nên $w \in P_{ji}$ và $z \in \psi_j(P_{ji}) \subseteq \psi_i(P_i)$.

*Tính chất phổ dụng.* Cho $a : T \to X$ và $b : T \to Y$ khớp nhau trên $S$. Các tập mở $T_i = a^{-1}(X_i)$ phủ $T$. Với mỗi $i$ có đúng một $h_i : T_i \to P_i$ với $p_i \circ h_i = a|_{T_i}$ và $q_i \circ h_i = b|_{T_i}$. Nếu $h : T \to P$ có các hợp thành $a$ và $b$ thì $h(T_i) \subseteq p^{-1}(X_i) = \psi_i(P_i)$. Vậy $h|_{T_i} = \psi_i \circ h_i$ theo tính duy nhất của $h_i$. Do đó có nhiều nhất một $h$.

Còn phải chứng tỏ rằng các cấu xạ $\psi_i \circ h_i$ trùng nhau trên các phần giao. Trên $T_i \cap T_j = a^{-1}(X_{ij})$ các cấu xạ $\varphi_{ij} \circ h_i$ và $h_j$ đi đến $P_{ji}$. Chúng có cùng các hợp thành với $p_j$ và với $q_j$, nên chúng bằng nhau. Vậy ở đó $\psi_i \circ h_i = \psi_j \circ \varphi_{ij} \circ h_i = \psi_j \circ h_j$. Theo @prop:lrs-glue-morphisms, các $\psi_i \circ h_i$ dán lại thành một cấu xạ $h : T \to P$. Các phương trình $p \circ h = a$ và $q \circ h = b$ đúng trên mỗi $T_i$, nên chúng đúng trên $T$.

*Bước 2. Trường hợp $S$ và $Y$ là afin.* Lấy một phủ mở afin của $X$. Với các tập của phủ này, các tích thớ tồn tại theo @lem:fpr-affine. Vậy $X \times_S Y$ tồn tại theo Bước 1.

*Bước 3. Trường hợp $S$ là afin.* Lấy một phủ mở afin của $Y$, gồm các tập $Y_j$. Theo Bước 2, các tích $X \times_S Y_j$ tồn tại. Định nghĩa đối xứng theo $X$ và $Y$. Vậy $X \times_S Y$ tồn tại theo Bước 1, với vai trò của $X$ và $Y$ đổi cho nhau.

*Bước 4. Trường hợp $S$ là một lược đồ bất kỳ.* Lấy một phủ mở afin $S = \bigcup_i S_i$, và đặt $X_i = f^{-1}(S_i)$ và $Y_i = g^{-1}(S_i)$. Theo Bước 3, tích $X_i \times_{S_i} Y_i$ tồn tại. Nó là một tích thớ của $X_i$ và $Y$ trên $S$. Thật vậy, cho $a : T \to X_i$ và $b : T \to Y$ khớp nhau trên $S$. Khi đó $g(b(T)) = f(a(T)) \subseteq S_i$, nên $b(T) \subseteq Y_i$. Do đó các cặp này là các cặp cấu xạ đến $X_i$ và $Y_i$ khớp nhau trên $S_i$. Các tập $X_i$ phủ $X$, và Bước 1 cho $X \times_S Y$.

*Phần 2.* Theo @lem:fpr-open, lược đồ con mở $p^{-1}(U) \cap q^{-1}(V)$ là $U \times_S V$. Đây là $U \times_W V$, vì hai cấu xạ đến $W$ bằng nhau khi chúng bằng nhau như các cấu xạ đến $S$. Theo @lem:fpr-affine nó là $\operatorname{Spec}(A \otimes_R B)$. Cho $z \in X \times_S Y$. Chọn $W$ chứa $f(p(z)) = g(q(z))$, rồi chọn $U$ trong $f^{-1}(W)$ chứa $p(z)$ và $V$ trong $g^{-1}(W)$ chứa $q(z)$. Khi đó $z \in p^{-1}(U) \cap q^{-1}(V)$.
:::

::: lean thm:fpr-existence
:::

Sau Bước 2, phép dựng không còn dùng đến một tích tensor nào nữa (@fig:fpr-gluing). Mọi mảnh trùng nhau trên các phần giao, vì mỗi mảnh là nghiệm của một bài toán phổ dụng, và nghiệm như vậy là duy nhất. Ta không phải chọn ánh xạ chuyển nào.

::: figure fig:fpr-gluing {fig=g13-fpr-gluing width=0.95}
Hai lần dán với một cơ sở afin. Trái: các tích của các lược đồ afin, mỗi cặp $(X_i, Y_j)$ cho một tích. Giữa: với một $Y_j$ cố định, các mảnh được dán thành $X \times_S Y_j$. Phải: các dải này được dán thành $X \times_S Y$.
:::

## Những ví dụ đầu tiên

::: example ex:fpr-affine-spaces (Tích của các không gian afin và xạ ảnh)
1. Với một vành $A$ ta có $A[x_1, \dots, x_m] \otimes_A A[y_1, \dots, y_n] = A[x_1, \dots, x_m, y_1, \dots, y_n]$, vì các đơn thức là các cơ sở. Vậy $\mathbb{A}^m_A \times_A \mathbb{A}^n_A = \mathbb{A}^{m + n}_A$.
2. Tương tự, $\mathbb{A}^n_{\mathbb{Z}} \times \operatorname{Spec} A = \mathbb{A}^n_A$. Công thức này có nghĩa với mỗi lược đồ $S$, nên ta định nghĩa
$$ \mathbb{A}^n_S = \mathbb{A}^n_{\mathbb{Z}} \times_{\mathbb{Z}} S , \qquad \mathbb{P}^n_S = \mathbb{P}^n_{\mathbb{Z}} \times_{\mathbb{Z}} S . $$ {#eq:fpr-spaces}
Với $S = \operatorname{Spec} A$, lược đồ thứ hai là lược đồ của @def:schm-projective-space. Các mảnh của $\mathbb{P}^n_{\mathbb{Z}}$ cho các mảnh của $\mathbb{P}^n_A$, với cùng các ánh xạ chuyển. Các $S$-cấu xạ $T \to \mathbb{A}^n_S$ là các bộ $n$ hàm trên $T$.
3. Lược đồ $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$ trên một trường $k$ được phủ bởi bốn mặt phẳng afin $U_i \times_k U_j$, với các tọa độ $t$ hoặc $1/t$ và $u$ hoặc $1/u$.
:::

::: example ex:fpr-open-intersection (Nghịch ảnh và giao)
Cho $f : X \to S$ là một cấu xạ và $V \subseteq S$ là một lược đồ con mở. Theo @lem:fpr-open, áp dụng cho $X \times_S S = X$, tích $X \times_S V$ là lược đồ con mở $f^{-1}(V)$. Nếu $X = U$ là một lược đồ con mở khác của $S$ thì $U \times_S V = U \cap V$. Vậy nghịch ảnh của một tập mở và giao của hai tập mở là các tích thớ. Trong @exr:fpr-basic-intersection bạn thấy điều này trong các vành.
:::

::: check chk:fpr-existence
1. Chứng minh dùng ở đâu việc $T$ là một lược đồ bất kỳ, chứ không chỉ là một lược đồ afin?
2. Cho $S = S_1 \cup S_2$ là hợp rời của hai lược đồ con mở, $X \to S$ có ảnh nằm trong $S_1$ và $Y \to S$ có ảnh nằm trong $S_2$. Tích $X \times_S Y$ là gì?
3. Cho $X$ và $Y$ được dán từ $m$ và $n$ tập mở afin, trên một cơ sở afin. Chứng minh dùng bao nhiêu tập mở afin cho $X \times_S Y$?
4. Tìm các hàm toàn cục của $\mathbb{A}^1_k \times_k \mathbb{P}^1_k$.
:::
