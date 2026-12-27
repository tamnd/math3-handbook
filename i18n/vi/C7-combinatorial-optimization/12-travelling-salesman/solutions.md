---
title: "Lời giải"
source: content/C7-combinatorial-optimization/12-travelling-salesman/solutions.md
source_hash: "623db4be"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:trsp-opening
1. Các bước là $5 + 4 + 4 + 8 + 4 + 6 + 5 + 6 = 42$ km.
2. Tám bán kính bằng 2 cho $2 \cdot 16 = 32$ km.
3. Khoảng cách AB là 5, mà các hình tròn của A và B sẽ cần $4 + 2 = 6$. Với AH cũng vậy.
4. Nó dài 41, 42 hoặc 43 km.
:::

::: answer chk:trsp-first
1. ABCD có chi phí $3 + 3 = 6$, ACBD có chi phí $5 + 3 = 8$, và ABDC có chi phí 6. Vậy ABCD và ABDC là các lộ trình tốt nhất.
2. Các chi phí được viết vào thể hiện. Nếu các con số quá dài, việc viết chúng ra sẽ mất nhiều hơn thời gian đa thức, và phép kiểm tra chu trình Hamilton sẽ không còn là đa thức.
3. Lộ trình là A, B, C, D, E. Bước từ C đến D thay cho C, B, D, và bước từ D đến E thay cho D, A, E.
4. Lộ trình tốt nhất bỏ đi cạnh đắt nhất của nó là một cây khung, nên $90 \le \frac{9}{10} \operatorname{opt}$ và $\operatorname{opt} \ge 100$. Cây được nhân đôi cho $\operatorname{opt} \le 180$.
:::

::: answer chk:trsp-christofides
1. Chỉ hai đầu của đường đi có bậc lẻ. Cặp ghép là cạnh giữa chúng, và thuật toán trả về đường đi được khép kín bằng cạnh này.
2. Mọi lá có bậc 1, và tâm có bậc lẻ $n - 1$. Vậy cả $n$ đỉnh nằm trong $S$, và $M$ có $n/2$ cạnh.
3. Ở cả hai lần dùng @lem:trsp-shortcut: một lối tắt từ chu trình Euler đến lộ trình có thể đắt hơn, và hành trình khép kín trên $S$ có thể đắt hơn lộ trình tốt nhất.
4. Ta có $150 \le (\frac32 - \frac{1}{100}) \operatorname{opt}$, nên $\operatorname{opt} \ge 150 / 1.49 > 100.6$ km.
:::

::: answer chk:trsp-subtour
1. Có. Mỗi bậc là $3 \cdot \frac23 = 2$. Một lát cắt có một đỉnh ở một phía có giá trị 2, và một lát cắt có hai đỉnh ở mỗi phía có bốn cạnh và giá trị $\frac83$.
2. Có ba lộ trình trên bốn đỉnh, và mỗi cặp nằm trong hai lộ trình đó. Tổ hợp lồi với trọng số $\frac13$ cho mỗi lộ trình cho $\frac23$ ở mỗi cặp.
3. Không. Nó có chi phí $18 + 20 = 38$, mà chi phí nhỏ nhất khi chỉ có các phương trình bậc là 36.
4. Với AC, tổng là $3 + 3 = 6$. Với DE, tổng là $1 + 2 + 1 = 4$, với CD là $3 + 1 + 1 = 5$, và với FG là $2 + 3 + 1 = 6$. Cả bốn tổng bằng các khoảng cách.
:::

::: answer chk:trsp-milestone
1. Một lộ trình bỏ đi một cạnh là một đường đi, và đây là một cây khung. Có năm đường đi như vậy. Cho mỗi đường trọng số $\frac15$. Mỗi cạnh của lộ trình nằm trong bốn đường, nên nó nhận $\frac45$.
2. Với $U = V$, lát cắt rỗng, và $\frac12 x$ có giá trị 0 ở đó. Đây không phải là một vi phạm, vì $\lvert V \cap S \rvert = \lvert S \rvert$ chẵn và hệ không có bất đẳng thức cho $V$.
3. Ta có $z_e = \frac34 \cdot \frac23 = \frac12$. Một tập có ba đỉnh có ba cạnh bên trong, nên $z(E[U]) = \frac32 \le 2$.
4. Ta biết $1250 \le \operatorname{opt} \le 1300$. Định lý nói rằng lộ trình dài nhiều nhất $1.49 \cdot 1250 = 1862.5$ km. Ở đây điều này không thêm được gì.
:::

::: answer chk:trsp-held-karp
1. Cây rẻ nhất trên bảy thị trấn còn lại có các cạnh BE, BH, DE, AB, BC, CF với 27 km. Hai cạnh rẻ nhất tại G là GD và GF. Tổng là $27 + 4 + 6 = 37$.
2. Hoàn toàn không thay đổi. Mỗi 1-cây có $n$ cạnh, nên chi phí mới của nó tăng thêm $20 n$, và ta lại trừ đi $20 n$.
3. Với giá 3 ở D và $-3$ ở H, các cạnh CD và CH có chi phí 8 và 6. 1-cây rẻ nhất là EH, CF, CH, DE, GF, GD với $1 + 5 + 6 + 7 + 6 + 7 = 32$. Các giá có tổng 0, nên cận là 32. Nó tốt hơn 28, và ta có một lộ trình tốt nhất sau hai vòng.
4. Có. Cho $n \ge 4$, và cho một giá cao $P$ ở một thị trấn $v \neq s$ và giá 0 ở mọi thị trấn khác. Khi đó $v$ có bậc 1 trong mỗi 1-cây rẻ nhất. Vậy $L(p) = c(B) - P$ với 1-cây $B$ này, và số này âm đến mức nào cũng được.
:::

