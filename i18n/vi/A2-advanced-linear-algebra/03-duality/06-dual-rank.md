---
title: Hạng không cần tọa độ
source: content/A2-advanced-linear-algebra/03-duality/06-dual-rank.md
source_hash: "eff90837"
translator: agent
reviewed_by: ""
---

A1 đã chứng minh rằng không gian hàng và không gian cột của một ma trận có cùng số chiều (@thm:row-rank-column-rank). Chứng minh đó đếm các phần tử trụ trong dạng bậc thang rút gọn. Mệnh đề là về $A$ và $A^{\mathsf T}$, và @thm:dual-map-matrix nói rằng $A^{\mathsf T}$ là ma trận của ánh xạ đối ngẫu. Vậy định lý phải là một mệnh đề về $T$ và $T'$. Mục này chứng minh nó dưới dạng đó, không cần rút gọn hàng.

## Hạng của ánh xạ đối ngẫu

::: theorem thm:dual-map-rank (Một ánh xạ và đối ngẫu của nó có cùng hạng)
Cho $V$ và $W$ hữu hạn chiều, và cho $T \colon V \to W$ là tuyến tính. Khi đó
$$ \operatorname{im} T' = (\ker T)^0 \qquad \text{và} \qquad \operatorname{rank} T' = \operatorname{rank} T . $$ {#eq:dual-rank}
:::

::: proof
Theo @prop:dual-map-kernel, $\ker T' = (\operatorname{im} T)^0$. Theo định lý hạng và số khuyết cho $T'$ và @thm:dual-annihilator-dimension cho $\operatorname{im} T$ bên trong $W$,
$$ \operatorname{rank} T' = \dim W^{*} - \dim (\operatorname{im} T)^0 = \dim W - (\dim W - \operatorname{rank} T) = \operatorname{rank} T . $$
Về ảnh: nếu $\psi$ nằm trong $W^{*}$ và $v$ nằm trong $\ker T$ thì $T'(\psi)(v) = \psi(Tv) = 0$. Vậy $\operatorname{im} T' \subseteq (\ker T)^0$. Theo định lý hạng và số khuyết cho $T$ và @eq:dual-annihilator-dimension, $\dim (\ker T)^0 = \dim V - \dim \ker T = \operatorname{rank} T$. Số này bằng $\operatorname{rank} T'$, nên hai không gian con bằng nhau.
:::

::: lean thm:dual-map-rank
:::

Bây giờ áp dụng điều này cho một ma trận. Cho $A$ là một ma trận cỡ $m \times n$ trên trường $F$, và cho $T \colon F^n \to F^m$ là $Tx = Ax$. Hạng của $T$ là số chiều của không gian cột của $A$. Theo @thm:dual-map-matrix, ma trận của $T'$ trong các cơ sở chính tắc đối ngẫu là $A^{\mathsf T}$, nên hạng của $T'$ là số chiều của không gian cột của $A^{\mathsf T}$, tức là không gian hàng của $A$.

::: corollary cor:dual-row-rank (Hạng hàng bằng hạng cột)
Với mỗi ma trận $A$ trên một trường, không gian hàng và không gian cột có cùng số chiều.
:::

::: lean cor:dual-row-rank
:::

Chứng minh không dùng dạng bậc thang và không dùng phần tử trụ. Nó dùng việc một không gian con và linh hóa tử của nó có số chiều bù nhau, và việc $T'$ triệt tiêu đúng những phiếm hàm triệt tiêu trên ảnh của $T$. Phần còn lại là định lý hạng và số khuyết.

## Hàng là phiếm hàm

@eq:dual-rank cũng cho biết những phiếm hàm nào là tổ hợp của các hàng. Hàng $i$ của $A$ là phiếm hàm $x \mapsto (Ax)_i$, tức là $T'(e_i^{*})$ với phiếm hàm tọa độ thứ $i$ là $e_i^{*}$ trên $F^m$. Vậy không gian hàng của $A$, khi đọc như một không gian các phiếm hàm, là ảnh của $T'$. Định lý nói rằng nó là $(\ker A)^0$: một phiếm hàm là tổ hợp của các hàng đúng khi nó bằng không trên không gian null.

::: example ex:dual-rank-example (Một ma trận hạng 1)
Cho
$$ A = \begin{pmatrix} 1 & 2 & 1 \\ 2 & 4 & 2 \end{pmatrix} . $$
Không gian null là mặt phẳng $x + 2y + z = 0$ trong $\mathbb{R}^3$, có số chiều 2. Linh hóa tử của nó có số chiều $3 - 2 = 1$, và nó được sinh bởi phiếm hàm $x + 2y + z$. Các hàng $(1, 2, 1)$ và $(2, 4, 2)$ sinh ra cùng đường thẳng đó. Cả hai hạng đều bằng 1.
:::

Trong $\mathbb{R}^n$, A1, Chương 10 phát biểu sự kiện này thành “không gian hàng và không gian null là phần bù trực giao của nhau”. Phiên bản ở đây không cần tích vô hướng, nên nó đúng trên mọi trường. Trên $\mathbb{F}_2$, phần bù trực giao có thể cắt chính không gian đó, như trong @pit:dual-annihilator-not-complement, nhưng mệnh đề về linh hóa tử vẫn đúng.

::: remark rem:dual-rank-infinite (Vô hạn chiều)
@prop:dual-map-kernel đúng với số chiều bất kỳ. Với sự tồn tại của cơ sở, $\operatorname{im} T' = (\ker T)^0$ cũng vậy: một phiếm hàm bằng không trên $\ker T$ phân tích qua $V/\ker T \cong \operatorname{im} T$, và một phiếm hàm trên không gian con $\operatorname{im} T$ mở rộng được lên $W$ bằng cách mở rộng một cơ sở. Hạng, là một bản số, đòi hỏi cẩn thận hơn, và ta không dùng nó.
:::

::: check chk:dual-rank
1. Một ma trận cỡ $4 \times 6$ có không gian null số chiều 3. Không gian hàng của nó có số chiều bao nhiêu, và không gian null của $A^{\mathsf T}$ thì sao?
2. Phiếm hàm $x - y$ có phải là tổ hợp của các hàng của $\begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix}$ không? Dùng không gian null để quyết định.
3. Cho $T \colon V \to W$ là toàn ánh, với $V$ và $W$ hữu hạn chiều. $\ker T'$ là gì?
:::
