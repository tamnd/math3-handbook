---
title: "Một định lý về các cây hữu hạn"
source: content/F13-proof-theory/11-predicativity/08-pdic-kruskal.md
source_hash: "12c803e0"
translator: agent
reviewed_by: ""
---

Hãy chơi một trò chơi cho một người. Bạn viết ra một cây có gốc hữu hạn, rồi một cây nữa, và cứ thế tiếp tục. Luật duy nhất là không cây nào đứng trước nhúng được vào cây mới. Bạn có thể lấy những cây lớn tùy ý. Bạn có thể tiếp tục mãi không? Không thể: đó là **định lý cây Kruskal**. Ta chứng minh nó, rồi ta đọc mỗi cây như một số thứ tự dưới $\Gamma_0$. Khi đó mỗi con đường đi xuống qua các số thứ tự này là một cách chơi trò chơi ấy.

## Các thứ tự không có dãy xấu vô hạn

Một *tựa thứ tự* $\le$ là một quan hệ có tính phản xạ và bắc cầu. Với hai vật khác nhau, mỗi vật có thể đứng dưới vật kia, như $-2$ và $2$ nếu ta so sánh các giá trị tuyệt đối.

::: definition def:pdic-well-quasi-order (Các tựa thứ tự tốt) {lean="none: dự kiến nối với định nghĩa tựa thứ tự tốt của Mathlib"}
Cho $\le$ là một tựa thứ tự trên một tập $Q$. Một dãy hữu hạn hoặc vô hạn $q_0, q_1, \dots$ trong $Q$ là *xấu* nếu không có $i < j$ nào với $q_i \le q_j$. Nếu không có dãy vô hạn nào là xấu thì $Q$ cùng với $\le$ là một **tựa thứ tự tốt**.
:::

Một thứ tự tốt là một tựa thứ tự tốt, vì trong một dãy xấu mỗi phần tử nhỏ hơn mọi phần tử đứng trước. Một tập hữu hạn với $=$ cũng vậy, vì một phần tử nào đó xuất hiện hai lần. Các cặp số tự nhiên với thứ tự ở từng vị trí cũng vậy: đó là bổ đề Dickson (@thm:noeth-dickson). Các số tự nhiên với “là ước của” thì không, vì các số nguyên tố là một dãy xấu.

Thuật ngữ này đã xuất hiện trong @sec:noeth-dickson. Ở đó nó có nghĩa là một thứ tự không có dãy giảm vô hạn và không có tập vô hạn những phần tử mà không có hai phần tử nào so sánh được. @exr:pdic-not-well chỉ ra rằng cả hai định nghĩa nói cùng một điều.

Trong định nghĩa ta được một cặp $i < j$. Ta luôn có thể có nhiều hơn thế.

::: lemma lem:pdic-rising-part (Một dãy con đi lên) {lean="none: dự kiến nối với định nghĩa tựa thứ tự tốt của Mathlib"}
Trong một tựa thứ tự tốt, mỗi dãy vô hạn $(q_i)$ có một dãy con vô hạn $q_{i_0} \le q_{i_1} \le q_{i_2} \le \dots$ với $i_0 < i_1 < i_2 < \dots$
:::

::: proof
Ta gọi $i$ là một *điểm cuối* nếu không có $j > i$ nào với $q_i \le q_j$. Các $q_i$ ở những điểm cuối tạo thành một dãy xấu, nên chỉ có hữu hạn điểm cuối. Cho $i_0$ lớn hơn tất cả các điểm cuối. Vì $i_0$ không phải là điểm cuối, có một $i_1 > i_0$ với $q_{i_0} \le q_{i_1}$. Số này cũng không phải là điểm cuối, và cứ thế tiếp tục.
:::

## Một dãy xấu nhỏ nhất

Giả sử có một dãy xấu các cây. C. Nash-Williams có ý tưởng lấy một dãy mà các cây của nó nhỏ nhất có thể, lần lượt cây này đến cây khác [@nashwilliams1963]. Khi đó *các phần* của những cây này có tính chất tốt. Ta phát biểu điều này cho mọi loại vật có kích thước và có các phần.

