---
title: "Đối đồng điều của đa tạp Grassmann"
source: content/G11-characteristic-classes/02-stiefel-whitney/06-swhc-grassmannian.md
source_hash: "be43476e"
translator: agent
reviewed_by: ""
---

Các lớp $w_i = w_i(\gamma_k)$ nằm trong $H^*(\operatorname{Gr}_k)$, trong đó $\operatorname{Gr}_k = \operatorname{Gr}_k(\mathbb{R}^\infty)$. Mục này chứng tỏ rằng chúng sinh ra vành này một cách tự do. Khi đó mỗi lớp đặc trưng của các phân thớ hạng $k$ với hệ số trong $\mathbb{Z}/2$ là một đa thức theo các lớp Stiefel-Whitney. Chứng minh so sánh hai phép đếm ở mỗi bậc $n$: các đơn thức theo $w_1, \dots, w_k$ có bậc $n$, và các ô $n$ chiều của $\operatorname{Gr}_k$.

## Hai phép đếm phân hoạch

Một *phân hoạch* của $n \geq 0$ là một dãy số nguyên $\lambda_1 \geq \lambda_2 \geq \cdots \geq \lambda_r \geq 1$ có tổng bằng $n$. Các số $\lambda_j$ là các *phần* của nó, và $r$ là số phần. Số $0$ chỉ có một phân hoạch, là dãy rỗng. Gọi $p_k(n)$ là số các phân hoạch của $n$ thành các phần không lớn hơn $k$.

::: lemma lem:swhc-partitions (Hai phép đếm phân hoạch) {lean="none: Mathlib có Nat.Partition, nhưng không có phát biểu này"}
Cho $n, k \geq 0$.

1. Số các phân hoạch của $n$ thành nhiều nhất $k$ phần là $p_k(n)$.
2. Cho $w_i$ bậc $i$. Số các đơn thức $w_1^{\beta_1} \cdots w_k^{\beta_k}$ có bậc $\beta_1 + 2 \beta_2 + \cdots + k \beta_k = n$ là $p_k(n)$.
:::

::: proof

1. Với một phân hoạch $\lambda$ có $r$ phần, gọi $\lambda'_i$ là số các chỉ số $j$ sao cho $\lambda_j \geq i$, với $1 \leq i \leq \lambda_1$. Vì các phần giảm dần, ta có $\lambda'_i \geq j$ khi và chỉ khi $\lambda_j \geq i$. Các số $\lambda'_i$ giảm dần, và tổng của chúng là $n$, vì $\lambda_j$ là số các $i$ sao cho $i \leq \lambda_j$. Vậy $\lambda'$ là một phân hoạch của $n$ có $\lambda_1$ phần, và phần lớn nhất của nó là $\lambda'_1 = r$. Sự tương đương trên cho $\lambda''_j = \# \{ i : \lambda'_i \geq j \} = \# \{ i : \lambda_j \geq i \} = \lambda_j$, nên $\lambda \mapsto \lambda'$ là nghịch đảo của chính nó. Ánh xạ này biến các phân hoạch có nhiều nhất $k$ phần lên các phân hoạch có phần lớn nhất không lớn hơn $k$.
2. Một phân hoạch có các phần không lớn hơn $k$ được cho bởi các số $\beta_i$ của các phần bằng $i$, với $1 \leq i \leq k$. Đây là các số $\beta_i \geq 0$ bất kỳ sao cho $\sum_i i \beta_i = n$, và chúng là các số mũ của đúng một đơn thức bậc $n$.
:::

Với $n = 4$ và $k = 2$, các phân hoạch có nhiều nhất hai phần là $4$, $3 + 1$ và $2 + 2$. Các phân hoạch có các phần không lớn hơn $2$ là $2 + 2$, $2 + 1 + 1$ và $1 + 1 + 1 + 1$. Các đơn thức là $w_2^2$, $w_1^2 w_2$ và $w_1^4$.

## Định lý

::: theorem thm:swhc-grassmannian (Đối đồng điều của đa tạp Grassmann) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có đa tạp Grassmann"}
Cho $k \geq 1$, và cho $g \colon (\mathbb{R}P^\infty)^k \to \operatorname{Gr}_k$ phân loại $\mathrm{pr}_1^* \gamma \oplus \cdots \oplus \mathrm{pr}_k^* \gamma$.

1. $H^*(\operatorname{Gr}_k) = \mathbb{Z}/2[w_1, \dots, w_k]$, một vành đa thức theo các lớp $w_i = w_i(\gamma_k)$ bậc $i$.
2. Ánh xạ $g^*$ là đơn ánh và biến $w_i$ thành $e_i(a_1, \dots, a_k)$. Ảnh của nó là vành các đa thức đối xứng theo $a_1, \dots, a_k$.
:::

Kế hoạch của chứng minh như sau.

1. Ánh xạ $g^*$ là đơn ánh, và nó biến $w_i$ thành $e_i(a)$.
2. Tính duy nhất cho các đa thức đối xứng làm cho các đơn thức theo các $w_i$ độc lập.
3. Đối đồng điều tế bào chặn $\dim H^n(\operatorname{Gr}_k)$ bởi số các ô.
4. Hai phép đếm phân hoạch bằng nhau, nên các đơn thức sinh ra cả không gian.

::: proof
*Bước 1.* Chứng minh của @prop:swhc-unique chứng tỏ rằng $g^*$ là đơn ánh. Theo @thm:swhc-axioms, $g^* w(\gamma_k) = w(\bigoplus_i \mathrm{pr}_i^* \gamma) = \prod_i (1 + a_i)$. Vậy $g^* w_i = e_i(a_1, \dots, a_k)$.

