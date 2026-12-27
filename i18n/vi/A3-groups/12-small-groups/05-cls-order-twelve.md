---
title: Cấp 12
source: content/A3-groups/12-small-groups/05-cls-order-twelve.md
source_hash: "5006981d"
translator: agent
reviewed_by: ""
---

Bốn nhóm cấp 12 là quen thuộc. Đó là nhóm cyclic $\mathbb{Z}/12$, tích $\mathbb{Z}/2 \times \mathbb{Z}/6$, nhóm đối xứng $D_6$ của một lục giác đều, và nhóm các phép quay của một tứ diện đều, mà Chương 2 đã đồng nhất với $A_4$ (@sec:cos-converse). Nhóm thứ năm ít quen thuộc hơn. Chương 7 đã dựng nó thành một tích nửa trực tiếp $\mathbb{Z}/3 \rtimes \mathbb{Z}/4$ (@ex:sdp-order-12). @fig:cls-profiles-twelve cho thấy năm phân bố đều khác nhau.

::: figure fig:cls-profiles-twelve {fig=a3-cls-profiles-twelve width=0.75}
Phân bố cấp của năm nhóm cấp 12. Mỗi hàng là một nhóm và mỗi cột là một cấp $d$; hình tròn đếm các phần tử cấp $d$, với diện tích tỉ lệ với số đếm. Các hàng xanh lam là các nhóm abel. Chỉ $\mathrm{Dic}_3$ có phần tử cấp 4 mà không cyclic.
:::

## Nhóm dicyclic

::: definition def:cls-dicyclic (Nhóm dicyclic)
**Nhóm dicyclic** $\mathrm{Dic}_3$ là tích nửa trực tiếp $\mathbb{Z}/3 \rtimes_\varphi \mathbb{Z}/4$ với $\varphi_1(x) = -x$. Trong nhóm này, $b = (1, 0)$ có cấp 3, $y = (0, 1)$ có cấp 4, và $y b y^{-1} = b^{-1}$. Mọi phần tử có dạng $b^i y^j$ với $0 \leq i < 3$ và $0 \leq j < 4$.
:::

::: lean def:cls-dicyclic
:::

Phần tử $y^2$ tác động lên $\langle b \rangle$ bởi $\varphi_2 = \varphi_1^2$, đó là ánh xạ đồng nhất. Vậy $y^2$ giao hoán với $b$ và với $y$, và nó nằm trong tâm. Nó là phần tử cấp 2 duy nhất: một phần tử $b^i y^j$ với $j$ lẻ có cấp 4, và một phần tử với $j = 2$ và $i \neq 0$ có cấp 6. Vậy phân bố của $\mathrm{Dic}_3$ là $1{:}1 \ 2{:}1 \ 3{:}2 \ 4{:}6 \ 6{:}2$. Tâm là $\{e, y^2\}$, và nhóm thương theo tâm là một nhóm cấp 6 không abel, nên nó là $S_3$.

@fig:cls-dicyclic vẽ đồ thị Cayley của $\mathrm{Dic}_3$ với các phần tử sinh $b$ và $y$. Bốn lớp kề của $\langle b \rangle$ là các tam giác. Phép nhân bên phải với $b$ quay các tam giác của các lớp kề $\langle b \rangle$ và $\langle b \rangle y^2$ theo một chiều và hai tam giác còn lại theo chiều kia, vì $b^i y b = b^{i - 1} y$.

::: figure fig:cls-dicyclic {fig=a3-cls-dicyclic width=0.6}
Đồ thị Cayley của $\mathrm{Dic}_3$ với các phần tử sinh $b$ (mũi tên xanh lam) và $y$ (mũi tên cam). Bốn nhóm ba điểm là các lớp kề $\langle b \rangle y^j$. Các mũi tên cam chạy vòng theo ba vòng tròn, và bốn bước theo chúng đưa bạn về chỗ cũ, vì $y^4 = e$.
:::

Phần tử $a = b y^2$ có cấp 6, và với $x = y$ nó thỏa mãn $x^2 = y^2 = a^3$ và $x a x^{-1} = a^{-1}$. Vậy theo định lý von Dyck, $\mathrm{Dic}_3$ là một nhóm thương của $\langle a, x \mid a^6, \ x^2 = a^3, \ x a x^{-1} = a^{-1} \rangle$. Với $a^4$, $x^2 = a^2$ thay cho $a^6$, $x^2 = a^3$, cùng các quan hệ đó cho $Q_8$ (@exr:pres-quaternion). Với mỗi $n \geq 2$, các quan hệ $a^{2n}$, $x^2 = a^n$ và $x a x^{-1} = a^{-1}$ xác định một nhóm cấp $4n$, nhóm dicyclic $\mathrm{Dic}_n$, và $\mathrm{Dic}_2 = Q_8$.

## Phân loại

Ta cần một sự kiện về $S_4$.

::: lemma lem:cls-s4-twelve (Nhóm con cấp 12 trong S4)
Nhóm con cấp 12 duy nhất trong $S_4$ là $A_4$.
:::

::: proof
Cho $H \leq S_4$ với $|H| = 12$. Nó có chỉ số 2, nên nó chứa bình phương của mọi phần tử của $S_4$ (@lem:cos-index-two-squares). Một 3-chu trình $c$ có cấp 3, nên $c = c^4 = (c^2)^2$ là một bình phương. Bình phương của $(1\ 2\ 3\ 4)$ là $(1\ 3)(2\ 4)$, và tương tự $(1\ 2)(3\ 4)$ và $(1\ 4)(2\ 3)$ là bình phương của các 4-chu trình. Vậy $H$ chứa $e$, tám 3-chu trình và ba tích của hai chuyển vị rời nhau. Đó là 12 phần tử, đều chẵn, nên $H = A_4$.
:::

