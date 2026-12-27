---
title: Tổ hợp tuyến tính và bao tuyến tính
source: content/A1-linear-algebra/01-vectors/03-linear-combinations.md
source_hash: "19f753a6"
translator: agent
reviewed_by: ""
---

Trở lại với robot ở phần mở đầu chương. Nó có thể đi bước $\mathbf{u} = (2, 1)$ và bước $\mathbf{v} = (1, 3)$, bao nhiêu lần tùy ý. Sau $a$ bước $\mathbf{u}$ và $b$ bước $\mathbf{v}$, nó đứng tại $a\mathbf{u} + b\mathbf{v}$. Vậy câu hỏi là có tồn tại các số $a$ và $b$ thỏa mãn
$$ a(2, 1) + b(1, 3) = (8, 9). $$
So sánh các thành phần: $2a + b = 8$ và $a + 3b = 9$. Phương trình thứ nhất cho $b = 8 - 2a$; thay vào phương trình thứ hai ta được $a + 24 - 6a = 9$, nên $a = 3$ và $b = 2$. Robot đến được đó bằng ba bước $\mathbf{u}$ và hai bước $\mathbf{v}$, theo thứ tự bất kỳ. @fig:grid-of-combinations vẽ một lộ trình.

::: figure fig:grid-of-combinations {fig=a1-grid-of-combinations width=0.7}
Các điểm $a\mathbf{u} + b\mathbf{v}$ với $a$ và $b$ là số nguyên, cho $\mathbf{u} = (2, 1)$ và $\mathbf{v} = (1, 3)$. Chúng tạo thành một lưới xiên. Lộ trình $\mathbf{u}, \mathbf{u}, \mathbf{u}, \mathbf{v}, \mathbf{v}$ kết thúc tại $3\mathbf{u} + 2\mathbf{v} = (8, 9)$.
:::

::: definition def:linear-combination (Tổ hợp tuyến tính)
Cho $\mathbf{v}_1, \dots, \mathbf{v}_k$ là các vectơ trong $\mathbb{R}^n$. Một **tổ hợp tuyến tính** của $\mathbf{v}_1, \dots, \mathbf{v}_k$ là một vectơ
$$ c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \dots + c_k\mathbf{v}_k $$
với $c_1, \dots, c_k$ là các số thực. Các số $c_i$ là các [hệ số]{.idx} của tổ hợp.
:::

::: lean def:linear-combination
:::

Robot đã dùng các số tự nhiên làm hệ số. Định nghĩa cho phép mọi số thực: nửa bước, hay một bước đi lùi. Với hệ số thực, robot đến được mọi điểm của mặt phẳng. Để đến $(x, y)$, nó cần
$$ 2a + b = x, \qquad a + 3b = y, $$
và các bước biến đổi như trên cho
$$ a = \frac{3x - y}{5}, \qquad b = \frac{2y - x}{5}. $$
Thay ngược lại để kiểm tra: $2a + b = (6x - 2y + 2y - x)/5 = x$ và $a + 3b = (3x - y + 6y - 3x)/5 = y$. Nếu chỉ dùng hệ số là số tự nhiên, robot không đến được $(1, 0)$: tại đó $a = \tfrac35$ và $b = -\tfrac15$, và đây là cặp hệ số duy nhất thỏa mãn.

::: definition def:span (Bao tuyến tính)
Cho $\mathbf{v}_1, \dots, \mathbf{v}_k$ là các vectơ trong $\mathbb{R}^n$. **Bao tuyến tính** của chúng là [[set>]] mọi tổ hợp tuyến tính của chúng:
$$ \operatorname{span}(\mathbf{v}_1, \dots, \mathbf{v}_k) = \{\, c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k : c_1, \dots, c_k \in \mathbb{R} \,\}. $$
:::

Trong Lean, bao tuyến tính là tập hợp các vectơ $\mathbf{x}$ sao cho có một danh sách số $c$ cho tổ hợp bằng $\mathbf{x}$:

::: lean def:span
:::

Phép tính ở trên chứng tỏ $\operatorname{span}((2, 1), (1, 3)) = \mathbb{R}^2$.

