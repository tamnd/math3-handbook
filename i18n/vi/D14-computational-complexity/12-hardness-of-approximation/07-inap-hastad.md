---
title: "Ba bit"
source: content/D14-computational-complexity/12-hardness-of-approximation/07-inap-hastad.md
source_hash: "02b7ea25"
translator: agent
reviewed_by: ""
---

Hằng số $\varepsilon_0$ của Mục 12.3 rất nhỏ. Håstad tìm ra các hằng số chính xác cho nhiều bài toán. Ông bắt đầu từ bài toán phủ nhãn với một khoảng cách lớn và viết các nhãn bằng một mã có các từ dài. Sau đó một bộ kiểm chứng kiểm tra các nhãn mà chỉ dùng ba bit. Ta phát biểu định lý của ông mà không chứng minh và suy ra từ đó ba tỉ số.

## Phương trình tuyến tính

Một phương trình $x + y + z = b$ theo môđun $2$ có ba biến khác nhau với giá trị trong $\{0, 1\}$ và một bit $b$. Một phép gán ngẫu nhiên thỏa mãn trung bình một nửa số phương trình của một danh sách, nên luôn có một phép gán thỏa mãn ít nhất một nửa. Định lý tiếp theo nói rằng khó làm tốt hơn thế, ngay cả khi có thể thỏa mãn cùng lúc hầu hết các phương trình.

::: theorem thm:inap-hastad (Định lý ba bit của Håstad) {lean="none: một định lý của Håstad, được phát biểu mà không chứng minh"}
Cho $0 < \varepsilon < \frac14$. Với các danh sách gồm $m \geq 1$ phương trình $x + y + z = b$ theo môđun $2$, trong đó mỗi phương trình có ba biến khác nhau, việc phân biệt hai trường hợp sau là $\mathrm{NP}$-khó:

1. có một phép gán thỏa mãn ít nhất $(1 - \varepsilon) m$ phương trình,
2. mỗi phép gán thỏa mãn nhiều nhất $(\frac12 + \varepsilon) m$ phương trình.
:::

Đây là [[hastad-three-bit-theorem|**định lý ba bit của Håstad**]] [@hastad2001]. Phát biểu theo các bộ kiểm chứng: mỗi ngôn ngữ trong $\mathrm{NP}$ có một bộ kiểm chứng với $O(\log n)$ bit ngẫu nhiên, đọc *ba* bit của chứng minh và so sánh tổng của ba bit đó với một bit $b$. Bộ kiểm chứng chấp nhận các chứng minh đúng với xác suất ít nhất là $1 - \varepsilon$, và chấp nhận mọi chứng minh của các mệnh đề sai với xác suất nhiều nhất là $\frac12 + \varepsilon$.

::: remark rem:inap-gauss (Vì sao không phải là xác suất một)
Trong trường hợp 1, không thể thay số $1 - \varepsilon$ bằng $1$, nếu $\mathrm{P} \neq \mathrm{NP}$. Nếu có thể thỏa mãn mọi phương trình cùng một lúc, thì phép khử Gauss theo môđun $2$ phát hiện ra điều này trong thời gian đa thức. Đó là cái giá của một phép kiểm tra tuyến tính.
:::

## Ba tỉ số

::: corollary cor:inap-hastad (Các tỉ số từ ba bit) {lean="none: dựa trên một định lý của Håstad, được phát biểu mà không chứng minh"}
Theo định lý Håstad (@thm:inap-hastad), khẳng định sau đúng, nếu $\mathrm{P} \neq \mathrm{NP}$. Với mọi $\varepsilon > 0$, không có thuật toán xấp xỉ nào có

1. tỉ số $\frac78 + \varepsilon$ cho MAX-3SAT, ngay cả khi mỗi mệnh đề tuyển có đúng ba literal,
2. tỉ số $\frac76 - \varepsilon$ cho phủ đỉnh nhỏ nhất,
3. tỉ số $\frac{16}{17} + \varepsilon$ cho MAX-CUT trong các đồ thị có cạnh song song.
:::

