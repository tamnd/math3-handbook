---
title: Lời giải
source: content/D3-graph-theory/06-edge-coloring/solutions.md
source_hash: "000546d9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ecol-line-graphs
1. Bốn cạnh của $K_{1,4}$ có chung tâm, nên $L(K_{1,4}) = K_4$. Bốn cạnh của $P_5$ tạo thành một chuỗi trong đó mỗi cạnh gặp cạnh tiếp theo, nên $L(P_5) = P_4$.
2. Các cạnh tại một đỉnh bậc $d$ cho $\binom{d}{2}$ cạnh của $L(G)$. Vậy $L(G)$ có $3 + 3 + 1 + 1 + 1 = 9$ cạnh.
3. Các đường đi từ $x$ bắt đầu bằng các cạnh khác nhau tại $x$, nên không có một đỉnh nào của $L(G)$ đại diện cho $x$. Đỉnh mới $a$ kề trong $L(G')$ với đúng các cạnh tại $x$, nên nó đóng vai trò của $x$. Tương tự $b$ đóng vai trò của $y$.
:::

::: answer chk:ecol-konig
1. Cạnh $uv$ chưa có màu, nên nhiều nhất $\Delta - 1$ cạnh tại $u$ có màu. Một trong $\Delta$ màu là tự do.
2. Trong tam giác $uvx$ với $c(ux) = 1$ và $c(vx) = 2$, màu 2 tự do tại $u$ và màu 1 tự do tại $v$. Đường đi $21$ từ $v$ là $v x u$, và nó kết thúc tại $u$. Sau phép đổi, màu 2 tự do tại $v$ nhưng không còn tự do tại $u$. Tính hai phía cho biết phía của các đỉnh trên đường đi, và điều này chỉ ra rằng $u$ không nằm trên đường đi.
3. Các đỉnh của $Q_3$ là các từ ba bit, và mỗi cạnh đổi một bit. Tô mỗi cạnh bằng vị trí của bit mà nó đổi.
:::

::: answer chk:ecol-vizing
1. Cạnh $uv_2$ có màu 2, và màu 2 không tự do tại $v_0$, vì cạnh $v_0 a_0$ có màu đó.
2. Màu $c_0$ tự do tại $u$, nên cạnh của $P$ tại $u$ có màu kia là $d$. Cạnh này là $uv_{j+1}$.
3. Lấy $P_3$ với các cạnh $ua$ và $ub$ và các màu $1, 2, 3$. Cạnh $ua$ nhận màu 1. Với $ub$, quạt là $b, a$, vì màu 1 của $ua$ tự do tại $b$. Màu $d = 2$ tự do tại $a$ và tại $u$, nên phép xoay cho $ub$ màu 1 và $ua$ màu 2. Với $K_3$ có các đỉnh $x, y, z$: $xy$ nhận 1. Với $xz$, quạt tại $x$ là $z, y$, và phép xoay với $d = 2$ cho $c(xz) = 1$ và $c(xy) = 2$. Với $yz$, quạt tại $y$ là $z, x$, và phép xoay với $d = 3$ cho $c(yz) = 2$ và $c(xy) = 3$. Không cần phép đổi trên đường đi nào.
:::

::: answer chk:ecol-classes
1. Cả hai đều thuộc lớp một. Cho vành là $r_1, \dots, r_n$ theo thứ tự vòng và dùng các màu $1, \dots, n$ modulo $n$. Tô nan hoa tới $r_i$ bằng màu $i$ và cạnh vành $r_i r_{i+1}$ bằng màu $i + 2$. Tại $r_i$ các màu là $i$, $i + 1$ và $i + 2$, khác nhau khi $n \ge 3$. Tại tâm các màu là $1, \dots, n$.
2. $K_{2n+1}$ có $n(2n + 1) = 2n^2 + n$ cạnh. Sau khi bỏ $n - 1$ cạnh, còn lại $2n^2 + 1$ cạnh. $n - 1$ cạnh này có nhiều nhất $2n - 2$ đầu, nên có một đỉnh giữ nguyên bậc $2n$. Vậy $\Delta = 2n$, và $2n^2 + 1 > 2n \cdot n$.
3. $K_4$ có một số chẵn đỉnh, nên nó không quá đầy. Nó thuộc lớp một: ba cặp ghép hoàn hảo $\{12, 34\}$, $\{13, 24\}$ và $\{14, 23\}$ là các lớp màu. $K_4$ với một cạnh được chia đôi là quá đầy, theo @fig:ecol-overfull, nên nó thuộc lớp hai.
:::

::: answer chk:ecol-multigraphs
1. Với $\Delta = 5$ các cặp đỉnh có 2, 2 và 3 cạnh, tổng cộng bảy cạnh, và hai cạnh bất kỳ trong số đó có chung một đầu. Tô chúng bằng các màu $1, \dots, 7$.
2. Cận Vizing cho $6 + 2 = 8$, và cận Shannon cho 9. Cận Vizing tốt hơn.
3. Chứng minh của Kőnig chỉ dùng các màu tự do tại mỗi đỉnh và các đường đi hai màu, và những thứ này vẫn dùng được khi có cạnh song song. Một quạt nói tới màu của cạnh $uv_i$, và nó dời màu này sang $uv_{i-1}$. Khi có cạnh song song, $uv_i$ không phải là một cạnh duy nhất, và màu đó có thể đã nằm trên một cạnh khác từ $u$ tới $v_{i-1}$.
:::

::: answer chk:ecol-tait
1. $10 + 11 = 01$. Ngoài ra $01 + 10 = 11$ và $11 + 11 = 00$.
2. Với $K_4$ có các đỉnh $1, 2, 3, 4$, dùng ba cặp ghép hoàn hảo trong câu trả lời của @chk:ecol-classes làm các lớp màu. Với $Q_3$, dùng cách tô màu trong câu trả lời của @chk:ecol-konig.
3. Ba cạnh tại một đỉnh của $G$ có các màu $01$, $10$ và $11$. Hai trong số đó, $10$ và $11$, có bit thứ nhất bằng 1.
:::

## Bài tập

::: solution exr:ecol-small
Chu trình $C_n$ có $\chi' = 2$ khi $n$ chẵn, với các màu luân phiên, và $\chi' = 3$ khi $n$ lẻ, vì nó chính quy với cấp lẻ. Hình sao có $\chi'(K_{1,n}) = n$, vì mọi cạnh gặp nhau tại tâm. $K_{2,3}$ có $\chi' = 3$ theo @thm:ecol-konig. Lăng trụ có chu trình Hamilton $a b c c' b' a' a$. Các cạnh của nó lần lượt nhận các màu 1 và 2, và các cạnh còn lại $ac$, $bb'$ và $a'c'$ tạo thành một cặp ghép hoàn hảo với màu 3. Vậy $\chi' = 3$. Bánh xe $W_n$ có $\chi' = n$ theo cách tô màu trong câu trả lời của @chk:ecol-classes.
:::

::: solution exr:ecol-line-k4
1. $K_4$ có sáu cạnh, và mỗi cạnh chỉ rời nhau với một cạnh khác, cạnh đối diện. Vậy $L(K_4)$ là $K_6$ bỏ đi một cặp ghép hoàn hảo, tức là $K_{2,2,2}$.
2. Cho $ab$ thuộc $S$. Nếu mọi cạnh của $S$ chứa $a$, hoặc mọi cạnh chứa $b$, ta xong. Nếu không, $S$ có một cạnh $e$ không chứa $a$ và một cạnh $f$ không chứa $b$. Khi đó $e = bx$ và $f = ay$, vì chúng gặp $ab$. Ngoài ra $e$ và $f$ có chung một đầu, nên $x = y$. Mọi cạnh khác của $S$ gặp $ab$, $bx$ và $ax$, nên nó có hai trong các đầu $a$, $b$, $x$. Vậy $S$ là tam giác $abx$.
3. Một clique của $L(G)$ là một tập $S$ như trong phần 2. Các cạnh tại một đỉnh cho nhiều nhất $\Delta(G)$ phần tử, và một tam giác cho $3 \le \Delta(G)$. Các cạnh tại một đỉnh có bậc lớn nhất tạo thành một clique cỡ $\Delta(G)$.
:::

::: solution exr:ecol-k33
Ba cạnh tại $a_i$ có các màu khác nhau, nên hàng $i$ chứa $1, 2, 3$, mỗi số một lần. Ba cạnh tại $b_j$ có các màu khác nhau, nên cột $j$ cũng vậy. Ngược lại, một hình vuông Latin cho một cách tô màu cạnh theo cùng cách. Một hình vuông Latin cấp 3 được xác định bởi hàng thứ nhất và hàng thứ hai của nó. Hàng thứ nhất là một trong $3! = 6$ thứ tự, và hàng thứ hai là một trong hai phép dịch vòng của hàng thứ nhất. Vậy có 12 cách tô màu cạnh bằng các màu $1, 2, 3$.
:::

::: solution exr:ecol-complete
1. Khi $n$ chẵn, một phân tích 1-nhân tử của $K_n$ có $n - 1$ cặp ghép hoàn hảo, và chúng tạo thành các lớp màu. Khi $n$ lẻ, $K_n$ chính quy với cấp lẻ, nên nó thuộc lớp hai theo @thm:ecol-overfull, và $\chi'(K_n) = n$.
2. $K_n - e$ có $n(n - 1)/2 - 1$ cạnh, và $\Delta = n - 1$, vì $n \ge 4$. Nó quá đầy nếu
$$ \frac{n(n - 1)}{2} - 1 > (n - 1) \cdot \frac{n - 1}{2} , $$
tức là $(n - 1)/2 > 1$, hay $n > 3$. Vậy nó thuộc lớp hai khi $n \ge 5$ lẻ. Khi $n = 3$, $K_3 - e$ là đường đi $P_3$, thuộc lớp một.
:::

::: solution exr:ecol-cut-vertex
Giả sử $G$ có một cách tô màu cạnh bằng $r$ màu. Mỗi đỉnh có $r$ cạnh với các màu khác nhau, nên mỗi lớp màu là một cặp ghép hoàn hảo. Các thành phần liên thông của $G - v$ không chứa đỉnh kề nào của $v$ là các thành phần liên thông của $G$. Vì $v$ là một đỉnh cắt, có ít nhất hai thành phần liên thông của $G - v$ chứa đỉnh kề của $v$. Cho $C$ là một trong số chúng, và cho $s$ là số cạnh từ $v$ tới $C$. Khi đó $1 \le s \le r - 1$.

Cho $M$ là một lớp màu. Các đỉnh của $C$ được phủ bởi các cạnh của $M$ nằm trong $C$, theo từng cặp, và có thể bởi một cạnh của $M$ đi từ $v$. Vậy $|C|$ lẻ nếu cạnh của $M$ tại $v$ đi tới $C$, và chẵn nếu ngược lại. Trường hợp đầu xảy ra với $s \ge 1$ màu, và trường hợp sau với $r - s \ge 1$ màu. Đây là một mâu thuẫn.
:::

::: solution exr:ecol-petersen-line
$L(P)$ có 15 đỉnh. Mỗi cạnh $uv$ có $d(u) + d(v) - 2 = 4$ đỉnh kề, nên $L(P)$ là 4-chính quy với 30 cạnh. Đồ thị Petersen không có tam giác, nên theo @exr:ecol-line-k4 các clique của nó trong $L(P)$ nằm tại một đỉnh, và $\omega(L(P)) = 3$. Theo @thm:ecol-line-chromatic và @thm:ecol-petersen-class-two, $\chi(L(P)) = 4$. Chương trình cho cùng kết quả: `LineGraph` cho 15 đỉnh và 30 cạnh. Hàm `Colorable` tìm một phép tô màu cạnh, và trên $P$ nó cho false với ba màu và true với bốn màu.
:::

::: solution exr:ecol-hamiltonian-tait
Một đồ thị bậc ba có một số chẵn đỉnh, vì tổng các bậc là $3n$, một số chẵn. Vậy chu trình Hamilton có độ dài chẵn, và các cạnh của nó lần lượt nhận các màu $01$ và $10$. Mỗi đỉnh có thêm một cạnh nữa, nên các cạnh còn lại tạo thành một cặp ghép hoàn hảo. Tô chúng bằng màu $11$. Với lăng trụ, xem lời giải của @exr:ecol-small. Với $Q_3$, chu trình $000, 001, 011, 010, 110, 111, 101, 100$ là chu trình Hamilton.
:::

::: solution exr:ecol-greedy-bad
Lấy một cạnh $uv$. Cho $u$ thêm các đỉnh kề $p_1, \dots, p_{\Delta - 1}$, là các lá. Cho $v$ thêm các đỉnh kề $w_1, \dots, w_{\Delta - 1}$, và cho mỗi $w_j$ thêm các đỉnh kề $q_{j,1}, \dots, q_{j, \Delta - 1}$, là các lá. Cây này có bậc lớn nhất $\Delta$.

Trước hết lấy các cạnh tại $u$ đi tới các lá. Chúng nhận $1, \dots, \Delta - 1$. Sau đó lấy các cạnh tại mỗi $w_j$ đi tới các lá của nó. Chúng cũng nhận $1, \dots, \Delta - 1$. Sau đó lấy $vw_1, \dots, vw_{\Delta - 1}$ theo thứ tự này. Khi tới lượt $vw_j$, $w_j$ có các màu $1, \dots, \Delta - 1$, và $v$ có các màu $\Delta, \dots, \Delta + j - 2$. Vậy $vw_j$ nhận $\Delta + j - 1$. Cuối cùng $u$ có $1, \dots, \Delta - 1$ và $v$ có $\Delta, \dots, 2\Delta - 2$, nên $uv$ nhận $2\Delta - 1$.
:::

::: solution exr:ecol-shannon-sharp
1. Hai cạnh bất kỳ trong $\lfloor 3\Delta/2 \rfloor$ cạnh của nó có chung một đầu, nên $\chi' \ge \lfloor 3\Delta/2 \rfloor$, và @thm:ecol-shannon cho dấu bằng. Khi $\Delta$ lẻ, số cạnh song song lớn nhất là $\lceil \Delta/2 \rceil = (\Delta + 1)/2$.
2. Khi $\Delta$ lẻ, $\Delta + \mu = (3\Delta + 1)/2$, trong khi $\lfloor 3\Delta/2 \rfloor = (3\Delta - 1)/2$.
3. Nếu $\mu \le \Delta/2$, thì $\Delta + \mu \le 3\Delta/2$. Chỉ số sắc là một số nguyên, nên $\chi' \le \lfloor 3\Delta/2 \rfloor$.
:::

::: solution exr:ecol-konig-hall
1. Cho $X_\Delta$ là tập các đỉnh bậc $\Delta$ trong $X$, và cho $S \subseteq X_\Delta$. Có đúng $\Delta |S|$ cạnh bắt đầu trong $S$, và chúng kết thúc trong $N(S)$. Mỗi đỉnh của $N(S)$ là đầu của nhiều nhất $\Delta$ cạnh. Vậy $\Delta |S| \le \Delta |N(S)|$, và định lý Hall, áp dụng cho $X_\Delta$ và các cạnh của nó tới $Y$, cho $M_X$. Tương tự ta được $M_Y$.
2. Mỗi đỉnh gặp nhiều nhất một cạnh của $M_X$ và một cạnh của $M_Y$, nên các thành phần liên thông là các đường đi và các chu trình với các cạnh luân phiên, và các chu trình là chẵn. Trên một chu trình, lấy các cạnh của $M_X$. Chúng phủ chu trình đó. Cho $Q$ là một đường đi, và cho $z$ là một đầu của $Q$. Nếu cạnh của $Q$ tại $z$ thuộc $M_X$, thì $z$ không gặp cạnh nào của $M_Y$. Vậy nếu $z$ thuộc $Y$, thì $z$ có bậc nhỏ hơn $\Delta$. Tương tự, nếu cạnh ở đầu thuộc $M_Y$ và $z$ thuộc $X$, thì $z$ có bậc nhỏ hơn $\Delta$. Nếu $Q$ có một số lẻ cạnh, hai cạnh ở hai đầu thuộc cùng một cặp ghép, và cặp ghép này phủ $Q$. Nếu $Q$ có một số chẵn cạnh, hai đầu nằm cùng một phía. Nếu đó là $X$, lấy các cạnh của $M_X$ trên $Q$. Chúng chỉ bỏ sót đầu có cạnh thuộc $M_Y$, và đầu này có bậc nhỏ hơn $\Delta$. Nếu đó là $Y$, lấy các cạnh của $M_Y$.
3. Cho $M$ là cặp ghép của phần 2. Khi đó $G - M$ có bậc lớn nhất $\Delta - 1$. Theo giả thiết quy nạp nó có một cách tô màu cạnh bằng $\Delta - 1$ màu, và $M$ nhận thêm một màu. Khi $\Delta = 1$, $G$ là một cặp ghép.
:::

::: solution exr:ecol-rotation
Cho $\gamma_i$ là màu cũ của $uv_i$ với $1 \le i \le k$. Chỉ các cạnh $uv_0, \dots, uv_k$ thay đổi. Vậy ta kiểm tra các đỉnh $u, v_0, \dots, v_k$.

Tại $u$ các màu $\gamma_1, \dots, \gamma_k$ vẫn nằm trên các cạnh tại $u$, và có thêm $d$. Màu $d$ đã tự do tại $u$, nên các màu tại $u$ vẫn khác nhau. Cho $0 \le i \le k - 1$. Tại $v_i$ chỉ cạnh $uv_i$ thay đổi, và màu mới $\gamma_{i+1}$ của nó đã tự do tại $v_i$ theo định nghĩa của quạt. Tại $v_k$ chỉ $uv_k$ thay đổi, và màu mới $d$ của nó đã tự do tại $v_k$. Vậy cách tô màu là đúng. Mọi cạnh đã có màu vẫn có màu, và $uv_0$ có màu $\gamma_1$.
:::

::: solution exr:ecol-parity-lemma
Cho $M$ là một lớp màu. Mỗi đỉnh gặp cả ba màu, nên $M$ là một cặp ghép hoàn hảo. Các cạnh của $M$ nằm trong $S$ phủ một số chẵn đỉnh của $S$, và mỗi đỉnh khác của $S$ gặp một cạnh của $M$ đi ra khỏi $S$. Vậy số cạnh của $M$ đi ra khỏi $S$ bằng $|S|$ trừ đi một số chẵn.

Cho $e$ là một cầu, và cho $S$ là tập đỉnh của một thành phần liên thông của $G - e$. Khi đó $e$ là cạnh duy nhất đi ra khỏi $S$. Màu của nó xuất hiện một lần trên lát cắt này, còn hai màu kia xuất hiện 0 lần. Các số này có tính chẵn lẻ khác nhau, mâu thuẫn với phần đầu.
:::

::: solution exr:ecol-petersen-parity
1. Các cạnh đi ra khỏi $S$ là năm nan hoa. Theo @exr:ecol-parity-lemma mỗi màu nằm trên một số lẻ nan hoa. Ba số lẻ có tổng bằng 5 là $3$, $1$ và $1$ theo một thứ tự nào đó.
2. Một đỉnh $u_i$ có nan hoa màu 1 không có cạnh màu 1 nào khác. Đỉnh $u_j$ có một cạnh màu 1, và cạnh này nằm trên chu trình ngoài. Đầu kia của nó là một đỉnh ngoài có nan hoa không mang màu 1, nên đó là $u_k$. Tương tự, cạnh màu 1 tại $v_j$ là một cạnh trong, và nó đi tới $v_k$.
3. Cạnh $u_j u_k$ cho $k = j \pm 1$, còn cạnh $v_j v_k$ cho $k = j \pm 2$, modulo 5. Hai điều này không thể cùng đúng. Vậy đồ thị Petersen không có tô màu Tait.
:::

::: solution exr:ecol-petersen-vertex
1. $P - v$ có 9 đỉnh: ba đỉnh kề của $v$ có bậc 2, và sáu đỉnh còn lại có bậc 3. Giả sử $P - v$ có một cách tô màu cạnh bằng ba màu. Mỗi lớp màu $M$ phủ cả sáu đỉnh bậc 3. Nó phủ một số chẵn đỉnh, nên nó phủ 0 hoặc 2 trong ba đỉnh bậc 2. Mỗi đỉnh bậc 2 được phủ bởi hai trong ba lớp, nên ba lớp phủ tổng cộng 6 lượt đỉnh như vậy. Vậy mỗi lớp phủ đúng hai trong số chúng, và mỗi màu tự do tại đúng một đỉnh bậc 2. Đặt $v$ trở lại và tô mỗi cạnh $vx$ bằng màu tự do tại $x$. Ba màu này khác nhau, nên đây là một cách tô màu cạnh của $P$ bằng ba màu, mâu thuẫn với @thm:ecol-petersen-class-two.
2. Cho $H$ có $n_H$ đỉnh, $n_H$ lẻ, và giả sử $H$ có nhiều hơn $3(n_H - 1)/2$ cạnh. Với $n_H = 9$, $H$ cần nhiều hơn 12 cạnh, nhưng $P - v$ có 12 cạnh. Với $n_H = 7$, $H$ cần nhiều hơn 9 cạnh. Bảy đỉnh của $P$ cảm sinh $15 - 9 + e$ cạnh, trong đó $e \le 2$ là số cạnh giữa ba đỉnh còn lại, vì $P$ không có tam giác. Vậy chúng cảm sinh nhiều nhất 8 cạnh. Với $n_H = 5$, $H$ cần nhiều hơn 6 cạnh. Một đồ thị có năm đỉnh và 6 cạnh có một chu trình. Nếu nó không có chu trình độ dài nhiều nhất 4, chu trình đó có độ dài 5, và cạnh thứ sáu là một dây cung của nó, tạo ra một chu trình độ dài 3 hoặc 4. Nhưng $P$ có chu vi vòng 5. Với $n_H \le 3$, $H$ không thể có $\Delta(H) = 3$.
:::

::: solution exr:ecol-konig-paper
Cho $G$ có hai phía $X$ và $Y$, và cho $G'$ có các bản sao $X'$ và $Y'$. Đồ thị mới có hai phía $X \cup Y'$ và $Y \cup X'$. Các cạnh của $G$ và của $G'$ nối giữa hai phía này, và mỗi cạnh mới $xx'$ hay $yy'$ cũng vậy. Một cạnh mới nối một đỉnh với bản sao của nó, nên nó không song song với cạnh cũ nào. Một đỉnh có bậc nhỏ hơn $\Delta$ được thêm một cạnh, và một đỉnh bậc $\Delta$ không được thêm cạnh nào. Vậy bậc nhỏ nhất trở thành $\delta + 1$, và bậc lớn nhất vẫn là $\Delta$. Sau $\Delta - \delta$ bước như vậy, đồ thị là $\Delta$-chính quy, đơn và hai phía, và nó chứa $G$.
:::

::: solution exr:ecol-misra-paper
1. Chứng minh chỉ dùng tính tối đại của quạt một lần: nếu $d$ không tự do tại $u$, thì cạnh $uw$ màu $d$ có $w$ nằm trong quạt. Quạt của phần 1 chỉ ngừng khi điều này đúng hoặc khi $d$ tự do tại $u$.
2. Bảng cho cạnh có một màu tại một đỉnh trong thời gian $O(1)$, và các danh sách cho một màu tự do trong thời gian $O(1)$. Một dấu đánh trên các đỉnh của quạt cho phép kiểm tra phần tử thuộc quạt trong thời gian $O(1)$. Quạt có nhiều nhất $\Delta + 1 \le n$ đỉnh, nên nó lớn lên trong thời gian $O(n)$. Đường đi có nhiều nhất $n$ đỉnh, và bảng đi theo nó trong thời gian $O(n)$. Một phép đổi chỉ thay đổi các màu tự do tại hai đầu của đường đi, và nó thay đổi hai ô của bảng cho mỗi cạnh. Phép xoay thay đổi nhiều nhất $n$ cạnh. Vậy một bước mất thời gian $O(n)$, và thuật toán mất thời gian $O(mn)$, sau khi các bảng được dựng trong thời gian $O(n\Delta) \le O(mn)$.
:::

::: solution exr:ecol-shannon-paper
1. Lấy một bản sao $G'$ của $G$, và nối mỗi đỉnh $x$ với bản sao $x'$ của nó bằng $\Delta - d(x)$ cạnh song song mới. Khi đó mọi đỉnh có bậc $\Delta$, và không có khuyên nào xuất hiện.
2. Đa đồ thị chính quy này chia thành $\Delta/2$ 2-nhân tử. Mỗi 2-nhân tử là hợp của các chu trình rời nhau, một số chu trình có thể có độ dài 2. Một chu trình độ dài chẵn cần hai màu và một chu trình độ dài lẻ cần ba màu. Vậy mỗi 2-nhân tử cần nhiều nhất ba màu riêng, và $3\Delta/2$ màu là đủ. Thu hẹp về $G$.
3. Một đa đồ thị chính quy bậc lẻ không có phân tích 2-nhân tử, vì một phân tích 2-nhân tử cho mỗi đỉnh bậc chẵn. Khi đó phương pháp cần $\Delta + 1$ thay cho $\Delta$, và cho $3(\Delta + 1)/2$, lớn hơn $\lfloor 3\Delta/2 \rfloor = (3\Delta - 1)/2$ hai đơn vị.
:::

::: solution exr:ecol-holyer-paper
1. Một cách tô bằng ba màu là một chứng chỉ. Nó có một màu cho mỗi cạnh, và có thể kiểm tra được trong thời gian $O(m)$.
2. Một cạnh $uv$ của một đồ thị bậc ba có $d(u) + d(v) - 2 = 4$ đỉnh kề trong đồ thị đường.
3. Cho một đồ thị bậc ba $G$, dựng $L(G)$ trong thời gian đa thức. Theo @thm:ecol-line-chromatic, $G$ có một cách tô màu cạnh bằng ba màu khi và chỉ khi $L(G)$ có một cách tô màu đỉnh bằng ba màu. Vậy một thuật toán cho các đồ thị 4-chính quy quyết định được bài toán của @thm:ecol-holyer. Bài toán cho các đồ thị 4-chính quy thuộc NP theo cùng lập luận chứng chỉ, nên nó là NP-đầy đủ.
:::
