---
title: Lời giải
source: content/D11-olympiad-combinatorics/04-extremal/solutions.md
source_hash: "5869cfe4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:xtr-largest
1. Chứng minh dùng đường tròn khi nó nói rằng số lớn nhất có hai láng giềng và là trung bình của chúng. Trong một hàng điều này sai ở hai số đầu mút, và các số không nhất thiết bằng nhau: trong hàng $1, 2, 3$ ta có $2 = (1 + 3)/2$. Số lớn nhất, 3, đứng ở một đầu mút, nơi chứng minh không nói gì.
2. Có hữu hạn đỉnh, nên một đỉnh $v$ nào đó mang số lớn nhất $M$. Các láng giềng của nó mang các số nhiều nhất là $M$ với trung bình $M$, nên chúng đều mang $M$. Đồ thị liên thông, nên một đường đi nối $v$ với đỉnh bất kỳ, và $M$ truyền dọc theo đường đi.
3. Tập các số hữu tỉ dương: mỗi $q$ là $\frac q3 + \frac{2q}3$, và $q$, $\frac q3$, $\frac{2q}3$ là ba số khác nhau.
:::

::: answer chk:xtr-graphs
1. Láng giềng $v_2$ khép kín chu trình $v_0 v_1 v_2$, độ dài 3. Đồ thị có một chu trình dài hơn, $v_0 v_1 v_2 v_3 v_5 v_6 v_4 v_0$, đi qua cả bảy đỉnh. @prop:xtr-long-cycle chỉ cho một cận dưới.
2. Mọi đỉnh đều có một láng giềng, nên đồ thị có một cạnh, và một cạnh là một đường đi có một cạnh. Một cạnh đơn lẻ, hoặc một cây bất kỳ, có $\delta = 1$ và không có chu trình.
3. Một cạnh đơn lẻ: hai đầu mút của nó có bậc 1, và láng giềng duy nhất của mỗi đầu là đầu kia, nên chúng không có láng giềng chung.
:::

::: answer chk:xtr-geometry
1. Đặt $A$ và $B$ ở hai đầu của một cạnh ngắn và $C$ và $D$ ở hai đầu của cạnh ngắn kia. Dịch chuyển bốn người một chút để cả sáu khoảng cách khác nhau. Khi đó $A$ và $B$ ném vào nhau, và $C$ và $D$ cũng vậy. Ai cũng bị ném trúng.
2. Hai đường chéo mỗi đường chứa ba điểm: hai đỉnh và tâm. Bốn cạnh mỗi cạnh chứa hai điểm, và chúng là các đường thẳng thường. Có tất cả sáu đường thẳng.
3. Đường thẳng $m$ đi qua $P$ và $A$, hai điểm của $S$, nên nó là một đường thẳng của $S$. Điểm $B$ thuộc $S$ và không nằm trên $m$. Vậy $(B, m)$ là một cặp gồm một điểm và một đường thẳng không đi qua nó.
:::

::: answer chk:xtr-descent
1. $3^2 + 27^2 = 738 = 9 \cdot 82$ và $3 \cdot 27 + 1 = 82$. Cũng vậy $27^2 + 240^2 = 58329 = 9 \cdot 6481$ và $27 \cdot 240 + 1 = 6481$. Từ $(27, 240)$ bước nhảy thay 240 bằng $9 \cdot 27 - 240 = 3$, cho $(27, 3)$. Bước nhảy tiếp theo thay 27 bằng $9 \cdot 3 - 27 = 0$, cho $(0, 3)$, và $9 = 3^2$.
2. Phương trình là $a^2 - ab + b^2 = 1$, tức là $(a - b)^2 + ab = 1$. Nếu $a$ và $b$ đều dương, thì $ab \ge 1$, nên $ab = 1$ và $a = b = 1$. Nếu một số bằng 0, số kia bằng 1. Các cặp là $(1, 1)$, $(1, 0)$ và $(0, 1)$.
3. Trong trường hợp thứ ba, để có $b^2/a \le a$, điều này cần $b \le a$.
:::

