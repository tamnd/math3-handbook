---
title: "Lời giải"
source: content/D3-graph-theory/12-kuratowski/solutions.md
source_hash: "1b99e516"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kur-plane-graphs
1. Theo @prop:kur-triangulation-edges nó có $3 \cdot 12 - 6 = 30$ cạnh và $2 \cdot 12 - 4 = 20$ mặt. Khối hai mươi mặt là một ví dụ.
2. $C_5$ có hai mặt, mặt trong và mặt ngoài, và mỗi cạnh ngăn cách chúng. Vậy đồ thị đối ngẫu có hai đỉnh nối với nhau bởi năm cạnh song song.
3. Không. Một đồ thị phẳng cực đại với 8 đỉnh có $3 \cdot 8 - 6 = 18$ cạnh. Một đường chéo vừa vặn bên trong mỗi mặt vuông của khối lập phương.
:::

::: answer chk:kur-minors
1. Có, cho cả hai câu. Viết các đỉnh của $Q_3$ dưới dạng các từ 3 bit. Các tập nhánh $\{000, 001\}$, $\{010, 110\}$, $\{100, 101\}$ và $\{011, 111\}$ là các cạnh, và hai tập bất kỳ trong số đó được nối bởi một cạnh, nên $K_4$ là một minor. Với một phép chia nhỏ, lấy các đỉnh nhánh $000$, $001$, $010$, $100$. Đỉnh $000$ kề với ba đỉnh kia, và các đường đi $001, 011, 010$ và $001, 101, 100$ và $010, 110, 100$ nối các đỉnh còn lại.
2. Chu trình $C_4$.
3. Một phép chia nhỏ của $K_5$ có năm đỉnh nhánh, và mỗi đỉnh có bậc 4. Các đỉnh khác có bậc 2.
:::

::: answer chk:kur-kuratowski
1. Bước đặt hình vẽ của $H_2$ vào một mặt của $H_1$ tại cạnh $xy$. Toàn bộ hình vẽ của $H_2$ phải nằm về một phía của $xy$, để nó vừa vặn vào một mặt của $H_1$ cạnh $xy$.
2. Trường hợp 1, vì cả hai đỉnh nằm trên đường đi $P_i$.
3. Mặt của $G/e - z$ quanh $z$ phải được bao bởi một chu trình $C$. Điều này đúng theo @prop:kur-face-cycles, vì $G/e - z$ là 2-liên thông khi $G/e$ là 3-liên thông.
:::

::: answer chk:kur-tutte
1. Đỉnh thứ tư có ba đỉnh đa giác là các đỉnh kề, nên nó đi tới trung bình của chúng, trọng tâm của tam giác.
2. Định lý cho một hình vẽ không có điểm cắt với mặt ngoài được bao bởi $C$. Nếu $C$ không bao một mặt trong hình vẽ nào, thì không có hình vẽ như vậy.
3. Năm tam giác tạo bởi tâm và một cạnh của vành ngoài, và chính vành ngoài. Có $2 - 6 + 10 = 6$ mặt, như công thức Euler nói.
:::

::: answer chk:kur-planarity-test
1. Hai đường chéo $02$ và $13$ là các mảnh. Mỗi mảnh có mặt trong và mặt ngoài là các mặt chấp nhận được, và hai đường chéo chồng nhau.
2. Một mảnh chỉ có một điểm gắn $a$ sẽ bị $a$ tách khỏi phần còn lại của $G$, nên $a$ sẽ là một đỉnh cắt. Một dây cung có hai điểm gắn.
3. Một lần chạy trên $G$, và sau đó một lần chạy cho mỗi cạnh trong 10 cạnh.
:::

::: answer chk:kur-four-color
1. $G - v$ phẳng và nhỏ hơn, nên nó có một cách tô 4 màu. Ba đỉnh kề của $v$ dùng nhiều nhất ba màu, và $v$ nhận màu thứ tư.
2. $8 - 6 - 4 \cdot \frac15 = \frac65$.
3. Mọi đỉnh của nó có bậc 5, nên mọi cạnh nối hai đỉnh bậc 5.
:::

