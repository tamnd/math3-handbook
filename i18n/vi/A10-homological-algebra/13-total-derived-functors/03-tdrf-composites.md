---
title: "Các hợp thành"
source: content/A10-homological-algebra/13-total-derived-functors/03-tdrf-composites.md
source_hash: "43755ca8"
translator: agent
reviewed_by: ""
---

## Một đẳng cấu

Cho $F\colon \mathcal{A} \to \mathcal{B}$ và $G\colon \mathcal{B} \to \mathcal{C}$ là các hàm tử cộng tính. Các nhóm $R^iG(R^jF(A))$ không xác định $R^n(GF)(A)$, và Chương 10 đã cần một dãy phổ. Với các hàm tử trên các phạm trù dẫn xuất, có một đẳng cấu. Ta phát biểu nó cho $\mathsf{K}^+$. Cùng chứng minh đó dùng được cho $\mathsf{K}(R)$ và cho phía trái.

::: theorem thm:tdrf-composite (Hàm tử dẫn xuất của một hợp thành) {lean="none: Mathlib có cấu xạ so sánh cho một hợp thành của các hàm tử dẫn xuất, nhưng không có điều kiện trên các lớp tương thích làm nó thành một đẳng cấu"}
Cho $\mathcal{L}$ là một lớp tương thích với $F$ trên $\mathsf{K}^+(\mathcal{A})$ và $\mathcal{M}$ là một lớp tương thích với $G$ trên $\mathsf{K}^+(\mathcal{B})$, và giả sử rằng $F(L) \in \mathcal{M}$ với mọi $L \in \mathcal{L}$. Khi đó $\mathcal{L}$ tương thích với $GF$, và có một đẳng cấu chính tắc
$$ \zeta\colon \mathbf{R}(GF) \to \mathbf{R}G \circ \mathbf{R}F . $$ {#eq:tdrf-composite}
:::

::: proof
Cho $L \in \mathcal{L}$ là acyclic. Khi đó $F(L)$ là $0$ trong $\mathsf{D}(\mathcal{B})$, nên nó là acyclic. Nó nằm trong $\mathcal{M}$, nên $G(F(L)) = 0$ trong $\mathsf{D}(\mathcal{C})$. Đây là điều kiện 2 cho $GF$, và điều kiện 1 không phụ thuộc vào hàm tử. Vậy $\mathbf{R}(GF)$ tồn tại.

Hai phép biến đổi $\eta$ cho một hợp thành tự nhiên $GF(A) \to \mathbf{R}G(F(A)) \to \mathbf{R}G(\mathbf{R}F(A))$. Theo tính chất phổ dụng, nó là $\zeta_A\eta_A$ với đúng một $\zeta$. Với $L \in \mathcal{L}$, ánh xạ thứ nhất là một đẳng cấu vì $F(L) \in \mathcal{M}$, và ánh xạ thứ hai là một đẳng cấu vì $L \in \mathcal{L}$. Hơn nữa $\eta_L$ là một đẳng cấu đối với $GF$. Vậy $\zeta_L$ là một đẳng cấu, và mỗi vật của $\mathsf{D}^+(\mathcal{A})$ đẳng cấu với một $L$ như vậy.
:::

Cho $F$ và $G$ là khớp trái, và cho $\mathcal{A}$ và $\mathcal{B}$ có đủ vật nội xạ. Theo @prop:tdrf-classes, giả thiết đúng nếu $F$ gửi các vật nội xạ đến các vật $G$-acyclic. Đây là điều kiện của @thm:grss-grothendieck. Không thể bỏ nó đi (@fig:tdrf-composite).

::: example ex:tdrf-no-composite (Một hợp thành không được như vậy)
Cho $F = G = \operatorname{Hom}(\mathbb{Z}/2, -)$ trên các nhóm abel. Một nhóm $V$ với $2V = 0$ có $F(V) = V$, nên $GF = F$ và $\mathbf{R}(GF) = \mathbf{R}F$. Nhóm $\mathbb{Q}/\mathbb{Z}$ là nội xạ, nên $\mathbf{R}(GF)(\mathbb{Q}/\mathbb{Z}) = \mathbf{R}F(\mathbb{Q}/\mathbb{Z}) = \mathbb{Z}/2$. Nhưng $\mathbf{R}G(\mathbb{Z}/2)$ có đối đồng điều $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$ và $\operatorname{Ext}^1(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$. Nhóm nội xạ $\mathbb{Q}/\mathbb{Z}$ đi đến $\mathbb{Z}/2$, và nhóm này không $G$-acyclic.
:::

::: figure fig:tdrf-composite {fig=a10-tdrf-composite width=0.95}
Giả thiết về một hợp thành. Lớp $\mathcal{L}$ phải rơi vào $\mathcal{M}$, khi đó một giải thức của $A$ phục vụ cả hai hàm tử. Bên dưới: $\mathbb{Q}/\mathbb{Z}$ rơi ra ngoài, tại $\mathbb{Z}/2$, và cần một giải thức thứ hai.
:::

## Dãy phổ đằng sau nó

Các phép cắt cụt của $B = \mathbf{R}F(A)$ cho một dãy phổ có cùng trang $2$ và cùng giới hạn với dãy phổ Grothendieck (@fig:tdrf-truncation).

::: theorem thm:tdrf-spectral (Dãy phổ của các phép cắt cụt) {lean="none: phát biểu dùng dãy phổ của các phép cắt cụt của một phức, mà Mathlib không có"}
Cho $G\colon \mathcal{B} \to \mathcal{C}$ là khớp trái, cho $\mathcal{B}$ có đủ vật nội xạ, và cho $B$ là một phức trong $\mathcal{B}$ với $H^i(B) = 0$ với $i < 0$. Có một dãy phổ tự nhiên hội tụ ở góc phần tư thứ nhất
$$ E_2^{a,b} = R^aG(H^b(B)) \Rightarrow H^{a+b}(\mathbf{R}G(B)) . $$ {#eq:tdrf-spectral}
Với $B = \mathbf{R}F(A)$, trong đó $A$ thuộc $\mathcal{A}$, dưới giả thiết của @thm:grss-grothendieck, nó là $R^aG(R^bF(A)) \Rightarrow R^{a+b}(GF)(A)$.
:::

::: proof
Ánh xạ $B \to \tau^{\geq 0}B$ là một tựa đẳng cấu. Vậy ta có thể thay $B$ bằng $\tau^{\geq 0}B$, một phức bị chặn dưới, và $\mathbf{R}G(B)$ được định nghĩa. Viết $T = \mathbf{R}G$ và $B_p = \tau^{\leq -p}B$ với $p \in \mathbb{Z}$. Theo @prop:chcx-truncation, thương $B_p/B_{p+1}$ tựa đẳng cấu với $H^{-p}(B)[p]$. Vậy có một tam giác
$$ B_{p+1} \to B_p \to H^{-p}(B)[p] \to B_{p+1}[1] , $$ {#eq:tdrf-truncation-triangle}
và nó là tự nhiên theo $B$. Đặt
$$ D^{p,q} = H^{p+q}(T(B_p)), \qquad E^{p,q} = H^{p+q}\bigl(T(H^{-p}(B)[p])\bigr) = R^{2p+q}G(H^{-p}(B)) . $$
*Cặp khớp.* Các dãy khớp dài đối đồng điều của $T$ áp dụng cho @eq:tdrf-truncation-triangle lập thành một cặp khớp, với $i$ có song bậc $(-1, 1)$, $j$ có song bậc $(0, 0)$ và $k$ có song bậc $(1, 0)$. Chứng minh của @thm:spsq-derived-couple dùng được trong phạm trù abel $\mathcal{C}$, với các phủ của Chương 1 thay cho các phần tử. Vậy cặp khớp cho các trang $E_r$ với $r \geq 1$, trong đó $d_r$ có song bậc $(r, 1-r)$.

*Các chỉ số.* Đặt $E_{r+1}^{a,b} = E_r^{p,q}$ với $p = -b$ và $q = a + 2b$. Khi đó $a = 2p + q$ và $a + b = p + q$, nên trang $1$ của cặp khớp trở thành $R^aG(H^b(B))$ trên trang $2$. Vi phân $d_r$ thay đổi $b = -p$ một lượng $-r$ và $a = 2p + q$ một lượng $r + 1$. Đây là quy tắc @eq:spsq-bidegree cho trang $r + 1$.

*Sự hội tụ.* Cho $n = p + q$. Ta có $B_p = 0$ trong $\mathsf{D}(\mathcal{B})$ với $p > 0$. Vật thứ ba của $B_p \to B$ là $\tau^{\geq 1-p}B$, và nó có một giải thức gồm các vật nội xạ ở các bậc $\geq 1 - p$. Vậy $D^{p,n-p} \to H^n(T(B))$ là một đẳng cấu với $p \leq -n$. Cho $\Phi^p$ là ảnh của $D^{p,n-p}$ trong $H^n(T(B))$. Đây là một bộ lọc hữu hạn, với $\Phi^{-n} = H^n(T(B))$ và $\Phi^1 = 0$. Với $r$ lớn, @eq:spsq-explicit có tử số $\ker k = \operatorname{im} j$ và mẫu số $j(\ker(D^{p,q} \to H^n(T(B))))$. Vì $\ker j = iD^{p+1,q-1}$, thương là $\Phi^p/\Phi^{p+1}$.

Với $B = \mathbf{R}F(A)$, giới hạn là $H^n(\mathbf{R}G(\mathbf{R}F(A))) \cong R^n(GF)(A)$ theo @thm:tdrf-composite.
:::

::: figure fig:tdrf-truncation {fig=a10-tdrf-truncation width=0.9}
Phức $B$ được tạo từ các vật đối đồng điều của nó bằng các phép cắt cụt $B_p$. Hàm tử $\mathbf{R}G$ biến mỗi khối $H^b(B)[-b]$ thành hàng $b$ của trang $2$, và các tam giác giữa các khối cho các vi phân.
:::

Dãy phổ nhìn các khối và các tam giác giữa chúng, mỗi lần một trang. Phức $\mathbf{R}G(B)$ có tất cả những điều đó.

::: check chk:tdrf-composites
1. Cho $G$ là khớp. @thm:tdrf-composite nói gì?
2. Giả sử rằng $H^b(B) = 0$ với $b \neq 0, 1$. Những vi phân nào của @eq:tdrf-spectral có thể khác $0$, và dãy khớp dài thu được là gì?
3. Viết hai vế của @eq:tdrf-spectral với $G = \operatorname{Hom}(\mathbb{Z}/2, -)$ và $B = \mathbf{R}G(\mathbb{Q}/\mathbb{Z})$.
:::