::: example ex:span-of-one-vector (Bao tuyến tính của một vectơ)
Bao tuyến tính của một vectơ $\mathbf{v}$ là tập hợp các bội $c\mathbf{v}$ của nó. Nếu $\mathbf{v} \neq \mathbf{0}$ thì đó là đường thẳng qua gốc tọa độ theo hướng của $\mathbf{v}$, như trên @fig:scalar-multiples. Bao tuyến tính của $\mathbf{0}$ là tập $\{\mathbf{0}\}$ chỉ có một điểm.
:::

Trong $\mathbb{R}^3$ có chỗ cho hướng thứ ba. Lấy $\mathbf{w}_1 = (1, 0, 1)$ và $\mathbf{w}_2 = (0, 1, 1)$. Một tổ hợp có dạng $a\mathbf{w}_1 + b\mathbf{w}_2 = (a, b, a + b)$: thành phần thứ ba bằng tổng hai thành phần đầu. Vậy bao tuyến tính là mặt phẳng $x + y - z = 0$, được vẽ trên @fig:span-line-plane.

::: figure fig:span-line-plane {fig=a1-span-line-plane width=0.95}
Bao tuyến tính trong $\mathbb{R}^3$. Ở (a), các bội của $\mathbf{w}_1 = (1, 0, 1)$ lấp đầy một đường thẳng qua gốc tọa độ. Ở (b), các tổ hợp của $\mathbf{w}_1$ và $\mathbf{w}_2 = (0, 1, 1)$ lấp đầy mặt phẳng $x + y - z = 0$; đường chéo của hình bình hành là $\mathbf{w}_1 + \mathbf{w}_2$.
:::

::: example ex:three-vectors (Vectơ thứ ba, nằm trong mặt phẳng hoặc ra ngoài nó)
Thêm $\mathbf{w}_3 = (1, 1, 2)$. Vì $\mathbf{w}_3 = \mathbf{w}_1 + \mathbf{w}_2$, mỗi tổ hợp của $\mathbf{w}_1, \mathbf{w}_2, \mathbf{w}_3$ là một tổ hợp của riêng $\mathbf{w}_1$ và $\mathbf{w}_2$:
$$ a\mathbf{w}_1 + b\mathbf{w}_2 + c\mathbf{w}_3 = (a + c)\mathbf{w}_1 + (b + c)\mathbf{w}_2 . $$
Bao tuyến tính vẫn là mặt phẳng đó. Bây giờ thêm $\mathbf{e}_3 = (0, 0, 1)$ thay cho $\mathbf{w}_3$. Các thành phần của nó cho $0 + 0 - 1 \neq 0$, nên nó nằm ngoài mặt phẳng, và lúc này mọi vectơ của $\mathbb{R}^3$ đều là một tổ hợp:
$$ (x, y, z) = x\mathbf{w}_1 + y\mathbf{w}_2 + (z - x - y)\mathbf{e}_3 . $$
Vậy $\operatorname{span}(\mathbf{w}_1, \mathbf{w}_2, \mathbf{e}_3) = \mathbb{R}^3$. @fig:three-vectors vẽ hai trường hợp này.
:::

::: figure fig:three-vectors {fig=a1-three-vectors width=0.8}
Vectơ thứ ba. Ở (a), vectơ $\mathbf{w}_3 = (1, 1, 2)$ là đường chéo của hình bình hành dựng trên $\mathbf{w}_1$ và $\mathbf{w}_2$, nên nó nằm trong mặt phẳng của chúng và không thêm gì vào bao tuyến tính của chúng. Ở (b), vectơ $\mathbf{e}_3 = (0, 0, 1)$ rời khỏi mặt phẳng; đoạn nét đứt hạ từ ngọn của nó xuống mặt phẳng.
:::

Các vectơ $\mathbf{e}_1 = (1, 0, 0)$, $\mathbf{e}_2 = (0, 1, 0)$, $\mathbf{e}_3 = (0, 0, 1)$ là [các vectơ đơn vị chính tắc]{.idx} của $\mathbb{R}^3$, và $(x, y, z) = x\mathbf{e}_1 + y\mathbf{e}_2 + z\mathbf{e}_3$. Trong $\mathbb{R}^n$, vectơ $\mathbf{e}_i$ có thành phần thứ $i$ bằng 1 và mọi thành phần khác bằng 0.