::: answer chk:kur-heawood
1. $\sqrt{193} \approx 13.9$ và $\sqrt{241} \approx 15.5$, nên $H(4) = 10$ và $H(5) = 11$.
2. $K_8$ có 28 cạnh, nhưng @eq:kur-genus-edges với $n = 8$ và $g = 1$ chỉ cho phép nhiều nhất $3 \cdot 8 = 24$.
3. $g = (2 - 10 + 20 - 8)/2 = 2$.
:::

::: answer chk:kur-formal-proof
1. Có $2m$ cạnh định hướng, hai cho mỗi cạnh, và mỗi chu trình của $\alpha$ có độ dài 2: một cạnh định hướng và cạnh đảo hướng của nó.
2. Bộ kiểm tra của Coq, chiếc máy tính và phần mềm chạy nó, và phát biểu hình thức, mà các định nghĩa của nó phải nói đúng điều ta muốn nói.
:::

## Bài tập

::: solution exr:kur-cube-dual
Sáu mặt của khối lập phương cho sáu đỉnh, và hai đỉnh kề nhau khi các mặt có chung một cạnh, tức là trừ khi chúng đối diện nhau. Đây là khối bát diện, với 6 đỉnh, 12 cạnh và 8 mặt, như @prop:kur-dual-faces nói. Tương tự, đồ thị đối ngẫu của khối bát diện là khối lập phương, với 8 đỉnh, 12 cạnh và 6 mặt.
:::

::: solution exr:kur-dual-dual
Cho $F$ là một mặt của $G^{*}$. Biên của nó chứa một cạnh $e^{*}$, cạnh này cắt một cạnh $e$ của $G$ tại một điểm. Gần điểm này, một phần của $e$ nằm trong $F$. Đi theo $e$ từ đó ra xa $e^{*}$. Nó chỉ gặp $G^{*}$ tại điểm cắt, nên nó ở lại trong $F$, và đầu mút của nó, một đỉnh của $G$, nằm trong $F$. Vậy mỗi mặt của $G^{*}$ chứa một đỉnh của $G$. Có $n$ mặt theo @prop:kur-dual-faces và $n$ đỉnh, nên mỗi mặt chứa đúng một đỉnh.

Bây giờ dùng đỉnh của $G$ trong mỗi mặt của $G^{*}$ làm đỉnh của $(G^{*})^{*}$. Hai đầu mút $u$ và $v$ của $e$ nằm ở hai phía của $e^{*}$, vì $e$ cắt $e^{*}$ một lần. Vậy cạnh của $(G^{*})^{*}$ đi qua $e^{*}$ nối $u$ và $v$, và ta có thể vẽ nó dọc theo $e$. Do đó $(G^{*})^{*} = G$.
:::

::: solution exr:kur-dual-loops
Cạnh $e^{*}$ là một khuyên khi và chỉ khi hai phía của $e$ nằm trong cùng một mặt. Theo sự kiện 1 của @thm:kur-plane-facts, điều này xảy ra khi và chỉ khi $e$ không nằm trên chu trình nào, tức là $e$ là một cầu. Áp dụng điều này cho $G^{*}$ và dùng @exr:kur-dual-dual: $(e^{*})^{*} = e$ là một khuyên của $G$ khi và chỉ khi $e^{*}$ là một cầu của $G^{*}$. Đặc biệt, đồ thị đối ngẫu của một tam giác phân phẳng không có cầu.
:::

::: solution exr:kur-petersen-two-ways
Giả sử đồ thị Petersen có một hình vẽ. Mỗi mặt có độ dài ít nhất 5, vì đồ thị không có chu trình nào ngắn hơn, nên $5f \le 2m = 30$ và $f \le 6$. Công thức Euler cho $f = 2 - 10 + 15 = 7$, một mâu thuẫn.

Với chứng minh thứ hai, đánh số chu trình ngoài là $0, \dots, 4$ và các đỉnh trong là $5, \dots, 9$, với $i + 5$ nối với $i$ và các cạnh trong $57, 79, 96, 68, 85$. Xóa đỉnh trong 5. Các đỉnh $0$, $7$ và $8$ bây giờ có bậc 2, và phần còn lại là một phép chia nhỏ của $K_{3,3}$ với các phần $\{1, 3, 9\}$ và $\{2, 4, 6\}$. Các đường đi qua $0$, $7$ và $8$ cho các cạnh $14$, $29$ và $36$. @fig:kur-subdivision thì xóa một đỉnh ngoài.
:::