::: answer chk:xtr-arrangements
1. Tổng nhỏ nhất lấy $c$ giảm dần: $1 \cdot 7 + 2 \cdot 5 + 3 \cdot 3 + 4 \cdot 2 = 34$. Tổng lớn nhất lấy $c$ tăng dần: $1 \cdot 2 + 2 \cdot 3 + 3 \cdot 5 + 4 \cdot 7 = 51$.
2. Lấy $R_1 = (0, 0)$, $B_1 = (1, -0.1)$, $R_2 = (2, 0)$, $B_2 = (3, 0.1)$. Cặp ghép $R_1 B_2$, $R_2 B_1$ không có giao cắt, vì $R_2$ và $B_1$ đều nằm dưới đường thẳng $R_1 B_2$, và độ dài của nó khoảng $4.01$. Cặp ghép $R_1 B_1$, $R_2 B_2$ có độ dài khoảng $2.01$.
3. Đơn biến là tổng độ dài, không phải số giao cắt. Tổng độ dài giảm ở mọi phép đổi chỗ, nên không cặp ghép nào có thể quay lại, và có hữu hạn cặp ghép.
:::

## Bài tập

::: solution exr:xtr-choose
(a) Lấy một đường đi dài nhất $v_0 \dots v_m$. Cây liên thông với ít nhất hai đỉnh, nên $m \ge 1$. Theo @lem:xtr-end mọi láng giềng của $v_0$ đều nằm trên đường đi. Một láng giềng $v_j$ với $j \ge 2$ sẽ khép kín chu trình $v_0 v_1 \dots v_j$, và một cây không có chu trình. Vậy $v_1$ là láng giềng duy nhất, và $v_0$ có bậc 1.

(b) Có ba điểm không thẳng hàng, nên có các tam giác có diện tích dương. Lấy một tam giác như vậy, $ABC$, có diện tích nhỏ nhất. Một điểm $D$ của tập nằm bên trong nó cho tam giác $DAB$ có diện tích dương nhỏ hơn. Một điểm $D$ nằm trên một cạnh, chẳng hạn ngặt giữa $A$ và $B$, cho tam giác $DBC$, có diện tích bằng $\frac{|DB|}{|AB|}$ lần diện tích của $ABC$. Cả hai đều mâu thuẫn với cách chọn.

(c) Lấy phần tử nhỏ nhất. Nó không phải tổng của hai phần tử nhỏ hơn, vì không có phần tử nào nhỏ hơn.
:::

::: solution exr:xtr-integer-board
(a) Cộng 10 vào mọi số. Các số mới là số tự nhiên, và mỗi số vẫn là trung bình của bốn láng giềng, vì cộng 10 vào bốn số thì cộng 10 vào trung bình của chúng. Theo @ex:xtr-board các số mới đều bằng nhau, nên các số cũ cũng vậy.

(b) Đặt $c + r$ vào ô ở cột $c$ và hàng $r$. Bốn láng giềng chứa $c + r \pm 1$, mỗi giá trị hai lần, với trung bình $c + r$. Không hàng nào và không cột nào là hằng. Bước 2 thất bại: không có số nhỏ nhất.
:::

::: solution exr:xtr-path-length
Lấy một đường đi dài nhất $v_0 v_1 \dots v_m$. Theo @lem:xtr-end ít nhất $d$ láng giềng của $v_0$ nằm trong số $v_1, \dots, v_m$, nên $m \ge d$. Trong đồ thị đầy đủ $K_{d+1}$ mọi đỉnh có bậc $d$, và một đường đi có nhiều nhất $d + 1$ đỉnh, nên nhiều nhất $d$ cạnh.
:::

::: solution exr:xtr-imo1988-chain
$240^2 + 27^2 = 58329$ và $240 \cdot 27 + 1 = 6481$, và $58329 = 9 \cdot 6481$, nên $k = 9$. Bước nhảy thay 240 bằng $9 \cdot 27 - 240 = 3$, cho $(3, 27)$. Bước nhảy tiếp theo thay 27 bằng $9 \cdot 3 - 27 = 0$, cho $(3, 0)$. Vậy phép lùi kết thúc tại $(\sqrt 9, 0)$.
:::

::: solution exr:xtr-rearrange-small
Tổng nhỏ nhất lấy $c$ giảm dần: $1 \cdot 4 + 2 \cdot 3 + 3 \cdot 2 + 4 \cdot 1 = 20$. Tổng lớn nhất lấy $c$ tăng dần: $1 + 4 + 9 + 16 = 30$. Các số $1, 2, 3, 4$ khác nhau, và theo @ex:xtr-rearrange mọi thứ tự nhỏ nhất đều giảm dần. Chỉ có một thứ tự của $1, 2, 3, 4$ là giảm dần, nên chỉ một thứ tự cho 20.
:::

