---
title: Hàm nhiều giá trị
source: content/G6-riemann-surfaces/01-riemann-surfaces/01-rsurf-many-valued.md
source_hash: "c5e6ccc9"
translator: agent
reviewed_by: ""
---

N5 đã thác triển các hàm chỉnh hình dọc các đường và thấy rằng kết quả có thể phụ thuộc vào đường đi. Mục này biến khiếm khuyết đó thành một mặt. Ta làm điều này cho $\sqrt{z}$ và $\log z$, rồi giới thiệu các mặt sẽ xuất hiện xuyên suốt cuốn sách.

## Hai lá của căn bậc hai

Viết $z = r e^{i \theta}$ với $r > 0$. Gần $z = 1$, nhánh chính $f_0(z) = \sqrt{r} \, e^{i \theta / 2}$, với $|\theta| < \pi/2$, chỉnh hình trên đĩa $D_0 = D(1, 1)$. Vậy $(f_0, D_0)$ là một [[function-element|phần tử hàm]] (@def:gz-function-element).

::: example ex:rsurf-sqrt-loop (Căn bậc hai quanh đường tròn)
Cho $\gamma(t) = e^{2 \pi i t}$ với $0 \le t \le 1$. Phủ đường tròn bằng các đĩa $D_j = D(e^{2 \pi i j/8}, 1)$ với $j = 0, \dots, 8$, và cho $f_j(z) = \sqrt{r} \, e^{i \theta / 2}$ trên $D_j$, trong đó $\theta$ được chọn cách $2 \pi j / 8$ không quá $\pi/2$. Mỗi $f_{j+1}$ trùng với $f_j$ trên $D_j \cap D_{j+1}$, nên đây là một [[continuation-along-path|thác triển dọc đường]] $\gamma$ (@def:gz-continuation-path). Trên $D_8 = D_0$ góc chạy gần $2\pi$, nên $f_8 = e^{i \pi} f_0 = -f_0$.
:::