::: solution exr:kur-k44-matching
Cho các phần là $\{a_1, \dots, a_4\}$ và $\{b_1, \dots, b_4\}$, và xóa các cạnh $a_i b_i$. Viết khối lập phương $Q_3$ bằng các từ 3 bit: mỗi từ có trọng số chẵn kề với ba từ có trọng số lẻ khác từ bù của nó. Vậy $K_{4,4}$ bỏ một cặp ghép hoàn hảo là $Q_3$, đồ thị này phẳng. $K_6$ bỏ một cặp ghép hoàn hảo là khối bát diện, đồ thị này cũng phẳng.
:::

::: solution exr:kur-cubic-minor
Một minor tô pô là một minor, theo nhận xét sau @def:kur-minor. Ngược lại, cho $V_h$ là các tập nhánh của $H$ trong $G$, và chọn một cạnh của $G$ cho mỗi cạnh của $H$, như trong chứng minh của @thm:kur-k5-k33-minor. Mỗi $V_h$ gặp nhiều nhất ba cạnh đã chọn. @lem:kur-tripod, hoặc một đường đi hay một đỉnh duy nhất khi có ít hơn ba cạnh, cho một tâm trong $V_h$ nối với các đầu mút của các cạnh này bằng các đường đi chỉ gặp nhau tại tâm. Các tâm, các đường đi và các cạnh đã chọn tạo thành một phép chia nhỏ của $H$.
:::

::: solution exr:kur-outerplanar
1. Nếu $G$ phẳng ngoài, đặt $v$ trong mặt ngoài và nối nó với mọi đỉnh, các đỉnh này nằm trên biên của mặt đó. Ngược lại, vẽ $G + v$ và xóa $v$ cùng các cạnh của nó. Điểm của $v$ bây giờ nằm trong một mặt của $G$, và mọi đỉnh của $G$ nằm trên biên của mặt này. Theo sự kiện 3 của @thm:kur-plane-facts, nó có thể là mặt ngoài.

2. $K_4 + v = K_5$, và $K_{2,3} + v$ chứa $K_{3,3}$, nên theo phần 1 cả $K_4$ và $K_{2,3}$ đều không phẳng ngoài, và các phép chia nhỏ của chúng cũng như các đồ thị chứa chúng cũng vậy. Ngược lại, giả sử $G$ không phẳng ngoài. Theo phần 1 và @thm:kur-kuratowski, $G + v$ có một đồ thị con Kuratowski $K$. Nếu $v \notin K$, thì $K \subseteq G$, và $K$ chứa một phép chia nhỏ của $K_4$ hoặc của $K_{2,3}$. Nếu $v$ là một đỉnh nhánh, $K - v$ là một phép chia nhỏ của $K_4$ hoặc của $K_{2,3}$. Nếu $v$ là một đỉnh trong của một đường đi, $K - v$ là một phép chia nhỏ của $K_5$ hoặc $K_{3,3}$ bớt một cạnh. Các đồ thị này chứa phép chia nhỏ của $K_4$ và của $K_{2,3}$.
:::

::: solution exr:kur-program-planarity
$K_{3,3}$ với một cạnh bên trong một phần không phẳng, và chương trình trả về chính $K_{3,3}$. $K_6$ bỏ một cặp ghép hoàn hảo là khối bát diện, đồ thị này phẳng. $Q_4$ không phẳng: nó là đồ thị hai phía với 16 đỉnh và 32 cạnh, nhiều hơn $2 \cdot 16 - 4 = 28$. Chương trình tìm ra một phép chia nhỏ của $K_{3,3}$. Đồ thị Petersen bỏ một đỉnh tự nó là một phép chia nhỏ của $K_{3,3}$, như trong @exr:kur-petersen-two-ways. Hàm `TestExercises` kiểm tra cả bốn câu trả lời.
:::

