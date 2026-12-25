---
title: Các số Catalan
source: content/D1-discrete-mathematics/07-generating-functions/04-catalan-numbers.md
source_hash: "251ac5cb"
translator: agent
reviewed_by: ""
---

Ta quay lại câu hỏi ở phần mở đầu. Một cây nhị phân hoặc là rỗng, hoặc là một gốc cùng một cặp có thứ tự $(L, R)$ các cây nhị phân, là cây con trái và cây con phải của gốc. Các nút của cây là gốc và các nút của $L$ và $R$. @fig:gf-binary-trees cho thấy năm cây nhị phân có ba nút. Trái và phải ở đây khác nhau: một gốc chỉ có con trái và một gốc chỉ có con phải là hai cây khác nhau.

::: definition def:catalan-number (Số Catalan)
Với $n \ge 0$, **số Catalan** $C_n$ là số các cây nhị phân có $n$ nút.
:::

::: lean def:catalan-number
:::

Cây rỗng cho $C_0 = 1$. Một cây có $n + 1$ nút là một gốc, một cây con trái có một số $k$ nút, và một cây con phải có $n - k$ nút. Theo quy tắc cộng trên $k$ và quy tắc nhân,
$$ C_{n+1} = \sum_{k=0}^{n} C_k C_{n-k} = C_0 C_n + C_1 C_{n-1} + \dots + C_n C_0 \qquad (n \ge 0) . $$ {#eq:gf-catalan-rule}
Từ quy tắc này, $C_1 = 1$, $C_2 = 2$, $C_3 = 5$, $C_4 = 14$, $C_5 = 42$ và $C_6 = 132$. Vế phải của @eq:gf-catalan-rule là tích chập của dãy với chính nó, nên @eq:gf-convolution biến quy tắc thành một phương trình cho hàm sinh.

::: proposition prop:gf-catalan-equation (Phương trình của chuỗi Catalan)
Hàm sinh $C(x) = \sum_{n \ge 0} C_n x^n$ thỏa mãn
$$ C(x) = 1 + x \, C(x)^2 . $$ {#eq:gf-catalan-equation}
:::

::: proof
Theo @eq:gf-convolution, hệ số của $x^n$ trong $C(x)^2$ là $\sum_{k=0}^n C_k C_{n-k} = C_{n+1}$. Vậy hệ số của $x^{n+1}$ trong $x C(x)^2$ là $C_{n+1}$ với mỗi $n \ge 0$, và hệ số tự do của nó bằng 0. Cộng thêm 1 cho hệ số tự do $C_0 = 1$.
:::

::: lean prop:gf-catalan-equation
:::

## Công thức

Nếu thay chuỗi bằng số, công thức nghiệm bậc hai sẽ giải @eq:gf-catalan-equation thành $C = \frac{1 - \sqrt{1 - 4x}}{2x}$. Chương này không có căn bậc hai của chuỗi, nhưng ý tưởng đằng sau công thức vẫn dùng được. Công thức nghiệm bậc hai đến từ việc đưa về bình phương đủ, và chứng minh tiếp theo cũng vậy.

::: theorem thm:catalan-formula (Công thức Catalan)
Với mỗi $n \ge 0$,
$$ C_n = \frac{1}{n + 1} \binom{2n}{n} = \frac{(2n)!}{n! \, (n + 1)!} . $$ {#eq:gf-catalan-formula}
:::

::: proof
Đặt $D(x) = 1 - 2x C(x) = \sum_{n \ge 0} d_n x^n$. Khi đó $d_0 = 1$ và $d_n = -2 C_{n-1}$ với $n \ge 1$. Theo @eq:gf-catalan-equation, $x C(x)^2 = C(x) - 1$, nên
$$ D(x)^2 = 1 - 4x C(x) + 4x \cdot x C(x)^2 = 1 - 4x C(x) + 4x (C(x) - 1) = 1 - 4x . $$
Lấy đạo hàm bằng @prop:gf-derivative: $2 D(x) D'(x) = -4$. Nhân với $D(x)$ và dùng $D(x)^2 = 1 - 4x$:
$$ (1 - 4x) D'(x) = -2 D(x) . $$
So sánh các hệ số của $x^n$: $(n + 1) d_{n+1} - 4n \, d_n = -2 d_n$, tức là
$$ (n + 1) \, d_{n+1} = (4n - 2) \, d_n \qquad (n \ge 0) . $$
Với $n \ge 1$, thay $d_{n+1} = -2C_n$ và $d_n = -2 C_{n-1}$ vào, rồi chia cho $-2$:
$$ C_n = \frac{4n - 2}{n + 1} \, C_{n-1} \qquad (n \ge 1) . $$ {#eq:gf-catalan-ratio}
Bây giờ ta chứng minh @eq:gf-catalan-formula bằng quy nạp theo $n$. Với $n = 0$ cả hai vế bằng 1. Cho $n \ge 1$ và giả sử công thức đúng với $n - 1$. Khi đó
$$ C_n = \frac{2(2n - 1)}{n + 1} \cdot \frac{(2n - 2)!}{(n - 1)! \, n!} = \frac{2n (2n - 1) (2n - 2)!}{n (n - 1)! \cdot (n + 1) n!} = \frac{(2n)!}{n! \, (n + 1)!} , $$
trong đó ta đã nhân tử số và mẫu số với $n$.
:::

::: lean thm:catalan-formula
:::

Quy tắc @eq:gf-catalan-ratio là một cách tính nhanh: $C_7 = \frac{26}{8} \cdot 132 = 429$ và $C_8 = \frac{30}{9} \cdot 429 = 1430$. Nó cũng cho thấy tốc độ tăng. Nhân tử $\frac{4n - 2}{n + 1}$ nhỏ hơn 4 và tiến tới 4, nên $C_n$ tăng gần 4 lần ở mỗi bước, chậm hơn $4^n$ một chút. Một ước lượng cẩn thận cho $C_n \approx 4^n / (n^{3/2} \sqrt{\pi})$.

## Đường Dyck

Các số Catalan đếm nhiều họ khác, và quy tắc @eq:gf-catalan-rule là sợi chỉ chung. Một đường Dyck độ dài $2n$ là một đường đi trong mặt phẳng từ $(0, 0)$ tới $(2n, 0)$ với các bước $U = (1, 1)$ và $D = (1, -1)$, không bao giờ xuống dưới trục hoành. Ta viết nó thành một từ gồm các chữ $U$ và $D$. Một từ có $n$ chữ $U$ và $n$ chữ $D$ là một đường Dyck khi và chỉ khi mỗi đoạn đầu của nó có số chữ $U$ ít nhất bằng số chữ $D$. @fig:gf-dyck cho thấy năm đường Dyck độ dài 6.

::: figure fig:gf-dyck {fig=d1-dyck-paths width=0.95}
Năm đường Dyck độ dài 6, với các bước lên và xuống không bao giờ xuống dưới trục. Dưới mỗi đường là từ của nó gồm các chữ $U$ và $D$.
:::

::: proposition prop:gf-dyck-count (Đếm đường Dyck)
Với mỗi $n \ge 0$, số các đường Dyck độ dài $2n$ là $C_n$.
:::

::: proof
Gọi $c_n$ là số các đường Dyck độ dài $2n$; khi đó $c_0 = 1$ ứng với đường rỗng. Một đường $P$ độ dài $2n + 2$ bắt đầu bằng $U$. Gọi $(2k + 2, 0)$ là điểm đầu tiên sau điểm xuất phát mà tại đó $P$ quay về trục. Khi đó $P = U P_1 D P_2$, trong đó $P_1$ là phần giữa bước đầu tiên và lần quay về này, được nâng lên một đơn vị, và $P_2$ là phần còn lại. Ở đây $P_1$ là một đường Dyck độ dài $2k$, vì nó không chạm trục trước điểm cuối, và $P_2$ là một đường Dyck độ dài $2(n - k)$. Ngược lại, mỗi lựa chọn $k$ cùng $P_1$ và $P_2$ cho một đường $U P_1 D P_2$ độ dài $2n + 2$ có lần quay về đầu tiên tại $(2k + 2, 0)$. Vậy $c_{n+1} = \sum_{k=0}^{n} c_k c_{n-k}$. Đây là quy tắc @eq:gf-catalan-rule với cùng giá trị đầu $c_0 = C_0$, nên $c_n = C_n$ với mỗi $n$ theo quy nạp mạnh.
:::

::: lean prop:gf-dyck-count
:::

Đường đi trên lưới cho một chứng minh thứ hai của công thức Catalan, hoàn toàn không dùng hàm sinh.

::: proof (Chứng minh thứ hai của @thm:catalan-formula)
Đổi mỗi bước $U$ thành một bước sang đông và mỗi bước $D$ thành một bước lên bắc. Một từ có $n$ chữ mỗi loại trở thành một đường đi trên lưới từ $(0, 0)$ tới $(n, n)$ (@def:lattice-path). Một đoạn đầu của từ có $u$ chữ $U$ và $d$ chữ $D$ kết thúc tại điểm $(u, d)$. Vậy từ là một đường Dyck khi và chỉ khi đường đi trên lưới của nó không bao giờ đi lên trên đường chéo $y = x$. Theo @cor:bin-paths-below với $m = n$, có $\binom{2n}{n} - \binom{2n}{n-1} = \frac{1}{n+1}\binom{2n}{n}$ đường như vậy. Theo @prop:gf-dyck-count, số này là $C_n$.
:::

## Cách đặt dấu ngoặc và phép tam giác phân

Chứng minh của @prop:gf-dyck-count ghép các đường Dyck với các cây nhị phân. Gửi cây rỗng tới từ rỗng, và một cây có các cây con $L$ và $R$ tới từ
$$ w(T) = U \, w(L) \, D \, w(R) . $$
Bằng quy nạp theo số nút, $w$ là một song ánh từ các cây nhị phân có $n$ nút lên các đường Dyck độ dài $2n$; phép phân tích $U P_1 D P_2$ ở trên là ánh xạ ngược của nó. Một họ thứ ba ẩn trong cùng các cây này. Treo một lá vào mỗi chỗ trống của một cây nhị phân $T$ có $n$ nút. Đếm các chỗ trống bằng quy nạp: cây rỗng có một chỗ, và một gốc cộng các chỗ trống của $L$ và của $R$. Vậy có $n + 1$ lá, và ta đặt tên chúng là $a, b, c, \dots$ từ trái sang phải. Bây giờ đọc cây như một cách đặt dấu ngoặc: một lá là tên của nó, và một nút là tích trong ngoặc $(X Y)$ của phần trái $X$ và phần phải $Y$ của nó. @fig:gf-bijections cho thấy ba đối tượng ứng với một cây.

::: figure fig:gf-bijections {fig=d1-catalan-bijections width=0.9}
Một cây nhị phân có ba nút, đường Dyck $UUDDUD$ của nó và cách đặt dấu ngoặc $((ab)(cd))$ của nó. Bốn lá nhỏ $a$, $b$, $c$ và $d$ nằm ở các chỗ trống của cây, từ trái sang phải.
:::

Vậy $C_n$ đếm số cách đặt dấu ngoặc vào một tích $a_0 a_1 \cdots a_n$ gồm $n + 1$ thừa số, sao cho mỗi cặp ngoặc chứa một tích của hai thừa số. Với $abcd$, đó là $(((ab)c)d)$, $((a(bc))d)$, $((ab)(cd))$, $(a((bc)d))$ và $(a(b(cd)))$. Mỗi cách đặt dấu ngoặc cho máy tính biết một thứ tự để thực hiện $n$ phép nhân.

::: proposition prop:gf-triangulations (Phép tam giác phân một đa giác)
Với mỗi $n \ge 1$, có đúng $C_n$ cách cắt một đa giác lồi có $n + 2$ đỉnh thành các tam giác bằng các đường chéo không cắt nhau.
:::

::: proof
Gọi $t_n$ là số các phép tam giác phân như vậy của một đa giác lồi có các đỉnh $0, 1, \dots, n + 1$ theo thứ tự, và đặt $t_0 = 1$ cho một đa giác có hai đỉnh, tức một đoạn thẳng. Trong một phép tam giác phân, cạnh từ $0$ tới $n + 1$ nằm trong đúng một tam giác. Đỉnh thứ ba $k$ của nó là một trong các đỉnh $1, \dots, n$. Tam giác cắt đa giác thành đa giác có các đỉnh $0, \dots, k$ và đa giác có các đỉnh $k, \dots, n + 1$. Hai đa giác này có $k + 1$ và $n - k + 2$ đỉnh, và phần còn lại của phép tam giác phân là một phép tam giác phân của mỗi đa giác. Vậy $t_n = \sum_{k=1}^{n} t_{k-1} t_{n-k}$, chính là @eq:gf-catalan-rule với chỉ số dịch đi một. Vì $t_0 = 1$, ta có $t_n = C_n$ theo quy nạp mạnh. @fig:gf-triangulations cho thấy trường hợp $n = 4$.
:::

::: lean prop:gf-triangulations
:::

::: figure fig:gf-triangulations {fig=d1-triangulations width=0.95}
Mười bốn phép tam giác phân của một lục giác lồi. Mỗi phép có ba đường chéo và bốn tam giác. Một lục giác có $n + 2 = 6$ đỉnh, và $C_4 = 14$.
:::

Ba chứng minh trong mục này dùng cùng một khuôn mẫu: cắt một đối tượng tại một chỗ tự nhiên thành hai đối tượng nhỏ hơn cùng họ. Khuôn mẫu này luôn cho quy tắc @eq:gf-catalan-rule, và hàm sinh làm nốt phần còn lại. [@stanley2015] liệt kê hơn hai trăm họ mà các số Catalan đếm.

::: check chk:gf-catalan
1. Tính $C_9$ từ $C_8 = 1430$ bằng @eq:gf-catalan-ratio.
2. Tìm cây nhị phân có đường Dyck là $UDUDUD$.
3. Liệt kê lại 5 cách đặt dấu ngoặc của tích $abcd$, và tìm cách đặt dấu ngoặc của cây có gốc chỉ có con phải, và con đó cũng chỉ có con phải.
:::