Vậy một vòng quanh $0$ đổi dấu của $\sqrt{z}$, và không có nhánh liên tục nào của $\sqrt{z}$ trên $\mathbb{C} \setminus \{ 0 \}$. Trên mặt phẳng có vết cắt $\mathbb{C} \setminus [0, \infty)$ có hai nhánh,
$$ f_{\pm}(r e^{i \theta}) = \pm \sqrt{r} \, e^{i \theta / 2} , \qquad 0 < \theta < 2 \pi . $$ {#eq:rsurf-two-branches}
Khi $\theta \to 0$ nhánh $f_+$ dần tới $\sqrt{r}$, và khi $\theta \to 2 \pi$ nó dần tới $-\sqrt{r}$, giới hạn của $f_-$ từ phía trên vết cắt. Lấy hai bản sao của mặt phẳng có vết cắt, gọi là các lá, mỗi lá cho một nhánh. Dán bờ dưới của vết cắt trên lá của $f_+$ với bờ trên trên lá của $f_-$, và dán hai bờ còn lại với nhau. Thêm một điểm phía trên $0$. Một điểm đi qua vết cắt thì chuyển sang lá kia, và giá trị của nhánh thay đổi liên tục. Đây là mặt của @fig:rsurf-opening.

Các lá đã dán có một mô tả ngắn hơn. Đặt
$$ X = \{ (z, w) \in \mathbb{C}^2 : w^2 = z \} , \qquad p(z, w) = z , \qquad q(z, w) = w . $$
Ánh xạ $q \colon X \to \mathbb{C}$ là một phép đồng phôi, với ánh xạ ngược $w \mapsto (w^2, w)$. Trên $X$ hàm $q$ đơn trị và $q^2 = p$, nên $q$ là căn bậc hai được trải lên $X$. Phía trên mỗi $z \neq 0$ ánh xạ $p$ có hai điểm, $(z, \pm w)$. Ngoài điểm phía trên $0$, ánh xạ $p$ chính là ánh xạ $w \mapsto w^2$ từ $\mathbb{C} \setminus \{ 0 \}$ vào chính nó, một [[covering-map|ánh xạ phủ]] hai lá (@def:covr-covering). Các nửa mặt phẳng $\operatorname{Im} w > 0$ và $\operatorname{Im} w < 0$ là hai lá phía trên mặt phẳng có vết cắt. Vậy mặt của $\sqrt{z}$ là một bản sao của mặt phẳng $w$, được vẽ phía trên mặt phẳng $z$ bởi $z = w^2$.

## Mặt đinh ốc của lôgarit

Cách dựng đó cũng áp dụng được cho $\log z$. Thác triển dọc $\gamma$ cộng thêm $2 \pi i$ vào mỗi nhánh, nên các nhánh trên mặt phẳng có vết cắt là $\operatorname{Log}_0 z + 2 \pi i k$ với $k \in \mathbb{Z}$, trong đó $\operatorname{Log}_0(r e^{i\theta}) = \ln r + i \theta$ và $0 < \theta < 2\pi$. Lấy vô số lá, và dán bờ dưới của lá $k$ với bờ trên của lá $k + 1$. Kết quả là mặt
$$ Y = \{ (z, w) \in \mathbb{C}^2 : e^w = z \} , $$
mà ánh xạ $(z, w) \mapsto w$ biến đồng phôi lên $\mathbb{C}$. Phép chiếu $(z, w) \mapsto z$ trở thành $\exp \colon \mathbb{C} \to \mathbb{C} \setminus \{ 0 \}$, một phép phủ có thớ trên $z$ là một lớp kề $w + 2 \pi i \mathbb{Z}$. @fig:rsurf-log-helix vẽ $Y$ trong không gian với độ cao $\operatorname{Im} w$, tức góc của $z$ được đếm mà không rút gọn. Các lá chồng lên nhau như các tầng của một bãi đỗ xe nhiều tầng.

::: figure fig:rsurf-log-helix {fig=g6-rsurf-log-helix width=0.6}
Mặt của $\log z$ trên hình vành khăn $\frac{1}{4} \le |z| \le 1$, vẽ như tập các điểm $(\operatorname{Re} z, \operatorname{Im} z, \operatorname{Im} w)$ với $e^w = z$ và $-2\pi \le \operatorname{Im} w \le 4\pi$. Đó là một mặt đinh ốc. Một vòng quanh $0$ leo lên $2 \pi$, và không vòng nào quay về lá xuất phát. Đường cong màu nhấn là một đường đi quanh $0$ một lần và leo lên một tầng.
:::

## Điều thác triển thấy được và không thấy được

Với $\sqrt{z}$ và $\log z$, chỉ số vòng mà một đường đóng quay quanh $0$ là quan trọng. [[monodromy-theorem|Định lý đơn đạo]] (@thm:gz-monodromy) nói rằng các thác triển dọc những đường đồng luân với các đầu mút cố định cho cùng một phần tử ở cuối. Miền $\mathbb{C} \setminus \{ 0 \}$ không đơn liên, và một đường đóng có điểm gốc $1$ đồng luân với $\gamma^n$, trong đó $n$ là số vòng quấn của nó quanh $0$. Vậy thác triển dọc một đường đóng nhân $\sqrt{z}$ với $(-1)^n$ và cộng $2 \pi i n$ vào $\log z$. Mỗi hàm nhiều giá trị của chương này có một tập hữu hạn điểm, các điểm rẽ nhánh, mà quanh chúng các giá trị của hàm bị hoán vị. Mục 1.6 gặp các hàm $y(x)$ xác định bởi một phương trình đa thức $F(x, y) = 0$, và Chương 2 đếm các điểm rẽ nhánh của những hàm như vậy.

Riemann dựng các mặt này trong luận án năm 1851 của ông [@riemann1851]. Ông trải một hàm nhiều giá trị lên các lá phía trên mặt phẳng, nối với nhau dọc các vết cắt kết thúc tại các điểm rẽ nhánh, và nghiên cứu hàm đó trên mặt. Năm 1857 ông dùng các mặt của hàm đại số để nghiên cứu tích phân của chúng [@riemann1857]. Weyl đưa ra định nghĩa bằng bản đồ trong cuốn sách năm 1913 của ông [@weyl1913]. Trong đó mặt có trước, không cần hàm nào, và các lá phía trên mặt phẳng chỉ là một cách mô tả nó. Mục 1.2 trình bày định nghĩa của Weyl.

## Các mặt xuyên suốt và kế hoạch của cuốn sách

Năm mặt Riemann xuất hiện xuyên suốt cuốn sách này. Mặt thứ nhất là mặt cầu Riemann $\mathbb{P}^1$ của Mục 1.3, có giống $0$. Mặt thứ hai là một hình xuyến $\mathbb{C}/\Lambda$, có giống $1$. Mặt thứ ba là mặt của $y^2 = x^5 - 1$, tức mặt của hàm $\sqrt{x^5 - 1}$ được đóng lại tại vô cùng, có giống $2$. Mặt thứ tư là đường bậc bốn Klein $x^3 y + y^3 z + z^3 x = 0$ trong mặt phẳng xạ ảnh, có giống $3$. Mặt thứ năm là họ các đường cong Fermat $x^d + y^d = z^d$, có giống $(d - 1)(d - 2)/2$. Mục 1.8 định nghĩa giống và tìm nó cho hai mặt đầu tiên. Chương 2 tìm giống của các mặt còn lại, bằng công thức Riemann-Hurwitz.

Phần I của cuốn sách, gồm Chương 1 và 2, dựng các mặt và các ánh xạ giữa chúng. Phần II, gồm các Chương 3 đến 6, nghiên cứu các dạng vi phân trên một mặt, chứng minh rằng một mặt compact có nhiều hàm phân hình, và chứng minh định lý Riemann-Roch. Phần III, gồm Chương 7 và 8, dựng đa tạp Jacobi của một mặt compact và chứng tỏ rằng mặt đó là một đường cong đại số. Phần IV, gồm Chương 9 và 10, chứng minh định lý đơn trị hóa và nghiên cứu các mặt là thương của đĩa.

::: check chk:rsurf-many-valued
1. Chứng tỏ rằng thác triển của $z^{1/3}$ một vòng quanh $0$ nhân nó với $e^{2 \pi i/3}$, và ba vòng đưa nó trở lại.
2. Mô tả mặt $\{ (z, w) : w^3 = z \}$, và chứng tỏ rằng $(z, w) \mapsto w$ là một phép đồng phôi lên $\mathbb{C}$.
3. Một đường đóng có điểm gốc $1$ quấn hai lần quanh $0$. Thác triển dọc đường đó tác động thế nào lên $\sqrt{z}$ và lên $\log z$?
:::