::: lemma lem:pdic-minimal-bad-sequence (Một dãy xấu nhỏ nhất) {lean="none: dự kiến nối với định lý của Mathlib về sự tồn tại của một dãy xấu nhỏ nhất"}
Cho $Q$ có một tựa thứ tự $\le$, và cho mỗi $q \in Q$ có một kích thước $|q|$ là số tự nhiên và có một tập các *phần* trong $Q$, với $p \le q$ và $|p| < |q|$ cho mỗi phần $p$ của $q$. Nếu $Q$ không phải là một tựa thứ tự tốt thì có một dãy xấu vô hạn $q_0, q_1, \dots$ sao cho tập $P$ gồm mọi phần của mọi $q_i$ là một tựa thứ tự tốt.
:::

::: proof
*Cách chọn.* Ta chọn $q_0$ có kích thước nhỏ nhất trong số các phần tử đầu tiên của những dãy xấu vô hạn. Nếu $q_0, \dots, q_{i-1}$ đã được chọn, hãy xét mọi dãy xấu vô hạn bắt đầu bằng các phần tử ấy, và chọn $q_i$ có kích thước nhỏ nhất xuất hiện ở vị trí $i$. Dãy $q_0, q_1, \dots$ là xấu, vì mỗi cặp $q_i, q_j$ cùng nằm trong phần đầu của một dãy xấu.