::: proof
Cho một danh sách gồm $m$ phương trình, và gọi $k$ là số phương trình lớn nhất mà một phép gán thỏa mãn. Trong mỗi phần, ta dựng một thể hiện từ danh sách và tính giá trị tối ưu của thể hiện đó khi $k \geq (1 - \varepsilon) m$ và khi $k \leq (\frac12 + \varepsilon) m$. Thương của hai cận dần tới tỉ số của hệ quả khi $\varepsilon \to 0$. Với một tỉ số $\rho$ cho trước của hệ quả, dùng @lem:inap-gap với $s = \rho c$. Với $\varepsilon$ nhỏ, các thể hiện “không” nằm hẳn ở phía bên kia của $s$, với dấu ngặt.

*Phần 1.* Trong tám phép gán của $x, y, z$, có bốn phép gán vi phạm phương trình. Với mỗi phép gán trong bốn phép gán này, viết mệnh đề tuyển chỉ sai với riêng phép gán đó. Nếu một phép gán thỏa mãn phương trình, thì nó thỏa mãn cả bốn mệnh đề tuyển, còn nếu vi phạm phương trình thì nó thỏa mãn đúng ba. Vậy số mệnh đề tuyển lớn nhất được thỏa mãn là $3m + k$. Số này ít nhất là $(4 - \varepsilon) m$ hoặc nhiều nhất là $(\frac72 + \varepsilon) m$, và $\frac72 : 4 = \frac78$.

*Phần 2.* Đồ thị có bốn đỉnh cho mỗi phương trình, đó là bốn phép gán của ba biến thỏa mãn phương trình. Nối hai đỉnh nếu chúng cho một biến chung các giá trị khác nhau. Nói riêng, bốn đỉnh của một phương trình được nối với nhau từng đôi một. Như trong @thm:inap-clique, một tập độc lập xuất phát từ một phép gán, và tập độc lập lớn nhất có $k$ đỉnh. Vậy phủ đỉnh nhỏ nhất có $4m - k$ đỉnh. Số này nhiều nhất là $(3 + \varepsilon) m$ hoặc ít nhất là $(\frac72 - \varepsilon) m$, và $\frac72 : 3 = \frac76$.

*Phần 3.* Thay mỗi biến bằng biến đối của nó, nếu việc này làm cho nhiều bit $b$ hơn bằng $0$. Phép thay này biến mỗi $b$ thành $1 - b$, vì một phương trình có ba biến. Vậy ta có thể giả sử rằng ít nhất một nửa số phương trình có $b = 0$. Đồ thị có một đỉnh $o$ và một đỉnh cho mỗi biến. Một lát cắt cho ta một phép gán: $x = 1$ nếu $x$ và $o$ ở hai phía khác nhau, và $x = 0$ nếu không. Với mỗi phương trình, ta nối bốn *đầu* $o, x, y, z$ với các đỉnh mới và các cạnh mới. Gọi $j$ là số các đầu $x, y, z$ có giá trị $1$.

Nếu $b = 0$, lấy hai đỉnh mới $p_T$, $q_T$ cho mỗi đầu $T$, với các cạnh $T p_T$, $p_T q_T$ và ba cạnh từ $q_T$ tới ba đầu còn lại. Tổng cộng có $20$ cạnh. Giả sử phía của các đầu đã cố định. Nếu $q_T$ ở cùng phía với $T$, thì đường đi $T, p_T, q_T$ có nhiều nhất hai cạnh bị cắt, còn nếu $q_T$ ở phía kia thì có nhiều nhất một cạnh. Xét bốn bit: các bit của ba đầu còn lại và bit đối của bit của $T$. Năm cạnh của $T$ đóng góp nhiều nhất $1$ cộng với số các bit trong bốn bit này khác với bit của $q_T$. Giả sử có $h$ trong bốn bit bằng $1$. Cách chọn tốt nhất của $q_T$ cho $1 + \max(h, 4 - h)$.