Không phải cặp vectơ nào trong $\mathbb{R}^2$ cũng sinh ra mặt phẳng. Hai vectơ $(1, 2)$ và $(2, 4)$ cùng nằm trên đường thẳng $y = 2x$, và mọi tổ hợp $a(1, 2) + b(2, 4) = (a + 2b)(1, 2)$ cũng vậy. Bao tuyến tính của chúng là đường thẳng đó, và $(8, 9)$ không thuộc nó, vì $9 \neq 2 \cdot 8$.

## Bao tuyến tính chứa những gì

Bao tuyến tính là đóng: bạn không thể ra khỏi nó bằng phép cộng và phép nhân với số. Chương 4 biến tính chất này thành định nghĩa của không gian con.

::: proposition prop:span-closed (Bao tuyến tính đóng với phép cộng và phép nhân với số)
Cho $S = \operatorname{span}(\mathbf{v}_1, \dots, \mathbf{v}_k)$ với các vectơ $\mathbf{v}_1, \dots, \mathbf{v}_k$ trong $\mathbb{R}^n$. Khi đó:

1. $S$ chứa $\mathbf{0}$ và mọi $\mathbf{v}_i$;
2. nếu $\mathbf{x}$ và $\mathbf{y}$ thuộc $S$ thì $\mathbf{x} + \mathbf{y}$ thuộc $S$;
3. nếu $\mathbf{x}$ thuộc $S$ và $c$ là một số thực thì $c\mathbf{x}$ thuộc $S$.
:::

::: proof
Với phần 1, lấy mọi hệ số bằng 0 thì được $\mathbf{0}$, và lấy hệ số 1 cho $\mathbf{v}_i$, hệ số 0 cho các vectơ còn lại thì được $\mathbf{v}_i$. Với phần 2, viết $\mathbf{x} = a_1\mathbf{v}_1 + \dots + a_k\mathbf{v}_k$ và $\mathbf{y} = b_1\mathbf{v}_1 + \dots + b_k\mathbf{v}_k$. Theo các quy tắc của @prop:vector-arithmetic,
$$ \mathbf{x} + \mathbf{y} = (a_1 + b_1)\mathbf{v}_1 + \dots + (a_k + b_k)\mathbf{v}_k , $$
đây là một tổ hợp tuyến tính, nên nó thuộc $S$. Với phần 3, cũng các quy tắc đó cho $c\mathbf{x} = (c a_1)\mathbf{v}_1 + \dots + (c a_k)\mathbf{v}_k$, và vectơ này thuộc $S$.
:::

::: lean prop:span-closed
:::

@ex:three-vectors cho thấy trường hợp đầu tiên của một câu hỏi sẽ trở lại ở nhiều chương. Vectơ $\mathbf{w}_3$ là một tổ hợp của $\mathbf{w}_1$ và $\mathbf{w}_2$, nên nó không thêm hướng mới nào; $\mathbf{e}_3$ thì không phải, nên nó thêm một hướng. Chương 5 đặt tên cho tính chất này là [[linear-independence>|độc lập tuyến tính]] và phát biểu nó một cách chính xác. Chương 2 đưa ra một phương pháp quyết định một vectơ có thuộc bao tuyến tính của một danh sách vectơ bất kỳ hay không. Đó chính là phép khử mà ta đã làm bằng tay cho robot.

::: pitfall
Bao tuyến tính của hai vectơ không phải lúc nào cũng là một mặt phẳng. Nếu một vectơ là bội của vectơ kia thì bao tuyến tính là một đường thẳng, và nếu cả hai đều là $\mathbf{0}$ thì nó chỉ là một điểm $\mathbf{0}$. Hãy kiểm tra xem có vectơ nào là bội của vectơ kia không trước khi nói “mặt phẳng”.
:::

::: pitfall
Bao tuyến tính luôn chứa $\mathbf{0}$. Vì vậy một đường thẳng hay mặt phẳng không đi qua gốc tọa độ, chẳng hạn $x + y = 1$, không là bao tuyến tính của bất kỳ vectơ nào.
:::

::: check chk:linear-combinations
1. Viết $(5, 5)$ thành tổ hợp tuyến tính của $(2, 1)$ và $(1, 3)$.
2. $(1, 1, 1)$ có thuộc $\operatorname{span}((1, 0, 1), (0, 1, 1))$ không?
3. Mô tả $\operatorname{span}((1, -1), (-3, 3))$.
:::