::: solution exr:xtr-pie-even
Xếp mọi người thành từng cặp. Trong mỗi cặp hai người đứng cách nhau 1 mét, với các khoảng cách hơi khác nhau cho các cặp khác nhau, và các cặp đứng cách nhau 100 mét, ở các vị trí được chọn sao cho mọi khoảng cách đều khác nhau. Khi đó người gần nhất của mỗi người là bạn cùng cặp, và hai bạn cùng cặp ném vào nhau. Ai cũng bị ném trúng.
:::

::: solution exr:xtr-descent-three
Một số chính phương đồng dư với $0$ hoặc $1$ theo môđun 3. Vậy $x^2 + y^2 \equiv 0$ theo môđun 3 buộc $x \equiv y \equiv 0$. Nếu $z = 0$, thì $x^2 + y^2 = 0$ và $x = y = 0$. Nếu không, lấy một nghiệm có $\lvert z \rvert$ dương nhỏ nhất. Vì $3z^2 = x^2 + y^2$ chia hết cho 3, cả $x$ và $y$ đều là bội của 3. Khi đó $x^2 + y^2$ chia hết cho 9, nên $3$ chia hết $z^2$, và $3$ chia hết $z$. Bây giờ $(x/3, y/3, z/3)$ là một nghiệm với $0 < \lvert z/3 \rvert < \lvert z \rvert$, đây là một mâu thuẫn.
:::

::: solution exr:xtr-sqrt-three
Giả sử $\sqrt3 = a/b$ với các số nguyên dương, và lấy $b$ nhỏ nhất. Vì $1 < \sqrt3 < 2$, ta có $b < a < 2b$, nên $0 < a - b < b$, và cũng có $3b - a > 0$. Từ $a^2 = 3b^2$,
$$ (3b - a)^2 - 3(a - b)^2 = 6b^2 - 2a^2 = 0 . $$
Vậy $\sqrt3 = (3b - a)/(a - b)$, với mẫu số dương nhỏ hơn $a - b$. Điều này mâu thuẫn với cách chọn $b$.
:::

::: solution exr:xtr-pie-five
Cho $A$ và $B$ là hai người ném vào $P$. Vì $P$ gần $A$ nhất, $\lvert AP \rvert < \lvert AB \rvert$, và tương tự $\lvert BP \rvert < \lvert AB \rvert$. Vậy $AB$ là cạnh dài nhất của tam giác $APB$, và góc tại $P$ là góc lớn nhất của nó. Ba góc có tổng $180°$ và không bằng nhau hết, nên góc lớn nhất lớn hơn $60°$. Nói riêng, $A$ và $B$ không nằm cùng một hướng nhìn từ $P$. Bây giờ sắp xếp những người ném vào $P$ theo hướng của họ nhìn từ $P$. Các hướng kề nhau tạo thành các góc lớn hơn $60°$, và các góc này có tổng $360°$. Vậy có nhiều nhất năm người như vậy.
:::

::: solution exr:xtr-polygon
Cho $O$ là điểm thấp nhất, và trong các điểm thấp nhất là điểm xa nhất về bên trái. Mọi điểm khác nằm phía trên đường nằm ngang qua $O$, hoặc nằm trên nó về bên phải của $O$. Vậy các hướng từ $O$ tới các điểm khác có góc trong $[0°, 180°)$. Không có hai hướng nào bằng nhau, vì không có ba điểm nào thẳng hàng. Liệt kê các điểm khác là $P_1, \dots, P_k$ theo góc tăng dần, và lấy đa giác $O P_1 P_2 \dots P_k O$. Cạnh $P_i P_{i+1}$ nằm trong hình quạt giữa các tia $O P_i$ và $O P_{i+1}$, và các hình quạt khác nhau chỉ gặp nhau dọc theo các tia này. Vậy hai cạnh không kề nhau không gặp nhau, và các cạnh kề nhau chỉ gặp nhau tại đỉnh chung của chúng.
:::

::: solution exr:xtr-max-principle
Có hữu hạn ô, nên một ô nào đó chứa số lớn nhất $M$. Nếu nó nằm trên biên, ta xong. Nếu không, bốn láng giềng của nó chứa các số nhiều nhất là $M$ với trung bình $M$, nên chúng đều chứa $M$, và nói riêng ô bên trái nó chứa $M$. Lặp lại với ô đó. Sau hữu hạn bước sang trái ta tới cột đầu tiên, nằm trên biên, và ô ở đó chứa $M$.
:::

