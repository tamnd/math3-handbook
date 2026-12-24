---
title: "Một phép thử địa phương"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/04-catz-link.md
source_hash: "c796974c"
translator: agent
reviewed_by: ""
---

Với các không gian tạo bởi những đa giác, có một phép thử chỉ nhìn vào các góc. Ta phát biểu hai định lý mà không chứng minh, và dùng chúng cho các nhóm.

Một phức đa giác là một không gian liên thông $K$ thu được từ các đa giác lồi trong $E^2$ bằng cách dán các cạnh theo các phép đẳng cự. Khoảng cách giữa hai điểm là cận dưới đúng của độ dài các đường đi gồm hữu hạn đoạn thẳng. Ta nói $K$ có hữu hạn hình dạng nếu mỗi đa giác của nó bằng một trong hữu hạn đa giác cho trước. Khi đó $K$ là một không gian trắc địa đầy đủ [@bridsonhaefliger1999, Theorem I.7.50].

::: definition def:catz-link (Đồ thị liên kết của một đỉnh)
Cho $v$ là một đỉnh của một phức đa giác $K$. Đồ thị liên kết (link) của $v$ là một đồ thị. Các đỉnh của nó là các đầu mút tại $v$ của các cạnh của $K$. Với mỗi góc của một đa giác tại $v$, đồ thị này có một cạnh nối các đầu mút của hai cạnh đa giác tại góc này. Độ dài của cạnh này là số đo của góc đó.
:::

Một cạnh của $K$ có cả hai đầu mút tại $v$ cho hai đỉnh của đồ thị liên kết (@fig:catz-links).

::: figure fig:catz-links {fig=g17-catz-links width=1.0}
Ba phức (hàng trên) và đồ thị liên kết của một đỉnh (hàng dưới). (a) Một hình vuông với các cạnh đối được dán lại là một mặt xuyến. Đồ thị liên kết của nó là một vòng gồm bốn cạnh. (b) Tại một góc của hình lập phương có ba hình vuông gặp nhau, và vòng chỉ có độ dài $\frac{3\pi}{2}$. (c) Bảy tam giác với các cạnh $x_i, x_{i+1}, x_{i+3}$, trong đó hai tam giác được vẽ. Đồ thị liên kết có $14$ đỉnh (chấm rỗng là điểm đầu của một cạnh $x_i$) và $21$ cạnh có độ dài $\frac\pi3$, và các vòng ngắn nhất của nó có sáu cạnh.
:::

::: definition def:catz-nonpositive (Độ cong không dương)
Một không gian mêtric $X$ có độ cong không dương nếu mỗi $x \in X$ có một hình cầu $B(x, r)$ với $r > 0$ là một không gian CAT(0) đối với khoảng cách của $X$.
:::

Một đường tròn có độ cong không dương, vì các hình cầu nhỏ của nó là các đoạn thẳng. Nhưng nó không phải là một không gian CAT(0).

::: theorem thm:catz-link-condition (Điều kiện về đồ thị liên kết)
Cho $K$ là một phức đa giác có hữu hạn hình dạng. Khi đó $K$ có độ cong không dương khi và chỉ khi với mỗi đỉnh $v$, mỗi vòng đơn ánh trong đồ thị liên kết của $v$ có độ dài ít nhất là $2\pi$.
:::

Đây là **điều kiện về đồ thị liên kết** cho các phức có số chiều $2$. Ta không chứng minh nó. Nguồn là [@bridsonhaefliger1999, Theorem II.5.5 and Lemma II.5.6], trong đó các phức đa diện cũng được xét.

::: theorem thm:catz-cartan-hadamard (Định lý Cartan-Hadamard cho không gian mêtric)
Cho $X$ là một không gian mêtric đầy đủ, liên thông và có độ cong không dương. Khi đó phủ phổ dụng của nó, với khoảng cách lấy từ độ dài các đường đi như trong @cor:qiso-universal-cover, là một không gian CAT(0).
:::

Định lý này cũng được phát biểu mà không chứng minh [@bridsonhaefliger1999, Theorem II.4.1]. Với các đa tạp, định lý này có trong G8.

::: corollary cor:catz-complexes (Nhóm của các phức)
Cho $K$ là một phức đa giác hữu hạn thỏa mãn điều kiện về đồ thị liên kết. Khi đó phủ phổ dụng $\widetilde K$ của nó là một không gian CAT(0) co rút được, $\pi_1(K)$ tác động lên đó một cách hình học, và $\pi_1(K)$ không có phần tử xoắn. Vậy nhóm này là vô hạn hoặc tầm thường.
:::