::: answer chk:trsp-gap
1. Gọi $m_i$ là đỉnh giữa của $P_i$. Hành trình $a_1, m_1, b_1, b_3, m_3, b_3, b_2, m_2, a_2, a_3, a_1$ có 10 bước.
2. Cho $U$ là một tập đỉnh. Tổng các bậc trong $U$ là chẵn. Tổng này đếm mỗi cạnh bên trong $U$ hai lần và mỗi cạnh của $\delta(U)$ một lần. Vậy $\lvert \delta(U) \rvert$ chẵn. Đồ thị thậm chí không cần liên thông.
3. Đường đi có các chi phí 1, 1, 1, 1, và cạnh ghép $v_0 v_4$ có chi phí 2. Tổng là $6 = 3k$. Lộ trình tốt nhất $v_0, v_2, v_4, v_3, v_1$ có năm bước với chi phí 1.
4. Điều kiện $4k + 2 \ge 1.3 (3k + 3)$ có nghĩa là $0.1 k \ge 1.9$, nên $k \ge 19$.
:::

::: answer chk:trsp-variants
1. Các thị trấn lẻ của cây là A, F, G, H. Với A và F, như vậy là đúng. Các thị trấn sai là G và H.
2. Hai đầu $s$ và $t$ có bậc 1, và mọi đỉnh khác có bậc 2. Vậy $W$ rỗng, và thuật toán trả về đường đi $T$. Đây là một đường đi tốt nhất, vì một đường đi là một cây khung.
3. Ta có $2^6 = 64 \le 100 < 128 = 2^7$, nên có nhiều nhất 6 vòng.
4. Các bước từ 5 đến 4, 4 đến 3, 3 đến 2, 2 đến 1 và 1 đến 5 có chi phí $4 + 4 + 8 + 2 + 7 = 25$.
:::

::: answer chk:trsp-computing
1. Hiệu này là $10^{16} \cdot 10^{-36} = 10^{-20}$ m. Số này nhỏ hơn một nguyên tử rất nhiều.
2. Mọi chi phí là số nguyên. Một lộ trình của nút có chi phí ít nhất 5126.5, nên nó có chi phí ít nhất 5127, và nó không ngắn hơn lộ trình mà ta đang có.
3. Mọi chi phí đều không âm, nên $r = c \ge 0$ và cận là 0.
4. Có. Chứng minh nói rằng không lộ trình nào có chi phí dưới 5127. Lộ trình đã được tìm ra như thế nào thì không quan trọng.
:::

## Bài tập

::: solution exr:trsp-neighbor
1. Từ F, thị trấn gần nhất là C với 5 km. Từ C, các thị trấn B và D gần như nhau, và B đứng trước. Rồi E và H gần B như nhau, và E đứng trước. Từ E ta đến D, từ D đến G, từ G đến H (12 km so với 15 km đến A), và từ H đến A. Lộ trình F, C, B, E, D, G, H, A có $5 + 5 + 4 + 4 + 4 + 12 + 5 + 11 = 50$ km.
2. Từ H, thứ tự là H, B, E, D, G, F, C, A, với $4 + 4 + 4 + 4 + 6 + 5 + 6 + 5 = 38$ km. Nếu đọc ngược lại từ A, đó là lộ trình ACFGDEBH, một trong ba lộ trình tốt nhất.
:::

::: solution exr:trsp-walk
1. Các bước là $6 + 5 + 6 + 4 + 4 + 4 + 4 + 4 + 5 = 42$ km.
2. Các lần ghé đầu tiên có thứ tự A, C, F, G, D, E, B, H. Bước từ H đến A thay cho H, B, A, và nó dài 5 km chứ không phải 9. Lộ trình dài 38 km.
3. Hành trình khép kín bây giờ là B, A, C, F, G, D, E, B, H, B. Các lần ghé đầu tiên cho B, A, C, F, G, D, E, H. Bây giờ E, H thay cho E, B, H và dài 4 km chứ không phải 8. Lộ trình có $5 + 6 + 5 + 6 + 4 + 4 + 4 + 4 = 38$ km. Vậy điểm xuất phát quyết định ta được lộ trình nào.
:::

::: solution exr:trsp-one-tree-bound
Bảy thị trấn còn lại có cây rẻ nhất BE, BH, AB, BC, CF, FG với $4 + 4 + 5 + 5 + 5 + 6 = 29$ km. Hai cạnh rẻ nhất tại D là DE và DG với 8 km. Vậy cận là 37.

Các bậc của A đến H là 1, 4, 2, 2, 2, 2, 2, 1. Thị trấn B thừa hai cạnh, nên giá của nó tăng lên. Các thị trấn A và H thiếu một cạnh, nên giá của chúng giảm xuống. (Có những 1-cây rẻ nhất khác, chẳng hạn với EH ở chỗ của BE.)
:::

::: solution exr:trsp-two-triangles
Cho $x_e = 1$ trên sáu cạnh bên trong hai nhóm và 0 trên mọi cạnh khác. Mỗi đỉnh có hai cạnh, và chi phí là 6. Tổng mọi tọa độ là 6 với mọi nghiệm của các phương trình bậc, và mỗi cặp có chi phí ít nhất 1. Vậy không nghiệm nào rẻ hơn.

Một lộ trình ghé cả hai nhóm, nên nó dùng ít nhất hai cạnh giữa chúng. Nó có chi phí ít nhất $4 \cdot 1 + 2 \cdot 10 = 24$. Nếu ta đi qua một nhóm, rồi qua nhóm kia và về nhà, ta được đúng chi phí này.

Cho $U$ là một trong hai nhóm. Khi đó $x(\delta(U)) = 0$, và bất đẳng thức $x(\delta(U)) \ge 2$ bị vi phạm.
:::

