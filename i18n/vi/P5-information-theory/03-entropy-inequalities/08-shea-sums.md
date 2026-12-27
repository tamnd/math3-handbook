---
title: "Entropy của các tổng"
source: content/P5-information-theory/03-entropy-inequalities/08-shea-sums.md
source_hash: "7789fb9f"
translator: agent
reviewed_by: ""
---

Ứng dụng thứ ba của tính dưới môđun là về phép cộng. Cho $X$ và $Y$ là các biến độc lập nhận giá trị trong một nhóm Abel, chẳng hạn các số nguyên, hoặc các từ gồm các bit với phép cộng modulo 2 tại mỗi vị trí. Entropy $H(X + Y)$ lớn bao nhiêu, và $H(X - Y)$ lớn bao nhiêu?

Hai cận có ngay lập tức. Hiệu là một hàm của cặp, nên $H(X - Y) \le H(X) + H(Y)$. Mặt khác, nếu biết $Y = y$, thì $X - Y$ có cùng entropy với $X$, vì $X$ độc lập với $Y$. Vậy
$$ H(X - Y) \ge H(X - Y \mid Y) = H(X) , $$ {#eq:shea-sum-below}
và tương tự $H(X - Y) \ge H(Y)$. Ở đây $H(X \pm Y)$ chỉ gần cận dưới nếu các giá trị có một cấu trúc tương thích với phép cộng, chẳng hạn nếu chúng tạo thành một nhóm con hoặc một dãy có các bước bằng nhau.

::: example ex:shea-intervals (Các khoảng)
Cho $X$ và $Y$ có phân phối đều trên $\{0, 1, 2, 3\}$ và độc lập. Hiệu có các giá trị $-3, \ldots, 3$ với các xác suất $\frac1{16}, \frac2{16}, \frac3{16}, \frac4{16}, \frac3{16}, \frac2{16}, \frac1{16}$. Vậy $H(X - Y) = 2.656$, nằm giữa hai cận 2 và 4. Nếu $X$ và $Y$ có phân phối đều trên $\{0, 1, 10, 100\}$, thì mọi hiệu của hai giá trị khác nhau đều khác nhau, và $H(X - Y) = 3.5$.
:::

Với ba biến, có một bất đẳng thức có dạng của một tam giác, như trong @fig:shea-ruzsa.

::: theorem thm:shea-ruzsa (Entropy của các hiệu) {lean="none: chưa có trong Mathlib"}
Cho $X$, $Y$ và $Z$ là các biến độc lập nhận giá trị trong một nhóm Abel, mỗi biến có hữu hạn giá trị. Khi đó
$$ H(X - Z) + H(Y) \le H(X - Y) + H(Y - Z) . $$ {#eq:shea-ruzsa}
:::

::: figure fig:shea-ruzsa {fig=p5-shea-ruzsa width=0.8}
Ba biến độc lập và các hiệu của chúng, với các phân phối đều trên $\{0, 1, 2, 3\}$, $\{0, \ldots, 7\}$ và $\{0, 1, 2, 3\}$. Hai hiệu ở phía trên có tổng là $X - Z$. Entropy của $X - Z$ cộng với entropy của $Y$ không vượt quá tổng của hai entropy ở phía trên: $2.656 + 3 \le 3.328 + 3.328$.
:::

Chứng minh dùng tính dưới môđun ở dạng sau đây. Nếu một biến $W$ là một hàm của $U$ và cũng là một hàm của $V$, thì
$$ H(U) + H(V) \ge H(U, V) + H(W) . $$ {#eq:shea-common-part}
Để thấy điều này, hãy áp dụng phần 2 của @thm:shea-submodular cho các biến $U, V, W$ và các tập ứng với $(U, W)$ và $(V, W)$. Hợp là $(U, V, W)$ và giao là $W$. Vì $W$ được xác định bởi $U$, và cũng được xác định bởi $V$, nên ta có thể bỏ $W$ khỏi $(U, W)$, $(V, W)$ và $(U, V, W)$.

::: proof
Đặt $U = (X - Y, \, Y - Z)$, $V = (X, Z)$ và $W = X - Z$. Biến $W$ là tổng của hai thành phần của $U$, và là hiệu của hai thành phần của $V$. Vậy ta áp dụng được @eq:shea-common-part. Ta tính các số hạng của bất đẳng thức này.

- Tính cộng tính dưới cho $H(U) \le H(X - Y) + H(Y - Z)$.
- Các biến $X$ và $Z$ độc lập, nên $H(V) = H(X) + H(Z)$.
- Cặp $(U, V)$ và bộ ba $(X, Y, Z)$ xác định lẫn nhau, vì $Y = X - (X - Y)$. Ba biến là độc lập, nên $H(U, V) = H(X) + H(Y) + H(Z)$.

Khi đó @eq:shea-common-part nói rằng $H(X - Y) + H(Y - Z) + H(X) + H(Z) \ge H(X) + H(Y) + H(Z) + H(X - Z)$. Trừ số hữu hạn $H(X) + H(Z)$ ở cả hai vế.
:::

## Một khoảng cách giữa các phân phối

::: definition def:shea-ruzsa-distance (Khoảng cách Ruzsa theo entropy) {lean="none: chưa có trong Mathlib"}
Cho $X$ và $Y$ là các biến có hữu hạn giá trị trong một nhóm Abel. Lấy các biến độc lập $X'$ và $Y'$ sao cho $X'$ có phân phối của $X$ và $Y'$ có phân phối của $Y$. **Khoảng cách Ruzsa theo entropy** của $X$ và $Y$ là
$$ d(X, Y) = H(X' - Y') - \tfrac12 H(X) - \tfrac12 H(Y) . $$ {#eq:shea-ruzsa-distance}
:::

Khoảng cách này chỉ phụ thuộc vào hai phân phối, và không phụ thuộc vào phân phối đồng thời của $X$ và $Y$. Với hai phân phối đều trên $\{0, 1, 2, 3\}$, khoảng cách là $2.656 - 2 = 0.656$. Vậy một phân phối có thể có khoảng cách dương đến chính nó. Mặt khác, hai phân phối khác nhau có thể có khoảng cách $0$, chẳng hạn hai hằng số. Vì vậy $d$ không phải là một mêtric. Nhưng $d$ đối xứng và không bao giờ âm, và thỏa mãn bất đẳng thức tam giác.

::: proposition prop:shea-ruzsa-distance (Các quy tắc cho khoảng cách) {lean="none: chưa có trong Mathlib"}
Cho $X, Y, Z$ có hữu hạn giá trị trong một nhóm Abel.

1. Ta có $d(X, Y) = d(Y, X) \ge \frac12 |H(X) - H(Y)| \ge 0$.
2. Ta có $d(X, Z) \le d(X, Y) + d(Y, Z)$.
3. Đẳng thức $d(X, X) = 0$ xảy ra khi và chỉ khi $X$ có phân phối đều trên một lớp kề của một nhóm con hữu hạn.
:::

::: proof
Ta có thể giả sử rằng $X, Y, Z$ độc lập, vì $d$ chỉ phụ thuộc vào phân phối của từng biến.

*Phần 1.* Ta có $Y - X = -(X - Y)$, và phép đổi dấu giữ nguyên entropy. Các cận ở @eq:shea-sum-below và ngay sau đó nói rằng $H(X - Y)$ ít nhất bằng số lớn hơn trong hai số $H(X)$ và $H(Y)$. Trừ đi một nửa tổng của hai số này: còn lại một nửa của $|H(X) - H(Y)|$.

*Phần 2.* Trừ $\frac12 H(X) + H(Y) + \frac12 H(Z)$ ở cả hai vế của @eq:shea-ruzsa.

*Phần 3.* Cho $X'$ và $X''$ độc lập và có phân phối $p$ của $X$. Nếu $p$ là phân phối đều trên $g + K$ với một nhóm con hữu hạn $K$, thì với mỗi giá trị của $X''$, hiệu $X' - X''$ có phân phối đều trên $K$. Vậy $H(X' - X'') = \log |K| = H(X)$, và $d(X, X) = 0$.

Ngược lại, giả sử $d(X, X) = 0$. Khi đó dấu bằng xảy ra trong @eq:shea-sum-below: $H(X' - X'') = H(X' - X'' \mid X'')$. Theo phần 1 của @thm:entr-conditioning, $X' - X''$ độc lập với $X''$. Nếu $X'' = y$, thì hiệu nhận giá trị $s$ với xác suất $p(s + y)$. Vậy $p(s + y) = p(s + y')$ với mọi $s$ và mọi $y, y'$ trong giá $S$ của $p$. Gọi $K$ là tập mọi $k$ có $p(x + k) = p(x)$ với mỗi $x$ trong nhóm. Tập $K$ là một nhóm con: tập này chứa 0, và nếu chứa $k$ và $l$ thì cũng chứa $k + l$ và $-k$. Ta đã chỉ ra rằng $y - y' \in K$ với mọi $y, y' \in S$. Cố định $y \in S$. Khi đó $S \subseteq y + K$. Theo định nghĩa của $K$, phân phối $p$ có giá trị không đổi $p(y) > 0$ trên $y + K$. Tổng các xác suất bằng 1, nên $y + K$ hữu hạn, và $p$ là phân phối đều trên tập đó.
:::

Với các tập hợp, có một bất đẳng thức của Ruzsa ra đời trước đó. Cho $A$, $B$ và $C$ là các tập hữu hạn khác rỗng trong một nhóm Abel, và gọi $A - B$ là tập mọi hiệu $a - b$ với $a \in A$ và $b \in B$. Khi đó
$$ |A - C| \, |B| \le |A - B| \, |B - C| . $$ {#eq:shea-ruzsa-sets}
Nếu thay mỗi entropy bằng một lôgarit như $\log |A|$, thì bất đẳng thức này trông giống @eq:shea-ruzsa, nhưng không bất đẳng thức nào trong hai bất đẳng thức là trường hợp riêng của bất đẳng thức kia. Nếu $X$ và $Z$ có phân phối đều trên $A$ và $C$, thì nói chung $X - Z$ không có phân phối đều trên $A - C$. Chứng minh cho các tập hợp cũng ngắn. Với mỗi $s \in A - C$, chọn một cặp gồm $a_s \in A$ và $c_s \in C$ có $a_s - c_s = s$. Cho $(s, b)$ ứng với $(a_s - b, \, b - c_s)$. Tổng của hai thành phần là $s$. Vậy ảnh xác định $s$, rồi $a_s$, và sau đó $b$. Như vậy ánh xạ này, từ $(A - C) \times B$ đến $(A - B) \times (B - C)$, là đơn ánh.

## Giả thuyết Marton

Theo phần 3 ở trên, $d(X, X)$ chỉ bằng 0 với các lớp kề. Điều gì xảy ra nếu $d(X, X)$ nhỏ? Với các tập con của $\mathbb{F}_2^n$, tức là các từ gồm $n$ bit với phép cộng modulo 2, một giả thuyết nói rằng tập phải ở gần các lớp kề, với phần mất mát chỉ là một lũy thừa. Katalin Marton đã đề xuất giả thuyết này. Timothy Gowers, Ben Green, Freddie Manners và Terence Tao đã chứng minh giả thuyết đó bằng entropy.

::: theorem thm:shea-marton (Giả thuyết Marton trên trường hai phần tử, được phát biểu mà không chứng minh) {lean="none: chưa có trong Mathlib"}
Cho $A \subseteq \mathbb{F}_2^n$ khác rỗng, cho $K \ge 1$ là một số thực, và giả sử $|A + A| \le K |A|$. Khi đó $A$ được phủ bởi nhiều nhất $2 K^{12}$ lớp kề của một nhóm con của $\mathbb{F}_2^n$ có nhiều nhất $|A|$ phần tử.
:::

Định lý này có trong [@gowers2025, Định lý 1.2]. Chứng minh làm việc với các biến ngẫu nhiên chứ không phải với các tập hợp. Chứng minh cho thấy rằng với mọi $X$ và $Y$ nhận giá trị trong $\mathbb{F}_2^n$, có một nhóm con $H$ với phân phối đều $U_H$ sao cho $d(X, U_H) + d(Y, U_H) \le 11 \, d(X, Y)$. Lập luận này thuộc về cuốn sách về tổ hợp cộng tính, D8. Các công cụ của lập luận gồm @thm:shea-ruzsa và nhiều bất đẳng thức khác được suy ra từ tính dưới môđun.

::: check chk:shea-sums
1. Cho $X$ có phân phối đều trên $\{0, 4\}$ trong nhóm các số modulo 8. Tìm $d(X, X)$. Trong nhóm các số nguyên thì số này bằng bao nhiêu?
2. Tìm $d(X, Y)$ nếu $Y$ là hằng số.
3. Trong chứng minh của @thm:shea-ruzsa, bước nào dùng việc $Y$ độc lập với cặp $(X, Z)$?
:::
