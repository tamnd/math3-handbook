---
title: "Phép chuyển"
source: content/A15-finite-group-theory/04-transfer/02-tnsf-transfer.md
source_hash: "fc5b385f"
translator: agent
reviewed_by: ""
---

Cho $H$ là một nhóm con của $G$. Nếu ta thay mỗi phần tử của $G$ bằng một phần tử đại diện của lớp kề chứa nó, ta phạm một sai số nằm trong $H$. Phép chuyển là tích của các sai số này. Một lớp kề cho một phần tử của $H$ phụ thuộc vào một cách chọn, nhưng khi lấy hết mọi lớp kề, các cách chọn triệt tiêu nhau. Muốn vậy, các sai số phải giao hoán, nên ta tính trong nhóm abel $H/H'$.

Trong mục này, $G$ có thể vô hạn. Chỉ có chỉ số của $H$ phải hữu hạn.

## Định nghĩa

Cho $H$ là một nhóm con của $G$ có chỉ số hữu hạn $n$, và cho $t_1, \dots, t_n$ là các phần tử đại diện của các lớp kề trái, sao cho $G$ là hợp rời của $t_1H, \dots, t_nH$. Với $g \in G$, phép nhân bên trái với $g$ hoán vị các lớp kề. Vậy có một hoán vị $\sigma_g$ của $\{1, \dots, n\}$ và các phần tử $h_i(g) \in H$ thỏa mãn
$$
gt_i = t_{\sigma_g(i)}\,h_i(g) , \qquad 1 \le i \le n .
$$ {#eq:tnsf-correction}
@fig:tnsf-definition cho thấy các phần tử trong phương trình này.

::: figure fig:tnsf-definition {fig=a15-tnsf-definition width=0.95}
Ba lớp kề của $H$ và một phần tử $g$ di chuyển chúng theo một chu trình. Khung nét đứt ở bên phải lại là lớp kề thứ nhất. Một chấm đặc là một phần tử đại diện $t_i$, và một chấm rỗng là $gt_i$. Chấm rỗng nằm đúng lớp kề, nhưng không nằm tại phần tử đại diện. Mũi tên thẳng đứng là phép nhân bên phải với phần tử hiệu chỉnh $h_i(g)$.
:::

::: definition def:tnsf-transfer (Phép chuyển) {lean="none: MonoidHom.transfer trong Mathlib là phép chuyển rồi đến một đồng cấu từ nhóm con đến một nhóm giao hoán"}
Cho $H$ là một nhóm con có chỉ số hữu hạn $n$ trong $G$. **Đồng cấu chuyển** từ $G$ đến $H/H'$ là ánh xạ
$$
V_{G \to H} : G \to H/H', \qquad V_{G \to H}(g) = \prod_{i=1}^n h_i(g)\,H' ,
$$ {#eq:tnsf-transfer}
với các phần tử $h_i(g)$ của @eq:tnsf-correction.
:::

Chữ $V$ lấy từ từ tiếng Đức Verlagerung. Vì $H/H'$ là abel, thứ tự của các nhân tử không quan trọng. Nếu $H$ là abel, ta viết $V_{G \to H}(g)$ như một phần tử của $H$. Tên gọi trong định nghĩa đã chứa sẵn hai khẳng định, và bây giờ ta chứng minh chúng.

::: theorem thm:tnsf-homomorphism (Phép chuyển là một đồng cấu) {lean="none: MonoidHom.transfer trong Mathlib được định nghĩa như một đồng cấu và chứa phát biểu này"}
Cho $H$ là một nhóm con có chỉ số hữu hạn trong $G$. Ánh xạ $V_{G \to H}$ không phụ thuộc vào các phần tử đại diện $t_1, \dots, t_n$, và nó là một đồng cấu.
:::

::: proof
*Tính đồng cấu.* Cố định các phần tử đại diện, và cho $g, g' \in G$. Đặt $i' = \sigma_{g'}(i)$. Khi đó
$$
gg't_i = g\,t_{i'}\,h_i(g') = t_{\sigma_g(i')}\,h_{i'}(g)\,h_i(g') .
$$
Vậy phần tử hiệu chỉnh của $gg'$ tại $i$ là $h_i(gg') = h_{\sigma_{g'}(i)}(g)\,h_i(g')$. Lấy tích theo mọi $i$ trong $H/H'$. Khi $i$ chạy qua $1, \dots, n$, thì $\sigma_{g'}(i)$ cũng vậy. Do đó các nhân tử thứ nhất cho $V_{G \to H}(g)$, và các nhân tử thứ hai cho $V_{G \to H}(g')$.

*Tính độc lập.* Các phần tử đại diện khác của cùng các lớp kề ấy là $t_i' = t_ik_i$ với $k_i \in H$. Hoán vị $\sigma = \sigma_g$ là như nhau cho cả hai cách chọn, vì nó chỉ phụ thuộc vào các lớp kề. Ta tính
$$
gt_i' = gt_ik_i = t_{\sigma(i)}\,h_i(g)\,k_i = t_{\sigma(i)}' \, k_{\sigma(i)}^{-1}h_i(g)k_i .
$$
Các phần tử hiệu chỉnh mới là $k_{\sigma(i)}^{-1}h_i(g)k_i$. Trong nhóm abel $H/H'$, tích của chúng là tích của các $h_i(g)$, nhân với mọi $k_i$, rồi chia cho mọi $k_{\sigma(i)}$. Hai tích sau bằng nhau, vì $\sigma$ là một hoán vị.
:::

Một đồng cấu từ $G$ đến một nhóm abel là tầm thường trên $G'$ (@prop:hom-abelianization). Vậy phép chuyển chỉ cho thông tin về nhóm abel $G/G'$. Nếu $G = G'$, nó luôn tầm thường. Ta sẽ dùng điều này theo chiều ngược lại: nếu phép chuyển không tầm thường, thì $G' \ne G$.

## Công thức với các chu trình

Định nghĩa cần $n$ phần tử hiệu chỉnh. Thường thì một cách chọn tốt hơn các phần tử đại diện làm cho gần như tất cả chúng bằng 1.

::: lemma lem:tnsf-evaluation (Tính giá trị của phép chuyển) {lean="none: Mathlib có công thức này là MonoidHom.transfer_eq_prod_quotient_orbitRel_zpowers_quot, phát biểu theo các quỹ đạo"}
Cho $H$ là một nhóm con có chỉ số hữu hạn $n$ trong $G$, và cho $g \in G$. Gọi $r_1, \dots, r_k$ là độ dài các chu trình của $g$ trên các lớp kề của $H$, và chọn một lớp kề $s_jH$ trong chu trình thứ $j$. Khi đó $r_1 + \dots + r_k = n$, mỗi phần tử $s_j^{-1}g^{r_j}s_j$ nằm trong $H$, và
$$
V_{G \to H}(g) = \prod_{j=1}^k s_j^{-1}g^{r_j}s_j\,H' .
$$ {#eq:tnsf-evaluation}
:::

::: proof
Chu trình thứ $j$ gồm các lớp kề khác nhau $s_jH, gs_jH, \dots, g^{r_j - 1}s_jH$, và $g^{r_j}s_jH = s_jH$. Đẳng thức cuối nói rằng $s_j^{-1}g^{r_j}s_j \in H$. Các chu trình chứa mỗi lớp kề đúng một lần, nên tổng của các $r_j$ bằng $n$.

Theo @thm:tnsf-homomorphism, ta có thể lấy các phần tử $g^es_j$ với $0 \le e < r_j$ làm phần tử đại diện. Với $e < r_j - 1$, tích $g \cdot g^es_j$ lại là một phần tử đại diện, và phần tử hiệu chỉnh bằng 1. Với $e = r_j - 1$, ta có
$$
g \cdot g^{r_j - 1}s_j = g^{r_j}s_j = s_j \cdot s_j^{-1}g^{r_j}s_j ,
$$
và phần tử hiệu chỉnh là $s_j^{-1}g^{r_j}s_j$, xem @fig:tnsf-cycles.
:::

::: figure fig:tnsf-cycles {fig=a15-tnsf-cycles width=0.8}
Một chu trình độ dài 5 của $g$ trên các lớp kề của $H$. Các phần tử đại diện là $s, gs, \dots, g^4s$. Bốn bước không cần hiệu chỉnh. Bước cuối kết thúc trong lớp kề $sH$, tại phần tử $g^5s = s \cdot s^{-1}g^5s$.
:::

::: example ex:tnsf-s3 (Từ $S_3$ đến một nhóm con cấp 2)
Cho $G = S_3$ và $H = \langle (1\ 2) \rangle$. Trước hết ta dùng định nghĩa, với $g = (1\ 2\ 3)$. Lấy $t_1 = 1$, $t_2 = (1\ 3)$ và $t_3 = (2\ 3)$. Các tích là
$$
gt_1 = t_2\,(1\ 2), \qquad gt_2 = t_3, \qquad gt_3 = t_1\,(1\ 2) .
$$
Vậy các phần tử hiệu chỉnh là $(1\ 2)$, $1$ và $(1\ 2)$, và $V_{G \to H}(g) = 1$.

Với @lem:tnsf-evaluation, công việc ít hơn. Lớp kề $tH$ ứng với điểm $t(3)$, vì $H$ là nhóm con ổn định của 3. Vậy các chu trình của $g$ trên các lớp kề là các chu trình của nó trên $\{1, 2, 3\}$.

| $g$ | các chu trình trên các điểm | các nhân tử $s_j^{-1}g^{r_j}s_j$ | $V_{G \to H}(g)$ |
| --- | --- | --- | --- |
| $1$ | ba chu trình độ dài 1 | $1,\ 1,\ 1$ | $1$ |
| $(1\ 2\ 3)$, $(1\ 3\ 2)$ | một chu trình độ dài 3 | $g^3 = 1$ | $1$ |
| $(1\ 2)$ | $\{3\}$, $\{1, 2\}$ | $(1\ 2)$, $g^2 = 1$ | $(1\ 2)$ |
| $(1\ 3)$ | $\{2\}$, $\{1, 3\}$ | $(2\ 3)(1\ 3)(2\ 3) = (1\ 2)$, $g^2 = 1$ | $(1\ 2)$ |
| $(2\ 3)$ | $\{1\}$, $\{2, 3\}$ | $(1\ 3)(2\ 3)(1\ 3) = (1\ 2)$, $g^2 = 1$ | $(1\ 2)$ |

Hạt nhân là $A_3$. Phép chuyển đến nhóm con kia, $V_{S_3 \to A_3}$, là tầm thường. Lý do là $S_3/S_3'$ có cấp 2 còn $A_3$ có cấp 3.
:::

::: example ex:tnsf-s4 (Từ $S_4$ đến một 2-nhóm con Sylow)
Cho $G = S_4$, và cho $P$ là nhóm cấp 8 được sinh bởi $(1\ 2\ 3\ 4)$ và $(1\ 3)$. Nhóm con hoán tử của nó là $P' = \{1, (1\ 3)(2\ 4)\}$. Ba lớp kề của $P$ ứng với ba cách chia $\{1, 2, 3, 4\}$ thành hai cặp, và $P$ là nhóm con ổn định của $\{1, 3\}, \{2, 4\}$.

Cho $g = (1\ 2\ 3\ 4)$. Nó giữ cố định cách chia này và đổi chỗ hai cách chia kia. Vậy có một chu trình độ dài 1 với $s_1 = 1$, và một chu trình độ dài 2. Với chu trình thứ hai, lấy một $s_2$ đưa cách chia của $P$ đến $\{1, 2\}, \{3, 4\}$. Khi đó $s_2^{-1}g^2s_2 = s_2^{-1}(1\ 3)(2\ 4)s_2$ nằm trong $V_4$ và khác $(1\ 3)(2\ 4)$. Modulo $P'$, nó là $(1\ 2)(3\ 4)$. Do đó
$$
V_{G \to P}(g) = (1\ 2\ 3\ 4)\,(1\ 2)(3\ 4)\,P' = (1\ 3)\,P' .
$$
Đây không phải là lớp kề tầm thường. Nhóm $G/G'$ có cấp 2, nên ảnh của phép chuyển là $\{P', (1\ 3)P'\}$, và hạt nhân là $A_4$. Trong thương $P/P'$ cấp 4, phép chuyển chỉ đạt tới một nửa. Mục 4.6 giải thích những mất mát như thế khi $P$ là abel.
:::

::: check chk:tnsf-transfer
1. Tính $V_{S_3 \to A_3}((1\ 2))$ trực tiếp từ định nghĩa.
2. $V_{G \to H}$ là gì khi $H = G$, và là gì khi $H = 1$ nếu $G$ hữu hạn?
3. Cho $g \in G$ không giữ cố định lớp kề nào của $H$, và cho cấp của nó là một số nguyên tố $p$. Tìm $V_{G \to H}(g)$.
:::