::: solution exr:trsp-crossing
*Phần 1.* Đặt tên sao cho lộ trình chạy $a, b, \dots, c, d, \dots, a$. Bỏ $ab$ và $cd$. Còn lại hai đường đi, từ $b$ đến $c$ và từ $d$ đến $a$. Thêm $ac$ và $bd$. Cách này cho một lộ trình mới: từ $a$ đến $c$, đi ngược lại đến $b$, rồi đến $d$ và đi tiếp đến $a$.

Cho $q$ là một điểm chung của hai đoạn thẳng $ab$ và $cd$. Khi đó
$$ \lvert ac \rvert + \lvert bd \rvert \le \lvert aq \rvert + \lvert qc \rvert + \lvert bq \rvert + \lvert qd \rvert = \lvert ab \rvert + \lvert cd \rvert . $$
Giả sử hai vế bằng nhau. Khi đó $q$ cũng nằm trên các đoạn thẳng $ac$ và $bd$, nên nó nằm trên cả bốn đoạn thẳng $ab$, $bd$, $dc$, $ca$.

- Nếu $q$ không phải là điểm nào trong bốn điểm, thì đường thẳng qua $q$ và $a$ chứa $b$ và $c$. Đường thẳng qua $q$ và $b$ chứa $d$, và đó là cùng một đường thẳng.
- Nếu $q$ là một trong các điểm, ta cho nó là $a$. Bốn đoạn thẳng lập thành một vòng $a, b, d, c, a$, nên các trường hợp khác cũng như vậy. Khi đó $a$ nằm trên các đoạn thẳng $bd$ và $dc$. Vậy đường thẳng qua $a$ và $d$ chứa $b$ và $c$.

Trong cả hai trường hợp, bốn điểm nằm trên một đường thẳng, trái với giả thiết. Vậy lộ trình mới ngắn hơn hẳn.

*Phần 2.* Giả sử một lộ trình ngắn nhất có hai cạnh như vậy, và bốn đầu mút của chúng nằm trên một đường thẳng $L$. Khi hai đoạn thẳng trên một đường thẳng gặp nhau, một đầu mút của đoạn này nằm trong đoạn kia. Vậy có một thị trấn $w$ nằm bên trong một cạnh $ab$, và nó không phải là $a$ hay $b$.

*Một thị trấn bên trong một cạnh có hai thị trấn kề nó trên $L$, ở hai phía khác nhau.* Cho $y$ và $z$ là hai thị trấn kề $w$ trong lộ trình. Lấy $w$ ra, việc này tiết kiệm $\lvert yw \rvert + \lvert wz \rvert - \lvert yz \rvert$, và đặt nó vào giữa $a$ và $b$, việc này không tốn gì. Lộ trình là ngắn nhất, nên phần tiết kiệm là 0, và $w$ nằm trên đoạn thẳng $yz$. Nếu $y$ là một trong các thị trấn $a$, $b$, thì nó nằm trên $L$, và khi đó $z$ cũng nằm trên $L$. Nếu không điểm nào trong hai điểm này là $a$ hay $b$ và đường thẳng $yz$ không phải là $L$, thì các cạnh $yw$ và $ab$ gặp nhau tại $w$ và không có đầu mút chung. Bốn đầu mút của chúng không cùng nằm trên một đường thẳng, trái với phần 1. Vậy $y$ và $z$ nằm trên $L$.

*Mọi thị trấn nằm trên $L$.* Các thị trấn trên $L$ chia nó thành các đoạn. Một đoạn là *kép* nếu có ít nhất hai cạnh của lộ trình phủ nó. Hai đoạn ở ngay cạnh $w$ là kép, vì cạnh $ab$ phủ cả hai, và mỗi cạnh trong hai cạnh $yw$ và $wz$ phủ một đoạn. Đi từ $w$ sang phải chừng nào các đoạn còn là kép. Xét một thị trấn $u$ ở đầu bên phải của một đoạn kép.

- Nếu $u$ nằm bên trong một cạnh, thì một trong các cạnh của chính nó đi sang phải trên $L$, và cạnh chứa nó bên trong cũng phủ đoạn tiếp theo. Vậy đoạn tiếp theo là kép.
- Nếu $u$ không nằm bên trong cạnh nào, thì hai cạnh phủ đoạn bên trái kết thúc ở $u$. Vậy đó là hai cạnh của $u$, và đoạn tiếp theo không được cạnh nào phủ.

Đường thẳng có hữu hạn thị trấn, nên ta đi đến một thị trấn $u$ thuộc loại thứ hai. Cũng như vậy, ta tìm được một thị trấn $u'$ thuộc loại thứ hai ở bên trái. Mọi thị trấn của $L$ nằm hẳn giữa $u'$ và $u$ đều nằm bên trong một cạnh. Xuất phát ở $u$ và đi theo lộ trình dọc theo mỗi cạnh trong hai cạnh của nó. Cả hai đều đi sang trái. Tại mỗi thị trấn giữa $u'$ và $u$, lộ trình tiếp tục đi sang trái, vì hai thị trấn kề ở hai phía khác nhau. Không cạnh nào nhảy qua $u'$. Vậy cả hai lối kết thúc ở $u'$, và lộ trình khép lại. Nó chỉ chứa các thị trấn của $L$, nhưng các thị trấn không cùng nằm trên một đường thẳng. Đây là một mâu thuẫn.

*Phần 3.* Cho các thị trấn là 0, 1, 2, 3 trên một đường thẳng. Lộ trình 0, 1, 3, 2 có độ dài $1 + 2 + 1 + 2 = 6$. Nó là ngắn nhất, vì mỗi lộ trình đi từ 0 đến 3 rồi trở về. Đoạn thẳng từ 1 đến 3 và đoạn thẳng từ 0 đến 2 chồng lên nhau.
:::

