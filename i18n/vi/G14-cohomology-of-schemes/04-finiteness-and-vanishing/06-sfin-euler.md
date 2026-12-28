---
title: "Đặc trưng Euler"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/06-sfin-euler.md
source_hash: "af9c2b1f"
translator: agent
reviewed_by: ""
---

## Những con số có bước nhảy và một con số không có bước nhảy

Trên $\mathbb{P}^1_k$, các số $h^0$ và $h^1$ của $\mathcal{O}(m)$ tuân theo các quy tắc khác nhau với $m \geq 0$ và với $m \leq -2$. Hiệu của chúng tuân theo một quy tắc duy nhất.

| $m$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0$ | $0$ | $0$ | $0$ | $0$ | $1$ | $2$ | $3$ |
| $h^1$ | $3$ | $2$ | $1$ | $0$ | $0$ | $0$ | $0$ |
| $h^0 - h^1$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |

Trong @cor:cpsp-numbers, ta đã thấy điều tương tự cho mọi $\mathbb{P}^n_k$. Mục 4.5 cho phép ta lập tổng đan dấu cho mỗi bó mạch lạc trên một lược đồ riêng.

::: definition def:sfin-euler (Đặc trưng Euler) {lean="none: định nghĩa dùng đối đồng điều của các bó mạch lạc trên các lược đồ, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ riêng trên một trường $k$ và $\mathcal{F}$ là một bó mạch lạc trên $X$. **Đặc trưng Euler của bó mạch lạc** $\mathcal{F}$ là số nguyên
$$ \chi(X, \mathcal{F}) = \sum_{i \geq 0} (-1)^i h^i(X, \mathcal{F}) , \qquad h^i(X, \mathcal{F}) = \dim_k H^i(X, \mathcal{F}) . $$ {#eq:sfin-euler}
Ta cũng viết $\chi(\mathcal{F})$.
:::

Theo @thm:sfin-proper, mọi $h^i$ đều hữu hạn, và chỉ có hữu hạn số trong chúng khác $0$. Đặc trưng này phụ thuộc vào $k$: trên $\mathbb{R}$, đặc trưng Euler của $\mathcal{O}$ trên $\mathbb{P}^1_{\mathbb{C}}$ là $2$, còn trên $\mathbb{C}$ thì nó là $1$.

::: proposition prop:sfin-euler (Các quy tắc cho đặc trưng Euler) {lean="none: phát biểu dùng đối đồng điều của các bó mạch lạc trên các lược đồ, mà thư viện này chưa phát biểu"}
Cho $X$ và $X'$ là các lược đồ riêng trên một trường $k$, và cho $\mathcal{F}$ là một bó mạch lạc trên $X$.

1. Với một dãy khớp $0 \to \mathcal{F}_1 \to \mathcal{F}_2 \to \cdots \to \mathcal{F}_r \to 0$ các bó mạch lạc trên $X$, ta có $\sum_{j=1}^r (-1)^j\chi(\mathcal{F}_j) = 0$. Với $r = 3$, đẳng thức này là $\chi(\mathcal{F}_2) = \chi(\mathcal{F}_1) + \chi(\mathcal{F}_3)$.
2. Với một mở rộng trường $K/k$, ta có $\chi(X_K, \mathcal{F}_K) = \chi(X, \mathcal{F})$.
3. Với một bó mạch lạc $\mathcal{G}$ trên $X'$, ta có $\chi(X \times_k X', \mathcal{F} \boxtimes \mathcal{G}) = \chi(X, \mathcal{F})\,\chi(X', \mathcal{G})$.
4. Với một cấu xạ hữu hạn $f : X \to X'$ trên $k$, ta có $\chi(X', f_\ast\mathcal{F}) = \chi(X, \mathcal{F})$.
:::

::: proof

1. Với $r = 3$, dãy khớp dài của đối đồng điều là một phức khớp bị chặn gồm các không gian hữu hạn chiều. Theo @prop:chcx-euler, tổng đan dấu các số chiều của nó bằng $0$. Ta nhóm các số hạng theo từng bó và được khẳng định. Với $r > 3$, gọi $\mathcal{N}$ là ảnh của $\mathcal{F}_{r-2} \to \mathcal{F}_{r-1}$. Dãy đã cho tách thành $0 \to \mathcal{F}_1 \to \cdots \to \mathcal{F}_{r-2} \to \mathcal{N} \to 0$ và $0 \to \mathcal{N} \to \mathcal{F}_{r-1} \to \mathcal{F}_r \to 0$. Bằng quy nạp theo $r$, tổng đan dấu là $\pm(\chi(\mathcal{N}) - \chi(\mathcal{F}_{r-1}) + \chi(\mathcal{F}_r)) = 0$. Với $r = 1$ và $r = 2$, khẳng định đúng vì các bó đẳng cấu có cùng $\chi$.

2. Lược đồ $X_K$ là riêng trên $K$. Một mở rộng trường là phẳng, nên $H^i(X_K, \mathcal{F}_K) \cong K \otimes_k H^i(X, \mathcal{F})$ theo @thm:cech-flat-base-change. Các số chiều bằng nhau.

3. Đặt $a_i = h^i(X, \mathcal{F})$ và $b_j = h^j(X', \mathcal{G})$. Theo @thm:cech-kunneth, vế trái là $\sum_{i,j} (-1)^{i+j}a_ib_j$. Tổng này bằng $\bigl(\sum_i (-1)^ia_i\bigr)\bigl(\sum_j (-1)^jb_j\bigr)$.

4. Mọi $h^i$ đều bằng nhau, theo @cor:cech-affine-morphism.
:::

Chẳng hạn, đẳng thức $\chi(\mathcal{O}(a, b)) = (a + 1)(b + 1)$ trên $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$ suy ra từ phần 3. Phần 1 làm cho $\chi$ dễ tính: ta chỉ cần các bó trong một dãy, và không cần cấu xạ nối nào. Nếu $X$ là một lược đồ con đóng của $\mathbb{P}^n_k$ thì @thm:sfin-serre cho ta
$$ \chi(X, \mathcal{F}(m)) = h^0(X, \mathcal{F}(m)) \quad \text{với mọi giá trị đủ lớn của } m . $$ {#eq:sfin-euler-large}
Vậy $\chi$ đếm các lát cắt ở các bậc lớn. Chương 9 chỉ ra rằng đó là một đa thức theo $m$.

## Giống số học

::: definition def:sfin-arithmetic-genus (Giống số học) {lean="none: định nghĩa dùng đối đồng điều của các bó mạch lạc trên các lược đồ, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ riêng khác rỗng có số chiều $n$ trên một trường $k$. **Giống số học** của $X$ là
$$ p_a(X) = (-1)^n\bigl(\chi(X, \mathcal{O}_X) - 1\bigr) . $$ {#eq:sfin-arithmetic-genus}
:::

Cho $X$ là một đường cong, ở đây nghĩa là $n = 1$. Theo @thm:shfc-vanishing, $H^i(X, \mathcal{O}_X) = 0$ với $i > 1$. Vậy $p_a(X) = 1 - h^0(\mathcal{O}_X) + h^1(\mathcal{O}_X)$. Nếu $H^0(X, \mathcal{O}_X) = k$ thì $p_a(X) = h^1(X, \mathcal{O}_X)$.

::: example ex:sfin-plane-curves (Các đường cong phẳng và các mặt trong không gian)
Cho $F \neq 0$ là một dạng bậc $d \geq 1$ theo ba biến và $X = V_+(F) \subset \mathbb{P}^2_k$. Theo @prop:cpsp-hypersurface, $h^0(\mathcal{O}_X) = 1$ và
$$ p_a(X) = h^1(\mathcal{O}_X) = \binom{d-1}{2} . $$ {#eq:sfin-plane-genus}
Số này là $0, 0, 1, 3, 6$ với $d = 1, 2, 3, 4, 5$. Đường cong $X$ có thể kỳ dị, khả quy hoặc không rút gọn: chỉ có $d$ là có vai trò (@fig:sfin-genus). Nói riêng, đường thẳng kép $x^2 = 0$ có $p_a = 0$, giống như một đường conic trơn.

Với một dạng bậc $d$ theo bốn biến và mặt $X \subset \mathbb{P}^3_k$ của nó, ta được $\chi(\mathcal{O}_X) = 1 + \binom{d-1}{3}$. Số này là $1, 1, 2, 5$ với $d = 2, 3, 4, 5$, và $p_a(X) = \binom{d-1}{3}$.
:::

::: figure fig:sfin-genus {fig=g14-sfin-genus width=1.0}
Các điểm thực của ba đường cong phẳng bậc $4$, tất cả đều có $p_a = 3$. Trái: một đường cong trơn. Giữa: $(x^2 + y^2)^2 = x^3 - 3xy^2$ với một điểm bội ba. Phải: hai elip cắt nhau tại bốn điểm.
:::

::: example ex:sfin-three-leaves (Đường cong có ba cánh)
Cho $X$ là đường cong ở giữa của @fig:sfin-genus trên $\mathbb{C}$. Với $t = y/x$, ta được phép tham số hóa
$$ x = \frac{1 - 3t^2}{(1 + t^2)^2} , \qquad y = \frac{t(1 - 3t^2)}{(1 + t^2)^2} . $$
Đây là phép chuẩn hóa $\nu : \mathbb{P}^1 \to X$. Gọi $\mathcal{T}$ là đối hạt nhân của ánh xạ đơn ánh $\mathcal{O}_X \to \nu_\ast\mathcal{O}_{\mathbb{P}^1}$. Bó này có giá gồm các điểm kỳ dị, nên $\chi(\mathcal{T}) = h^0(\mathcal{T})$. Theo phần 1 và phần 4 của @prop:sfin-euler, ta có
$$ h^0(\mathcal{T}) = \chi(\mathcal{O}_{\mathbb{P}^1}) - \chi(\mathcal{O}_X) = 1 - (1 - 3) = 3 . $$
Ta có thể thấy số này tại điểm bội ba. Có ba điểm của $\mathbb{P}^1$ nằm trên điểm đó. Một hàm trên $X$ chỉ có một giá trị tại điểm đó, và như vậy là $2$ điều kiện. Phần tuyến tính của một hàm theo $x$ và $y$ chỉ có $2$ hệ số, nhưng cả ba nhánh cộng lại có $3$ hệ số góc. Như vậy là thêm $1$ điều kiện nữa, và $2 + 1 = 3$. Vậy $X$ không có điểm kỳ dị nào khác.
:::

Chuẩn hóa của $X$ có $p_a = 0$. Vậy giống số học của $X$ không phải là giống của một đường cong trơn có cùng trường hàm. Giống số học nhìn thấy các điểm kỳ dị. Đây là một điểm mạnh: khi các hệ số của $F$ thay đổi, đường cong trơn có thể trở thành kỳ dị, còn $p_a$ vẫn giữ nguyên. Số $p_a$ là hằng số trong nhiều họ, và Chương 8 nói vì sao.

## Các giá trị âm

Cho $X$ là hợp rời của hai đường cong $X_1$ và $X_2$. Khi đó $\chi(\mathcal{O}_X) = \chi(\mathcal{O}_{X_1}) + \chi(\mathcal{O}_{X_2})$, nên
$$ p_a(X) = p_a(X_1) + p_a(X_2) - 1 . $$ {#eq:sfin-disjoint}
Đối với hai đường thẳng rời nhau, số này là $-1$.

::: example ex:sfin-skew (Hai đường thẳng chéo nhau)
Đặt $L_1 = V_+(x_0, x_1)$ và $L_2 = V_+(x_2, x_3)$ trong $\mathbb{P}^3_k$, đặt $X = L_1 \cup L_2$, và gọi $\mathcal{I}$ là bó iđêan của $X$. Các lát cắt của $\mathcal{O}_X(m)$ là các cặp gồm một dạng theo $x_2, x_3$ và một dạng theo $x_0, x_1$, cả hai đều có bậc $m$. Với $m \geq 1$, mỗi cặp là thu hẹp của tổng của hai dạng đó. Với $m = 0$, các cặp hằng số lập thành $k^2$, và chỉ các cặp $(c, c)$ đến từ $S_0 = k$. Theo @eq:sfin-gap, ta có
$$ h^1(\mathcal{I}(m)) = \begin{cases} 1 & \text{nếu } m = 0 , \\ 0 & \text{nếu } m \neq 0 . \end{cases} $$ {#eq:sfin-skew}
Lớp còn thiếu là hàm $f$ bằng $0$ trên $L_1$ và bằng $1$ trên $L_2$, như trong @fig:sfin-skew.
:::

::: example ex:sfin-double-line (Một đường thẳng kép có $p_a = -1$)
Bây giờ cho $X$ được xác định trong $\mathbb{P}^3_k$ bởi $x_0^2, x_0x_1, x_1^2$ và $x_0x_2 - x_1x_3$. Lược đồ con rút gọn của nó là đường thẳng $L = L_1$. Gọi $\mathcal{N}$ là bó iđêan của $L$ trong $X$. Khi đó $\mathcal{N}^2 = 0$, nên $\mathcal{N}$ là một $\mathcal{O}_L$-môđun. Môđun này được sinh bởi $x_0$ và $x_1$ với một hệ thức duy nhất $x_2x_0 = x_3x_1$. Điều này cho ta một dãy khớp
$$ 0 \to \mathcal{O}_L(-2) \xrightarrow{(x_2, -x_3)} \mathcal{O}_L(-1)^2 \to \mathcal{N} \to 0 . $$
Ánh xạ $(a, b) \mapsto ax_3 + bx_2$ từ $\mathcal{O}_L(-1)^2$ đến $\mathcal{O}_L$ là toàn ánh và có cùng hạt nhân đó. Vậy $\mathcal{N} \cong \mathcal{O}_L$ và $\chi(\mathcal{O}_X) = \chi(\mathcal{O}_L) + \chi(\mathcal{N}) = 2$. Do đó $p_a(X) = -1$, bằng giá trị của hai đường thẳng chéo nhau. Đường thẳng kép trong một mặt phẳng có $p_a = 0$. Vậy $p_a$ phụ thuộc vào các hàm lũy linh chứ không chỉ vào $X_{\mathrm{red}}$.
:::

::: check chk:sfin-euler

1. Tìm $\chi(\mathcal{I}(m))$ đối với bó iđêan của đường cong hữu tỉ bậc bốn của Mục 4.1. So sánh trường hợp $m = 2$ với các số $h^i(\mathcal{I}(2))$.
2. Cho $X_1$ và $X_2$ là các đường cong trên $k$ có $H^0 = k$ và có các giống $p_a = g_1$ và $g_2$. Tìm $\chi(\mathcal{O})$ và $p_a$ của $X_1 \times_k X_2$.
3. Cho $V_+(F)$ và $V_+(G)$ là các đường cong phẳng có bậc $d$ và $e$. Từ @eq:sfin-plane-genus và @eq:sfin-disjoint, hãy chỉ ra rằng chúng cắt nhau.
:::