::: proof
Không gian $K$ là compact, đầy đủ và trắc địa. Theo hai định lý trên, $\widetilde K$ là CAT(0), và nó co rút được theo @prop:catz-geodesics. Theo @cor:qiso-universal-cover, nhóm biến đổi phủ tác động một cách hình học, và nó tác động tự do. Theo @lem:catz-proper, $\widetilde K$ là đầy đủ, nên theo @thm:catz-fixed-point chỉ có thể có nhóm con hữu hạn tầm thường.
:::

::: example ex:catz-cones (Các nón)
Dán $k$ góc phần tư thành một chu trình quanh một đỉnh chung. Kết quả là một nón có góc toàn phần $\theta = \frac{k\pi}{2}$ tại đỉnh nón (@fig:catz-cones).

1. Cho $k = 3$. Lấy hai điểm cách đỉnh nón một khoảng $1$, với góc giữa chúng là $\frac{3\pi}{4}$ ở cả hai phía. Chúng được nối với nhau bởi hai đường trắc địa có độ dài $2\sin\frac{3\pi}{8} = 1.848$. Vậy nón này không phải là một không gian CAT(0).
2. Cho $k = 5$. Cắt các góc phần tư thành các hình vuông đơn vị. Đồ thị liên kết của đỉnh nón là một vòng có độ dài $\frac{5\pi}{2}$, và mọi đồ thị liên kết khác là các vòng có độ dài $2\pi$. Nón này đơn liên, nên nó là một không gian CAT(0).
:::

::: figure fig:catz-cones {fig=g17-catz-cones width=1.0}
Các nón có góc toàn phần $\frac{3\pi}{2}$, $2\pi$ và $\frac{5\pi}{2}$, được cắt ra và trải phẳng. Hai cạnh tại một đường cắt được dán với nhau. Trong (a), hai đường trắc địa nối $p$ và $q$, và đường thứ hai đi qua đường cắt. Trong (c), nón không nằm vừa trong mặt phẳng, nên một góc phần tư được vẽ riêng. Đường trắc địa từ $p$ đến $q$ đi qua đỉnh nón.
:::

::: example ex:catz-seven (Một nhóm với bảy phần tử sinh)
Cho $G$ có các phần tử sinh $x_0, \dots, x_6$ và các hệ thức $x_i x_{i+1} x_{i+3} = 1$ với $i = 0, \dots, 6$, trong đó các chỉ số lấy theo môđun $7$. Dán bảy tam giác đều có cạnh $1$ theo các từ này. Phức $K$ có một đỉnh, bảy cạnh và bảy tam giác, và $\pi_1(K) = G$.

Đồ thị liên kết có $14$ đỉnh $x_i^-$ và $x_i^+$, là điểm đầu và điểm cuối của cạnh $x_i$. Góc giữa $x_i$ và $x_{i+1}$ nối $x_i^+$ với $x_{i+1}^-$. Với hai góc còn lại, ta thấy $x_j^+$ được nối với $x_{j+1}^-$, $x_{j+2}^-$ và $x_{j+4}^-$. Sáu hiệu của hai số khác nhau trong $1, 2, 4$ là sáu số $1, \dots, 6$ theo môđun $7$, mỗi số đúng một lần. Vậy hai đỉnh khác nhau $x_j^+$ và $x_k^+$ có đúng một đỉnh kề chung. Do đó không có vòng nào gồm hai hoặc bốn cạnh. Mỗi vòng có một số chẵn cạnh, nên độ dài của nó ít nhất là $6 \cdot \frac\pi3 = 2\pi$.

Theo @cor:catz-complexes, nhóm $G$ là vô hạn hoặc tầm thường. Nó không tầm thường, vì các vectơ
$$ (1,0,0),\ (0,1,0),\ (0,0,1),\ (1,1,0),\ (0,1,1),\ (1,1,1),\ (1,0,1) \in (\mathbb{Z}/2)^3 $$
theo thứ tự này thỏa mãn bảy hệ thức trên. Vậy $G$ là một nhóm vô hạn không xoắn. Chương 8 nghiên cứu cùng nhóm này với cùng đồ thị này.
:::

::: check chk:catz-link
1. Bốn mặt của một tứ diện đều tạo thành một phức gồm các tam giác. Tính độ dài đồ thị liên kết của một đỉnh. Vì sao với cùng cách dán, mọi cách chọn các tam giác khác đều không thỏa mãn điều kiện về đồ thị liên kết?
2. Hệ thức $tat^{-1}a^{-2} = 1$ của $BS(1, 2)$ cho một hình năm cạnh đều với các cạnh được dán. Tìm một vòng gồm ba cạnh trong đồ thị liên kết của nó, và so sánh độ dài của vòng này với $2\pi$.
:::