::: solution exr:trsp-double-tight
Mọi chi phí là 1 hoặc 2, nên bất đẳng thức tam giác đúng. Mỗi cây khung có $n - 1$ cạnh và có chi phí ít nhất $n - 1$. Hình sao với tâm này có chi phí đó, nên nó là một cây khung rẻ nhất.

Hành trình vòng quanh hình sao được nhân đôi ghé $m = n - 1$ thị trấn bên ngoài theo thứ tự tùy ta chọn, và trước mỗi thị trấn đó nó ghé tâm. Mọi bước giữa hai thị trấn bên ngoài trở thành lối tắt. Ta chọn một thứ tự mà trong đó hai thị trấn liền nhau không bao giờ kề nhau trên đường tròn: trước hết là các số lẻ $1, 3, 5, \dots$ rồi đến các số chẵn $2, 4, \dots$. Bên trong mỗi phần, các số hơn kém nhau 2, và $m \ge 5$, nên đó không phải là các thị trấn kề nhau. Số lẻ cuối cùng là $m$ hoặc $m - 1$, và nó ít nhất là 5. Sau nó là 2, mà hai thị trấn kề của 2 là 1 và 3. Vậy cả $m - 1$ lối tắt có chi phí 2. Cùng với bước đầu và bước cuối, lộ trình có chi phí $2(m - 1) + 2 = 2n - 2$.

Lộ trình $0, 1, 2, \dots, n - 1$ có $n$ bước với chi phí 1, và không lộ trình nào rẻ hơn. Vậy $\operatorname{opt} = n$. Thương là $2 - \frac2n$, đúng bằng cận của @thm:trsp-double-tree.
:::

::: solution exr:trsp-upper-bound
Cho $e = uv$ và $U = \{u, v\}$. Vì $n \ge 3$, ta có $U \neq V$. Cộng các phương trình bậc của $u$ và $v$. Cạnh $e$ được đếm hai lần, và mỗi cạnh của $\delta(U)$ một lần:
$$ 4 = 2 x_e + x(\delta(U)) \ge 2 x_e + 2 . $$
Vậy $x_e \le 1$.

Bây giờ cho $n = 5$. Với $\lvert U \rvert = 1$ và $\lvert U \rvert = 4$, bất đẳng thức là phương trình bậc của một đỉnh. Với $\lvert U \rvert = 2$, cũng dòng trên cho thấy rằng $x_e \le 1$ cho $x(\delta(U)) = 4 - 2 x_e \ge 2$. Với $\lvert U \rvert = 3$, phần bù có hai đỉnh và có cùng lát cắt. Vậy mọi bất đẳng thức lát cắt đều suy ra được.
:::

::: solution exr:trsp-half-matching
*Phần 1.* Đây là bước 2 trong chứng minh của @thm:trsp-milestone, bước này không bao giờ dùng đến việc $S$ từ đâu ra. Với $S = \emptyset$, không có gì phải chứng minh. Cho $x$ là một nghiệm tốt nhất của bài toán nới lỏng. Nếu $\lvert U \cap S \rvert$ lẻ, thì $\emptyset \neq U \subsetneq V$, vì $\lvert S \rvert$ chẵn. Vậy $\frac12 x(\delta(U)) \ge 1$. Theo @thm:mpol-t-join, có một $S$-nối $J$ với $c(J) \le \frac12 cx$. Nó chứa $\lvert S \rvert / 2$ đường đi không có cạnh chung, chúng nối các đỉnh của $S$ thành từng cặp (@lem:wmat-join-paths). Theo bất đẳng thức tam giác, các cặp đầu của chúng lập thành một cặp ghép hoàn hảo trên $S$ có chi phí nhiều nhất là $c(J)$.

*Phần 2.* Cho mọi chi phí bằng 1 và $S = V$. Khi đó $c(M) = \frac n2$ và $\operatorname{opt} = n$.

*Phần 3.* Cho các đỉnh là 1, 2, 3, 4 và $S = \{1, 2\}$. Cặp 12 có chi phí 100, và năm cặp còn lại có chi phí 1. Lộ trình 1, 3, 2, 4 có chi phí 4, nên $\operatorname{sub} \le 4$. Nhưng $c(M) = 100$.
:::

::: solution exr:trsp-prices
*Phần 1.* Một lộ trình $C$ có hai cạnh tại mỗi đỉnh, nên $c^p(C) = c(C) + 2 \sum_v p_v$. Mọi lộ trình tăng thêm cùng một số, và các lộ trình tốt nhất vẫn là các lộ trình đó.

*Phần 2.* Cho $K$ là số lớn nhất trong các số $\lvert c(uv) \rvert$, và cho $p_v = \frac32 K$ với mọi $v$. Khi đó $c^p(uv) = c(uv) + 3K \ge 0$. Bất đẳng thức tam giác cho $c^p$ nói rằng $c(uw) + 3K \le c(uv) + c(vw) + 6K$. Điều này đúng, vì $c(uw) - c(uv) - c(vw) \le 3K$.

*Phần 3.* Giá trị tối ưu mới là $\operatorname{opt} + 3Kn$. Một thuật toán có tỉ số $\frac32$ cho $c^p$ cho một lộ trình với
$$ c(C) \le \tfrac32 (\operatorname{opt} + 3Kn) - 3Kn = \tfrac32 \operatorname{opt} + \tfrac32 Kn . $$
Số hạng cuối có thể lớn hơn $\operatorname{opt}$ rất nhiều. Vậy một tỉ số cho các chi phí mới không phải là một tỉ số cho các chi phí cũ. Các lộ trình tốt nhất thì như nhau, nhưng các thương thì không.
:::