::: solution exr:kur-tutte-prism
Các phương trình là $3 p_i = u_i + p_j + p_k$, trong đó $\{i, j, k\} = \{1, 2, 3\}$. Cộng chúng lại, với $P = p_1 + p_2 + p_3$ và $S = u_1 + u_2 + u_3$: $3P = S + 2P$, nên $P = S$. Khi đó $3 p_i = u_i + P - p_i$, nên $p_i = (u_i + S)/4$. Với $S = (3, 3)$ ta được $p_1 = (3/4, 3/4)$, $p_2 = (3/2, 3/4)$ và $p_3 = (3/4, 3/2)$. Với các đỉnh đa giác của `Tutte`, $S = (3, 5)$, và các đỉnh trong đi tới $(3/4, 5/4)$, $(1, 3/2)$ và $(5/4, 9/4)$.
:::

::: solution exr:kur-tutte-two-connected
Lấy một hình vuông $abcd$ và một đỉnh $x$ nối với $a$ và $b$. Đồ thị là 2-liên thông, và $x$ đi tới trung điểm của cạnh $ab$. Bước không đúng là bước cuối: $D = \{x\}$ chỉ có hai đỉnh kề $a$ và $b$ trên $C$. Chúng tách $x$ khỏi $c$ và $d$, và điều này không phải là mâu thuẫn, vì $G$ chỉ 2-liên thông. Với ví dụ thứ hai, nối hai đỉnh kề nhau $x$ và $y$ đều với $a$ và với $c$. Các phương trình $3x = a + c + y$ và $3y = a + c + x$ cho $x = y = (a + c)/2$.
:::

::: solution exr:kur-dmp-k33
Cho các phần là $\{0, 1, 2\}$ và $\{3, 4, 5\}$, và bắt đầu với chu trình $0, 3, 1, 4, 2, 5$. Các mảnh là các dây cung $04$, $15$ và $23$, mỗi dây cung có hai mặt chấp nhận được. Giả sử thuật toán vẽ $04$ bên trong. Mặt trong tách thành các mặt $0, 3, 1, 4$ và $4, 2, 5, 0$. Bây giờ $15$ chỉ có mặt ngoài là mặt chấp nhận được, nên nó đi vào đó, và mặt ngoài tách thành các mặt với các đỉnh $\{1, 4, 2, 5\}$ và $\{5, 0, 3, 1\}$. Dây cung $23$ cần một mặt có cả $2$ và $3$, và không mặt nào trong bốn mặt có cả hai. Thuật toán trả về "không phẳng".
:::

::: solution exr:kur-blocks
Một đồ thị con của một đồ thị phẳng là phẳng, nên các khối của một đồ thị phẳng là phẳng. Với chiều ngược lại, dùng quy nạp theo số khối, và vẽ các thành phần cạnh nhau. Một đồ thị liên thông có nhiều hơn một khối có một khối $B$ chỉ chứa một đỉnh cắt $x$. Vẽ $G - (V(B) \setminus \{x\})$ theo giả thiết quy nạp, và vẽ $B$ với $x$ trên mặt ngoài của nó theo sự kiện 3 của @thm:kur-plane-facts. Thu nhỏ hình vẽ của $B$ và đặt nó vào một mặt tại $x$, với hai bản sao của $x$ tại cùng một điểm.
:::

::: solution exr:kur-degree-five-count
Theo @eq:kur-charge, $\sum_d (d - 6)\, n_d = -12$. Các đỉnh bậc 6 đóng góp 0, nên $-n_5 + \sum_{d \ge 7} (d - 6)\, n_d = -12$. Do đó $n_5 \ge 12$, và $T$ có ít nhất 12 đỉnh. Khối hai mươi mặt có đúng 12 đỉnh, tất cả có bậc 5.
:::

::: solution exr:kur-heawood-table
Các giá trị là $4, 7, 8, 9, 10, 11, 12, 12, 13, 13, 14$. Số $x = (7 + \sqrt{1 + 48 g})/2$ là nghiệm lớn hơn của $(x - 3)(x - 4) = 12 g$, và $(x - 3)(x - 4)$ tăng khi $x \ge 4$. Vậy $h = \lfloor x \rfloor$ thỏa mãn $(h - 3)(h - 4) \le 12 g$, và $h + 1 > x$ cho $(h - 2)(h - 3) > 12 g$. Hàm `TestHeawood` kiểm tra điều này với $g \le 10$.
:::

