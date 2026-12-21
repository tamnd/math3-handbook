---
title: "Đường đẳng khuynh không và các miền"
source: content/N4-ordinary-differential-equations/11-phase-plane/02-phpl-nullclines.md
source_hash: "7aebbf5c"
translator: agent
reviewed_by: ""
---

Các điểm cân bằng và loại của chúng mô tả chân dung pha gần một vài điểm. Các đường đẳng khuynh không mô tả nó ở mọi nơi, ở một mức thô: chúng cắt mặt phẳng thành các miền, và trong mỗi miền trường hướng vào một góc phần tư cố định. Thường thì điều này đủ để quyết định mỗi quỹ đạo đi về đâu.

::: definition def:phpl-nullcline (Đường đẳng khuynh không)
**Đường đẳng khuynh không** của $x'$ đối với hệ @eq:phpl-system là tập $\{ f = 0 \}$, và đường đẳng khuynh không của $y'$ là tập $\{ g = 0 \}$.
:::

::: lean def:phpl-nullcline
:::

Các điểm cân bằng là những điểm mà hai đường đẳng khuynh không gặp nhau. Trên đường đẳng khuynh không của $x'$, trường $(0, g)$ thẳng đứng, và trên đường đẳng khuynh không của $y'$, nó nằm ngang. Chương 1 đã dùng cùng ý tưởng này cho một phương trình, ở đó đường đẳng tà có hệ số góc $0$ là đường cong trên đó các nghiệm nằm ngang.

Cho $U$ là tập các điểm của $W$ không nằm trên đường đẳng khuynh không nào. Nó là tập mở, và trên mỗi thành phần liên thông $R$ của $U$ các hàm $f$ và $g$ không có không điểm. Theo định lý giá trị trung gian dọc theo các đường đi trong $R$, mỗi hàm giữ một dấu trên $R$. Vậy trong $R$ trường hướng vào một góc phần tư mở: lên trên sang phải nơi $f > 0$ và $g > 0$, lên trên sang trái nơi $f < 0$ và $g > 0$, và tương tự. Dọc theo mỗi quỹ đạo trong $R$, cả hai tọa độ đều đơn điệu.

::: proposition prop:phpl-monotone (Các quỹ đạo bị chặn trong một miền thì hội tụ)
Cho $R$ là một thành phần liên thông của $U$, và cho $\mathbf{x}$ là một nghiệm của @eq:phpl-system có $\mathbf{x}(t) \in R$ với mọi $t \ge t_0$ và có quỹ đạo bị chặn. Khi đó $\mathbf{x}(t)$ hội tụ tới một điểm $\mathbf{p}$ của bao đóng của $R$ khi $t \to \infty$. Nếu $\mathbf{p} \in W$, thì $\mathbf{p}$ là một điểm cân bằng.
:::

::: proof
Cả hai tọa độ của $\mathbf{x}(t)$ đều đơn điệu với $t \ge t_0$ và bị chặn, nên chúng hội tụ, và $\mathbf{x}(t) \to \mathbf{p}$ trong bao đóng của $R$. Cho $\mathbf{p} \in W$ và giả sử $f(\mathbf{p}) = c \ne 0$. Theo tính liên tục, $|f(\mathbf{x}(t)) - c| < |c|/2$ với mọi $t$ đủ lớn, và khi đó
$$ \big| x(t + 1) - x(t) \big| = \Big| \int_t^{t + 1} f(\mathbf{x}(s)) \, ds \Big| \ge \frac{|c|}{2} , $$
điều này mâu thuẫn với sự hội tụ của $x(t)$. Vậy $f(\mathbf{p}) = 0$, và tương tự $g(\mathbf{p}) = 0$.
:::

Cùng lập luận đó cho thấy một sự kiện tổng quát mà ta dùng thường xuyên: nếu một nghiệm hội tụ tới một điểm của $W$ khi $t \to \infty$, thì điểm đó là một điểm cân bằng.

## Các loài cạnh tranh