::: solution exr:trsp-five
Theo @exr:trsp-upper-bound, đa diện lộ trình con với $n = 5$ được cho bởi các phương trình bậc và $0 \le x_e \le 1$. Cho $x$ là một góc, và cho $F$ là đồ thị gồm các cạnh với $0 < x_e < 1$.

*F chỉ có các chu trình lẻ.* Tổng tại một đỉnh là 2, nên không đỉnh nào có đúng một cạnh trong $F$. Cho $K$ là một thành phần liên thông của $F$ có ít nhất một cạnh. Mọi bậc của nó ít nhất là 2, nên nó có số cạnh ít nhất bằng số đỉnh. Giả sử nó có nhiều cạnh hơn đỉnh. Khi đó các phương trình tuyến tính $z(\delta(v)) = 0$ cho các đỉnh $v$ của $K$ có một nghiệm $z \neq 0$ trên các cạnh của $K$. Với một $t > 0$ nhỏ, cả $x + tz$ và $x - tz$ nằm trong đa diện, và $x$ không phải là góc. Vậy hai số này bằng nhau, mọi bậc là 2, và $K$ là một chu trình. Nếu chu trình này chẵn, lấy $z = 1, -1, 1, -1, \dots$ dọc theo nó, và ta có cùng mâu thuẫn. Vậy mỗi thành phần như vậy là một chu trình lẻ.

*Không có chu trình nào như vậy.* Hai chu trình rời nhau cần ít nhất sáu đỉnh. Vậy giả sử $F$ có đúng một chu trình, với $q = 3$ hoặc $q = 5$ đỉnh. Tại một đỉnh của chu trình, hai phân số có tổng nguyên nằm hẳn giữa 0 và 2, nên tổng là 1. Có đúng một cạnh nữa tại đỉnh này có $x_e = 1$. Tại mỗi đỉnh trong $5 - q$ đỉnh còn lại, đúng hai cạnh có $x_e = 1$. Vậy trong đồ thị gồm các cạnh với $x_e = 1$, tổng các bậc là $q + 2 (5 - q) = 10 - q$. Số này lẻ, điều này không thể xảy ra.

Vậy $x$ nguyên, và theo Mục 12.4 nó là một lộ trình. Đa diện này bị chặn và không rỗng, nên giá trị nhỏ nhất $\operatorname{sub}$ đạt được tại một góc. Góc này là một lộ trình, và $\operatorname{sub} = \operatorname{opt}$.
:::

::: solution exr:trsp-bottleneck
*Phần 1.* Lộ trình ABCFGDEH có các bước 5, 5, 5, 6, 4, 4, 4, 5, và bước dài nhất là 6. Không thể có một lộ trình với mọi bước dưới 6, vì F chỉ có một thị trấn ở khoảng cách dưới 6, đó là thị trấn C.

*Phần 2.* Cho $G$ là một đồ thị có $n \ge 3$ đỉnh. Cho một cặp chi phí 1 nếu nó là một cạnh của $G$, và 2 nếu không phải. Chi phí này là mêtric. Nếu $G$ có một chu trình Hamilton, giá trị tốt nhất là 1, và một thuật toán có tỉ số dưới 2 trả về một lộ trình mà cạnh đắt nhất có chi phí dưới 2. Vậy mọi cạnh của nó nằm trong $G$. Nếu $G$ không có chu trình Hamilton, không tồn tại lộ trình nào như vậy. Vậy thuật toán đó sẽ quyết định một bài toán NP-đầy đủ.

*Phần 3.* Ta quy nạp theo số đỉnh của $T$. Bỏ cạnh $uv$. Cây tách thành $T_u$ chứa $u$ và $T_v$ chứa $v$. Nếu $T_u$ chỉ có đỉnh $u$, đặt $u' = u$. Nếu không, cho $u'$ là một đỉnh kề của $u$ trong $T_u$. Theo giả thiết quy nạp, có một đường đi từ $u$ đến $u'$ qua mọi đỉnh của $T_u$ với các bước đi qua nhiều nhất ba cạnh. Cũng như vậy, ta được $v'$ và một đường đi từ $v'$ đến $v$ trong $T_v$. Bước từ $u'$ đến $v'$ đi qua nhiều nhất ba cạnh $u'u$, $uv$, $vv'$. Tất cả cùng nhau là đường đi mà ta muốn.

Với thuật toán, cho $b$ là giá trị tốt nhất. Các cặp có chi phí nhiều nhất là $b$ chứa một lộ trình, nên chúng lập thành một đồ thị liên thông. Thuật toán Kruskal xét chúng trước mọi cặp khác, và vì vậy cây khung rẻ nhất $T$ của nó chỉ có các cạnh với chi phí nhiều nhất là $b$ (@thm:kruskal-correct). Lấy đường đi của phần này cho một cạnh $uv$ bất kỳ của $T$, và khép nó lại bằng $uv$. Với $n \ge 3$, đây là một lộ trình. Mỗi bước đi qua nhiều nhất ba cạnh của $T$, nên theo bất đẳng thức tam giác nó có chi phí nhiều nhất là $3b$. Cách dựng này cần thời gian đa thức.
:::

::: solution exr:trsp-insertion
Cho $V_k$ là tập $k$ thị trấn đầu tiên mà quy tắc lấy. Thị trấn tiếp theo $w$ là một thị trấn có khoảng cách nhỏ nhất đến $V_k$. Cho $s \in V_k$ là một thị trấn có khoảng cách $c(sw)$ này. Khi đó $sw$ là một cạnh rẻ nhất của lát cắt của $V_k$. Đây đúng là một bước của thuật toán Prim (@alg:prim). Vậy $n - 1$ cạnh $sw$ lập thành một cây khung rẻ nhất, và tổng của chúng là $c(T)$.