- Nếu $j$ chẵn, thì $h$ lẻ với mỗi $T$, và mỗi $T$ đóng góp $4$. Tổng cộng có $16$ cạnh.
- Nếu $j$ lẻ, thì có một đầu có bit khác với ba bit còn lại. Với đầu này, $h$ là $0$ hoặc $4$, và đầu này đóng góp $5$. Với các đầu còn lại, $h = 2$, và mỗi đầu đóng góp $3$. Tổng cộng có $14$ cạnh.

Nếu $b = 1$, lấy một đỉnh mới $q$ với bốn cạnh song song tới mỗi đầu, và hai cạnh song song giữa mỗi cặp đầu. Các cặp đóng góp $2 j (4 - j)$, và phía tốt nhất của $q$ cho $4 \max(j, 4 - j)$. Tổng là $16$ với $j = 0$ và $j = 2$, và là $18$ với $j = 1$ và $j = 3$.

Vậy với $b = 0$, một phương trình được thỏa mãn đóng góp $16$ và một phương trình bị vi phạm đóng góp $14$. Với $b = 1$, các số là $18$ và $16$. Gọi $M$ là $16$ lần số phương trình có $b = 0$ cộng với $18$ lần số phương trình có $b = 1$. Khi đó lát cắt lớn nhất có $M - 2(m - k)$ cạnh. Số này ít nhất là $M - 2\varepsilon m$ hoặc nhiều nhất là $M - (1 - 2\varepsilon) m$. Ít nhất một nửa số phương trình có $b = 0$, nên $M \leq 17m$, và
$$
\frac{M - (1 - 2\varepsilon) m}{M - 2\varepsilon m} \leq \frac{17 - 1 + 2\varepsilon}{17 - 2\varepsilon} \to \frac{16}{17} .
$$
:::

Hai đồ thị nhỏ của phần 3 được gọi là các *khối ghép*. Trevisan, Sorkin, Sudan và Williamson chỉ ra cách tìm các khối ghép tốt nhất bằng quy hoạch tuyến tính, và họ thu được số $\frac{16}{17}$ [@trevisanetal2000]. Các phép kiểm thử của chương này kiểm tra các số $16$, $14$ và $18$ với mọi cách chọn phía cho các đầu.

Bảng sau so sánh các kết quả. Cột thứ hai là tỉ số mà một thuật toán đạt được, và cột thứ ba là tỉ số mà @cor:inap-hastad loại trừ.

| Bài toán | Đạt được | Bị loại trừ |
|---|---|---|
| phương trình tuyến tính, ba biến | $\frac12$, phép gán ngẫu nhiên | $\frac12 + \varepsilon$ |
| MAX-3SAT, đúng ba literal | $\frac78$, @exr:inap-random-assignment | $\frac78 + \varepsilon$ |
| phủ đỉnh | $2$, @exr:inap-vertex-cover-two | $\frac76 - \varepsilon$ |
| MAX-CUT | trung bình $0.878$, với các bit ngẫu nhiên, Mục 12.8 | $\frac{16}{17} + \varepsilon$, với $\frac{16}{17} = 0.941\dots$ |

Đối với hai bài toán đầu, các con số gặp nhau: nhờ phương pháp kỳ vọng có điều kiện (@def:drnd-conditional-method), phép gán ngẫu nhiên trở thành một thuật toán không có bit ngẫu nhiên. Đối với hai bài toán cuối, sách này để lại một khoảng trống giữa các con số. Các Mục 12.8 và 12.9 nói về khoảng trống đối với MAX-CUT.

::: check chk:inap-hastad
1. Viết bốn mệnh đề tuyển của phần 1 cho phương trình $x + y + z = 1$.
2. Trong phần 3, ta sẽ thu được tỉ số nào nếu mọi phương trình đều có $b = 1$?
3. Một danh sách chỉ có các phương trình $x + y = 1$ với hai biến. Với đồ thị nào thì số phương trình lớn nhất được thỏa mãn bằng lát cắt lớn nhất?
:::
