---
title: Phép liên hợp và phương trình lớp
source: content/A3-groups/04-group-actions/05-act-class-equation.md
source_hash: "4d0f98a5"
translator: agent
reviewed_by: ""
---

Hãy xếp 24 phần tử của $S_4$ theo dạng chu trình của chúng: phần tử đơn vị, 6 phép chuyển vị, 3 tích của hai phép chuyển vị rời nhau, 8 chu trình độ dài 3 và 6 chu trình độ dài 4 (@fig:act-classes-s4). Phép liên hợp giữ nguyên dạng chu trình, vì $\sigma\tau\sigma^{-1}$ là $\tau$ với các số được $\sigma$ đổi tên (@ex:hom-conjugate-permutations). Và hai hoán vị bất kỳ của $S_4$ có cùng dạng thì liên hợp với nhau, vì có một $\sigma$ đổi tên các số của hoán vị này thành các số của hoán vị kia. Vậy năm ô là các quỹ đạo của $S_4$ tác động lên chính nó bằng phép liên hợp, và tổng các cỡ của chúng là 24.

::: figure fig:act-classes-s4 {fig=a3-act-classes-s4 width=0.95}
Các phần tử của $S_4$ trong các lớp liên hợp của chúng, với cỡ của mỗi lớp ở phía trên và dạng chu trình của lớp ở phía dưới. Các cỡ $1, 6, 3, 8, 6$ chia hết 24 và có tổng là 24.
:::

## Lớp liên hợp, tâm hóa tử và chuẩn hóa tử

::: definition def:act-conjugacy-class (Lớp liên hợp)
Cho $G$ tác động lên chính nó bằng phép liên hợp, $g \cdot x = gxg^{-1}$. Quỹ đạo của $x$ là **lớp liên hợp** của $x$,
$$ \operatorname{cl}(x) = \{ gxg^{-1} : g \in G \} . $$
:::

::: lean def:act-conjugacy-class
:::

Theo @prop:act-orbits-partition, các lớp liên hợp tạo thành một phân hoạch của $G$. Lớp của $x$ là $\{x\}$ khi và chỉ khi $x$ giao hoán với mọi phần tử, tức là khi $x$ nằm trong tâm $Z(G)$. Trong một nhóm abel, mỗi lớp có một phần tử.

::: definition def:act-centralizer (Tâm hóa tử và chuẩn hóa tử)
Cho $G$ là một nhóm.

1. **Tâm hóa tử** của $x \in G$ là tập $C_G(x) = \{ g \in G : gx = xg \}$ gồm các phần tử giao hoán với $x$. Nó là nhóm con ổn định của $x$ đối với phép liên hợp.
2. **Chuẩn hóa tử** của một nhóm con $H$ là tập $N_G(H) = \{ g \in G : gHg^{-1} = H \}$. Nó là nhóm con ổn định của $H$ khi $G$ tác động bằng phép liên hợp lên tập các nhóm con của nó.
:::

::: lean def:act-centralizer
:::

Cả hai đều là nhóm con, vì chúng là nhóm con ổn định (@prop:act-stabilizer-subgroup). Tâm là giao của tất cả các tâm hóa tử. Chuẩn hóa tử của $H$ chứa $H$, và $H$ chuẩn tắc trong $N_G(H)$; $H$ chuẩn tắc trong $G$ khi và chỉ khi $N_G(H) = G$. Giờ đây định lý quỹ đạo-nhóm con ổn định đếm các phần tử liên hợp.

::: proposition prop:act-class-size (Đếm các phần tử liên hợp)
Cho $G$ là một nhóm hữu hạn.

1. Lớp của $x$ có $[G : C_G(x)]$ phần tử. Nói riêng, cỡ của nó chia hết $|G|$.
2. Một nhóm con $H$ có $[G : N_G(H)]$ nhóm con liên hợp $gHg^{-1}$.
:::