Bây giờ ta chứng minh rằng ở bước này, chuyến đi vòng dài thêm nhiều nhất $2 c(sw)$. Với $k = 1$, chuyến đi mới đi từ $s$ đến $w$ rồi trở về, và nó có chi phí $2 c(sw)$. Với $k \ge 2$, cho $t$ là thị trấn đứng sau $s$ trong chuyến đi. Nếu $w$ được đặt giữa $s$ và $t$, phần tăng thêm là
$$ c(sw) + c(wt) - c(st) \ \le \ c(sw) + c(ws) + c(st) - c(st) = 2 c(sw) . $$
Quy tắc lấy chỗ tốt nhất, nên nó không kém hơn. Tổng trên mọi bước nhiều nhất là $2 c(T) \le 2 \operatorname{opt}$.
:::

::: solution exr:trsp-comb
*Phần 1.* Cho $C$ là một lộ trình. Các tập $H$ và $T_i$ không rỗng và không bằng $V$, nên $C$ vượt qua mỗi lát cắt trong các lát cắt này một số chẵn lần, và ít nhất hai lần. Gọi $a$ là số răng mà lát cắt của nó được vượt qua đúng hai lần. $s - a$ lát cắt của các răng còn lại được vượt qua ít nhất bốn lần.

Cho $T_i$ là một răng thuộc loại thứ nhất. Khi đó các cạnh của $C$ bên trong $T_i$ lập thành một đường đi qua mọi đỉnh của $T_i$. Một số đỉnh trong đó nằm trong $H$ và một số thì không. Vậy đường đi này có một cạnh bên trong $T_i$ vượt qua $\delta(H)$. Các răng rời nhau, nên các cạnh này khác nhau, và $C$ vượt qua $\delta(H)$ ít nhất $a$ lần. Vế trái ít nhất là
$$ a + 2a + 4 (s - a) = 4s - a \ge 3s . $$
Vế trái là một tổng các số chẵn, nên nó chẵn. Nhưng $3s$ lẻ. Vậy vế trái ít nhất là $3s + 1$.

*Phần 2.* Cho $H = \{a_1, a_2, a_3\}$ là một tam giác. Cho $T_i$ chứa $a_i$ và đỉnh tiếp theo trên đường đi $P_i$, với $i = 1, 2, 3$. Với $k = 1$, đỉnh tiếp theo này là $b_i$. Các răng rời nhau, và mỗi răng có một đỉnh ở trong $H$ và một đỉnh ở ngoài. Ta có $x(\delta(H)) = 3$, vì các cạnh đầu tiên của ba đường đi có giá trị 1. Mỗi răng có một cạnh với giá trị 1 bên trong, nên $x(\delta(T_i)) = 2 + 2 - 2 = 2$. Tổng là $3 + 6 = 9$, mà bất đẳng thức đòi hỏi $3 \cdot 3 + 1 = 10$. Vậy bất đẳng thức này cắt bỏ $x$. Bài toán nới lỏng với mọi bất đẳng thức cái lược mạnh hơn bài toán nới lỏng theo lộ trình con.
:::

::: solution exr:trsp-one-end
*Phần 1.* Tìm một cây khung rẻ nhất $T$. Cho $S$ là tập các đỉnh bậc lẻ của nó, và cho $S'$ là hiệu đối xứng của $S$ và $\{s\}$. Khi đó $\lvert S' \rvert$ lẻ. Tìm một cặp ghép rẻ nhất $M$ bỏ lại đúng một đỉnh $t$ của $S'$ và ghép mọi đỉnh khác của tập này thành cặp. Muốn vậy, thử mỗi $t \in S'$ và lấy kết quả tốt nhất.

Trong $T$ cùng với $M$, các đỉnh bậc lẻ là hiệu đối xứng của $S$ và $S' \setminus \{t\}$. Nếu $t \neq s$, đó là $s$ và $t$, và theo @thm:euler-trail có một đường đi Euler từ $s$ đến $t$. Nếu $t = s$, mọi bậc đều chẵn, và có một chu trình Euler từ $s$. Trong cả hai trường hợp, các lần ghé đầu tiên lập thành một đường đi từ $s$ qua mọi đỉnh. Nhờ các lối tắt, nó có chi phí nhiều nhất là $c(T) + c(M)$.

Cho $P$ là một đường đi tốt nhất từ $s$ qua mọi đỉnh, với chi phí $\operatorname{opt}$. Nó là một cây khung, nên $c(T) \le \operatorname{opt}$. Cho $w_1, w_2, \dots, w_{2q+1}$ là các đỉnh của $S'$ theo thứ tự của chúng trên $P$. Hành trình theo danh sách này có chi phí nhiều nhất là $c(P)$ nhờ các lối tắt. Các cạnh $w_1 w_2, w_3 w_4, \dots, w_{2q-1} w_{2q}$ của nó bỏ lại $w_{2q+1}$, và các cạnh còn lại $w_2 w_3, \dots, w_{2q} w_{2q+1}$ bỏ lại $w_1$. Một trong hai cặp ghép này có chi phí nhiều nhất là $\frac12 \operatorname{opt}$. Vậy $c(M) \le \frac12 \operatorname{opt}$, và đường đi có chi phí nhiều nhất là $\frac32 \operatorname{opt}$.

*Phần 2.* Dùng phần 1 cho mỗi đỉnh $s$ và giữ đường đi tốt nhất. Một đường đi tốt nhất khi không cho trước đầu nào bắt đầu ở một đỉnh $s$ nào đó. Với $s$ này, chi phí của nó cũng là giá trị tối ưu của phần 1.
:::