Chương 9 nghiên cứu hai loài cạnh tranh cùng một nguồn thức ăn,
$$ x' = x (3 - x - 2y) , \qquad y' = y (2 - x - y) , $$ {#eq:phpl-competition}
trên góc phần tư đóng $x, y \ge 0$. Các trục là bất biến: nếu $x = 0$ tại một thời điểm, thì $x = 0$ với mọi thời điểm, theo tính duy nhất. Vậy góc phần tư mở cũng bất biến. Các điểm cân bằng là $(0, 0)$, $(3, 0)$, $(0, 2)$ và $(1, 1)$. Các ma trận Jacobi cho một điểm nút không ổn định tại $(0, 0)$, các điểm nút ổn định tại $(3, 0)$ và $(0, 2)$, và một điểm yên ngựa tại $(1, 1)$ với các trị riêng $-1 \pm \sqrt{2}$.

::: example ex:phpl-competition (Các đường đẳng khuynh không quyết định loài thắng)
Trong góc phần tư mở, đường đẳng khuynh không của $x'$ là đường thẳng $x + 2y = 3$ và của $y'$ là đường thẳng $x + y = 2$. Chúng gặp nhau tại $(1, 1)$ và cắt góc phần tư thành bốn miền, như trong @fig:phpl-nullclines. Phía dưới cả hai đường thẳng trường hướng lên trên sang phải, và phía trên cả hai đường thẳng trường hướng xuống dưới sang trái.

Xét miền $L$ giữa hai đường thẳng ở bên trái $(1, 1)$, nơi $x + 2y > 3$ và $x + y < 2$. Trong $L$ ta có $x' < 0$ và $y' > 0$. Trên cạnh $x + 2y = 3$ với $0 < x < 1$, trường thẳng đứng với $y' > 0$. Đi lên làm tăng $x + 2y$, nên trường hướng vào $L$. Trên cạnh $x + y = 2$ với $0 < x < 1$, trường nằm ngang với $x' = x(x - 1) < 0$. Đi sang trái làm giảm $x + y$, nên trường lại hướng vào $L$. Do đó một quỹ đạo trong $L$ không bao giờ rời khỏi $L$: tại thời điểm rời đi đầu tiên, nó sẽ nằm trên một cạnh mà trường hướng vào trong, và ngay trước thời điểm đó nó sẽ ở ngoài $L$. Quỹ đạo bị chặn, nên theo @prop:phpl-monotone nó hội tụ tới một điểm cân bằng trong bao đóng của $L$. Đó là $(1, 1)$ và $(0, 2)$. Vì $x(t)$ giảm ngặt từ một giá trị dưới $1$, giới hạn là $(0, 2)$. Tương tự, mọi quỹ đạo trong miền bên phải $(1, 1)$ dần tới $(3, 0)$.

Một quỹ đạo trong miền dưới đi lên trên sang phải. Nó đi vào $L$ hoặc miền bên phải, hoặc nó ở lại trong miền dưới với mọi $t \ge 0$. Trong trường hợp cuối, nó hội tụ tới một điểm cân bằng theo @prop:phpl-monotone, và vì cả hai tọa độ đều tăng, giới hạn là $(1, 1)$. Một quỹ đạo trong miền trên đi xuống dưới sang trái và kết thúc theo cùng ba cách đó, hoặc nó dần tới một điểm nút từ bên trong miền trên. Vậy mọi quỹ đạo trong góc phần tư mở dần tới $(3, 0)$, tới $(0, 2)$ hoặc tới điểm yên ngựa $(1, 1)$. Các quỹ đạo dần tới $(1, 1)$ là hai đường phân lưu đi vào điểm yên ngựa. Cùng nhau chúng tạo thành một đường cong chia đôi góc phần tư mở: phía trên nó loài $y$ thắng và loài $x$ bị tuyệt chủng, phía dưới nó loài $x$ thắng.
:::

::: figure fig:phpl-nullclines {fig=n4-phpl-nullclines width=1.0}
Đường đẳng khuynh không $x + 2y = 3$ của $x'$ (nét đứt) và $x + y = 2$ của $y'$ (nét chấm) cho các loài cạnh tranh @eq:phpl-competition, với các mũi tên chỉ hướng của trường trong mỗi miền trong bốn miền. Các quỹ đạo màu xám chạy tới các điểm nút $(3, 0)$ và $(0, 2)$. Các đường phân lưu đi vào điểm yên ngựa $(1, 1)$ (màu nhấn) chia góc phần tư giữa hai điểm nút đó.
:::

Phép phân tích không dùng con số nào ngoài các điểm cân bằng và các dấu. Nó không cho biết các quỹ đạo chuyển động nhanh đến đâu hay đường phân lưu nằm chính xác ở đâu. Một chương trình tìm ra đường phân lưu, như trong @pit:phpl-grid-misses.

::: check chk:phpl-nullclines
1. Tìm các đường đẳng khuynh không của $x' = y - x^2$, $y' = x - 2$ và giao điểm của chúng.
2. Trong @ex:phpl-competition, trong miền phía trên cả hai đường thẳng trường hướng theo chiều nào?
3. Một nghiệm hội tụ tới $(2, 5)$ khi $t \to \infty$. $\mathbf{f}(2, 5)$ bằng bao nhiêu?
:::
