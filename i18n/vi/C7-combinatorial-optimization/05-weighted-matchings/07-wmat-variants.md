---
title: "Trọng số lớn nhất và phủ cạnh"
source: content/C7-combinatorial-optimization/05-weighted-matchings/07-wmat-variants.md
source_hash: "1690711b"
translator: agent
reviewed_by: ""
---

Một cặp ghép không nhất thiết phải phủ mọi đỉnh. Giả sử mỗi cạnh có một trọng số, chẳng hạn là lợi nhuận của một cặp, và một số đỉnh có thể không có bạn cặp. Cặp ghép nào có trọng số lớn nhất? Ta không cần một thuật toán mới. Ta chạy thuật toán cũ và dừng nó đúng lúc.

## Trọng số lớn nhất

Lấy một tam giác có trọng số 2 trên mỗi cạnh. Một cặp ghép có nhiều nhất một cạnh, nên trọng số lớn nhất là 2. Để có một cận trên bằng các số ở các đỉnh, ta cần $Y_u + Y_v \ge 2$ với mỗi cạnh. Lựa chọn tốt nhất là $Y_v = 1$ với tổng 3. Một cặp ghép có nhiều nhất một cạnh trong tam giác, và nhiều nhất $(\lvert S \rvert - 1)/2$ cạnh trong một tập lẻ $S$. Vậy ta cho $S$ một số $z_S \ge 0$. Số này được cộng vào vế trái của điều kiện cho mỗi cạnh nằm *bên trong* $S$, và được tính $(\lvert S \rvert - 1)/2$ lần trong tổng. Trong tam giác, $z_S = 2$ và $Y_v = 0$ chứng minh cận 2.