::: proof
Áp dụng @thm:act-orbit-stabilizer cho $G$ tác động bằng phép liên hợp, lên $G$ cho phần 1 và lên tập các nhóm con cho phần 2.
:::

::: lean prop:act-class-size
:::

::: example ex:act-classes (Các lớp liên hợp)
1. Trong $D_4$, với $r$ là phép quay một phần tư vòng: các lớp là $\{e\}$, $\{r^2\}$, $\{r, r^3\}$, $\{s, r^2 s\}$ và $\{rs, r^3 s\}$, có cỡ $1, 1, 2, 2, 2$. Chẳng hạn $C_{D_4}(r) = \langle r \rangle$ có chỉ số 2, và $rsr^{-1} = r^2 s$ (@sec:hom-automorphisms).
2. Trong $D_n$ với $n$ lẻ: $\{e\}$, $(n - 1)/2$ cặp $\{r^k, r^{-k}\}$, và một lớp gồm cả $n$ phép phản xạ. Với $D_5$: $10 = 1 + 2 + 2 + 5$.
3. Trong $D_n$ với $n$ chẵn: $\{e\}$, $\{r^{n/2}\}$, $(n - 2)/2$ cặp $\{r^k, r^{-k}\}$, và hai lớp, mỗi lớp gồm $n/2$ phép phản xạ. Với $D_6$: $12 = 1 + 1 + 2 + 2 + 3 + 3$.
4. Trong $S_4$, các lớp là các lớp của @fig:act-classes-s4. Tâm hóa tử của $(1\ 2\ 3)$ là $\langle (1\ 2\ 3) \rangle$, có chỉ số $24/3 = 8$, bằng cỡ của lớp các chu trình độ dài 3.
5. Trong $S_4$, chuẩn hóa tử của $\langle (1\ 2\ 3\ 4) \rangle$ là bản sao của $D_4$ chứa nó, nên nhóm con cyclic này có $24/8 = 3$ nhóm con liên hợp. Mỗi nhóm con đó chứa hai trong sáu chu trình độ dài 4, một chu trình độ dài 4 và nghịch đảo của nó.
:::

Chương 6 chứng minh rằng hai hoán vị trong $S_n$ liên hợp với nhau khi và chỉ khi chúng có cùng dạng chu trình, với mọi $n$.

## Phương trình lớp

Các lớp có một phần tử là các phần tử của tâm. Hãy gom chúng lại, và chọn một phần tử $x_1, \dots, x_k$ từ mỗi lớp còn lại. Vì các lớp tạo thành một phân hoạch của $G$, đẳng thức sau đúng. Nó là **phương trình lớp** của $G$.