::: solution exr:trsp-assignment
*Phần 1.* Lấy một phủ rẻ nhất. Giả sử nó có một chu trình với $2q \ge 4$ đỉnh. $2q$ bước của chu trình này chia thành hai cặp ghép hoàn hảo của các đỉnh ấy, xen kẽ nhau. Lấy cặp ghép rẻ hơn, và đi qua mỗi cặp trong $q$ cặp của nó cả chiều đi lẫn chiều về. $q$ chu trình hai đỉnh này có chi phí nhiều nhất bằng chu trình cũ. Làm như vậy với mọi chu trình chẵn có bốn đỉnh trở lên.

*Phần 2.* Cho $m$ là giá trị nhỏ nhất của $cx$. Với một phủ, cho $x_{uv}$ là một nửa số bước của nó giữa $u$ và $v$, theo chiều nào cũng được. Mỗi đỉnh có một bước vào và một bước ra, nên $x(\delta(v)) = 1$, và phủ có chi phí $2 cx \ge 2m$.

Theo chiều ngược lại, cho $x$ là một nghiệm tốt nhất. Ma trận với các phần tử $a_{uv} = a_{vu} = x_{uv}$ và $a_{vv} = 0$ có tổng 1 ở mỗi hàng và mỗi cột. Theo @thm:mpol-birkhoff, nó là một tổ hợp lồi của các ma trận hoán vị. Tất cả chúng có các số không trên đường chéo, nên mỗi ma trận là một phủ chu trình. Chi phí trung bình của các phủ này là $\sum_{u, v} c(uv) a_{uv} = 2 cx = 2m$. Vậy có một phủ với chi phí nhiều nhất là $2m$.

*Phần 3.* Lấy các bán kính của các hình tròn trong Mục 12.1, $r = 3$ với A và F và $r = 2$ với các thị trấn khác. Với mỗi cặp, $r_u + r_v \le c(uv)$. Vậy mỗi $x$ của phần 2 có
$$ cx \ge \sum_{uv} (r_u + r_v) x_{uv} = \sum_v r_v \, x(\delta(v)) = \sum_v r_v = 18 . $$
Vậy mỗi phủ có chi phí ít nhất 36. Bốn cặp AH, BE, CF, DG, đi rồi về, có chi phí này.

*Phần 4.* Lấy sáu đỉnh của @exr:trsp-two-triangles, với chi phí 1 trong mỗi nhóm và 10 giữa hai nhóm. Hai chu trình có hướng ba đỉnh có chi phí 6. Một phủ có chi phí 6 chỉ dùng các bước bên trong hai nhóm. Ba đỉnh không có phủ nào chứa một chu trình hai đỉnh, vì đỉnh thứ ba sẽ bị thừa ra. Vậy mỗi phủ rẻ nhất có hai chu trình ba đỉnh.
:::

::: solution exr:trsp-cubic
*Phần 1.* Mỗi đỉnh có tổng $3 \cdot \frac13 = 1$. Số $n$ chẵn, vì $3n$ bằng hai lần số cạnh. Cho $U$ là một tập có số lẻ đỉnh. Khi đó $U \neq V$, và $U \ne \emptyset$. Tổng các bậc trong $U$ là $3 \lvert U \rvert$, một số lẻ, và nó bằng $\lvert \delta(U) \rvert$ cộng một số chẵn. Vậy $\lvert \delta(U) \rvert$ lẻ. Nó không bằng 1, vì không có cây cầu nào, nên nó ít nhất là 3, và $x(\delta(U)) \ge 1$. Theo @thm:mpol-edmonds, vectơ $x$ là một tổ hợp lồi của các vectơ liên thuộc của các cặp ghép hoàn hảo. Lấy mỗi cặp ghép với xác suất bằng trọng số của nó. Khi đó mỗi cạnh $e$ nằm trong $M$ với xác suất $x_e = \frac13$.

*Phần 2.* Trong một phép tìm kiếm theo chiều sâu trên một đồ thị, mỗi cạnh ở ngoài cây nối một đỉnh với một tổ tiên (@prop:conn-dfs-ancestor). Cho $w$ là một con của gốc $r$. Mọi cạnh đi ra khỏi cây con của $w$ đi đến các tổ tiên của $w$, nên chúng đi đến $r$. Có ít nhất hai cạnh như vậy, vì không có cây cầu nào. Gốc chỉ có ba cạnh, nên nó chỉ có một con. Hai cạnh còn lại của nó là các cạnh ngược.

Cho $u \neq r$ là đầu trên của một cạnh ngược. Đầu dưới nằm ở dưới $u$, nên $u$ có một con. Một cạnh của $u$ đi đến cha của nó. Vậy hai cạnh kia là một cạnh đến một con và một cạnh ngược. Điều này chứng minh cả hai khẳng định.

*Phần 3.* Đồ thị có $\frac32 n$ cạnh, và cây có $n - 1$ cạnh. Vậy có $\frac n2 + 1$ cạnh ngược. Gốc là đầu trên của hai cạnh trong đó, và mỗi đỉnh khác là đầu trên của nhiều nhất một cạnh. Vậy có $\frac n2$ đầu trên $u$ khác nhau. Các cạnh $e_u$ là các cạnh khác nhau của cây. Tổng là $\lvert R \rvert = \frac n2 + 1 + \frac n2 = n + 1$.

*Phần 4.* Mỗi đỉnh có đúng một cạnh của $M$. Cạnh này bị bỏ đi hoặc được nhân đôi. Vậy bậc trở thành 2 hoặc 4.

