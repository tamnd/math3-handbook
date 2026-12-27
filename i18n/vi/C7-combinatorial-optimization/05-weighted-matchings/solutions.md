---
title: "Lời giải"
source: content/C7-combinatorial-optimization/05-weighted-matchings/solutions.md
source_hash: "e85afcc7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wmat-opening
1. Chỉ các quy tắc cho AB và AH, vì $4 + 2 > 5$. Với AC ta được $4 + 2 = 6$, và điều này được phép.
2. Các quy tắc trở nên yếu hơn, nên các hình tròn vẫn được phép và vẫn chứng minh rằng cần 18 km. Bây giờ AB không chặt. Vậy AH, BE, CF, DG là cách ghép cặp duy nhất dài 18 km, còn cách kia có 19.
3. $9 \cdot 7 \cdot 5 \cdot 3 = 945$.
4. Trong tổng trên các cặp, mỗi thị trấn có mặt đúng một lần, nên dấu của nó không quan trọng. Ta đã dùng việc không có bán kính nào âm khi xét hai thị trấn không có con đường nối nhau: ta bỏ đi bán kính của các thị trấn nằm trên đường.
:::

::: answer chk:wmat-hungarian
1. Các cặp chặt là 1a, 1b, 1d, 2c, 3d và 4b. Việc a chỉ chặt với người 1. Vậy 4 nhận b, 2 nhận c, và 3 nhận d. Không có phép phân công thứ hai.
2. Lấy $u = (-1, 0, 0)$ và $v = (1, 1, 0)$.
3. Giá $u_2$ tăng thêm 5, và mọi thứ khác có thể giữ nguyên. Mỗi phép phân công tốn thêm 5, nên phép tốt nhất vẫn như cũ.
4. Trong các vòng của ba người 1, 2 và 3 và trong vòng đầu của người 4. Một vòng như thế đưa một việc mới vào $J$ mà không thay đổi các giá. Nếu việc này còn tự do thì cặp ghép lớn thêm.
:::

::: answer chk:wmat-time
1. Đường đi $g, f, e, d, c, b, a, r$. Nó không cần cây cầu nào, vì $d$ đã là đỉnh ngoài ngay từ đầu.
2. Nếu hai đế bằng nhau thì cả hai đầu mút nằm trong cùng một đỉnh đã co. Khi đó cạnh nằm bên trong đỉnh ấy và không cho chu trình mới nào, nên chương trình bỏ qua nó.
3. Có 10 đỉnh: các bạn cặp của 7 đỉnh trong và 3 gốc.
4. Chứng minh đếm một pha dừng lại ở đường đi đầu tiên.
:::

::: answer chk:wmat-dual
1. Với mọi $s, t \ge 0$ có $s + t = 9$. Một con đường nối hai bên có $\frac12 + s + t + \frac12 = 10$ km, và giá trị là $3 + s + t = 12$.
2. Chỉ có lát cắt của $\{a, b, c\}$ và của $\{d, e, f\}$, và hai tập này có cùng một lát cắt. Ở đó tổng bằng 0.
3. Một tập như thế có cùng lát cắt với đỉnh còn thiếu. Biến của đỉnh này làm được cùng một việc, và nó còn là biến tự do.
4. Không có tập nào. Các giá là các biến của các đỉnh.
:::

::: answer chk:wmat-blossom
1. Các cạnh $ac$, $bc$, $ad$, $be$ và $cf$ chặt, còn $ab$ có độ hở 1. Nghiệm này không phải là nghiệm tối ưu duy nhất. Chẳng hạn, hãy bớt 1 ở $y_a$ và cộng 1 vào $y_d$.
2. Trong giới hạn 2, cả hai đầu mút đều là đỉnh ngoài, nên tổng ở cạnh tăng thêm $2\varepsilon$. Trong giới hạn 1, chỉ một đầu mút là đỉnh ngoài.
3. Chỉ nút $p = q$ còn ở lại, và nó là nút trong. Bốn nút kia rời khỏi cây thành hai cặp đã ghép.
4. Không. Mọi cạnh trên chu trình của nó đều chặt. Trong ví dụ, cạnh $ab$ sẽ khép lại chính chu trình ấy ngay lập tức, và chương trình sẽ co lại rồi mở ra mãi mãi.
:::

