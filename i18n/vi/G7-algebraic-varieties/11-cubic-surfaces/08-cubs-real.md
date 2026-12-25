---
title: "Các đường thẳng thực và các mặt đặc biệt"
source: content/G7-algebraic-varieties/11-cubic-surfaces/08-cubs-real.md
source_hash: "4f032f5b"
translator: agent
reviewed_by: ""
---

## Các mặt trên trường số thực

Cho $F$ là một dạng bậc $3$ có các hệ số thực và trơn trên $\mathbb{C}$. Mặt này có $27$ đường thẳng phức. Bao nhiêu đường trong số đó có các phương trình thực?

::: theorem thm:cubs-real (Các đường thẳng thực) {lean="none: Mathlib has no real lines on real cubic surfaces with the topology of the space of these surfaces, so this count has no statement there"}
Một mặt bậc ba trơn có các hệ số thực có $27$, $15$, $7$ hoặc $3$ đường thẳng thực. Mỗi con số trong bốn con số này đều xảy ra.
:::

Segre nghiên cứu các mặt này một cách chi tiết [@segre1942]. Trong @exr:cubs-real-lines có một chứng minh rằng không có con số nào khác. Ở đây ta chứng tỏ rằng bốn con số này đều xảy ra. Lấy sáu điểm ở vị trí tổng quát đối với đường bậc ba. Ta yêu cầu rằng phép liên hợp phức đổi chỗ hai điểm của mỗi cặp trong $r$ cặp, và $6 - 2r$ điểm còn lại là thực. Có những điểm như vậy, vì các điều kiện về vị trí tổng quát chỉ loại bỏ các không điểm của hữu hạn đa thức khác $0$. Không gian $W$ gồm các dạng bậc ba triệt tiêu tại chúng có một cơ sở với các hệ số thực. Vậy mặt có một phương trình thực. Phép liên hợp tác động lên ký hiệu Schläfli như hoán vị của sáu điểm. Các đường thẳng thực là $6 - 2r$ đường $a_i$, cũng từng ấy đường $b_i$, và các đường $c_{ij}$ với hai điểm thực hoặc với một cặp được đổi chỗ. Tổng số của chúng là
$$ 2(6 - 2r) + \binom{6 - 2r}{2} + r = 27, \ 15, \ 7, \ 3 \qquad \text{với } r = 0, 1, 2, 3 . $$ {#eq:cubs-real-count}

::: example ex:cubs-real-family (Một họ cho bốn con số)
Với các số thực $\alpha, \gamma \ne 0$, xét mặt
$$ \alpha(x^3 + y^3) + \gamma(z^3 + w^3) = (x + y + z + w)^3 . $$ {#eq:cubs-real-family}
Nó chứa đường thẳng $x + y = z + w = 0$. Một chương trình tìm được các đường thẳng khác nhờ năm mặt phẳng của @sec:cubs-planes. Các cặp $(\alpha, \gamma) = (1, 1)$, $(\frac{1}{2}, 3)$, $(2, 5)$, $(5, 5)$ cho $27$, $15$, $7$ và $3$ đường thẳng thực (@fig:cubs-real).
:::

::: figure fig:cubs-real {fig=g7-cubs-real width=0.85}
Bốn mặt bậc ba thực của họ @eq:cubs-real-family với tất cả các đường thẳng thực của chúng: $27$, $15$, $7$ và $3$. Chỉ phần nằm trong một hình cầu được vẽ.
:::

## Mặt Clebsch

Mặt với $(\alpha, \gamma) = (1, 1)$ có một dạng đối xứng hơn với năm tọa độ.

::: definition def:cubs-clebsch (Mặt chéo Clebsch)
Cho $\operatorname{char} k \ne 3, 5$. **Mặt chéo Clebsch** là tập các điểm $[x_0 : \dots : x_4] \in \mathbb{P}^4$ với
$$ x_0 + x_1 + x_2 + x_3 + x_4 = 0 , \qquad x_0^3 + x_1^3 + x_2^3 + x_3^3 + x_4^3 = 0 . $$ {#eq:cubs-clebsch}
:::

::: lean def:cubs-clebsch
:::

Phương trình thứ nhất mô tả một $\mathbb{P}^3$, nên đây là một mặt bậc ba. Nó trơn: tại một điểm kỳ dị các đạo hàm $3x_i^2$ của phương trình thứ hai đều bằng nhau, nên $x_i = \pm 1$ sau khi đổi tỉ lệ. Tổng của năm dấu là $\pm 1$, $\pm 3$ hoặc $\pm 5$, và nó khác $0$ trong $k$. Trong đặc số $5$ điểm $[1 : 1 : 1 : 1 : 1]$ là điểm kỳ dị, và trong đặc số $3$ phương trình thứ hai là lập phương của phương trình thứ nhất.

::: proposition prop:cubs-clebsch (Các đường thẳng của mặt Clebsch) {lean="none: the 27 lines of the Clebsch surface need the solution of the equations of a line in the surface, a computation that Mathlib does not give as a short proof"}
Cho $\rho \in k$ với $\rho^2 + \rho = 1$. Các đường thẳng của mặt chéo Clebsch, $27$ đường tất cả, là

- $15$ đường thẳng $x_i + x_j = x_k + x_l = x_m = 0$, trong đó $i, j, k, l, m$ là năm chỉ số theo một thứ tự nào đó;
- $12$ đường thẳng có được từ đường thẳng với $x_{i - 1} + x_{i + 1} = \rho x_i$ với mọi $i$ (chỉ số modulo $5$) bằng một hoán vị của các tọa độ.

Trên $\mathbb{R}$ cả $27$ đường thẳng đều thực.
:::

::: proof
Trên một đường thẳng loại thứ nhất, các tọa độ và các lập phương của chúng triệt tiêu nhau theo từng cặp. Có $5 \cdot 3 = 15$ đường thẳng như vậy. Cho $\zeta \ne 1$ là một căn bậc năm của $1$. Khi đó $\zeta + \zeta^{-1}$ là một nghiệm của $\rho^2 + \rho = 1$, và ta chọn $\zeta$ sao cho nó bằng $\rho$. Các điểm với $x_i = s\zeta^i + t\zeta^{-i}$ lập thành một đường thẳng với $x_{i - 1} + x_{i + 1} = \rho x_i$. Ta có $\sum_i \zeta^{ni} = 0$ nếu $5$ không chia hết $n$. Phương trình thứ nhất cần điều này với $n = \pm 1$. Các lập phương $(s\zeta^i + t\zeta^{-i})^3$ chỉ chứa các lũy thừa $\zeta^{\pm 3i}$ và $\zeta^{\pm i}$, nên phương trình thứ hai cũng đúng.

Một hoán vị xếp năm chỉ số lên một đường tròn theo một thứ tự khác. Có $5!/10 = 12$ vòng tròn như vậy, sai khác phép quay và phép phản xạ. Trên một đường thẳng như vậy không có hai tọa độ nào tỉ lệ với nhau, nên nó không thuộc loại thứ nhất. Đường thẳng xác định vòng tròn: hai chỉ số kề với $i$ là cặp duy nhất $j, k$ với $x_j + x_k = \rho x_i$. Với hai chỉ số còn lại, tổng là $-(1 + \rho)x_i$, và $-(1 + \rho) \ne \rho$ vì $\operatorname{char} k \ne 5$. Nếu chỉ có $j$ kề với $i$, thì $x_j + x_k = \rho x_i$ làm cho $x_k$ bằng tọa độ của chỉ số kề kia, nhưng không có hai tọa độ nào tỉ lệ với nhau. Vậy ta có $15 + 12 = 27$ đường thẳng. Nghiệm $\rho = (-1 + \sqrt{5})/2$ là số thực.
:::

## Các điểm Eckardt

::: proposition prop:cubs-eckardt (Các điểm Eckardt của hai mặt) {lean="none: the Eckardt points of the Fermat and the Clebsch surfaces need all lines of these surfaces, a computation that Mathlib does not give as a short proof"}
Mặt Fermat có $18$ điểm Eckardt nếu $\operatorname{char} k \ne 2, 3$, và có $45$ điểm nếu $\operatorname{char} k = 2$. Mặt chéo Clebsch có $10$ điểm nếu $\operatorname{char} k \ne 2, 3, 5$: đó là các điểm có các tọa độ $1, -1, 0, 0, 0$ theo một thứ tự nào đó.
:::

::: proof
*Fermat.* Các hoán vị của các tọa độ và các phép nhân tọa độ với các căn bậc ba của $1$ nối cả $27$ đường thẳng với nhau (@exr:cubs-fermat-group). Vậy chỉ cần xét đường thẳng $l$ của @ex:cubs-fermat-planes. Theo @eq:cubs-fermat-conic đường conic còn lại cắt $l$ tại những điểm có $\lambda x^2 + \mu z^2 = 0$. Ba đường thẳng của một mặt phẳng tiếp xúc tại ba điểm cùng đi qua một điểm khi và chỉ khi phương trình này chỉ cho một điểm. Nếu $\operatorname{char} k \ne 2$, điều này chỉ đúng với $\lambda = 0$ và với $\mu = 0$. Vậy $l$ chứa hai điểm Eckardt, và số các điểm Eckardt là $27 \cdot 2/3 = 18$. Trong đặc số $2$ phương trình này cho một điểm trong mỗi mặt phẳng của năm mặt phẳng. Năm điểm này của $l$ khác nhau, và số các điểm Eckardt là $27 \cdot 5/3 = 45$.

*Clebsch.* Cho $l$ là đường thẳng $u = v = 0$ với $u = x_0 + x_1$ và $v = x_2 + x_3$. Khi đó $x_4 = -u - v$, và tổng các lập phương là
$$ u(u^2 - 3x_0x_1) + v(v^2 - 3x_2x_3) - (u + v)^3 . $$
Trên $l$ ta có $x_1 = -x_0$ và $x_3 = -x_2$. Vậy như ở trên, đường conic còn lại của mặt phẳng $\mu u = \lambda v$ cắt $l$ tại những điểm có $\lambda x_0^2 + \mu x_2^2 = 0$. Vậy $l$ chứa đúng hai điểm Eckardt, một điểm với $x_0 = 0$ và một điểm với $x_2 = 0$. Chúng có trong danh sách. Điều tương tự đúng với cả $15$ đường thẳng loại thứ nhất.

Còn phải thấy rằng mỗi mặt phẳng tiếp xúc tại ba điểm chứa một đường thẳng loại thứ nhất. Các mặt phẳng $u = 0$, $v = 0$ và $x_4 = 0$ chứa $l$, và ngoài $l$ chúng chứa sáu đường thẳng loại thứ nhất. Tám đường thẳng còn lại của loại thứ nhất không cắt $l$, vì một điểm chung có mọi tọa độ bằng $0$. Vậy trong các mặt phẳng chứa $l$, ba mặt phẳng chứa ba đường thẳng loại thứ nhất, và hai mặt phẳng chứa một. Điều này cho $15 \cdot 3/3 + 15 \cdot 2 = 45$ mặt phẳng. Theo @prop:cubs-numbers đó là tất cả các mặt phẳng.
:::

## Một mặt có điểm kỳ dị

::: example ex:cubs-cayley (Mặt Cayley)
Xét mặt
$$ xyz + xyw + xzw + yzw = 0 $$ {#eq:cubs-cayley}
trong một đặc số bất kỳ. Tại một điểm kỳ dị bốn đạo hàm $yz + yw + zw$, v.v., bằng $0$. Nếu không tọa độ nào bằng $0$, gọi $e$ là tổng của bốn số $1/x$, $1/y$, $1/z$, $1/w$. Phương trình của mặt nói rằng $e = 0$, và đạo hàm thứ nhất nói rằng $e - 1/x = 0$. Điều này mâu thuẫn. Nếu $x = 0$, thì ba đạo hàm kia cho $zw = yw = yz = 0$, nên có thêm hai tọa độ bằng $0$. Vậy các điểm kỳ dị là bốn điểm tọa độ. Gần $[0 : 0 : 0 : 1]$ phương trình là $xy + xz + yz + xyz = 0$, và theo @lem:cubs-conic phần bậc hai của nó không phải là một tích. Vậy ở đó mặt trông giống một mặt nón trên một đường conic trơn. Sáu đường thẳng đi qua hai trong bốn điểm này nằm trên mặt, và cả đường thẳng $x + y = z + w = 0$ và hai đường thẳng của các cách ghép còn lại cũng vậy. Không có đường thẳng nào khác (@exr:cubs-cayley-lines), nên có $9$ chứ không phải $27$ đường (@fig:cubs-cayley).
:::

::: figure fig:cubs-cayley {fig=g7-cubs-cayley width=0.72}
Mặt Cayley với bốn điểm kỳ dị và chín đường thẳng của nó. Sáu đường thẳng là các cạnh của tứ diện có các đỉnh là bốn điểm này. Ba đường còn lại nằm trong một mặt phẳng.
:::

::: check chk:cubs-real
1. Những đường thẳng nào trong @prop:cubs-clebsch có các phương trình với hệ số hữu tỉ?
2. Có bao nhiêu điểm Eckardt của mặt Fermat có các tọa độ thực?
3. Ba đường thẳng của mặt Cayley không phải là cạnh của tứ diện nằm trong mặt phẳng nào?
:::