Với một đỉnh $v$, cho $T_v$ là tập gồm $v$ và mọi đỉnh ở dưới nó. Ta chứng minh bằng quy nạp, từ các lá đi lên, rằng các cạnh còn lại bên trong $T_v$ nối $T_v$ thành liên thông. Với một lá, điều này rõ ràng. Cho $w$ là một con của $v$. Theo giả thiết quy nạp, $T_w$ liên thông. Nếu cạnh $vw$ vẫn còn đó, nó nối $v$ với $T_w$. Nếu $vw$ đã bị bỏ, thì nó nằm trong $M \cap R$, nên nó là cạnh $e_v$, và $v$ là đầu trên của một cạnh ngược $f$. Đỉnh $v$ chỉ có một cạnh này của $M$, nên $f$ không nằm trong $M$, và nó vẫn còn đó. Đầu dưới của $f$ nằm ở dưới $v$, và $w$ là con duy nhất của $v$. Vậy $f$ nối $v$ với $T_w$. Với $v = r$, kết quả là khẳng định cho mọi đỉnh.

*Phần 5.* Số cạnh sau các thay đổi là $\frac32 n - \lvert M \cap R \rvert + \lvert M \setminus R \rvert$. Mỗi cạnh nằm trong $M$ với xác suất $\frac13$. Vậy số cạnh kỳ vọng là
$$ \frac32 n - \frac13 (n + 1) + \frac13 \Bigl( \frac32 n - n - 1 \Bigr) = \frac43 n - \frac23 . $$
Với một cặp ghép $M$ nào đó, số cạnh nhiều nhất bằng số này. Theo phần 4, đa đồ thị có một chu trình Euler, và đây là một hành trình khép kín qua mọi đỉnh. Mỗi bước có chi phí 1. Nhờ các lối tắt (@lem:trsp-shortcut), ta được một lộ trình có chi phí nhiều nhất là $\frac43 n - \frac23$. Để tìm $M$, cho các cạnh trong $R$ chi phí $-1$ và các cạnh khác chi phí 1. Một cặp ghép hoàn hảo rẻ nhất với các chi phí này ít nhất cũng tốt bằng trung bình.
:::

::: solution exr:trsp-random
Dùng gói `examples/C7/tour` với hạt giống 1. Phép thử của gói có các con số này.

| Đại lượng | Giá trị |
| --- | --- |
| cây khung rẻ nhất | 5315 |
| phép leo với các 1-cây, 150 vòng | 6167.92 |
| bài toán nới lỏng theo lộ trình con | 6168.5 |
| lộ trình sau các phép đổi hai cặp | 6317 |
| lộ trình của @alg:trsp-christofides | 6683 |

Ba cận đứng theo đúng thứ tự mà lý thuyết đòi hỏi: một lộ trình bỏ đi một cạnh là một cây khung, và phép leo không bao giờ ở trên bài toán nới lỏng. Phép leo kém bài toán nới lỏng chưa đến 1.

Các chi phí là số nguyên. Vậy mỗi lộ trình có chi phí ít nhất 6169, và lộ trình tốt nhất có chi phí từ 6169 đến 6317. Lộ trình tốt hơn trong hai lộ trình dài quá nhiều nhất $6317 / 6169 - 1 < 2.5$ phần trăm. Lộ trình đầu tiên dài quá nhiều nhất 8.4 phần trăm, còn xa mức 50 phần trăm. Ta biết điều này mà không cần có lộ trình tốt nhất.
:::

::: solution exr:trsp-lean-shortcut
Phép quy nạp đi theo quy tắc của danh sách con: một phần tử bị bỏ ra, hoặc được giữ lại. Để bỏ phần tử $b$ đứng sau $a$, ta cần bất đẳng thức tam giác tại $b$. Vì vậy ta chứng minh hai khẳng định cùng nhau, một cho các danh sách và một cho các danh sách có thêm một điểm $a$ ở đầu.

```lean
import Mathlib

variable {X : Type*} [PseudoMetricSpace X]

/-- The length of the walk along a list of points. -/
def walkLength : List X → ℝ
  | a :: b :: l => dist a b + walkLength (b :: l)
  | _ => 0

theorem walkLength_le_cons (a : X) (l : List X) :
    walkLength l ≤ walkLength (a :: l) := by
  cases l with
  | nil => simp [walkLength]
  | cons b l => simp [walkLength]

theorem walkLength_detour (a b : X) (l : List X) :
    walkLength (a :: l) ≤ dist a b + walkLength (b :: l) := by
  cases l with
  | nil => simp [walkLength]
  | cons c l =>
    have h := dist_triangle a b c
    simp only [walkLength]
    linarith

theorem walkLength_sublist {k l : List X} (h : k.Sublist l) :
    walkLength k ≤ walkLength l ∧
      ∀ a, walkLength (a :: k) ≤ walkLength (a :: l) := by
  induction h with
  | slnil => simp
  | @cons k l b _ ih =>
    refine ⟨ih.1.trans (walkLength_le_cons b l), fun a => ?_⟩
    calc walkLength (a :: k)
        ≤ dist a b + walkLength (b :: k) := walkLength_detour a b k
      _ ≤ dist a b + walkLength (b :: l) := by gcongr; exact ih.2 b
      _ = walkLength (a :: b :: l) := rfl
  | @cons_cons k l b _ ih =>
    refine ⟨ih.2 b, fun a => ?_⟩
    simpa [walkLength] using ih.2 b

theorem closedWalk_shortcut (a : X) {k l : List X} (h : k.Sublist l) :
    walkLength (a :: (k ++ [a])) ≤ walkLength (a :: (l ++ [a])) :=
  (walkLength_sublist (h.append (List.Sublist.refl [a]))).2 a
```

Với phát biểu cuối cùng, hành trình khép kín bắt đầu ở $a$, ghé các điểm của danh sách, và kết thúc ở $a$. Một danh sách con của phần giữa cho một danh sách con của cả hành trình.
:::
