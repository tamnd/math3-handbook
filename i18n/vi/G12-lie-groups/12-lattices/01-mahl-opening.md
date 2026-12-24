---
title: "Một dàn ngẫu nhiên"
source: content/G12-lie-groups/12-lattices/01-mahl-opening.md
source_hash: "e314207f"
translator: agent
reviewed_by: ""
---

Từ *dàn* có hai nghĩa trong chương này. Một *dàn trong* $\mathbb{R}^n$ là tập $\Lambda = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_n$ gồm mọi tổ hợp nguyên của một cơ sở của $\mathbb{R}^n$. Một *dàn trong một nhóm Lie* là một nhóm con rời rạc có một tính chất mà Mục 12.2 định nghĩa. Các dàn trong $\mathbb{R}^n$ là các ví dụ đầu tiên cho nghĩa thứ hai, với nhóm $\mathbb{R}^n$.

Nếu $g$ là ma trận có các cột $v_1, \dots, v_n$ thì $\Lambda = g\mathbb{Z}^n$. Hộp $\{ \sum_i x_iv_i : 0 \le x_i < 1 \}$ là một *ô* của $\Lambda$, và thể tích của nó là $|\det g|$. Số này không phụ thuộc vào cơ sở. Hai cơ sở của $\Lambda$ sai khác nhau bởi một ma trận nguyên có nghịch đảo nguyên, với định thức $\pm 1$. Ta gọi $|\det g|$ là *đối thể tích* của $\Lambda$. Từ giờ, đối thể tích là $1$, trừ khi ta nói khác đi.

Có một trường hợp dễ của vị trí ngẫu nhiên. Giữ $\Lambda$ cố định và dời nó đi một vectơ ngẫu nhiên.

::: example ex:mahl-shift (Một phép tịnh tiến ngẫu nhiên)
Cho $\Lambda = g\mathbb{Z}^n$ với $\det g = 1$, cho $C$ là ô của nó, và cho $B$ là một tập Borel có thể tích $A$. Chọn ngẫu nhiên một điểm $x$ của $C$, với phân phối đều. Số điểm trung bình của $x + \Lambda$ trong $B$ là
$$ \int_C \sum_{v \in \Lambda} \mathbf{1}_B(x + v) \, dx = \sum_{v \in \Lambda} \int_{C + v} \mathbf{1}_B(y) \, dy = \int_{\mathbb{R}^n} \mathbf{1}_B(y) \, dy = A , $$ {#eq:mahl-shift}
vì các tập tịnh tiến $C + v$ của ô phủ $\mathbb{R}^n$ mà không chồng lên nhau. Một tổng trên $\Lambda$ và một tích phân trên một ô trở thành một tích phân trên $\mathbb{R}^n$. Bước này được gọi là *trải ra*, và cả chương dùng nó.
:::

Câu hỏi của ta khó hơn. Điểm $0$ đứng yên tại chỗ, và hình dạng của dàn là ngẫu nhiên. Có một nhóm tác động lên tập mọi dàn có đối thể tích $1$: $h \in SL(n, \mathbb{R})$ đưa $\Lambda$ đến $h\Lambda$. Tác động này bắc cầu, vì $g\mathbb{Z}^n$ là ảnh của $\mathbb{Z}^n$. Nếu một vectơ của cơ sở được thay bằng vectơ đối của nó thì định thức đổi dấu, nên ta có thể lấy $\det g = 1$. Nhóm con ổn định của $\mathbb{Z}^n$ là $SL(n, \mathbb{Z})$. Vậy tập các dàn là thương $SL(n, \mathbb{R})/SL(n, \mathbb{Z})$, và một phân phối đều phải là một độ đo xác suất trên đó bất biến dưới $SL(n, \mathbb{R})$. Chương 5 nói khi nào có một độ đo bất biến. Câu hỏi mới là khối lượng toàn phần của nó có hữu hạn hay không.

Giả sử có một phân phối như vậy trên các dàn của mặt phẳng. Với một hàm $f \ge 0$ trên $\mathbb{R}^2$, cho $E(f)$ là trung bình của $\sum_{v \in \Lambda,\, v \ne 0} f(v)$. Phân phối này bất biến, nên $E(f \circ h) = E(f)$ với mọi $h \in SL(2, \mathbb{R})$. Do đó $E(f)$ là tích phân của $f$ theo một độ đo trên $\mathbb{R}^2 \setminus \{0\}$ mà $SL(2, \mathbb{R})$ giữ bất biến. Diện tích là một độ đo như vậy, và theo @thm:lhaa-quotient-measure không có độ đo nào khác ngoài các bội của nó. Vậy ta chờ đợi $E(f) = c\int f$. Trong một hình tròn lớn, số điểm của dàn gần bằng diện tích, và điều này gợi ý rằng $c = 1$.

Lập luận này có một lỗ hổng: $E(f)$ có thể vô hạn. Mục 12.6 cho một chứng minh không có lỗ hổng đó. Mục ấy cũng đếm các *vectơ nguyên thủy* của $\Lambda$, tức là các vectơ không có dạng $mw$ với $w \in \Lambda$ và $m \ge 2$. Số trung bình của chúng trong một miền có diện tích $A$ là $6A/\pi^2 \approx 0.6079A$.

::: check chk:mahl-opening
1. Chứng minh rằng $(2, 0)$, $(1, \frac12)$ là một cơ sở của một dàn có đối thể tích $1$. Dàn này có chứa $(0, 1)$ không? Đó có phải là một vectơ nguyên thủy không?
2. Tại sao số điểm trung bình trong $B$ không chứa thông tin nào về hình dạng của $B$?
3. Điều gì không còn đúng khi số chiều bằng $1$?
:::