*Bước 2.* Cho biến $s_i$ bậc $i$, và gọi $\phi \colon \mathbb{Z}/2[s_1, \dots, s_k] \to H^*(\operatorname{Gr}_k)$ là đồng cấu vành với $\phi(s_i) = w_i$. Nó tồn tại, vì theo @thm:cup-commutative vành $H^*(\operatorname{Gr}_k)$ giao hoán. Nó giữ nguyên bậc. Cho $P$ với $\phi(P) = 0$. Khi đó $P(e_1(a), \dots, e_k(a)) = g^* \phi(P) = 0$. Theo @lem:swhc-rp-products, đây là một đẳng thức trong vành đa thức $\mathbb{Z}/2[a_1, \dots, a_k]$. Phần tính duy nhất của @lem:swhc-symmetric cho $P = 0$. Vậy $\phi$ là đơn ánh. Theo phần 2 của @lem:swhc-partitions, ảnh của nó ở bậc $n$ có số chiều $p_k(n)$.

*Bước 3.* Theo phần 2 của @prop:coh-cellular, nhóm $H^n(\operatorname{Gr}_k)$ đẳng cấu với nhóm đối đồng điều thứ $n$ của phức đối xích $\operatorname{Hom}(C^{\mathrm{CW}}_\bullet(\operatorname{Gr}_k), \mathbb{Z}/2)$. Theo phần 1 của @lem:cell-skeleta, nhóm $C^{\mathrm{CW}}_n$ là nhóm abel tự do với một phần tử cơ sở cho mỗi ô $n$ chiều. Theo @thm:clsp-schubert và @cor:clsp-cell-count, có hữu hạn ô như thế. Số các ô này là số các phân hoạch của $n$ thành nhiều nhất $k$ phần, và theo phần 1 của @lem:swhc-partitions số này là $p_k(n)$. Vậy $\operatorname{Hom}(C^{\mathrm{CW}}_n, \mathbb{Z}/2)$ có số chiều $p_k(n)$ trên $\mathbb{Z}/2$. Nhóm đối đồng điều là một thương của một không gian con của nó, nên $\dim H^n(\operatorname{Gr}_k) \leq p_k(n)$.

*Bước 4.* Ở bậc $n$, ảnh của $\phi$ là một không gian con có số chiều $p_k(n)$ trong một không gian có số chiều nhiều nhất là $p_k(n)$. Vậy $\phi$ là toàn ánh ở mỗi bậc, và nó là một đẳng cấu. Đây là phần 1. Theo phần 1 và Bước 1, ảnh của $g^*$ là tập các đa thức theo $e_1(a), \dots, e_k(a)$. Mỗi đa thức như thế là đối xứng, và theo phần sự tồn tại của @lem:swhc-symmetric mỗi đa thức đối xứng là một trong số chúng. Đây là phần 2.
:::

Chứng minh cũng cho thấy rằng $\dim H^n(\operatorname{Gr}_k)$ bằng số các ô $n$ chiều. Với $k = 2$, các số chiều ở các bậc $0, 1, 2, 3, 4, 5$ là $1, 1, 2, 2, 3, 3$.

## Mọi lớp

::: corollary cor:swhc-all-classes (Mỗi lớp là một đa thức theo các lớp Stiefel-Whitney) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có các lớp Stiefel-Whitney"}
Cho $c$ là một lớp đặc trưng bậc $n$ của các phân thớ hạng $k$, với hệ số trong $\mathbb{Z}/2$. Có đúng một đa thức $P$ theo $s_1, \dots, s_k$, thuần nhất bậc $n$ khi $s_i$ có bậc $i$, sao cho $c(E) = P(w_1(E), \dots, w_k(E))$ với mỗi phân thớ $E$ hạng $k$ trên một đáy tốt.
:::

::: proof
Với mỗi $P$ như thế, quy tắc $E \mapsto P(w_1(E), \dots, w_k(E))$ là một lớp đặc trưng. Nó chỉ phụ thuộc vào lớp đẳng cấu của $E$, và nó tự nhiên, vì $f^*$ là một đồng cấu vành và mỗi $w_i$ là tự nhiên. Theo @prop:clsp-classes-yoneda, hai lớp đặc trưng bằng nhau khi và chỉ khi các giá trị của chúng tại $\gamma_k$ bằng nhau. Theo @thm:swhc-grassmannian, $c(\gamma_k) = P(w_1, \dots, w_k)$ với đúng một đa thức thuần nhất $P$ bậc $n$.
:::

Vậy mọi lớp đặc trưng của các phân thớ thực với hệ số trong $\mathbb{Z}/2$ đều nhận được từ các lớp Stiefel-Whitney. Chẳng hạn, ở bậc $2$ với $k \geq 2$ có bốn lớp: $0$, $w_1^2$, $w_2$ và $w_1^2 + w_2$. Các hệ số khác, và các phân thớ có định hướng, cho thêm các lớp khác. Các chương sau xây dựng chúng.

::: check chk:swhc-grassmannian

1. Hãy liệt kê các phân hoạch của $5$ thành nhiều nhất $3$ phần và các đơn thức theo $w_1, w_2, w_3$ có bậc $5$. Hai số này có bằng nhau không?
2. Với $k = 2$, hãy viết $g^*(w_1^2 + w_2)$ dưới dạng một đa thức theo $a_1$ và $a_2$.
3. Các phân thớ hạng $2$ có những lớp đặc trưng bậc $3$ nào với hệ số trong $\mathbb{Z}/2$?
:::
