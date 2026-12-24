---
title: "Chỉ số của nhóm các lũy thừa"
source: content/T5-local-fields/04-complete-dvrs/08-lcdv-powers.md
source_hash: "25941b18"
translator: agent
reviewed_by: ""
---

T2 đã chứng tỏ rằng $\mathbb{Q}_p^\times$ modulo các bình phương có $4$ phần tử với $p$ lẻ và $8$ phần tử với $p = 2$ (@prop:padl-squares). Khi đã biết cấu trúc của $K^\times$, ta có thể đếm các lớp modulo các lũy thừa bậc $m$ với mọi $m$. Gọi $\mu_m(K)$ là nhóm gồm mọi $x \in K$ với $x^m = 1$. Ta dùng [[normalized-absolute-value|giá trị tuyệt đối chuẩn hóa]] $\lvert x \rvert_K = q^{-v_K(x)}$.

::: theorem thm:lcdv-power-index (Chỉ số của nhóm các lũy thừa bậc $m$) {lean="none: chứng minh cần cấu trúc của nhóm đơn vị của một trường địa phương, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương, và cho $m \geq 1$ là một số nguyên không chia hết cho đặc số của $K$. Khi đó
$$ [K^\times : K^{\times m}] = \frac{m \cdot \lvert \mu_m(K) \rvert}{\lvert m \rvert_K} , \qquad [U_K : U_K^m] = \frac{\lvert \mu_m(K) \rvert}{\lvert m \rvert_K} . $$ {#eq:lcdv-power-index}
Ở đây $U_K^m$ là nhóm các lũy thừa bậc $m$ của các phần tử khả nghịch. Nếu $K$ có đặc số $p$ và $p$ là ước của $m$ thì chỉ số của $K^{\times m}$ là vô hạn.
:::

::: proof
Với một nhóm abel $A$, viết theo lối cộng, gọi $A[m]$ là hạt nhân và $mA$ là ảnh của phép nhân với $m$. Nếu $A[m]$ và $A/mA$ hữu hạn, đặt $h(A) = \lvert A/mA \rvert/\lvert A[m] \rvert$. Với một tích, ta có $h(A \times B) = h(A)h(B)$. Ta cần ba giá trị.

- $h(\mathbb{Z}) = m$, vì $\mathbb{Z}$ không có phần tử xoắn khác không.
- $h(A) = 1$ nếu $A$ hữu hạn, vì $\lvert mA \rvert = \lvert A \rvert/\lvert A[m] \rvert$.
- $h(\mathbb{Z}_p) = p^{v_p(m)}$, vì $m\mathbb{Z}_p = p^{v_p(m)}\mathbb{Z}_p$.

**Đặc số 0.** Theo @thm:lcdv-units-zero, nhóm $U_K$ là tích của một nhóm hữu hạn và $\mathbb{Z}_p^d$. Vậy $h(U_K) = p^{dv_p(m)}$, và $h(K^\times) = m\,h(U_K)$. Theo @prop:lcdv-over-qp, ta có $d = e_Kf$. Vậy
$$ \lvert m \rvert_K^{-1} = q^{v_K(m)} = p^{f \cdot e_Kv_p(m)} = p^{dv_p(m)} = h(U_K) . $$
Nhóm $K^\times[m]$ là $\mu_m(K)$, và nó nằm trong $U_K$. Từ đó ta được cả hai công thức.

**Đặc số $p$, với $p \nmid m$.** Bây giờ $U_K$ là tích của nhóm hữu hạn $\mu_{q - 1}$ và $\mathbb{Z}_p$-môđun $U_K^{(1)}$. Số nguyên $m$ khả nghịch trong $\mathbb{Z}_p$, nên $u \mapsto u^m$ là song ánh trên $U_K^{(1)}$. Vậy $h(U_K) = 1$ và $\lvert m \rvert_K = 1$.

**Đặc số $p$, với $p \mid m$.** Khi đó $K^{\times m} \subseteq K^{\times p}$. Trường $K$ đẳng cấu với $\mathbb{F}_q((t))$ theo @thm:lcdv-equal-characteristic, nên ta áp dụng được @thm:lcdv-units-p. Thương của $U_K^{(1)}$ theo các lũy thừa bậc $p$ là tích của vô hạn bản sao của $\mathbb{Z}_p/p\mathbb{Z}_p$. Vậy nhóm các lũy thừa bậc $p$ có chỉ số vô hạn trong $U_K^{(1)}$. Theo @eq:lcdv-three-parts, nhóm $K^\times/K^{\times p}$ cũng vô hạn.
:::

::: corollary cor:lcdv-square-classes (Các lớp bình phương) {lean="none: chứng minh cần chỉ số của các lũy thừa bậc m, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương mà trường thặng dư có $q$ phần tử.

1. Nếu $q$ lẻ thì $K^\times/K^{\times 2}$ có $4$ phần tử. Chúng là các lớp của $1, \varepsilon, \pi, \varepsilon\pi$, trong đó $\varepsilon$ là một phần tử khả nghịch mà lớp trong $k$ không phải là một bình phương.
2. Nếu $K$ là một mở rộng của $\mathbb{Q}_2$ có bậc $d$ thì $K^\times/K^{\times 2}$ có $2^{d + 2}$ phần tử.
3. Nếu $K$ có đặc số $2$ thì $K^\times/K^{\times 2}$ là vô hạn.
:::

::: proof
Ta có $\mu_2(K) = \{1, -1\}$, với hai phần tử nếu đặc số khác $2$. Nếu $q$ lẻ thì $\lvert 2 \rvert_K = 1$ và chỉ số là $4$. Bốn phần tử đã nêu nằm trong các lớp khác nhau: ta phân biệt chúng bằng định giá modulo $2$ và bằng lớp của phần khả nghịch modulo các bình phương trong $k^\times$. Nếu $K$ chứa $\mathbb{Q}_2$ thì $\lvert 2 \rvert_K^{-1} = 2^d$ và chỉ số là $2 \cdot 2 \cdot 2^d$. Phần 3 là khẳng định cuối của định lý.
:::

::: example ex:lcdv-square-classes-two (Tám lớp bình phương của $\mathbb{Q}_2$)
Một phần tử khả nghịch của $\mathbb{Z}_2$ là một bình phương khi và chỉ khi nó đồng dư với $1$ modulo $8$. Vậy các phần tử khả nghịch có bốn lớp, là lớp của $1, 3, 5, 7$. Thêm thừa số $2$, ta được
$$ 1, \; 5, \; 3, \; 7, \; 2, \; 10, \; 6, \; 14 . $$
@fig:lcdv-powers xếp các lớp phần tử khả nghịch theo mức. Các số $3$ và $7$ có mức $1$. Số $5$ có mức $2$, và $1$ đại diện cho mọi phần tử khả nghịch có mức ít nhất là $3$. Lớp của $5$ đặc biệt, và Chương 6 cho biết vì sao: $\mathbb{Q}_2(\sqrt5)$ là mở rộng bậc hai duy nhất của $\mathbb{Q}_2$ có trường thặng dư lớn hơn.
:::

::: figure fig:lcdv-powers {fig=t5-lcdv-powers width=0.95}
Tám lớp của $\mathbb{Q}_2^\times$ modulo các bình phương. Các cột là mức của phần khả nghịch, và các hàng là tính chẵn lẻ của định giá. Các phần tử của $U_K^{(3)} = 1 + 8\mathbb{Z}_2$ là các bình phương của các phần tử khả nghịch.
:::

::: example ex:lcdv-cube-classes (Chín lớp modulo lập phương trong $\mathbb{Q}_3$)
Định lý cho chỉ số $3 \cdot 1 \cdot 3 = 9$ khi $m = 3$ và $K = \mathbb{Q}_3$, vì $\mathbb{Q}_3$ không có căn bậc ba của đơn vị nào ngoài $1$. Nhóm $U_K^{(1)} = 1 + 3\mathbb{Z}_3$, xem như một $\mathbb{Z}_3$-môđun, được sinh bởi $4$, và $-1 = (-1)^3$. Vậy các lập phương trong số các phần tử khả nghịch là các phần tử khả nghịch đồng dư với $\pm1$ modulo $9$. Các đại diện của các lớp phần tử khả nghịch là $1, 2, 4$, và tất cả các lớp là lớp của
$$ 1, 2, 4, \quad 3, 6, 12, \quad 9, 18, 36 . $$
Với $K = \mathbb{Q}_3(\sqrt{-3})$, nhóm $\mu_3(K)$ có ba phần tử và $\lvert 3 \rvert_K = \frac19$, nên chỉ số là $3 \cdot 3 \cdot 9 = 81$.
:::

::: corollary cor:lcdv-power-open (Khi nào nhóm các lũy thừa bậc $m$ là mở) {lean="none: chứng minh cần chỉ số của các lũy thừa bậc m, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương và $m \geq 1$. Khi đó $K^{\times m}$ là mở trong $K^\times$ khi và chỉ khi đặc số của $K$ không là ước của $m$. Trong trường hợp này nó có chỉ số hữu hạn.
:::

::: proof
Nếu đặc số không là ước của $m$ thì $K^{\times m}$ là mở theo @prop:lhen-powers. Chỉ số hữu hạn theo định lý. Bây giờ cho $K$ có đặc số $p$, khi đó $K \cong \mathbb{F}_q((t))$, và cho $p$ là ước của $m$. Nếu $K^{\times m}$ là mở thì nó chứa một $U_K^{(n)}$ nào đó. Nhưng $1 + t^l$ với $l \geq n$ nguyên tố cùng nhau với $p$ không phải là một lũy thừa bậc $p$, vì mọi lũy thừa bậc $p$ là chuỗi theo $t^p$.
:::

Định lý này sẽ trở lại ở hai chỗ. T6 cần chỉ số này để tính cỡ của các nhóm chuẩn. Trong Chương 11, đặc số của $K$ khác $2$. Khi đó nhóm $K^\times/K^{\times 2}$ là một không gian vectơ trên $\mathbb{F}_2$ có số chiều $2$ hoặc $d + 2$, và ký hiệu Hilbert là một dạng song tuyến tính trên không gian đó.

::: check chk:lcdv-powers
1. Chỉ số của nhóm các lũy thừa bậc bốn trong $\mathbb{Q}_5^\times$ là bao nhiêu, và trong $\mathbb{Q}_2^\times$ là bao nhiêu?
2. Với những số nguyên tố $p$ nào thì mọi phần tử khả nghịch của $\mathbb{Z}_p$ là một lập phương?
3. Những lớp nào trong tám lớp của @ex:lcdv-square-classes-two chứa $-1$, $\frac12$ và $24$?
:::