::: corollary cor:wmat-max-weight (Cặp ghép có trọng số lớn nhất) {lean="none: Mathlib không có cặp ghép với trọng số"}
Cho $G = (V, E)$ là một đồ thị không có khuyên, với các trọng số thực $w$, và cho $\mathcal{O}$ là họ các tập lẻ như trong @def:wmat-dual. Khi đó
$$ \max \{ w(M) : M \text{ là một cặp ghép} \} = \min \Bigl\{ \sum_{v \in V} Y_v + \sum_{S \in \mathcal{O}} \frac{\lvert S \rvert - 1}{2}\, z_S \Bigr\} , $$ {#eq:wmat-max-weight}
trong đó giá trị nhỏ nhất lấy trên mọi $Y \ge 0$ và $z \ge 0$ thỏa
$$ Y_u + Y_v + \sum_{S \in \mathcal{O} : u, v \in S} z_S \ge w_e \qquad \text{với mỗi cạnh } e = uv . $$ {#eq:wmat-weight-dual}
Nếu mọi trọng số đều nguyên thì có một nghiệm tối ưu trong đó mỗi $Y_v$ là một bội của $\frac12$ và mỗi $z_S$ là một số nguyên. Thuật toán Edmonds tìm được một cặp ghép và các số như thế trong $O(n^2(n+m))$ bước.
:::

::: proof
*Nửa dễ.* Cho $M$ là một cặp ghép, và cộng @eq:wmat-weight-dual trên các cạnh của $M$. Mỗi $Y_v \ge 0$ xuất hiện nhiều nhất một lần, và mỗi $z_S \ge 0$ xuất hiện nhiều nhất $(\lvert S \rvert - 1)/2$ lần. Vậy $w(M)$ nhiều nhất bằng số ở vế phải.

*Lần chạy.* Các cạnh có $w_e \le 0$ thỏa @eq:wmat-weight-dual với mọi $Y, z \ge 0$, và một cặp ghép không cần đến chúng. Ta xóa chúng đi. Nếu không còn cạnh nào, lấy $M = \emptyset$, $Y = 0$ và $z = 0$. Ngược lại, gọi $W > 0$ là trọng số lớn nhất. Chạy @alg:wmat-weighted-blossom với các chi phí $c_e = -w_e$. Mọi $y_v$ bắt đầu từ $-W/2$.

Gọi $q$ là $-W/2$ cộng với tổng mọi thay đổi $\varepsilon$ cho đến lúc này. Như trong chứng minh của @prop:wmat-half-integral, gọi $p(v)$ là tổng của $y_v$ và mọi $y_S$ với $v \in S$. Trong mỗi vòng, $p(v)$ thay đổi $\varepsilon$, $-\varepsilon$ hoặc 0. Vậy $p(v) \le q$ với mỗi $v$, và đẳng thức đúng với các đỉnh luôn tự do. Ta thêm giới hạn thứ tư $\varepsilon \le -q$, và ta dừng khi $q = 0$. Vậy ta dừng khi $q = 0$ hoặc khi không còn nút nào tự do. Trường hợp không có giới hạn bây giờ không xảy ra. Theo @thm:wmat-edmonds-weighted, số vòng là hữu hạn, và cận vẫn như trước.

*Câu trả lời.* Ta mở mọi bông hoa. Trong một bông hoa tự do, ta dùng @lem:wmat-open với một đỉnh $v$ luôn tự do, nên $v$ này không được phủ. Như vậy ta được một cặp ghép $M$. Đặt
$$ Y_v = -p(v), \qquad z_S = 2 y_S . $$
Vì $p(v) \le q \le 0$, không có $Y_v$ nào âm. Ràng buộc của một cạnh $uv$ trong bài toán đối ngẫu là
$$ p(u) + p(v) - 2 \sum_{S : u, v \in S} y_S \le -w_{uv} , $$
vì $p(u) + p(v)$ tính hai lần một tập chứa cả hai đầu mút, mà một tập như thế không được tính cho cạnh này. Đó là @eq:wmat-weight-dual, và nó là một đẳng thức với mỗi cạnh của $M$.

Bây giờ hãy cộng các đẳng thức này trên $M$. Mỗi đỉnh được phủ đóng góp $Y_v$. Một đỉnh không được phủ là một đỉnh luôn tự do, và khi đó lần chạy đã dừng với $q = 0$, nên $Y_v = -q = 0$. Cho $z_S > 0$. Khi đó $S$ là tập đỉnh của một bông hoa, và theo @lem:wmat-open, cặp ghép phủ mọi đỉnh của $S$ trừ một đỉnh bằng các cạnh nằm trong $S$. Vậy nó có $(\lvert S \rvert - 1)/2$ cạnh trong $S$. Tổng cộng, $w(M)$ bằng vế phải của @eq:wmat-max-weight.

Với các trọng số nguyên, mọi $y_v$, $y_S$ và $q$ luôn là bội của $\frac12$, theo chứng minh của @prop:wmat-half-integral. Vậy $Y_v$ là một bội của $\frac12$ và $z_S$ là một số nguyên.
:::

Có một cách khác không cần sửa thuật toán. @prop:gopt-matching-transform dựng một đồ thị từ hai bản sao của $G$, với $2n$ đỉnh, và một cặp ghép hoàn hảo rẻ nhất ở đó cho một cặp ghép có trọng số lớn nhất trong $G$.

## Phủ cạnh

Một cặp ghép không bao giờ phủ một đỉnh hai lần. Một [[edge-cover|phủ cạnh]] (@def:gmat-edge-cover) phủ mỗi đỉnh ít nhất một lần. Giả sử các con đường trên bản đồ được trải mặt đường mới, và mỗi thị trấn phải có ít nhất một con đường mới. Lựa chọn rẻ nhất là gì?

Hãy xét các thị trấn không kể F. Cách thử đầu tiên là mỗi thị trấn lấy con đường rẻ nhất của mình. Thị trấn A và C cần 5 km, còn B, D, E, G và H cần 4 km. Tổng cộng là 30 km nếu mỗi thị trấn trả tiền cho con đường của mình. Nhưng một con đường phục vụ hai thị trấn. Nếu A và B cùng lấy con đường AB, họ trả 5 thay vì $5 + 4$ và tiết kiệm được 4. Khoản tiết kiệm của nhiều con đường cộng lại được với nhau nếu các con đường ấy tạo thành một cặp ghép. Vậy ta cần một cặp ghép có khoản tiết kiệm lớn nhất.

::: proposition prop:wmat-edge-cover (Phủ cạnh rẻ nhất) {lean="none: Mathlib không có phủ cạnh với chi phí"}
Cho $G$ là một đồ thị không có khuyên và không có đỉnh cô lập, với các chi phí $c \ge 0$. Gọi $m_v$ là chi phí nhỏ nhất của một cạnh ở $v$, và cho cạnh $e = uv$ trọng số $w_e = m_u + m_v - c_e$. Khi đó
$$ \min \{ c(F) : F \text{ là một phủ cạnh} \} = \sum_{v \in V} m_v - \max \{ w(M) : M \text{ là một cặp ghép} \} . $$ {#eq:wmat-cover}
Nếu $M$ là một cặp ghép có trọng số lớn nhất thì $M$ cùng với một cạnh rẻ nhất ở mỗi đỉnh mà $M$ không phủ là một phủ cạnh rẻ nhất.
:::

::: proof
Cho $M$ là một cặp ghép, và gọi $U$ là tập các đỉnh mà nó không phủ. Các cạnh của $M$ và một cạnh rẻ nhất ở mỗi đỉnh của $U$ tạo thành một phủ cạnh $F$ với
$$ c(F) \le c(M) + \sum_{v \in U} m_v = \sum_{e = uv \in M} (m_u + m_v - w_e) + \sum_{v \in U} m_v = \sum_{v \in V} m_v - w(M) . $$
Vậy vế trái của @eq:wmat-cover nhiều nhất bằng vế phải.

Bây giờ cho $F$ là một phủ cạnh rẻ nhất. Chọn một cặp ghép $M \subseteq F$ không nằm trong một cặp ghép lớn hơn nào trong $F$, và gọi $U$ là tập các đỉnh mà $M$ không phủ. Mỗi $v \in U$ có một cạnh $f_v \in F$. Đầu mút kia của $f_v$ không nằm trong $U$, vì nếu không thì $M$ và $f_v$ sẽ tạo thành một cặp ghép lớn hơn. Vậy các cạnh $f_v$ khác nhau và khác các cạnh của $M$. Mọi chi phí đều không âm, nên
$$ c(F) \ge c(M) + \sum_{v \in U} c(f_v) \ge c(M) + \sum_{v \in U} m_v = \sum_{v \in V} m_v - w(M) . $$
Số này ít nhất bằng vế phải của @eq:wmat-cover. Vậy hai vế bằng nhau, và phủ cạnh dựng từ một cặp ghép tốt nhất là rẻ nhất.
:::

::: example ex:wmat-cover (Bảy thị trấn)
Tổng của mọi $m_v$ là 30. Khoản tiết kiệm là $4 + 4 - 4 = 4$ cho năm con đường ngắn. Nó là $5 + 4 - 5 = 4$ cho AB, AH, BC và CD, và là $5 + 5 - 6 = 4$ cho AC. Vậy mỗi con đường tiết kiệm 4 km, và ta cần càng nhiều con đường càng tốt. Một cặp ghép trên bảy thị trấn có nhiều nhất ba cạnh. Lấy AB, CD và EH. Chỉ còn lại G, và nó lấy DG. Bốn con đường dài $5 + 5 + 4 + 4 = 18$ km, bằng $30 - 3 \cdot 4$. Không có phủ cạnh nào rẻ hơn.
:::

*Chi phí âm.* Chứng minh đã dùng $c \ge 0$ khi nó bỏ đi các cạnh của $F$. Nếu có chi phí âm, hãy lấy *mọi* cạnh có chi phí âm. Điều này chỉ có lợi, vì thêm cạnh không bao giờ làm hỏng một phủ cạnh. Rồi thay mỗi chi phí âm bằng 0 và giải bài toán với các chi phí mới $c^+$. Nếu $E^-$ là tập các cạnh có chi phí âm thì phủ cạnh rẻ nhất đối với $c$ có chi phí bằng $c(E^-)$ cộng với chi phí của một phủ cạnh rẻ nhất đối với $c^+$. Để thấy điều này, cho $F$ là một phủ cạnh bất kỳ. Khi đó $F \cup E^-$ là một phủ cạnh không đắt hơn, và $c(F \cup E^-) = c(E^-) + c^+(F \cup E^-)$.

::: pitfall pit:wmat-cover (Một phủ cạnh không phải là một cặp ghép có thêm vài cạnh)
Một phủ cạnh có thể rẻ hơn mọi cặp ghép hoàn hảo. Cho các cạnh từ D tới A, B và C có chi phí 1 mỗi cạnh, và cho các cạnh giữa A, B và C có chi phí 10 mỗi cạnh. Ba cạnh ở D là một phủ cạnh có chi phí 3. Một cặp ghép hoàn hảo cần một cạnh giữa A, B và C, nên nó có chi phí 11. Nhiều cạnh có thể rẻ hơn ít cạnh.
:::

::: check chk:wmat-variants
1. Trong một đường đi có các trọng số 2, 3, 2, một cặp ghép có trọng số lớn nhất có hai cạnh. Hãy tìm $Y$ chứng minh điều này.
2. Vì sao đôi khi $m_u + m_v - c_e$ âm? Một cặp ghép có trọng số lớn nhất có thể chứa một cạnh như thế không?
3. Mọi trọng số đều bằng 1. @eq:wmat-max-weight nói gì về cỡ lớn nhất của một cặp ghép?
4. Tam giác có các chi phí 1, 1, 1. Phủ cạnh rẻ nhất là gì, và hai vế của @eq:wmat-cover cho giá trị nào?
:::