::: solution exr:xtr-rearrange-max
Lấy một thứ tự có tổng lớn nhất, và giả sử $c_i > c_j$ với một cặp $i < j$ nào đó. Đổi chỗ chúng làm tổng thay đổi một lượng $(a_i - a_j)(c_j - c_i)$, tích của hai số âm, nên tổng tăng. Điều này là không thể, nên thứ tự là tăng dần. Khi cả hai danh sách đều tăng, thứ tự $b_1, \dots, b_n$ tăng dần và cho tổng lớn nhất, và thứ tự $b_n, \dots, b_1$ giảm dần và cho tổng nhỏ nhất, theo @ex:xtr-rearrange. Điều này chứng minh bất đẳng thức.
:::

::: solution exr:xtr-matching-code
Sinh các điểm như `randomPoints` trong các phép kiểm thử, và chạy `Uncross` từ `rand.Perm(n)`. Sau đó so sánh độ dài của cặp ghép cuối cùng với độ dài của `Least`. Chúng tôi đã chạy 300 tập cho mỗi $n$. Tỉ lệ các lần chạy dừng tại cặp ghép nhỏ nhất vào khoảng 0.44 với $n = 3$, 0.36 với $n = 4$, 0.22 với $n = 5$, 0.13 với $n = 6$ và 0.04 với $n = 7$. Số phép đổi chỗ lớn nhất là 3, 6, 7, 9 và 9. Các số của bạn sẽ hơi khác, nhưng tỉ lệ giảm nhanh khi $n$ tăng.
:::

::: solution exr:xtr-lean
Với một `s : Finset ℝ` khác rỗng, bổ đề `Finset.exists_max_image s id h` cho một `x ∈ s` với `y ≤ x` với mọi `y ∈ s`; ở đây `h : s.Nonempty`. Với một `s : Set ℕ` khác rỗng, số hạng `wellFounded_lt.min s h` là một phần tử của `s` theo `WellFounded.min_mem`, và `WellFounded.not_lt_min` nói rằng không phần tử nào của `s` nhỏ hơn nó. Phát biểu thứ nhất cần tính hữu hạn và cho phép thứ tự tuyến tính bất kỳ. Phát biểu thứ hai không cần tính hữu hạn, nhưng cần một thứ tự được sắp tốt, chẳng hạn thứ tự của ℕ. Đây là hai trường hợp của bước 2.
:::

::: solution exr:xtr-area-four
Lấy một tam giác $ABC$ có diện tích lớn nhất trong các tam giác có đỉnh trong số các điểm; diện tích của nó nhiều nhất là 1. Qua mỗi đỉnh vẽ đường thẳng song song với cạnh đối diện. Ba đường thẳng tạo thành một tam giác $A'B'C'$ có trung điểm các cạnh là $A$, $B$, $C$, nên diện tích của nó gấp 4 lần diện tích của $ABC$, nhiều nhất là 4. Cho $X$ là một trong các điểm. Giả sử $X$ nằm bên kia đường thẳng qua $A$ song song với $BC$, ở phía không chứa $BC$. Khi đó $X$ xa $BC$ hơn $A$, và tam giác $XBC$ có diện tích lớn hơn $ABC$, điều này là không thể. Điều tương tự đúng với hai đường thẳng còn lại. Vậy $X$ nằm trong $A'B'C'$.
:::

::: solution exr:xtr-de-bruijn-erdos
Quy nạp theo $n$. Với $n = 3$ ba điểm tạo thành một tam giác có ba đường thẳng. Cho $n \ge 4$. Theo @thm:xtr-sylvester-gallai có một đường thẳng thường đi qua hai điểm $P$ và $Q$ của $S$. Bỏ $P$ đi, và cho $S' = S \setminus \{P\}$, có $n - 1 \ge 3$ điểm.

Nếu các điểm của $S'$ nằm trên một đường thẳng $m$, thì $P$ không nằm trên $m$. Các đường thẳng của $S$ là $m$ và $n - 1$ đường thẳng từ $P$ tới các điểm của $S'$, đều khác nhau. Đó là $n$ đường thẳng.