*Các phần.* Giả sử $p_0, p_1, \dots$ là một dãy xấu vô hạn trong $P$. Cho $p_j$ là một phần của $q_{n(j)}$. Hãy chọn $j$ với $n(j)$ nhỏ nhất, và đặt $n = n(j)$. Ta khẳng định rằng
$$ q_0, \dots, q_{n - 1}, \; p_j, p_{j + 1}, p_{j + 2}, \dots $$ {#eq:pdic-smaller-sequence}
là xấu. Trong @fig:pdic-bad-sequence bạn thấy điều này với $n = 2$. Hai phần tử trong các $q$ không tạo thành cặp tốt nào, và hai phần tử trong các $p$ cũng không. Nếu $q_i \le p_l$ với $i < n$ và $l \ge j$ thì $q_i \le p_l \le q_{n(l)}$ và $i < n \le n(l)$, trái với cách chọn các $q$. Vậy dãy này là xấu. Nó bắt đầu bằng $q_0, \dots, q_{n-1}$, và ở vị trí $n$ nó có $p_j$ nhỏ hơn $q_n$. Điều này trái với cách chọn $q_n$.
:::

::: figure fig:pdic-bad-sequence {fig=f13-pdic-bad-sequence width=0.95}
Bước của chứng minh, với $n = 2$. Ở trên là dãy xấu nhỏ nhất, và ở dưới nó là các phần được giả sử là xấu. Một đường đứt nét nối một phần với phần tử mà nó thuộc về. Con đường giữ $q_0$ và $q_1$ rồi đi xuống các phần là một dãy xấu với một phần tử nhỏ hơn ở vị trí 2.
:::

Việc chọn $q_i$ xét mọi dãy xấu vô hạn cùng một lúc, và nó được thực hiện vô hạn lần. Đây là toán học thông thường, nhưng nó mạnh. Ở cuối mục này ta sẽ thấy rằng lý thuyết $\mathsf{ATR}_0$ của Chương 10 không chứng minh định lý Kruskal. Định nghĩa này cũng không có tính vị từ: dãy ấy được chọn trong số mọi dãy, kể cả chính nó.

Lần dùng đầu tiên là về các từ. Một từ $u$ *nhúng được* vào một từ $v$ nếu ta tìm thấy được các chữ cái của $u$ trong $v$, theo đúng thứ tự của chúng, mỗi chữ cái là chính nó hoặc một chữ cái lớn hơn: $u = a_1 \dots a_m$, $v = b_1 \dots b_n$, và $a_i \le b_{j_i}$ với các vị trí $j_1 < \dots < j_m$.

::: lemma lem:pdic-higman (Bổ đề Higman) {lean="none: Mathlib có bổ đề này dưới một dạng khác, với các tập hợp danh sách"}
Nếu các chữ cái là một tựa thứ tự tốt $Q$ thì các từ hữu hạn trên $Q$ với phép nhúng các từ là một tựa thứ tự tốt.
:::

::: proof
Kích thước của một từ là độ dài của nó. Một từ $a w$ với chữ cái đầu tiên $a$ có một phần duy nhất là $w$, và từ rỗng không có phần nào. Nếu khẳng định sai thì @lem:pdic-minimal-bad-sequence cho một dãy xấu $w_0, w_1, \dots$ có các phần là một tựa thứ tự tốt. Không $w_i$ nào là rỗng, vì từ rỗng nhúng được vào mỗi từ. Vậy $w_i = a_i v_i$. Theo @lem:pdic-rising-part, có $i_0 < i_1 < \dots$ với $a_{i_0} \le a_{i_1} \le \dots$ Các từ $v_{i_0}, v_{i_1}, \dots$ là các phần. Vậy có $k < l$ sao cho $v_{i_k}$ nhúng được vào $v_{i_l}$. Cùng với $a_{i_k} \le a_{i_l}$, điều này cho ta một phép nhúng $w_{i_k}$ vào $w_{i_l}$, và dãy không xấu.
:::

Đây là **bổ đề Higman**. G. Higman chứng minh nó năm 1952, dưới một dạng tổng quát hơn [@higman1952]. Ta sẽ dùng nó với các cây làm chữ cái.

## Các cây

Định nghĩa tiếp theo cũng có trong @sec:indp-outlook, và ở đây ta đưa ra nó đầy đủ. Với các nút $x$ và $y$ của một cây có gốc hữu hạn, gọi $x \wedge y$ là nút chung cuối cùng của các đường đi từ gốc đến $x$ và đến $y$. Một cây $S$ nhúng được vào $T$ nếu có một đơn ánh $f$ từ các nút của $S$ đến các nút của $T$ với $f(x \wedge y) = f(x) \wedge f(y)$. Các con của một nút không có thứ tự. Một *cây con tại một nút con* của $T$ là cây tại một con của gốc.

::: lemma lem:pdic-embedding-children (Phép nhúng qua các con) {lean="none: Mathlib không có định lý Kruskal"}
Cây $S$ nhúng được vào $T$ khi và chỉ khi một trong các điều sau đúng:

1. cây $S$ nhúng được vào một cây con tại một nút con của $T$;
2. các cây con tại các nút con của $S$ có thể được gửi đến những cây con *khác nhau* tại các nút con của $T$ sao cho mỗi cây nhúng được vào ảnh của nó.
:::

::: proof
Trong trường hợp 1, một phép nhúng vào cây con tại nút con ấy là một phép nhúng vào $T$. Trong trường hợp 2, hãy gửi gốc đến gốc và dùng các phép nhúng đã cho trên các cây con tại các nút con. Nếu $x$ và $y$ nằm trong cùng một cây con tại một nút con của $S$ thì điều kiện đúng ở đó. Nếu không thì $x \wedge y$ là gốc của $S$. Các ảnh của chúng không nằm trong cùng một cây con tại một nút con của $T$, nên $f(x) \wedge f(y)$ là gốc của $T$.

Bây giờ cho $f$ là một phép nhúng và $r$ là gốc của $S$. Với mỗi nút $x$, ta có $f(r) = f(r \wedge x) = f(r) \wedge f(x)$. Vậy mọi ảnh đều nằm trong cây con tại $f(r)$. Nếu $f(r)$ không phải là gốc của $T$ thì ta có trường hợp 1.

Cho $f(r)$ là gốc. Nếu $c$ là một con của $r$ thì theo cùng lập luận ấy, $f$ gửi cây con tại $c$ vào cây con tại $f(c)$. Cây này nằm trong một cây con $T_c$ nào đó tại một nút con của $T$, vì $f(c)$ không phải là gốc. Nếu $c'$ là một con khác thì $c \wedge c' = r$, nên $f(c) \wedge f(c')$ là gốc, và $T_c$ khác $T_{c'}$. Đây là trường hợp 2.
:::

@fig:pdic-kruskal cho thấy cây nào trong các cây nhỏ nhúng được vào cây nào.

::: figure fig:pdic-kruskal {fig=f13-pdic-kruskal width=0.95}
Tám cây có nhiều nhất bốn nút, xếp theo kích thước. Có một đường nối từ một cây lên mỗi cây lớn hơn kế tiếp mà cây ấy nhúng được vào. Đường đi có ba nút không nhúng được vào hình sao có ba lá. Hình sao có hai lá không nhúng được vào đường đi có bốn nút.
:::

::: theorem thm:pdic-kruskal (Định lý Kruskal) {lean="none: Mathlib không có định lý Kruskal"}
Các cây có gốc hữu hạn với quan hệ nhúng được là một tựa thứ tự tốt. Vậy mỗi dãy vô hạn $T_0, T_1, \dots$ các cây có gốc hữu hạn có $i < j$ sao cho $T_i$ nhúng được vào $T_j$.
:::

::: proof
Kích thước của một cây là số nút của nó, và các phần của nó là các cây con tại các nút con của gốc. Chúng nhỏ hơn cây ấy và nhúng được vào cây ấy. Giả sử định lý sai. Khi đó @lem:pdic-minimal-bad-sequence cho một dãy xấu $T_0, T_1, \dots$ sao cho mọi cây con tại các nút con của mọi $T_i$ tạo thành một tựa thứ tự tốt $P$.

Hãy viết các cây con tại các nút con của $T_i$ lần lượt cây này sau cây kia, theo một thứ tự tùy ý. Đây là một từ $w_i$ trên $P$. Theo @lem:pdic-higman, có một $w_i$ nhúng được vào một $w_j$ với $i < j$. Vậy các cây con tại các nút con của $T_i$ đi đến những cây con khác nhau tại các nút con của $T_j$, và chúng nhúng được vào các cây ấy. Đây là trường hợp 2 của @lem:pdic-embedding-children, nên $T_i$ nhúng được vào $T_j$, và dãy không xấu.
:::

## Số thứ tự của một cây

Trong Chương 6, một cây là một tổng các lũy thừa của $\omega$, và tất cả các cây cho các số thứ tự dưới $\varepsilon_0$. Một phép nhúng không thể làm cho số thứ tự nhỏ đi. Ta muốn có cùng điều ấy với $\Gamma_0$, nên các tổng và mọi hàm $\varphi_{\alpha}$ phải đến từ hình dạng của một cây. *Số các con* có thể nói phép toán nào được dùng.

Gọi $a_1 \ge a_2 \ge \dots$ là các số thứ tự của những cây con tại các nút con của $T$, xếp theo độ lớn và kể cả các số lặp lại. *Số thứ tự* $h(T)$ là $F_i(a_1, a_2)$, trong đó $i$ là số các con, nhưng nhiều nhất là 4, và một giá trị còn thiếu thì là 0.

| số con | $h(T) = F_i(a_1, a_2)$ |
| --- | --- |
| 0 | $F_0 = 0$ |
| 1 | $F_1 = a_1$ |
| 2 | $F_2 = a_1 + a_2$ |
| 3 | $F_3 = \varphi_{a_2}(a_1)$, nhưng $F_3 = a_1 + a_2$ trong *trường hợp đặc biệt* $\varphi_{a_2}(a_1) = a_1$ |
| 4 trở lên | $F_4 = \varphi_{a_1}(a_2)$ |

Ba lá ở một gốc cho $\varphi_0(0) = 1$. Đây là cây duy nhất có nhiều nhất bốn nút mà số thứ tự khác 0. Nếu các con có các số thứ tự $1, 0, 0$ thì cây có 7 nút và có số thứ tự $\varphi_0(1) = \omega$. Thêm một lá nữa ở gốc thì được 8 nút và $\varphi_1(0) = \varepsilon_0$. Trong Chương 6, không cây nào có số thứ tự này.

::: theorem thm:pdic-kruskal-gamma (Các cây và các số thứ tự dưới Γ₀) {lean="none: Mathlib không có định lý Kruskal"}

1. Nếu $S$ nhúng được vào $T$ thì $h(S) \le h(T)$.
2. Mỗi số thứ tự dưới $\Gamma_0$ là $h(T)$ với một cây hữu hạn $T$ nào đó, và mọi $h(T)$ đều nhỏ hơn $\Gamma_0$.
3. Vậy định lý Kruskal kéo theo rằng không có dãy giảm vô hạn các mã, tức là $\Gamma_0$ được sắp thứ tự tốt.
:::

::: proof
Mọi giá trị đều nhỏ hơn $\Gamma_0$ theo @prop:pdic-gamma-closed. Ta dùng rằng các giá trị của $\varphi$ là các lũy thừa của $\omega$, nên tổng của hai số thứ tự nhỏ hơn một giá trị vẫn nhỏ hơn giá trị ấy, và rằng $\varphi$ không giảm nếu ta làm cho chỉ số hoặc đối số lớn hơn. Ta cũng dùng $a < \varphi_a(0)$, điều này đúng ở dưới $\Gamma_0$. Bước 1 và bước 2 chuẩn bị cho bước 3, và bước 3 là phần 1.

*Bước 1. Mỗi $F_i$ là đơn điệu:* nếu $a_1 \le b_1$ và $a_2 \le b_2$, trong đó $a_1 \ge a_2$ và $b_1 \ge b_2$, thì $F_i(a_1, a_2) \le F_i(b_1, b_2)$. Chỉ $F_3$ là không rõ ngay. Nếu không cặp nào là đặc biệt, hãy dùng tính đơn điệu của $\varphi$. Nếu cả hai đều đặc biệt, hãy dùng tính đơn điệu của tổng. Có hai trường hợp hỗn hợp.

- Chỉ $b$ là đặc biệt. Khi đó $\varphi_{a_2}(a_1) \le \varphi_{b_2}(b_1) = b_1 \le b_1 + b_2$.
- Chỉ $a$ là đặc biệt. Khi đó $a_2 \le a_1 \le b_1 < \varphi_{b_2}(b_1)$, nên $a_1 + a_2 < \varphi_{b_2}(b_1)$.

*Bước 2. Nhiều con hơn không làm cho giá trị nhỏ đi:* $F_0 \le F_1 \le F_2 \le F_3 \le F_4$ với cùng $a_1 \ge a_2$. Hai bất đẳng thức đầu là rõ. Với $F_2 \le F_3$: trong trường hợp đặc biệt chúng bằng nhau, và nếu không thì $a_2 \le a_1 < \varphi_{a_2}(a_1)$, nên tổng nhỏ hơn lũy thừa này của $\omega$. Với $F_3 \le F_4$: đặt $v = \varphi_{a_1}(a_2)$. Ta có $a_1 < \varphi_{a_1}(0) \le v$. Trong trường hợp đặc biệt cũng có $a_1 + a_2 < v$. Nếu không phải trường hợp đặc biệt và $a_1 = a_2$ thì $F_3 = F_4$. Nếu không phải trường hợp đặc biệt và $a_2 < a_1$ thì $\varphi_{a_2}(a_1) < \varphi_{a_2}(v) = v$, vì $\varphi_{a_2}$ giữ nguyên các giá trị của $\varphi_{a_1}$.

*Bước 3. Các phép nhúng.* Ta dùng quy nạp theo tổng số nút của $S$ và $T$, với hai trường hợp của @lem:pdic-embedding-children. Theo bước 2, $h(T) \ge a_1$. Vậy $h(T)$ ít nhất bằng số thứ tự của mỗi cây con tại một nút con, và trường hợp 1 suy ra từ giả thiết quy nạp. Trong trường hợp 2, mỗi cây con tại một nút con của $S$ có số thứ tự nhiều nhất bằng số thứ tự của ảnh của nó, và các ảnh là khác nhau. Vậy số thứ tự lớn nhất ở $S$ nhiều nhất bằng số lớn nhất ở $T$, và số thứ hai nhiều nhất bằng số thứ hai. Số con của gốc của $T$ không nhỏ hơn số con của gốc của $S$. Bước 1 và bước 2 cho $h(S) \le h(T)$.

*Bước 4. Mỗi số thứ tự đều xuất hiện.* Ta dùng quy nạp theo kích thước của mã. Mã 0 thuộc về cây có một nút. Với một tổng có hai số hạng trở lên, hãy lấy một cây cho tổng bỏ đi số hạng cuối và một cây cho số hạng cuối. Một gốc với hai con này có số thứ tự $F_2$, tức là toàn bộ tổng. Bây giờ hãy lấy một số hạng $\varphi_a(b)$. Trong một mã, $b < \varphi_a(b)$. Nếu $b \ge a$, hãy lấy ba con với các số thứ tự $b, a, 0$. Trường hợp này không đặc biệt, nên $F_3 = \varphi_a(b)$. Nếu $b < a$, hãy lấy bốn con với các số thứ tự $a, b, 0, 0$. Khi đó $F_4 = \varphi_a(b)$.

*Phần 3.* Cho $c_0 > c_1 > c_2 > \dots$ là các mã. Bước 4 cho các cây với $h(T_i) = c_i$. Theo định lý Kruskal, $T_i$ nhúng được vào $T_j$ với một cặp $i < j$ nào đó. Khi đó theo phần 1, $c_i \le c_j$, trái với $c_i > c_j$.
:::

Theo cách này, mã của @fig:pdic-codes cho ta một cây có 32 nút. Trường hợp đặc biệt trông có vẻ lạ, nhưng không có nó thì phần 1 sai (@exr:pdic-special-case).

## Định lý này cần những gì

Hãy xem chứng minh của phần 3 cần gì ngoài định lý Kruskal. Các cây là hữu hạn, và mọi điều còn lại là các tính chất của các mã: thứ tự của chúng là tuyến tính, các tổng và $\varphi$ là đơn điệu, và các mã nhỏ hơn một giá trị của $\varphi$ đóng dưới phép cộng. Ở đây ta có chúng từ các số thứ tự. Nhưng mỗi tính chất là một phát biểu về các mã hữu hạn, và có thể chứng minh nó bằng quy nạp theo *kích thước* của mã. Không có phép quy nạp nào dọc theo $\Gamma_0$ ẩn trong chứng minh. H. Friedman thấy rằng phép kéo theo từ định lý Kruskal đến “$\Gamma_0$ được sắp thứ tự tốt” có thể chứng minh được trong $\mathsf{ACA}_0$ ([@gallier1991, Mục 10], và [@simpson1985]).

Vậy một lý thuyết chứa $\mathsf{ACA}_0$ và không chứng minh rằng $\Gamma_0$ được sắp thứ tự tốt thì không thể chứng minh định lý Kruskal. Lý thuyết $\mathsf{ATR}_0$ là một lý thuyết như thế, điều này phù hợp với số thứ tự của nó trong @thm:pdic-atr. Do đó $\mathsf{ATR}_0$ *không chứng minh định lý Kruskal*. Bước duy nhất mà ta không chứng minh ở đây là $\mathsf{ATR}_0$ không chứng minh rằng $\Gamma_0$ được sắp thứ tự tốt. Gallier phát biểu điều này trong cùng mục ấy, như một kết quả của Friedman, K. McAloon và Simpson.

::: check chk:pdic-kruskal

1. Đường đi có ba nút có nhúng được vào một cây mà gốc có hai con, và mỗi con có một con không? Có bao nhiêu phép nhúng khác nhau?
2. Tìm số thứ tự của hai cây sau: một gốc với năm lá, và một gốc với hai con mà mỗi con là gốc của ba lá.
3. Chứng minh của @thm:pdic-kruskal dùng ở chỗ nào việc các cây con tại các nút con của *mọi* $T_i$ gộp lại là một tựa thứ tự tốt, chứ không chỉ các cây con của một cây?
:::