::: answer chk:wmat-correct
1. Số $\varepsilon$ có thể bằng 0. Với chi phí thực, các số $\varepsilon$ dương cũng có thể ngày càng nhỏ đi, đến mức giá trị không bao giờ vượt qua một cận nào đó.
2. Câu trả lời thứ hai, vì 9 lẻ. Nếu đồ thị là đầy đủ thì $G - A$ có nhiều nhất một thành phần. Số này chỉ lớn hơn $\lvert A \rvert$ khi $A = \emptyset$.
3. Ở chỗ đếm số lần mở ra. Các đỉnh của một bông hoa mới vẫn là đỉnh ngoài trong pha đó. Vậy bông hoa không được mở ra trước pha sau, và chỉ các bông hoa cũ được tính.
4. Hai. Tính cả bông hoa có 7 đỉnh và mọi bông hoa bên trong nó, có nhiều nhất $(7 - 1)/2 = 3$ bông.
:::

::: answer chk:wmat-variants
1. $Y = (\frac12, \frac32, \frac32, \frac12)$ có tổng 4, và hai cạnh ở hai đầu có trọng số 4.
2. Một cạnh có thể đắt hơn cả hai cạnh rẻ nhất ở hai đầu mút của nó cộng lại. Một cặp ghép có trọng số lớn nhất không bao giờ chứa nó: bỏ cạnh này đi thì trọng số lớn hơn.
3. Cỡ lớn nhất là giá trị nhỏ nhất của $\sum_v Y_v + \sum_S \frac{\lvert S \rvert - 1}{2} z_S$, trong đó mỗi cạnh nhận được ít nhất 1 từ hai đầu mút của nó và từ các tập lẻ bao quanh nó.
4. Hai cạnh với chi phí 2. Ở vế phải, tổng của các $m_v$ là 3, và mỗi cạnh có trọng số 1. Ta được $3 - 1 = 2$.
:::

::: answer chk:wmat-t-join
1. Cho đường đi là 1, 2, 3, 4. Tập duy nhất là $\{12, 23\}$.
2. Với một hành trình từ A tới $x$, các cạnh được dùng hai lần tạo thành một T-nối với tập $T \mathbin{\triangle} \{A, x\}$. Nơi kết thúc tốt nhất là D, với con đường EH đi hai lần, và H, với con đường DE đi hai lần. Cả hai hành trình dài $57 + 4 = 61$ km.
3. Ở chỗ $c(J) \le d(N)$, và ở chỗ bỏ đi các cạnh của $J'$ không nằm trên các đường đi.
4. Đồ thị $G$ liên thông, và ta chỉ thêm cạnh.
:::

::: answer chk:wmat-computing
1. Một cặp ghép hoàn hảo có thể không có cạnh nào trong lát cắt của một tập chẵn. Vậy một số dương ở một tập như thế sẽ cộng thêm vào cận một lượng mà không cặp ghép nào phải trả.
2. Theo đối ngẫu yếu, không có nghiệm đối ngẫu nào có giá trị bằng chi phí của cặp ghép này. Vậy bộ kiểm tra báo rằng hai giá trị khác nhau, hoặc rằng một cạnh mang quá nhiều.
3. Một cặp ghép hoàn hảo có $n/2$ cạnh, nên hai chi phí của nó chênh nhau nhiều nhất $\frac n2 \delta$. Ta dùng điều này một lần cho cặp ghép đã tìm được và một lần cho cặp ghép tốt nhất.
:::

## Bài tập

::: solution exr:wmat-two-assignments
Lúc bắt đầu $u = (2, 1, 2)$ và $v = (0, 0, 0)$, và các cặp chặt là 1a, 2a và 3c. Người 1 nhận a. Trong pha của người 2, vòng đầu có $\varepsilon = 0$ và tới a, việc đang thuộc về 1. Bây giờ $P = \{2, 1\}$ và $J = \{a\}$. Độ hở nhỏ nhất là 1, ở 2b và ở 1b. Vậy $u = (3, 2, 2)$ và $v = (-1, 0, 0)$. Việc b còn tự do, và một trong hai người 1 và 2 nhận nó. Người 3 nhận c. Chi phí là 6, và tổng các giá là $7 - 1 = 6$.

Một phép phân công rẻ nhất chỉ có các cặp chặt. Bây giờ đó là 1a, 1b, 2a, 2b và 3c. Vậy 3 nhận c, và có đúng hai phép phân công rẻ nhất: 1a, 2b, 3c với $2 + 2 + 2$ giờ và 1b, 2a, 3c với $3 + 1 + 2$ giờ.
:::

::: solution exr:wmat-four-towns
Các khoảng cách là AB 5, AC 6, AD 11, BC 5, BD 8 và CD 5. Hai cặp AB và CD có 10 km. Các hình tròn có bán kính 3, 2, 3, 2 cho A, B, C, D có tổng 10. Chúng thỏa mọi quy tắc: $3 + 2 \le 5$ cho AB, BC và CD, $3 + 3 \le 6$ cho AC, $3 + 2 \le 11$ cho AD, và $2 + 2 \le 8$ cho BD.

