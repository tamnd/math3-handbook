---
title: "Lời giải"
source: content/D11-olympiad-combinatorics/02-invariants/solutions.md
source_hash: "2f718dd8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ivt-what-stays
1. Tổng trên bảng là một bất biến, vì nước đi bỏ đi $a + b$ và thêm vào $a + b$. Nó bắt đầu là 55, nên số cuối cùng là 55, bất kể thứ tự các nước đi.
2. Với mỗi nước đi lật một đồng xu, bốn trạng thái HH, HT, TT, TH tạo thành một chu trình bốn cạnh, và có một thành phần. Với mỗi nước đi lật cả hai đồng xu, HH được nối với TT và HT với TH, và có hai thành phần.
3. Với $a, b \ge 0$ ta có $\lvert a - b \rvert \le \max(a, b)$, nên số mới không lớn hơn số lớn nhất trên bảng. Số cuối cùng không quá 10, và vì nó là số lẻ nên nó không quá 9.
:::

::: answer chk:ivt-parity
1. Không. Một nước đi của con mã đi từ một ô sáng sang một ô tối hoặc ngược lại, nên màu của ô mà con mã đứng thay đổi ở mỗi nước đi. Sau 25 nước đi, nó đứng trên màu kia.
2. Lật ba cốc thay đổi số cốc đứng ngửa một lượng $-3$, $-1$, $1$ hoặc $3$, một số lẻ, nên tính chẵn lẻ của số này thay đổi ở mỗi nước đi. Nó đi từ 0 tới 8, cả hai đều chẵn, nên số nước đi là số chẵn. Bốn nước đi làm được việc này, với các cốc được đánh số từ 1 tới 8, là $\{1, 7, 8\}$, $\{2, 7, 8\}$, $\{3, 7, 8\}$ và $\{4, 5, 6\}$: các cốc 7 và 8 được lật ba lần và các cốc khác một lần.
3. Không. Đèn 1 nằm trong lớp 1 và đèn 5 trong lớp 2, nên $c_0 = 0$, $c_1 = 1$ và $c_2 = 1$, và $c_0 + c_1$ là số lẻ.
:::

::: answer chk:ivt-remainders
1. Màu nâu. Mọi con có thể trở thành màu nâu chỉ khi $g \equiv c \pmod 3$, và $14 \equiv 17$. Với màu xám ta sẽ cần $15 \equiv 17$, và với màu đỏ thẫm cần $14 \equiv 15$, và cả hai đều sai. @exr:ivt-chameleons chỉ ra rằng màu nâu có thể đạt tới.
2. $W = 0 \cdot 1000 + 1 \cdot 1011 = 1011 \equiv 1 \pmod 5$, nên trò chơi chỉ có thể thắng tại đỉnh 1.
3. MIIIIII có 6 chữ cái I và MUUU không có chữ cái I nào, và 3 chia hết cả 6 và 0, nên mệnh đề loại trừ chúng. MUII có 2 chữ cái I, và mệnh đề không loại trừ nó. (Nó có thể được tạo ra: MI, MII, MIIII, MIIIIIIII, MIIIIIIIIU, MUIIIIIU, MUIIUU, MUII.)
:::

::: answer chk:ivt-algebraic
1. Tích của $1 + x$ là $2 \cdot 3 \cdot 4 \cdot 5 = 120$, nên số cuối cùng $x$ có $1 + x = 120$, và $x = 119$.
2. Tổng các nghịch đảo là một bất biến, $2 + 3 + 6 = 11$, nên số cuối cùng là $\frac{1}{11}$.
3. Bắt đầu từ $3, 4, 12$, có tích 144, và áp dụng nước đi cho $a = 3$, $b = 4$. Cặp mới là $\frac{9 - 16}{5} = -\frac75$ và $\frac{12 + 12}{5} = \frac{24}{5}$, và tích trở thành $-\frac75 \cdot \frac{24}{5} \cdot 12 = -\frac{2016}{25}$.
:::

::: answer chk:ivt-permutations
1. Trong $2\,4\,1\,3$ các nghịch thế là $(2, 1)$, $(4, 1)$ và $(4, 3)$, nên có 3. Trong $4\,3\,2\,1$ mọi cặp đều là nghịch thế, nên có $\binom42 = 6$.
2. Không. Danh sách là $15, 14, \dots, 1, 16$. 15 phần tử đầu tiên theo thứ tự ngược, cho $\binom{15}{2} = 105$ nghịch thế, và phần tử 16 ở cuối không thêm nghịch thế nào. Với $d = 0$ tổng là 105, một số lẻ.
3. Đổi chỗ hai phần tử đầu tiên của $1\,2\,3$ để được $2\,1\,3$, rồi hai phần tử cuối để được $2\,3\,1$. Cần hai phép đổi chỗ: một phép đổi chỗ sẽ cho một hoán vị lẻ. Các nghịch thế là $(2, 1)$ và $(3, 1)$, có hai nghịch thế, một số chẵn.
:::