Nếu không, theo giả thiết quy nạp $S'$ có ít nhất $n - 1$ đường thẳng, và mỗi đường là một đường thẳng của $S$. Đường thẳng $PQ$ là một đường thẳng của $S$, nhưng không phải của $S'$, vì nó chỉ chứa $Q$ từ $S'$. Vậy $S$ có ít nhất $n$ đường thẳng.
:::

::: solution exr:xtr-empty-circle
Cho $A$ và $B$ là một cặp gần nhau nhất. Với mọi điểm $X$ khác, cạnh $AB$ là một cạnh ngắn nhất của tam giác $AXB$, nên góc $AXB$ nhiều nhất là $60°$. Một điểm trên đường thẳng $AB$ cho góc 0, và có một điểm nằm ngoài đường thẳng này. Lấy một điểm $C$ làm cho góc $ACB$ lớn nhất; khi đó $0 < \angle ACB \le 60°$. Cho $\Gamma$ là đường tròn qua $A$, $B$, $C$. Một điểm $D$ bên trong $\Gamma$ ở cùng phía của $AB$ với $C$ sẽ nhìn $AB$ dưới một góc lớn hơn $\angle ACB$, theo định lý góc nội tiếp, trái với cách chọn $C$. Vì $\angle ACB < 90°$, cung của $\Gamma$ ở phía bên kia của $AB$ là cung nhỏ. Một điểm $D$ bên trong $\Gamma$ ở phía đó nhìn $AB$ dưới một góc lớn hơn $180° - \angle ACB > 90°$, trái với $\angle ADB \le 60°$. Một điểm bên trong $\Gamma$ trên đường thẳng $AB$ nằm giữa $A$ và $B$, và gần $A$ hơn $B$, trái với cách chọn $A$ và $B$. Vậy không có điểm nào nằm bên trong $\Gamma$.
:::

::: hint exr:xtr-even-cycle
Cho $v_0 v_1 \dots v_m$ là một đường đi dài nhất. Theo @lem:xtr-end, $v_0$ có ba láng giềng trên đường đi, $v_1$, $v_i$ và $v_j$ với $1 < i < j$. Xét ba chu trình $v_0 v_1 \dots v_i$, $v_0 v_1 \dots v_j$ và $v_0 v_i v_{i+1} \dots v_j$. Độ dài của chúng là $i + 1$, $j + 1$ và $j - i + 2$. Nếu hai độ dài đầu là lẻ, thì $i$ và $j$ chẵn, và độ dài thứ ba chẵn.
:::

::: hint exr:xtr-imo2007
Theo môđun $4ab - 1$ ta có $4ab \equiv 1$, nên $b(4a^2 - 1) = a \cdot 4ab - b \equiv a - b$. Suy ra $4ab - 1$ chia hết $(a - b)^2$. Giả sử có một cặp với $a \ne b$ thỏa $(a - b)^2 = k(4ab - 1)$ với $k \ge 1$, và lấy một cặp như vậy có $a + b$ nhỏ nhất và $a > b$. Xem như phương trình bậc hai theo $a$, phương trình là $a^2 - (2b + 4kb)a + b^2 + k = 0$, và nghiệm kia $a' = (2 + 4k)b - a = (b^2 + k)/a$ là một số nguyên dương. Nó khác $b$, vì $a' = b$ sẽ cho $k = 0$. Cặp $(a', b)$ thuộc họ đó, nên theo cách chọn $a' + b \ge a + b$. Khi đó $a' \ge a$, nên $b^2 + k = a a' \ge a^2$. Nhưng $k = (a - b)^2/(4ab - 1) < (a - b)^2 < (a - b)(a + b) = a^2 - b^2$. Đây là một mâu thuẫn.
:::

::: hint exr:xtr-hesse
Cả chín điểm đều nằm trên đường cong $x^3 + y^3 + z^3 = 0$. Ba điểm có $z = 0$ nằm trên đường thẳng $z = 0$, và tương tự với $x = 0$ và $y = 0$. Mọi đường thẳng khác qua hai trong số các điểm chứa một điểm từ mỗi nhóm trong ba nhóm. Nhân một tọa độ với $\omega$, và hoán vị vòng quanh các tọa độ, đưa tập vào chính nó và giữ nguyên các đường thẳng, nên chỉ cần tính một vài định thức. Có 12 đường thẳng, mỗi điểm nằm trên 4 đường, và 36 cặp điểm chia thành 12 đường thẳng, mỗi đường 3 cặp.
:::