Với A, B, E, H, các khoảng cách là AB 5, AH 5, AE 9, và 4 cho BE, BH và EH. Các cặp AB, EH và cả AH, BE đều có 9 km. Bán kính 3 cho A và 2 cho ba thị trấn kia chứng minh điều đó.
:::

::: solution exr:wmat-blocks
Cho các giao lộ là các điểm $(x, y)$ với $0 \le x \le 3$ và $0 \le y \le 2$. Sáu điểm $(1,0)$, $(2,0)$, $(1,2)$, $(2,2)$, $(0,1)$ và $(3,1)$ có bậc 3, và sáu điểm còn lại có bậc 2 và 4. Theo @thm:wmat-postman và @thm:wmat-t-join, ta cần một cặp ghép rẻ nhất của sáu điểm này với các khoảng cách của chúng.

Hai điểm $(0,1)$ và $(3,1)$ cách nhau 3, và mỗi điểm cách bốn điểm kia ít nhất 2. Nếu chúng là bạn cặp thì cặp ghép tốn ít nhất $3 + 1 + 1 = 5$. Nếu không, nó tốn ít nhất $2 + 2 + 1 = 5$. Các cặp $(1,0)(2,0)$, $(1,2)(2,2)$ và $(0,1)(3,1)$ tốn $1 + 1 + 3 = 5$. Vậy hành trình ngắn nhất dài $17 + 5 = 22$.
:::

::: solution exr:wmat-no-join
Với một $T$-nối, thành phần có $a$ và $b$ chứa một số chẵn đỉnh của $T$, theo @lem:wmat-join-paths. Với $T = \{a, c\}$, nó chứa một đỉnh. Có bốn tập cạnh. Chúng là các $T$-nối với $\emptyset$, $\{a, b\}$, $\{c, d\}$ và $\{a, b, c, d\}$. Vậy với mỗi tập trong bốn tập này có đúng một $T$-nối, và với các tập khác thì không có.
:::

::: solution exr:wmat-price-change
1. Với một cặp trong cây, $i \in P$ và $j \in J$. Giá $u_i$ tăng thêm $\varepsilon$, và $v_j$ giảm đi $\varepsilon$. Vậy tổng giữ nguyên.
2. Tổng các giá thay đổi $\varepsilon \lvert P \rvert - \varepsilon \lvert J \rvert = \varepsilon$, vì $\lvert P \rvert = \lvert J \rvert + 1$. Lúc bắt đầu, tổng này là tổng các số nhỏ nhất của các hàng, và lúc kết thúc nó là chi phí nhỏ nhất. Vậy tổng của mọi $\varepsilon$ là hiệu của hai số này. Trong Mục 5.2, nó là $6 - 4 = 2$, và lần chạy có $\varepsilon = 1$ hai lần.
:::

::: solution exr:wmat-bottleneck
Với một số $t$, gọi $G_t$ là đồ thị hai phía gồm mọi cặp có $s_{ij} \ge t$. Có một phép phân công có chất lượng nhỏ nhất ít nhất bằng $t$ khi và chỉ khi $G_t$ có một cặp ghép hoàn hảo. Nếu $t$ tăng thì $G_t$ mất đi các cạnh. Vậy hãy sắp thứ tự các giá trị khác nhau, có nhiều nhất $n^2$ giá trị, và tìm giá trị tốt lớn nhất $t$ bằng cách chia đôi danh sách. Giá trị nhỏ nhất lúc nào cũng tốt. Việc này cần nhiều nhất $\lceil \log_2 n^2 \rceil + 1 = O(\log n)$ phép thử, và mỗi phép thử là một lần tìm cặp ghép lớn nhất. Câu trả lời là một cặp ghép hoàn hảo của $G_t$ với giá trị tốt lớn nhất ấy.
:::

::: solution exr:wmat-greedy-half
Gọi $M$ là cặp ghép tham lam và $M^*$ là một cặp ghép có trọng số lớn nhất. Lấy $e \in M^*$. Phương pháp tham lam chỉ dừng khi mỗi cạnh có một đỉnh chung với một cạnh của $M$, hoặc nằm trong $M$. Gọi $g(e)$ là cạnh đầu tiên mà nó lấy và trùng với $e$ hoặc có một đỉnh chung với $e$. Lúc đó vẫn còn có thể lấy $e$, nên $w_{g(e)} \ge w_e$. Một cạnh của $M$ có hai đầu mút, và mỗi đầu mút nằm trong nhiều nhất một cạnh của $M^*$. Vậy mỗi cạnh của $M$ là $g(e)$ với nhiều nhất hai cạnh $e$. Mọi trọng số đều không âm, nên $w(M^*) \le 2 w(M)$.