::: theorem thm:act-class-equation (Phương trình lớp)
Cho $G$ là một nhóm hữu hạn, và cho $x_1, \dots, x_k$ là một phần tử từ mỗi lớp liên hợp có nhiều hơn một phần tử. Khi đó
$$ |G| = |Z(G)| + \sum_{i = 1}^{k} [G : C_G(x_i)] , $$ {#eq:act-class-equation}
và mỗi chỉ số $[G : C_G(x_i)]$ lớn hơn 1 và chia hết $|G|$.
:::

::: proof
Các lớp phân hoạch $G$. Các lớp có một phần tử là các $\{z\}$ với $z \in Z(G)$, và chúng cho số hạng $|Z(G)|$. Lớp của $x_i$ có $[G : C_G(x_i)]$ phần tử theo @prop:act-class-size, và số này lớn hơn 1 do cách chọn $x_i$.
:::

::: lean thm:act-class-equation
:::

@fig:act-class-equation-bars vẽ hai phương trình lớp. Với $S_3$, phương trình là $6 = 1 + 2 + 3$: tâm tầm thường, hai chu trình độ dài 3 tạo thành một lớp, và ba phép chuyển vị tạo thành một lớp. Phương trình này là một điều kiện mạnh lên các cỡ, như các kết quả tiếp theo và @exr:act-order-p-cubed cho thấy.

::: figure fig:act-class-equation-bars {fig=a3-act-class-equation-bars width=0.85}
Phương trình lớp của $D_6$ và của $S_4$ dưới dạng thanh. Các phần tô đậm là tâm. Với $D_6$: $12 = 2 + 2 + 2 + 3 + 3$. Với $S_4$: $24 = 1 + 3 + 6 + 6 + 8$.
:::

## Các nhóm có cấp là lũy thừa của một số nguyên tố

::: definition def:act-p-group (p-nhóm)
Cho $p$ là một số nguyên tố. Một **p-nhóm** là một nhóm hữu hạn có cấp là một lũy thừa $p^k$ của $p$, với $k \geq 0$.
:::

::: lean def:act-p-group
:::

$D_4$ và $Q_8$ là các 2-nhóm cấp 8, và $\mathbb{Z}/27$ là một 3-nhóm. Khi một $p$-nhóm tác động lên một tập, mỗi quỹ đạo có cỡ chia hết $p^k$, nên mỗi quỹ đạo có nhiều hơn một điểm có cỡ chia hết cho $p$. Điều này cho một đồng dư thức.

::: proposition prop:act-fixed-points-mod-p (Điểm bất động của một p-nhóm)
Cho một $p$-nhóm $P$ tác động lên một tập hữu hạn $X$. Khi đó
$$ |X| \equiv |X^P| \pmod p . $$
:::

::: proof
Các quỹ đạo phân hoạch $X$. Các quỹ đạo có một điểm là các điểm của $X^P$. Mỗi quỹ đạo khác có cỡ $[P : P_x] > 1$, chia hết $|P| = p^k$ (@cor:act-orbit-divides), nên nó là một bội của $p$. Do đó $|X| - |X^P|$ là một bội của $p$.
:::

::: lean prop:act-fixed-points-mod-p
:::

::: proposition prop:act-p-group-center (Tâm của một p-nhóm)
Một $p$-nhóm $P$ với $|P| > 1$ có tâm với nhiều hơn một phần tử.
:::

::: proof
Cho $P$ tác động lên chính nó bằng phép liên hợp. Các điểm bất động là các phần tử của $Z(P)$, nên @prop:act-fixed-points-mod-p cho $|Z(P)| \equiv |P| \equiv 0 \pmod p$. Vì $e \in Z(P)$, tâm có ít nhất $p$ phần tử.
:::

::: lean prop:act-p-group-center
:::

::: corollary cor:act-order-p-squared (Các nhóm cấp p bình phương)
Mọi nhóm cấp $p^2$, với $p$ nguyên tố, đều là abel.
:::

::: proof
Cho $|G| = p^2$. Theo @prop:act-p-group-center, $|Z(G)|$ bằng $p$ hoặc $p^2$. Nếu nó bằng $p$ thì $G/Z(G)$ có cấp $p$, nên nó cyclic (@cor:cos-prime-order). Nhưng nếu $G/Z(G)$ cyclic thì $G$ là abel (@exr:hom-center-cyclic-quotient), và khi đó $Z(G) = G$, mâu thuẫn. Vậy $Z(G) = G$.
:::

::: lean cor:act-order-p-squared
:::

Vậy các nhóm cấp 4, 9, 25 và 49 đều là abel. Cấp 8 là lũy thừa nguyên tố đầu tiên có những nhóm không abel, đó là $D_4$ và $Q_8$; tâm của chúng có cấp 2, đúng như mệnh đề đòi hỏi.

::: check chk:act-class-equation
1. Viết phương trình lớp của $Q_8$.
2. Tìm tâm hóa tử của $s$ trong $D_4$ và kiểm tra rằng chỉ số của nó bằng cỡ của lớp của $s$.
3. Một nhóm cấp 27 có thể có tâm cấp 9 không?
4. Vì sao phương trình lớp $10 = 1 + 1 + 3 + 5$ là không thể?
:::