::: solution exr:kur-k4-rotation
Mỗi đỉnh có bậc 3 và vì vậy có hai thứ tự vòng, điều này cho $2^4 = 16$ hệ quay. Hai trong số đó có 4 đường đi mặt và giống 0: hình vẽ phẳng và ảnh gương của nó. 14 hệ quay còn lại có 2 đường đi mặt và giống 1. Theo @thm:kur-genus-integer, $2 - 4 + 6 - f$ là số chẵn, nên $f$ là số chẵn.
:::

::: solution exr:kur-genus-k5-k33
Cả hai đồ thị đều không phẳng, nên giống của chúng ít nhất 1. Cả hai là đồ thị con của $K_7$. Thu hẹp hệ quay có giống 1 của @cor:kur-k7-torus về chúng. Theo chứng minh của @thm:kur-genus-integer, việc xóa cạnh và đỉnh không làm giảm $\Phi$, nên giống vẫn nhiều nhất 1.

Trong một đồ thị hai phía, mọi đường đi đóng có độ dài chẵn, và một đường đi mặt độ dài 2 chỉ xuất hiện trong $K_2$. Vậy với $n \ge 3$, mỗi đường đi mặt có độ dài ít nhất 4, $4f \le 2m$, và $n - m + m/2 \ge 2 - 2g$ cho $m \le 2(n - 2 + 2g)$. Với $K_{3,3}$ điều này thành $9 \le 8 + 4g$, đây là một chứng minh thứ hai rằng $g \ge 1$.
:::

::: solution exr:kur-genus-kn-lower
Với $m = n(n - 1)/2$, @eq:kur-genus-edges trở thành $n^2 - n \le 6n - 12 + 12 g$, tức là $(n - 3)(n - 4) = n^2 - 7n + 12 \le 12 g$. Với $K_8$ điều này cho $g \ge 20/12$, nên $\gamma(K_8) \ge 2$. Theo @thm:kur-ringel-youngs, giống đúng bằng 2.
:::

::: solution exr:kur-papers-kuratowski
Bài báo của Kuratowski làm việc với các đường cong và các tập trong mặt phẳng, và chứng minh của ông nghiên cứu một phản ví dụ nhỏ nhất qua nhiều trường hợp. Trong chứng minh của Thomassen, @thm:kcon-contractible-edge cho phép phép quy nạp co một cạnh mà vẫn giữ tính 3-liên thông. Ba trường hợp của @lem:kur-extend-embedding sau đó làm công việc của phép phân tích dài. Bài báo của Wagner cho dạng phát biểu bằng minor, @thm:kur-wagner. Nó cũng mô tả mọi đồ thị không có minor $K_5$, các đồ thị này được dán lại từ các đồ thị phẳng và một đồ thị với 8 đỉnh.
:::

::: solution exr:kur-papers-drawing
Trong một đồ thị 3-liên thông, mỗi đỉnh trong có các đỉnh kề ở cả hai phía của mỗi đường thẳng đi qua nó, trừ khi tất cả chúng nằm trên đường thẳng đó. Cùng với phép đếm các góc tại các mặt, điều này loại trừ các điểm cắt. Phép kiểm tra của Hopcroft và Tarjan dùng tìm kiếm theo chiều sâu. Nó thêm từng đường đi của cây tìm kiếm một, và giữ các phía có thể của mỗi đường đi trong các ngăn xếp, sao cho mỗi cạnh được xử lý một số bị chặn lần.
:::

::: solution exr:kur-papers-four-color
Với chứng minh của Robertson, Sanders, Seymour và Thomas, người đọc tin các chương trình kiểm tra tính khả quy và tính không tránh được, trình biên dịch và máy tính, và các phần của lập luận được viết bằng tay. Với chứng minh của Gonthier, người đọc tin bộ kiểm tra của Coq và phát biểu hình thức. Ringel và Youngs dựng các hệ quay của $K_n$ có đúng giống cần thiết bằng một cách dựng riêng cho mỗi số dư của $n$ modulo 12. Cận dưới là @exr:kur-genus-kn-lower, và lập luận của Heawood (@thm:kur-heawood) chặn sắc số với $g \ge 1$ mà không cần cấu hình nào. Vậy không cần máy tính.
:::