Trên một đường đi có các trọng số $1, 1 + \delta, 1$ với $\delta > 0$, phương pháp tham lam lấy cạnh ở giữa. Hệ số là $(1 + \delta)/2$, và số này gần $\frac12$ bao nhiêu tùy ý.
:::

::: solution exr:wmat-concave
Gọi $M$ là một cặp ghép tốt nhất có $k - 1$ cạnh và $M'$ là một cặp ghép tốt nhất có $k + 1$ cạnh. Mỗi đỉnh có bậc nhiều nhất là 2 trong $(V, M \mathbin{\triangle} M')$. Vậy các thành phần là các đường đi và các chu trình, và các cạnh của chúng nằm xen kẽ trong $M$ và trong $M'$. Một chu trình có số cạnh của $M'$ bằng số cạnh của $M$, và trên một đường đi, hai số này chênh nhau nhiều nhất 1. Vì $M'$ hơn cặp ghép kia hai cạnh, có một đường đi $P$ mà trên đó $M'$ hơn cặp ghép kia đúng một cạnh. Bây giờ $M \mathbin{\triangle} P$ và $M' \mathbin{\triangle} P$ là các cặp ghép, và cả hai có $k$ cạnh. Gộp lại, chúng chứa đúng các cạnh của $M$ và $M'$ gộp lại, với cùng số lần. Vậy $f(k-1) + f(k+1) = w(M) + w(M') \le 2 f(k)$.

Chứng minh không dùng việc đồ thị là hai phía. Khẳng định đúng trong mọi đồ thị.
:::

::: solution exr:wmat-undirected-path
Có hữu hạn $\{s, t\}$-nối, và có ít nhất một, nên có một $J$ rẻ nhất. Theo @lem:wmat-join-paths, nó chứa một đường đi $P$ từ $s$ tới $t$. Trong $J \setminus P$, mỗi bậc đều chẵn, nên tập này gồm các chu trình không có cạnh chung. Mỗi chu trình có chi phí ít nhất là 0, nên $c(P) \le c(J)$. Các cạnh của một đường đi $Q$ bất kỳ từ $s$ tới $t$ tạo thành một $\{s, t\}$-nối. Vậy $c(P) \le c(J) \le c(Q)$, và $P$ là một đường đi rẻ nhất.

Để tính $J$, hãy dùng @eq:wmat-join-negative: lấy tập $E^-$ các cạnh có chi phí âm, tìm một $(\{s, t\} \mathbin{\triangle} T^-)$-nối rẻ nhất với các chi phí $\lvert c_e \rvert$ theo @thm:wmat-t-join, rồi lấy hiệu đối xứng với $E^-$. Sau đó đi theo các cạnh của $J$ từ $s$ cho đến khi tới $t$, và bỏ đi mỗi đoạn khép kín trên đường.
:::

::: solution exr:wmat-join-exists
Nếu có một $T$-nối thì điều kiện trong đề bài đúng, theo @lem:wmat-join-paths. Bây giờ giả sử điều kiện ấy đúng. Trong mỗi thành phần, hãy ghép các đỉnh của $T$ thành từng cặp, và chọn một đường đi cho mỗi cặp. Theo @eq:wmat-join-sum, hiệu đối xứng của mọi đường đi này là một $T$-nối.

Cho $G$ là một cây, $J$ là một $T$-nối, và $e$ là một cạnh. Bỏ $e$ đi thì cây có hai phần. Gọi $K$ là một trong hai phần ấy. Tổng các bậc trong $(V, J)$ trên các đỉnh của $K$ tính mỗi cạnh của $J$ nằm trong $K$ hai lần và tính $e$ một lần, nếu $e \in J$. Tổng này có cùng tính chẵn lẻ với $\lvert T \cap K \rvert$. Vậy $e \in J$ khi và chỉ khi $\lvert T \cap K \rvert$ lẻ. Điều này mô tả $J$ hoàn toàn, nên có nhiều nhất một tập như thế.
:::

::: solution exr:wmat-directed-postman
Cho một hành trình khép kín dùng con phố $a$ đúng $k_a \ge 1$ lần, và đặt $f_a = k_a - 1 \ge 0$. Hành trình đi vào mỗi giao lộ $v$ bao nhiêu lần thì đi ra khỏi đó bấy nhiêu lần. Vậy số lượt đi thêm ra khỏi $v$ trừ số lượt đi thêm vào $v$ bằng $b_v$, là số con phố đi vào $v$ trừ số con phố đi ra khỏi $v$. Các số $f$ này là một luồng nguyên có lượng cung cấp $b_v$ tại $v$. Tổng của mọi $b_v$ là 0.

Một luồng như thế có thể được cắt thành các đường đi và các chu trình có hướng, trong đó có $b_v$ đường đi bắt đầu tại mỗi $v$ có $b_v > 0$ và $-b_v$ đường đi kết thúc tại mỗi $v$ có $b_v < 0$. Các chu trình có chi phí ít nhất là 0, và một đường đi có chi phí ít nhất bằng khoảng cách giữa hai đầu của nó. Vậy hãy đặt $b_v$ người cho mỗi $v$ có $b_v > 0$ và $-b_v$ việc cho mỗi $v$ có $b_v < 0$. Chi phí của một cặp là độ dài của một đường đi có hướng ngắn nhất. Các độ dài này là hữu hạn, vì từ mỗi giao lộ ta tới được mọi giao lộ khác. Mỗi luồng có chi phí ít nhất bằng chi phí của một phép phân công rẻ nhất. Ngược lại, các đường đi ngắn nhất của một phép phân công rẻ nhất cho một luồng có chi phí này, và theo @thm:wmat-egervary đó là một luồng nguyên. Mỗi lần một đường đi dùng con phố $a$, hãy thêm một bản sao của con phố ấy. Bây giờ mỗi giao lộ có số con phố đi vào bằng số con phố đi ra, và đồ thị liên thông. Theo @thm:dig-euler-directed, có một hành trình khép kín qua mọi con phố và mọi bản sao.

Một con phố có thể được dùng ba lần. Lấy ba con phố từ $x$ đến $y$ và một con phố từ $y$ đến $x$. Khi đó mỗi hành trình khép kín dùng mọi con phố đi từ $y$ đến $x$ ít nhất ba lần.
:::

::: solution exr:wmat-town-cover
Các chi phí nhỏ nhất là 5 cho A, C và F và 4 cho B, D, E, G và H. Tổng là 35. Con đường CF có trọng số $5 + 5 - 5 = 5$, và FG có $5 + 4 - 6 = 3$. Mọi con đường khác có trọng số 4. Một cặp ghép có nhiều nhất bốn cạnh, nên trọng số của nó nhiều nhất là $5 + 3 \cdot 4 = 17$. Các cặp AB, CF, DG và EH đạt được số này. Vậy một phủ cạnh rẻ nhất có chi phí $35 - 17 = 18$ km.

Đó là độ dài nhỏ nhất của một cách ghép cặp trong @ex:wmat-towns, và phủ cạnh này chính là cách ghép cặp ấy. Các hình tròn chứng minh điều đó một lần nữa: mỗi thị trấn cần một con đường ở đó, và không có bán kính nào âm.
:::

::: solution exr:wmat-laminar
1. Đặt $y_S = 1$ với $S = \{1,2,3\}$ và với $S = \{3,4,5\}$, và đặt mọi biến khác bằng 0. Mỗi cạnh mang đúng bằng chi phí của nó, nên mọi cạnh đều chặt. Giá trị là 2. Cặp ghép 12, 36, 45 có chi phí $0 + 2 + 0 = 2$, nên nghiệm này tối ưu. Hai tập có đỉnh chung 3, và không tập nào chứa tập kia.

2. Đồ thị có một cặp ghép hoàn hảo. Vậy $n$ chẵn, và các giá trị đối ngẫu có một cận trên. Theo tính đối ngẫu, có một nghiệm đối ngẫu tối ưu. Cố định một đỉnh $r$. Nếu $r \in S$ và $y_S > 0$, hãy cộng $y_S$ vào biến của $V \setminus S$ rồi đặt $y_S = 0$. Nếu $V \setminus S$ là một đỉnh $u$, hãy cộng nó vào $y_u$. Không có gì thay đổi trong các ràng buộc hay trong giá trị, vì lát cắt vẫn như cũ. Vậy có các nghiệm tối ưu trong đó $y_S > 0$ chỉ với các tập không chứa $r$. Chúng tạo thành một tập đa diện khác rỗng. Trên tập đó, hàm tuyến tính
$$ \Phi(y) = \sum_S y_S \lvert S \rvert \lvert V \setminus S \rvert $$
không âm, nên nó có một giá trị nhỏ nhất. Gọi $y$ là một nghiệm có $\Phi$ nhỏ nhất.

Giả sử $R$ và $S$ có các biến dương, chúng có một đỉnh chung, và không tập nào chứa tập kia. Gọi $\eta > 0$ là số nhỏ hơn trong hai số $y_R$ và $y_S$. Hãy bớt $\eta$ ở cả hai.

*Trường hợp 1: $\lvert R \cap S \rvert$ lẻ.* Khi đó $\lvert R \cup S \rvert$ cũng lẻ. Cộng $\eta$ vào các biến của $R \cap S$ và của $R \cup S$. Giá trị giữ nguyên. Nếu một cạnh nằm trong $\delta(R \cap S)$ hoặc trong $\delta(R \cup S)$ thì nó nằm trong $\delta(R)$ hoặc $\delta(S)$, và nếu nó nằm trong cả hai lát cắt đầu thì nó nằm trong cả hai lát cắt sau. Vậy không có cạnh nào mang nhiều hơn trước. Tổng hai cỡ vẫn như cũ, nhưng so với trước, cỡ nhỏ thì nhỏ hơn và cỡ lớn thì lớn hơn. Hàm $k \mapsto k(n - k)$ lõm ngặt. Vậy $\Phi$ nhỏ đi. Nếu $R \cap S$ là một đỉnh thì biến của nó không được tính trong $\Phi$, và $\Phi$ càng nhỏ hơn nữa.

*Trường hợp 2: $\lvert R \cap S \rvert$ chẵn.* Khi đó $R \setminus S$ và $S \setminus R$ lẻ. Cộng $\eta$ vào các biến của chúng. Giá trị lại giữ nguyên, và bạn có thể kiểm tra theo cùng cách rằng không có cạnh nào mang nhiều hơn trước. Đặt $\lvert R \rvert = a$, $\lvert S \rvert = b$ và $\lvert R \cap S \rvert = t > 0$. Khi đó $\Phi$ giảm đi ít nhất bằng tích của $\eta$ với
$$ a(n-a) + b(n-b) - (a-t)(n-a+t) - (b-t)(n-b+t) = 2t(n - a - b + t) = 2t(n - \lvert R \cup S \rvert) . $$
Số này dương, vì $r \notin R \cup S$.

Trong cả hai trường hợp, ta được một nghiệm tối ưu không có $r$ trong các tập của nó và có $\Phi$ nhỏ hơn. Điều này mâu thuẫn với cách chọn $y$.
:::

::: solution exr:wmat-negative-join
1. Hãy xét một cạnh $e$. Nếu $c_e \ge 0$ thì $e \notin E^-$. Ở vế trái, nó được tính $c_e$ nếu $e \in J$, và ở vế phải, nó nằm trong $J \mathbin{\triangle} E^-$ cũng trong trường hợp đó. Nếu $c_e < 0$ thì $c(E^-)$ chứa $c_e$. Nếu $e \in J$ thì $e \notin J \mathbin{\triangle} E^-$, và cả hai vế có $c_e$. Nếu $e \notin J$ thì $e \in J \mathbin{\triangle} E^-$, và cả hai vế có $c_e + \lvert c_e \rvert = 0$. Tổng trên mọi cạnh là @eq:wmat-join-negative.

Ánh xạ $J \mapsto J \mathbin{\triangle} E^-$ đưa các $T$-nối thành các $(T \mathbin{\triangle} T^-)$-nối, và chính ánh xạ này đưa chúng trở lại. Số $c(E^-)$ là cố định. Vậy $J$ là một $T$-nối rẻ nhất đối với $c$ khi và chỉ khi $J \mathbin{\triangle} E^-$ là một T-nối rẻ nhất cho tập kia và các chi phí $\lvert c_e \rvert$. Các chi phí này không âm, và @thm:wmat-t-join tìm được một T-nối như thế.

2. Cho $J$ là một $T$-nối rẻ nhất và $C$ là một chu trình. Theo @eq:wmat-join-sum, tập $J \mathbin{\triangle} C$ là một $T$-nối. Chi phí của nó là $c(J) - c(C \cap J) + c(C \setminus J)$, và số này ít nhất bằng $c(J)$. Bây giờ cho điều kiện đúng với mỗi chu trình, và cho $J'$ là một $T$-nối bất kỳ. Trong $J \mathbin{\triangle} J'$, mỗi bậc đều chẵn. Vậy nó gồm các chu trình $C_1, \dots, C_k$ không có cạnh chung. Trong $C_i$, các cạnh không thuộc $J$ là các cạnh của $J'$. Vậy
$$ c(J') - c(J) = \sum_{i=1}^{k} \bigl( c(C_i \setminus J) - c(C_i \cap J) \bigr) \ge 0 . $$
:::

::: solution exr:wmat-triangle-inequality
Cho $u, v, w$ là ba đỉnh khác nhau. Cộng $c_{uv} \le c_{uw} + c_{wv}$ và $c_{uw} \le c_{uv} + c_{vw}$. Ta được $0 \le 2 c_{vw}$. Vậy mọi chi phí đều không âm, và mọi biến bắt đầu bằng một nửa chi phí nhỏ nhất, tức là ít nhất bằng 0.

Giả sử không có $y_v$ nào âm trước một vòng. Một biến $y_v$ chỉ nhỏ đi nếu $v$ là một nút trong và là một đỉnh đơn lẻ. Khi đó, trong cây của nó, $v$ có một nút cha là nút ngoài và một nút con là nút ngoài. Gọi $u$ và $w$ là đầu mút của hai cạnh này trong nút cha và trong nút con. Hai cạnh $uv$ và $vw$ chặt. Với các số $p$ của @prop:wmat-half-integral, điều này có nghĩa là $p(u) + y_v = c_{uv}$ và $y_v + p(w) = c_{vw}$. Nút cha và nút con là hai nút ngoài cùng khác nhau. Vậy cạnh $uw$ có độ hở
$$ c_{uw} - p(u) - p(w) \le c_{uv} + c_{vw} - p(u) - p(w) = 2 y_v . $$
Nó nối hai nút ngoài, nên giới hạn 2 cho $\varepsilon \le y_v$. Sau vòng đó, $y_v - \varepsilon \ge 0$. Khi thuật toán kết thúc, không có bán kính nào âm.
:::

::: solution exr:wmat-planar-cut
1. Hãy đi một vòng quanh một chu trình. Mỗi cạnh của $\delta(U)$ đưa bạn từ $U$ ra ngoài hoặc trở vào, và lúc kết thúc bạn trở lại chỗ xuất phát. Vậy số các cạnh này là chẵn. Bây giờ cho mỗi chu trình có một số chẵn cạnh trong $F$. Chọn một cây khung và một gốc. Gọi $U$ là tập các đỉnh mà đường đi từ gốc tới đó trong cây có một số lẻ cạnh trong $F$. Một cạnh của cây nằm trong $F$ khi và chỉ khi hai đầu mút của nó ở hai phía khác nhau. Một cạnh $uv$ ngoài cây khép lại một chu trình với cây. Chu trình này có một số chẵn cạnh trong $F$. Vậy $uv \in F$ khi và chỉ khi hai đường đi tới $u$ và tới $v$ có tính chẵn lẻ khác nhau. Với một khuyên, cả hai mệnh đề đều sai. Do đó $F = \delta(U)$.

2. Bậc của một mặt $f$ trong $F^* = \{ e^* : e \in F \}$ là số các phía của các cạnh của $F$ nằm ở $f$. Biên của $f$ là một hành trình khép kín trong $G$, vì $G$ liên thông, và hành trình này dùng mỗi cạnh một lần cho mỗi phía của nó ở $f$. Nếu $F = \delta(U)$ thì hành trình này đổi phía của $U$ một số chẵn lần, nên bậc là chẵn. Bây giờ cho mọi bậc đều chẵn, và cho $C$ là một chu trình. Cộng bậc của mọi mặt bên trong $C$. Mỗi cạnh của $F$ bên trong $C$ được tính hai lần, và mỗi cạnh của $F$ trên $C$ được tính một lần. Tổng là chẵn, nên $\lvert F \cap C \rvert$ chẵn.

3. Đặt $J = E \setminus F$. Tại mỗi mặt, bậc trong $F^*$ và bậc trong $J^*$ cộng lại bằng bậc trong $G^*$. Vậy mọi bậc trong $F^*$ đều chẵn khi và chỉ khi $J^*$ có bậc lẻ đúng tại các mặt của $T$. Điều này nói rằng $J^*$ là một $T$-nối. Một khuyên được tính hai lần và không ảnh hưởng đến tính chẵn lẻ. Vì $w(F) = w(E) - w(J)$, một lát cắt lớn nhất ứng với một $T$-nối rẻ nhất.

Để tính nó, hãy đưa mỗi khuyên của $G^*$ vào $J$ nếu trọng số của nó âm, và bỏ nó ra nếu không. Với các cạnh khác, hãy dùng @eq:wmat-join-negative và @thm:wmat-t-join. Đồ thị $G^*$ có nhiều nhất $m + 1$ đỉnh và $m$ cạnh, nên thời gian là đa thức.

4. Bản đồ có các mặt ABC, ABH và BEH với ba con đường, BCDE và CDGF với bốn con đường, và mặt ngoài với bảy con đường AC, CF, FG, GD, DE, EH và HA. Vậy $T$ gồm ba mặt đầu và mặt ngoài. Tập rẻ nhất gồm hai con đường AB và EH với 9 km: AB nối các mặt ABC và ABH, còn EH nối BEH với mặt ngoài. Vậy lát cắt lớn nhất có $57 - 9 = 48$ km. Hai phía của nó là A, B, D, F và C, E, G, H, và mọi con đường trừ AB và EH đều nối hai phía.
:::

::: solution exr:wmat-thirty-points
Các điểm trong phép thử của chúng tôi lấy từ một bộ sinh số ngẫu nhiên có hạt giống cố định. Một cặp ghép rẻ nhất có chi phí 2274, và chương trình cần 54 vòng. Nghiệm đối ngẫu có cùng giá trị và có 10 hào, và bộ kiểm tra chấp nhận nó. Các khoảng cách làm tròn lên thỏa bất đẳng thức tam giác, vì $\lceil a + b \rceil \le \lceil a \rceil + \lceil b \rceil$. Vậy theo @exr:wmat-triangle-inequality, không có bán kính nào âm. Trong lần chạy của chúng tôi, bán kính nhỏ nhất là $\frac32$. Các điểm khác cho các số khác, nhưng các bán kính vẫn không âm.

Với hình vẽ, trước hết hãy vẽ một hình tròn quanh mỗi điểm, rồi vẽ các hào từ trong ra ngoài. Việc làm tròn khiến các chi phí lớn hơn các khoảng cách một chút, nên hai miền có thể chồng lên nhau một phần rất nhỏ.
:::

::: solution exr:wmat-lean-duality
Với một tập lẻ $S$, có một $v \in S$ với $f(v) \notin S$, vì nếu không thì $f$ sẽ ghép các phần tử của $S$ thành từng cặp. Khi đó các số hạng của $v$ và của $f(v)$ đều chứa $z_S$. Vậy mỗi tập đóng góp ít nhất $2 z_S$ vào tổng trên mọi $v$. Tổng trên $v$ tính mỗi cạnh của cặp ghép hai lần, và đó là lý do có hệ số 2.

```lean
import Mathlib

open Finset

variable {V : Type*} [DecidableEq V]

/-- A perfect matching leaves each odd set at least once. -/
theorem exists_crossing (f : V → V) (hf : ∀ v, f (f v) = v) (h0 : ∀ v, f v ≠ v)
    (S : Finset V) (hS : Odd S.card) : ∃ v ∈ S, f v ∉ S := by
  by_contra! h
  have h2 : ∑ _v ∈ S, (1 : ZMod 2) = 0 :=
    Finset.sum_involution (fun v _ => f v) (fun _ _ => by decide)
      (fun v _ _ => h0 v) (fun v hv => h v hv) (fun v _ => hf v)
  rw [Finset.sum_const, nsmul_one, ZMod.natCast_eq_zero_iff_even] at h2
  exact (Nat.not_even_iff_odd.mpr hS) h2

theorem weak_duality [Fintype V] (f : V → V) (hf : ∀ v, f (f v) = v) (h0 : ∀ v, f v ≠ v)
    (c : V → V → ℝ) (y : V → ℝ) (O : Finset (Finset V)) (hO : ∀ S ∈ O, Odd S.card)
    (z : Finset V → ℝ) (hz : ∀ S ∈ O, 0 ≤ z S)
    (h : ∀ v, y v + y (f v) + ∑ S ∈ O, (if (v ∈ S ↔ f v ∈ S) then 0 else z S)
      ≤ c v (f v)) :
    2 * (∑ v, y v + ∑ S ∈ O, z S) ≤ ∑ v, c v (f v) := by
  have hy : ∑ v, y (f v) = ∑ v, y v :=
    Equiv.sum_comp (Function.Involutive.toPerm f hf) y
  have hS : ∀ S ∈ O, 2 * z S ≤ ∑ v, (if (v ∈ S ↔ f v ∈ S) then 0 else z S) := by
    intro S hS
    obtain ⟨v, hv, hfv⟩ := exists_crossing f hf h0 S (hO S hS)
    have hsub : ∑ w ∈ ({v, f v} : Finset V), (if (w ∈ S ↔ f w ∈ S) then 0 else z S)
        ≤ ∑ w, (if (w ∈ S ↔ f w ∈ S) then 0 else z S) := by
      apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _)
      intro w _ _
      split_ifs
      · exact le_rfl
      · exact hz S hS
    rw [Finset.sum_pair (h0 v).symm] at hsub
    simp only [hf, hv, hfv, true_iff, iff_true, ite_false] at hsub
    linarith
  have hsum := Finset.sum_le_sum fun v (_ : v ∈ univ) => h v
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, hy, Finset.sum_comm] at hsum
  have := Finset.sum_le_sum hS
  rw [← Finset.mul_sum] at this
  linarith
```
:::