::: answer chk:ivt-complete
1. Các đèn 2 và 3 nằm trong các lớp 2 và 0, nên $c_0 = 1$, $c_1 = 0$, $c_2 = 1$, và $c_0 + c_1$ là số lẻ: không thể đạt tới trạng thái đó. Các đèn 1, 2, 4, 5 cho $c_0 = 0$, $c_1 = 2$, $c_2 = 2$, nên cả hai tổng đều chẵn, và các nước đi tại $\{1, 2, 3\}$ và $\{3, 4, 5\}$ đạt tới trạng thái đó.
2. Các tổng hàng $(r_1, r_2)$ là $(2, 0)$, $(1, 1)$ hoặc $(0, 2)$, và các tổng cột là một trong ba bộ đó. Mỗi cặp trong $3 \cdot 3 = 9$ cặp là một lớp.
3. Không. Danh sách có một nghịch thế duy nhất $(8, 7)$ và chỗ trống ở góc của nó, nên $\operatorname{inv} + d = 1$ là số lẻ.
:::

## Bài tập

::: solution exr:ivt-board-thirty
Tổng trên bảng thay đổi một lượng $\lvert a - b \rvert - (a + b) = -2\min(a, b)$, một số chẵn, nên tính chẵn lẻ của nó là một bất biến. Nó bắt đầu là $1 + 2 + \dots + 30 = 465$, một số lẻ. Lúc cuối tổng là số cuối cùng, nên số đó là số lẻ.
:::

::: solution exr:ivt-cups
Lật bốn cốc thay đổi số cốc đứng ngửa một lượng $-4$, $-2$, $0$, $2$ hoặc $4$, nên tính chẵn lẻ của nó là một bất biến. Nó bắt đầu là 0 và phải kết thúc là 7, nên điều này không thể xảy ra. Với năm cốc mỗi nước đi, gọi các cốc là $A, B, C, D, 1, 2, 3$ và lật $\{A, B, C, D, 1\}$, $\{A, B, C, D, 2\}$ và $\{A, B, C, D, 3\}$. Mỗi cốc $A, B, C, D$ được lật ba lần và mỗi cốc 1, 2, 3 được lật một lần, nên mỗi cốc được lật một số lẻ lần và cuối cùng đứng ngửa.
:::

::: solution exr:ivt-inversions-count
Trong $5\,1\,4\,2\,3$, phần tử 5 đứng trước bốn phần tử nhỏ hơn, và phần tử 4 đứng trước hai, nên có 6 nghịch thế. Trong $2\,3\,4\,5\,1$ chỉ có phần tử 1 đứng sai chỗ, và nó đứng sau bốn phần tử lớn hơn, nên có 4. Cả hai hoán vị đều chẵn.
:::

::: solution exr:ivt-sum-board
Một nước đi giảm tổng trên bảng đi 1, và nó cũng giảm số lượng số trên bảng đi 1. Vậy tổng trừ đi số lượng là một bất biến. Nó bắt đầu là $210 - 20 = 190$. Lúc cuối còn lại một số $x$, và $x - 1 = 190$, nên $x = 191$.
:::

::: solution exr:ivt-difference-final
Tổng bắt đầu là 55, một số lẻ, nên số cuối cùng là số lẻ. Theo câu tự kiểm tra của Mục 1, số lớn nhất không bao giờ tăng, nên số cuối cùng không quá 10. Vậy nó là một trong các số $1, 3, 5, 7, 9$.

Mỗi số đó đều có thể là số cuối cùng. Các nước đi $(10, 9)$, $(8, 7)$, $(6, 5)$, $(4, 3)$, $(2, 1)$ để lại năm số 1, và bốn trong số đó triệt tiêu từng cặp thành 0: số cuối cùng là 1. Các nước đi $(10, 7)$, $(9, 8)$, $(6, 5)$, $(4, 3)$, $(2, 1)$ để lại $3, 1, 1, 1, 1$; bốn số 1 triệt tiêu thành 0, và số cuối cùng là 3. Các nước đi $(2, 3)$, $(4, 5)$, $(6, 7)$, $(8, 9)$ để lại $1, 1, 1, 1, 1, 10$. Trừ $j$ số 1 khỏi 10, mỗi lần một số, để được $10 - j$, và triệt tiêu từng cặp $5 - j$ số 1 còn lại. Với $j = 5$, $j = 3$ và $j = 1$, số cuối cùng là 5, 7 và 9.
:::