::: lean lem:cls-s4-twelve
:::

::: theorem thm:cls-order-twelve (Các nhóm cấp 12)
Mọi nhóm cấp 12 đều đẳng cấu với đúng một trong các nhóm
$$ \mathbb{Z}/12, \qquad \mathbb{Z}/2 \times \mathbb{Z}/6, \qquad A_4, \qquad D_6, \qquad \mathrm{Dic}_3 . $$
:::

::: proof
Các phân bố ở @fig:cls-profiles-twelve đều khác nhau, nên không có hai nhóm nào trong năm nhóm đẳng cấu. Cho $|G| = 12 = 2^2 \cdot 3$. Theo @thm:syl-third, số $n_3$ các 3-nhóm con Sylow chia hết 4 và đồng dư với 1 theo môđun 3, nên $n_3 = 1$ hoặc $n_3 = 4$.

*Trường hợp $n_3 = 1$.* 3-nhóm con Sylow $N$ là chuẩn tắc, và một 2-nhóm con Sylow $H$ cấp 4 giao với nó bằng $\{e\}$, nên $H$ là một phần bù và $G \cong \mathbb{Z}/3 \rtimes_\varphi H$ (@thm:sdp-internal-semidirect). Theo @prop:cls-p-squared, $H$ là $\mathbb{Z}/4$ hoặc $\mathbb{Z}/2 \times \mathbb{Z}/2$, và $\varphi$ là một đồng cấu từ $H$ vào $\operatorname{Aut}(\mathbb{Z}/3) = \{x \mapsto x, \ x \mapsto -x\}$. @ex:sdp-order-12 xét qua các lựa chọn. Với $H = \mathbb{Z}/4$, $\varphi$ tầm thường cho $\mathbb{Z}/12$, và $\varphi_1(x) = -x$ cho $\mathrm{Dic}_3$. Với $H = \mathbb{Z}/2 \times \mathbb{Z}/2$, $\varphi$ tầm thường cho $\mathbb{Z}/3 \times \mathbb{Z}/2 \times \mathbb{Z}/2 \cong \mathbb{Z}/2 \times \mathbb{Z}/6$, và ba lựa chọn còn lại đều cho $D_6$.

*Trường hợp $n_3 = 4$.* Cho $P_1, \dots, P_4$ là các 3-nhóm con Sylow. $G$ tác động lên chúng bằng phép liên hợp, và điều này cho một đồng cấu $\psi : G \to S_4$. Theo @thm:syl-second tác động có một quỹ đạo, nên nhóm con ổn định $N_G(P_1)$ của $P_1$ có chỉ số 4, và nó có cấp 3. Nó chứa $P_1$, nên nó bằng $P_1$, và tương tự với mỗi $P_i$. Hạt nhân của $\psi$ cố định mọi $P_i$, nên nó nằm trong $P_1 \cap P_2$, tức là $\{e\}$, vì hai nhóm con cấp 3 khác nhau chỉ giao nhau tại $e$. Vậy $\psi$ là đơn ánh, và $G$ đẳng cấu với ảnh của nó, một nhóm con cấp 12 trong $S_4$. Theo @lem:cls-s4-twelve ảnh đó là $A_4$.
:::

Trường hợp thứ hai cho thấy thêm về $A_4$. Bốn 3-nhóm con Sylow của nó chứa tám phần tử cấp 3, và bốn phần tử còn lại tạo thành 2-nhóm con Sylow duy nhất $\{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$. Trong tứ diện của @fig:cls-tetrahedron-a4, các 3-nhóm con Sylow là các phép quay quanh bốn trục đi qua một đỉnh và tâm của mặt đối diện. Các phần tử cấp 2 là các phép quay nửa vòng quanh ba trục đi qua trung điểm của các cạnh đối diện.

::: figure fig:cls-tetrahedron-a4 {fig=a3-cls-tetrahedron-a4 width=0.9}
$A_4$ là nhóm các phép quay của một tứ diện đều. (a) Một trục qua một đỉnh và tâm của mặt đối diện; các phép quay $120^\circ$ và $240^\circ$ có cấp 3, và bốn trục như vậy cho tám phần tử. (b) Một trục qua trung điểm của hai cạnh đối diện; phép quay nửa vòng có cấp 2, và ba trục như vậy cho ba phần tử.
:::

Vậy năm nhóm cấp 12 chia theo $n_3$. Trong bốn nhóm, 3-nhóm con Sylow là chuẩn tắc, và các nhóm này được dựng từ nó và một nhóm cấp 4. Trong $A_4$ thì ngược lại, 2-nhóm con Sylow là chuẩn tắc, và $A_4 \cong (\mathbb{Z}/2 \times \mathbb{Z}/2) \rtimes \mathbb{Z}/3$, trong đó một 3-chu trình hoán vị ba phần tử cấp 2.

::: check chk:cls-order-twelve
1. Tìm một phần tử cấp 6 trong $D_6$, và chứng minh rằng $D_6$ không có phần tử cấp 4.
2. Cho $G = \mathbb{Z}/3 \rtimes \mathbb{Z}/4$ như ở @def:cls-dicyclic. Tính $(b y)^2$ và cấp của $b y$.
3. Những nhóm nào trong năm nhóm cấp 12 có 2-nhóm con Sylow chuẩn tắc?
:::
