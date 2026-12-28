---
title: "Tác động tích"
source: content/A15-finite-group-theory/10-onan-scott/06-onan-product.md
source_hash: "e69323f3"
translator: agent
reviewed_by: ""
---

Các ô của một bàn cờ vuông là các cặp điểm trên một đường thẳng. Cũng như vậy, mỗi điểm của một hình lập phương gồm các ô là một bộ ba. Các nhóm tác động lên từng tọa độ và hoán vị các tọa độ cho thêm nhiều nhóm nguyên thủy.

## Tác động lên một hình lập phương

::: definition def:onan-product (Tác động tích) {lean="none: không có trong Mathlib"}
Cho $H$ tác động lên $Y$, cho $l \ge 1$ và $K \le S_l$. **Tác động tích** của $H \wr K$ lên $Y^l$ là
$$
(h_1, \dots, h_l)\sigma \cdot (y_1, \dots, y_l) = (h_1y_{\sigma^{-1}(1)}, \dots, h_ly_{\sigma^{-1}(l)}) .
$$ {#eq:onan-product-action}
:::

Vậy $\sigma$ chuyển phần tử ở vị trí $i$ tới vị trí $\sigma(i)$, như trong @eq:sdp-shuffle, rồi $h_i$ tác động ở vị trí $i$. Đây là một tác động, vì tích vòng hoa được định nghĩa bằng cùng quy tắc đó. Bậc là $|Y|^l$. Nhóm con ổn định của điểm $(y, \dots, y)$ là $H_y \wr K$. Nhóm $G_1$ của Mục 10.1 là $S_5 \wr S_2$ với tác động tích, trong đó $|Y| = 5$ và $l = 2$. Với $l = 3$, tập $Y^3$ là một hình lập phương, xem @fig:onan-product.

Cũng nhóm $H \wr K$ này còn tác động lên $l$ bản sao của $Y$, với $l \cdot |Y|$ điểm (@thm:prim-imprimitive). Tác động đó luôn có các bản sao làm khối. Tác động tích có nhiều điểm hơn, và nó có cơ hội là nguyên thủy.

::: figure fig:onan-product {fig=a15-onan-product width=0.6}
Tập $Y^3$ với một tập $Y$ có ba điểm, dưới dạng một hình lập phương gồm 27 điểm. Phần tử $\sigma = (1\ 2\ 3)$ chuyển phần tử ở vị trí 1 tới vị trí 2, phần tử ở vị trí 2 tới vị trí 3 và phần tử ở vị trí 3 tới vị trí 1. Nó quay hình lập phương quanh đường chéo vẽ đậm, và nó giữ cố định ba điểm của đường chéo này. Các mũi tên cho thấy quỹ đạo của một điểm khác.
:::

::: example ex:onan-wreath-cyclic (Một tích vòng hoa không nguyên thủy)
Cho $Y = \mathbb{Z}/5$ và cho $H = \mathbb{Z}/5$ tác động lên nó bởi $y \mapsto y + h$. Đây là một nhóm nguyên thủy, vì 5 là một số nguyên tố. Xét $H \wr S_2$ trên 25 điểm của $Y^2$. Nhóm này được sinh bởi các phép tịnh tiến và phép đổi chỗ hai tọa độ. Hiệu $y_1 - y_2$ cho ta biết đường chéo nào chứa điểm $(y_1, y_2)$. Một phép tịnh tiến cộng cùng một số vào mọi hiệu, và phép đổi chỗ đổi dấu của chúng. Vậy năm đường chéo là các khối, và nhóm không nguyên thủy, xem @fig:onan-regular-top.

Với $H = \mathrm{AGL}_1(5)$, ánh xạ $(y_1, y_2) \mapsto (2y_1, y_2)$ thuộc nhóm. Nó phá vỡ các đường chéo. Bây giờ tích vòng hoa là nguyên thủy. Nó nằm trong $\mathrm{AGL}_2(5)$, và nó thuộc kiểu afin.
:::

::: figure fig:onan-regular-top {fig=a15-onan-regular-top width=0.9}
25 điểm của $Y^2$ với $Y = \mathbb{Z}/5$, và mỗi giá trị của $y_1 - y_2$ có một dấu riêng. Bên trái: một phép tịnh tiến theo tọa độ thứ nhất chuyển mỗi dấu sang phải một bước, nên các điểm có dấu giống nhau vẫn có dấu giống nhau. Năm đường chéo là các khối. Bên phải: ánh xạ $(y_1, y_2) \mapsto (2y_1, y_2)$ đã di chuyển các dấu. Các điểm có cùng một dấu không còn tạo thành một đường chéo.
:::

$\mathbb{Z}/5$ có điều gì không ổn? Nó chính quy, nên nó không có phần tử nào giữ cố định một điểm và di chuyển một điểm khác. Định lý nói rằng đây là trở ngại duy nhất.

::: theorem thm:onan-product (Tính nguyên thủy của tác động tích) {lean="none: không có trong Mathlib"}
Cho $H \le \operatorname{Sym}(Y)$ với $|Y| \ge 2$, cho $l \ge 2$ và $K \le S_l$. Tác động tích của $H \wr K$ lên $Y^l$ là nguyên thủy khi và chỉ khi

- $H$ nguyên thủy trên $Y$ và không chính quy, và
- $K$ bắc cầu trên $\{1, \dots, l\}$.
:::

Với điều kiện cần, ứng với mỗi điều kiện, ta chỉ ra một quan hệ vẫn được giữ nguyên khi điều kiện đó không đúng. Với chiều kia, ta lấy một nhóm $J$ chứa nhóm con ổn định. Nó chứa một phần tử làm thay đổi một tọa độ nào đó, và các hoán tử loại bỏ các tọa độ khác khỏi phần tử này.

::: proof
Cho $G = H \wr K$, cho $B = H^l$, cho $y \in Y$ và $x = (y, \dots, y)$. Khi đó $G_x = L \wr K$ với $L = H_y$.

*Các điều kiện là cần.* Cho $G$ là nguyên thủy.

(a) Nếu $H = 1$, thì $G$ giữ cố định $x$ và không bắc cầu. Vậy $B \ne 1$, và nhóm con chuẩn tắc $B$ của $G$ bắc cầu trên $Y^l$ (@thm:prim-normal-transitive). Do đó $H$ bắc cầu trên $Y$.

(b) Cho $\sim$ là một quan hệ tương đương trên $Y$ mà $H$ giữ nguyên. Ta gọi hai điểm $u, v$ của $Y^l$ là tương đương nếu $u_i \sim v_i$ với mọi $i$. Nhóm $G$ giữ nguyên quan hệ này, nên quan hệ này tầm thường. Khi đó $\sim$ cũng tầm thường. Vậy $H$ là nguyên thủy.

(c) Cho $O$ là một quỹ đạo của $K$ trên $\{1, \dots, l\}$. Ta gọi $u, v$ là tương đương nếu $u_i = v_i$ với mọi $i \in O$. Nhóm $G$ giữ nguyên quan hệ này. Vì $|Y| \ge 2$, nó không phải là quan hệ trong đó mọi điểm tương đương với nhau. Vậy nó là quan hệ bằng nhau, và điều này có nghĩa là $O$ là cả tập.

(d) Giả sử $H$ chính quy. Một nhóm nguyên thủy chính quy có cấp nguyên tố $p$ (@cor:prim-regular-primitive). Ta đồng nhất $Y$ với $\mathbb{Z}/p$ sao cho $H$ tác động bằng các ánh xạ $y \mapsto y + h$. Ta gọi $u$ và $v$ là tương đương nếu mọi hiệu $u_i - v_i$ bằng nhau. Một phần tử của $B$ không làm thay đổi các hiệu, và một phần tử của $K$ hoán vị chúng. Vậy $G$ giữ nguyên quan hệ này. Một lớp có $p$ điểm, và $1 < p < p^l$ vì $l \ge 2$. Điều này mâu thuẫn với tính nguyên thủy của $G$.

*Các điều kiện là đủ.* Nhóm $B$ bắc cầu vì $H$ bắc cầu, nên $G$ bắc cầu. Nhóm $L$ là một nhóm con tối đại của $H$. Nó khác $1$, vì $H$ không chính quy. Nếu $L$ chuẩn tắc trong $H$, thì $L$ sẽ giữ cố định mỗi điểm của $Y$ và sẽ là $1$. Vậy chuẩn hóa tử của $L$ trong $H$ không phải là $H$, và nhờ tính tối đại, nó là $L$.

Cho $G_x \le J \le G$ và $J \ne G_x$. Theo @lem:onan-maximal-invariant, áp dụng cho nhóm con chuẩn tắc $B$, ta có $J \cap B \ne B_x = L^l$. Vậy có một phần tử $(h_1, \dots, h_l) \in J$ với $h_i \notin L$ với một $i$ nào đó. Vì $h_i$ không chuẩn hóa $L$, có $u \in L$ với $h_iuh_i^{-1} \notin L$. Cho $u_{(i)}$ là phần tử của $L^l \le J$ có $u$ ở vị trí $i$ và $1$ ở các vị trí khác. Hoán tử của $(h_1, \dots, h_l)$ và $u_{(i)}$ nằm trong $J$. Ở vị trí $i$, nó có $h_iuh_i^{-1}u^{-1} \notin L$, và ở các vị trí khác nó có $1$. Vậy nhóm gồm mọi $h \in H$ với $h_{(i)} \in J$ chứa $L$ và lớn hơn $L$. Nhờ tính tối đại, nó là $H$. Vậy $J$ chứa nhân tử thứ $i$ của $B$. Vì $K \le J$ bắc cầu trên các vị trí, $J$ chứa mọi nhân tử. Do đó $B \le J$, và $J \ge BG_x = G$.
:::

Ta đã dùng ba giả thiết ở đâu? Hoán tử cần một phần tử $u \ne 1$ trong $L$, nên $H$ phải không chính quy. Bước cuối cùng cần $K$ bắc cầu.

Các trường hợp nhỏ đáng để xem qua. Với $l = 1$, nhóm chính là $H$, và nó có thể chính quy. Với $|Y| = 2$, nhóm $H$ là $1$ hoặc $S_2$. Cả hai đều bị loại, vì $S_2$ chính quy trên hai điểm. Vậy $S_2 \wr K$, nhóm trên các đỉnh của một hình lập phương $l$ chiều, không bao giờ nguyên thủy với $l \ge 2$. Một đỉnh và đỉnh đối diện tạo thành một khối.

## Kiểu tích

Giả sử $H$ là nguyên thủy với một đế không abel và không chính quy. Tác động tích của $H \wr K$ có nhóm con chuẩn tắc $\operatorname{Soc}(H)^l$, và nhóm con ổn định của một điểm trong nhóm đó là một tích của $l$ nhóm bằng nhau. Nhiều nhóm nhỏ hơn nằm giữa $\operatorname{Soc}(H)^l$ và $H \wr S_l$ cũng nguyên thủy. Vì vậy ta định nghĩa kiểu này bằng một phép nhúng.

::: definition def:onan-product-type (Kiểu tích) {lean="none: không có trong Mathlib"}
Cho $l \ge 2$, và cho $H \le \operatorname{Sym}(Y)$ là một nhóm nguyên thủy kiểu hầu đơn hoặc kiểu đường chéo có đế không chính quy trên $Y$. Một nhóm nguyên thủy $G$ thuộc *kiểu tích* nếu, với một $l$ và một $H$ nào đó như thế, nó đẳng cấu hoán vị với một nhóm $G'$ với
$$
\operatorname{Soc}(H)^l \le G' \le H \wr S_l
$$ {#eq:onan-product-type}
trong tác động tích lên $Y^l$, và $\operatorname{Soc}(G') = \operatorname{Soc}(H)^l$.
:::

Đế của một nhóm kiểu đường chéo không bao giờ chính quy, vì nhóm con ổn định của một điểm trong đế là $D \cong T$. Với $H$ hầu đơn, điều kiện này là một điểm còn để ngỏ ở đây, như ta đã nói sau @thm:onan-almost-simple. Theo @thm:onan-product, chính nhóm $H \wr K$ thuộc kiểu tích khi $K$ bắc cầu. Về đế, chú ý rằng $C_H(\operatorname{Soc}(H)) = 1$ theo @prop:onan-embedding, nên $\operatorname{Soc}(H)^l$ có tâm hóa tử tầm thường trong $H \wr K$. Một nhóm con chuẩn tắc tối tiểu không nằm trong $\operatorname{Soc}(H)^l$ sẽ giao hoán với mọi phần tử của nó. Vậy đế của $H \wr K$ là một tích của một số nhân tử đơn của $\operatorname{Soc}(H)^l$. Tích của các nhân tử còn lại cũng chuẩn tắc, nên không còn nhân tử nào.

::: example ex:onan-degree-3600 (Hai kiểu có cùng bậc)
Ngoài $A_{3600}$ và $S_{3600}$, đây là hai loại nhóm nguyên thủy khác có bậc $3600 = 60^2$.

- Nhóm $A_5^3 \rtimes \mathbb{Z}/3$ của @ex:onan-cube thuộc kiểu đường chéo. Các điểm của nó là các cặp $(x, y)$ gồm hai phần tử của $A_5$. Đế là $A_5^3$, và nhóm con ổn định của một điểm trong đế đẳng cấu với $A_5$.
- Cho $H = A_5 \times A_5$ trên 60 phần tử của $A_5$. Nó nguyên thủy và không chính quy, nên $H \wr S_2$ nguyên thủy trên 3600 điểm. Nhóm này thuộc kiểu tích. Đế là $A_5^4$, và nhóm con ổn định của một điểm trong đế đẳng cấu với $A_5 \times A_5$.

Cả hai đế tác động lên cùng một tập các cặp $(x, y)$. Bốn nhân tử của đế thứ hai tác động bởi $x \mapsto ax$, $x \mapsto xb^{-1}$, $y \mapsto cy$ và $y \mapsto yd^{-1}$. Nhóm thứ nhất chứa các ánh xạ $(x, y) \mapsto (xs^{-1}, ys^{-1})$, chúng thay đổi cả hai tọa độ với cùng một $s$. Nhóm thứ nhất không nằm trong $H \wr S_2$: chu trình của ba nhân tử trong nhóm này không tôn trọng hai tọa độ.
:::

::: check chk:onan-product
1. Bậc của $S_5 \wr S_3$ với tác động tích là bao nhiêu, và cấp của nhóm con ổn định của một điểm là bao nhiêu?
2. Vì sao tác động tích của $D_5 \wr S_2$ lên 25 điểm là nguyên thủy? Kiểu của nó là gì?
3. Cho $H$ là nguyên thủy kiểu afin và không chính quy. $H \wr S_2$ với tác động tích thuộc kiểu nào?
:::