::: solution exr:ivt-chameleons
Viết trạng thái là (xám, nâu, đỏ thẫm), bắt đầu tại $(14, 15, 17)$. Mười bốn cuộc gặp giữa một con màu xám và một con màu đỏ thẫm cho $(0, 43, 3)$. Một cuộc gặp giữa một con màu nâu và một con màu đỏ thẫm cho $(2, 42, 2)$. Thêm hai cuộc gặp giữa một con màu xám và một con màu đỏ thẫm cho $(0, 46, 0)$, và cả 46 con tắc kè hoa đều màu nâu.
:::

::: solution exr:ivt-product-board
Theo @prop:ivt-product-board, tích của $1 + x$ trên bảng là một bất biến. Nó bắt đầu là $2 \cdot 3 \cdots (n + 1) = (n + 1)!$, nên số cuối cùng là $(n + 1)! - 1$.
:::

::: solution exr:ivt-harmonic
Vì $\frac{a + b}{ab} = \frac1a + \frac1b$, tổng các nghịch đảo của các số là một bất biến. Nó bắt đầu là $1 + \frac12 + \dots + \frac16 = \frac{49}{20}$. Số cuối cùng là nghịch đảo của nó, $\frac{20}{49}$.
:::

::: solution exr:ivt-cycle-parity
Một chu trình $(a_1\,a_2 \dots a_m)$ là tích của $m - 1$ phép đổi chỗ $a_1$ với $a_2$, rồi $a_1$ với $a_3$, và cứ thế tới $a_1$ với $a_m$, thực hiện từ cuối lên đầu. Một điểm bất động là một chu trình với $m = 1$ và không cần phép đổi chỗ nào. Nếu các chu trình của $p$ có độ dài $m_1, \dots, m_c$, thì $p$ là tích của $\sum (m_j - 1) = n - c$ phép đổi chỗ, và theo @cor:ivt-swap-count, $\operatorname{inv}(p) \equiv n - c \pmod 2$. Một chu trình có độ dài chẵn $m$ cùng với $n - m$ điểm bất động có $c = n - m + 1$ chu trình, nên $n - c = m - 1$ là số lẻ.
:::

::: solution exr:ivt-shifted-fifteen
Không. Danh sách là $16, 1, 2, \dots, 15$. Phần tử 16 đứng trước 15 phần tử nhỏ hơn, và các phần tử còn lại theo đúng thứ tự, nên có 15 nghịch thế. Chỗ trống cách góc dưới bên phải 3 hàng và 3 cột, nên $d = 6$. Tổng $15 + 6 = 21$ là số lẻ, và theo @thm:ivt-fifteen vị trí này không thể giải được.
:::

::: solution exr:ivt-knights
Gọi tên các ô theo hàng (trên, giữa, dưới) và cột (trái, giữa, phải). Từ ô trung tâm không có nước đi nào của con mã, và các nước đi của con mã giữa tám ô còn lại tạo thành một chu trình: trên trái, giữa phải, dưới trái, trên giữa, dưới phải, giữa trái, trên phải, dưới giữa, và trở lại trên trái. Một con mã di chuyển tới một ô láng giềng trống trên chu trình này, nên không con mã nào có thể vượt qua con mã khác, và thứ tự của bốn con mã quanh chu trình là một bất biến.

Các góc xuất hiện quanh chu trình theo thứ tự trên trái, dưới trái, dưới phải, trên phải. Lúc đầu các màu theo thứ tự này là trắng, đen, đen, trắng: hai con mã trắng kề nhau theo thứ tự vòng. Với hai con mã trắng ở hai góc đối diện, các màu theo thứ tự này xen kẽ: trắng, đen, trắng, đen. Vậy không thể đạt tới cách sắp xếp đó. (Một phép tìm kiếm trên máy tính tìm ra 280 cách sắp xếp đạt tới được, trong đó có cách sắp xếp với các màu đổi chỗ cho nhau, cần 16 nước đi.)
:::

::: solution exr:ivt-bfs-code
Sửa `Moves` cho một bàn 2 hàng và 3 cột, và `Solved` thành $1\,2\,3\,4\,5\,0$. Phép tìm kiếm tìm ra 360 vị trí. Vị trí xa nhất cần 21 nước đi, và có một vị trí như vậy: $4\,5$ và chỗ trống ở hàng trên, $1\,2\,3$ ở hàng dưới. Một nước đi theo chiều dọc đổi chỗ hai phần tử của danh sách cách nhau ba vị trí, nên chứng minh của @thm:ivt-fifteen vẫn đúng với $d$ là khoảng cách từ chỗ trống tới góc dưới bên phải. Tính chẵn lẻ của $\operatorname{inv} + d$ chia $6! = 720$ cách sắp xếp thành hai nửa, mỗi nửa 360, và phép tìm kiếm đạt tới toàn bộ một nửa, nên phép thử là đầy đủ.
:::

::: solution exr:ivt-lean
Lấy một kiểu quy nạp với ba hàm tạo cho các chữ cái, và một quan hệ quy nạp `Derivable` trên các danh sách chữ cái với một hàm tạo cho điểm xuất phát MI và một hàm tạo cho mỗi quy tắc. Số chữ cái I là `List.count`. Chứng minh là một phép quy nạp theo `Derivable` với mệnh đề “số đếm không chia hết cho 3”, và mỗi trường hợp là một phép tính ngắn bằng `omega` theo môđun 3, như trong chứng minh của @prop:ivt-miu. Archive của Mathlib có một cách trình bày đầy đủ về câu đố này trong các tệp về ngôn ngữ MIU. Với phép đổi chỗ, `Equiv.Perm.sign_swap` của Mathlib nói rằng dấu của `Equiv.swap x y` là $-1$ khi $x \ne y$.
:::

::: solution exr:ivt-pentagon-win
Viết $v_i$ cho sự thay đổi tạo ra bởi lượt chơi tại đỉnh $i$ với $m = 1$: nó cộng 2 tại đỉnh $i$ và $-1$ tại các đỉnh $i + 2$ và $i + 3$. Một lượt chơi với $m$ bất kỳ cộng $m v_i$, nên mọi tổ hợp nguyên của $v_0, \dots, v_4$ là sự thay đổi tạo ra bởi một dãy lượt chơi. Hai tổ hợp làm được việc. Thứ nhất,
$$ v_0 - v_1 + v_2 = (1, -2, 1, 0, 0) , $$
và bằng cách xoay ngũ giác, với mỗi đỉnh $u$ có một tổ hợp cộng 1 tại hai đỉnh kề với $u$ và $-2$ tại $u$. Thứ hai,
$$ -3v_0 + 3v_1 - v_2 + v_4 = (-5, 5, 0, 0, 0) , $$
nên có một tổ hợp chuyển 5 từ một đỉnh bất kỳ sang đỉnh tiếp theo.

Cho $k \equiv W \pmod 5$, và cho $y$ là trạng thái cuối có 2011 tại đỉnh $k$ trừ đi trạng thái đầu. Khi đó các phần tử của $y$ có tổng bằng 0, và tổng có trọng số của nó là $2011k - W \equiv k - W \equiv 0 \pmod 5$. Đánh số các đỉnh bắt đầu từ $k$, sao cho $k$ là đỉnh 0. Dùng tổ hợp thứ nhất tại đỉnh 3 để làm phần tử tại đỉnh 4 bằng 0. Rồi dùng nó tại đỉnh 2 để làm phần tử tại đỉnh 3 bằng 0, và tại đỉnh 1 để làm phần tử tại đỉnh 2 bằng 0. Mỗi bước giữ nguyên các số 0 đã tạo ra. Phần còn lại là $(a, b, 0, 0, 0)$, và các lượt chơi đã dùng không thay đổi tổng hay tổng có trọng số theo môđun 5. Vậy $a + b = 0$ và $b \equiv 0 \pmod 5$: phần còn lại là một bội của tổ hợp thứ hai. Hoàn tác các bước này từ $y$ viết $y$ thành một tổ hợp nguyên của các $v_i$, và các lượt chơi của tổ hợp đó thắng trò chơi tại $k$.
:::

::: hint exr:ivt-miu-complete
Phép nhân đôi cho $\mathrm{M}\mathrm{I}^{2^j}$, và các lũy thừa của 2 theo môđun 3 chạy $1, 2, 1, 2, \dots$. Chọn $j$ với $2^j \ge k$ và $2^j \equiv k \pmod 3$, và viết $2^j - k = 3t$. Thay $t$ khối III ở cuối bằng U, và xóa các chữ cái U theo từng cặp. Nếu $t$ lẻ, trước hết thêm một U bằng quy tắc 1.
:::

::: solution exr:ivt-lamps-circle
Đánh số các đèn $0, 1, \dots, n - 1$ quanh vòng tròn, và đọc các số theo môđun $n$. Như trên hàng, thứ tự các nước đi không quan trọng, và mỗi nước đi có thể được hoàn tác.

Cho $3 \nmid n$. Các nước đi tại $\{k, k + 1, k + 2\}$ và $\{k + 1, k + 2, k + 3\}$ gộp lại chỉ bật tắt các đèn $k$ và $k + 3$. Vì $3 \nmid n$, các bước nhảy 3 quanh vòng tròn đi qua mọi đèn, nên một chuỗi các cặp như vậy bật tắt hai đèn bất kỳ và không đèn nào khác. Một nước đi bật tắt $k$, $k + 1$, $k + 2$, và cặp $\{k + 1, k + 2\}$ bật tắt lại hai trong số đó, nên đèn $k$ có thể được bật tắt mà không đèn nào khác. Khi đó mọi trạng thái đều có thể đạt tới.

Cho $3 \mid n$. Khi đó lớp của một đèn theo môđun 3 được xác định quanh cả vòng tròn, và một nước đi bật tắt một đèn của mỗi lớp. Như trong @prop:ivt-lamps, $c_0 + c_1$ và $c_1 + c_2$ theo môđun 2 là các bất biến, nên chỉ các trạng thái với $c_0$, $c_1$, $c_2$ cùng tính chẵn lẻ là có thể đạt tới, tức là một phần tư số trạng thái, $2^{n-2}$. Tất cả các trạng thái đó đều có thể đạt tới. Hai đèn cùng lớp được nối bởi một chuỗi các bước nhảy 3. Vậy các nước đi theo cặp ở trên bật tắt hai đèn bất kỳ của một lớp, và chúng đạt tới mọi trạng thái với cả ba số đếm đều chẵn. Thêm một nước đi làm cả ba số đếm đều lẻ, và các nước đi theo cặp khi đó đạt tới mọi trạng thái với cả ba số đếm đều lẻ.
:::

::: solution exr:ivt-chameleon-rule
Nếu mọi con tắc kè hoa cuối cùng đều màu đỏ thẫm, thì lúc cuối $g = b = 0$, nên lúc cuối $g \equiv b \pmod 3$, và do đó lúc đầu cũng vậy theo Mục 3. Nếu mọi con tắc kè hoa đều màu xám và có $3t \ge 3$ con, không cuộc gặp nào có thể xảy ra, và chúng vẫn màu xám; điều tương tự đúng với màu nâu.

Cho $g \equiv b \pmod 3$ ngoài ngoại lệ, và giả sử $g \ge b$. Trong khi $g > b$, giảm $g - b$ đi 3 như sau. Nếu $c \ge 1$, một cuộc gặp giữa một con màu xám và một con màu đỏ thẫm cho $(g - 1, b + 2, c - 1)$. Nếu $c = 0$, thì $b \ge 1$: với $b = 0$ ta sẽ ở trong ngoại lệ. Một cuộc gặp giữa một con màu xám và một con màu nâu cho $(g - 1, b - 1, 2)$, giữ nguyên $g - b$, và tiếp theo là một cuộc gặp giữa một con màu xám và một con màu đỏ thẫm. Trong mỗi trường hợp, $g > b$ trước bước đó bảo đảm $g \ge 1$. Khi $g = b$, $g$ cuộc gặp giữa một con màu xám và một con màu nâu làm mọi con tắc kè hoa thành màu đỏ thẫm.
:::

::: hint exr:ivt-fifteen-solvable
Di chuyển chỗ trống tới góc dưới bên phải; khi đó $d = 0$ và hoán vị của các quân là chẵn. Chứng minh rằng ba quân của một khối hai nhân hai cùng chỗ trống có thể được hoán vị vòng quanh. Sau đó đưa ba quân bất kỳ vào một khối như vậy, hoán vị vòng quanh chúng, và hoàn tác các nước đi đầu tiên: vậy ba quân bất kỳ có thể được hoán vị vòng quanh. Sau đó chứng minh rằng mọi hoán vị chẵn là tích của các chu trình độ dài 3.
:::
