---
title: "Các góc phần tư"
source: content/S10-integers-and-rational-numbers/11-coordinate-plane/02-quadrants.md
source_hash: "1ef32377"
translator: agent
reviewed_by: ""
---

Trên bản đồ thị trấn, trường học $(3, 2)$ nằm ở phía đông bắc tòa thị chính, và cái ao $(-2, -3)$ nằm ở phía tây nam. Hai con đường chia thị trấn thành bốn khu. Để biết khu của một chỗ, ta không cần địa chỉ chính xác của nó. Ta chỉ cần dấu của hai số của nó: đông hay tây, bắc hay nam.

::: definition def:quad-quadrant (Góc phần tư) {lean="none: the school name for the four open parts of the plane by the signs of the coordinates; in Mathlib each is a set of pairs given by the signs of p.1 and p.2"}
Hai trục chia mặt phẳng tọa độ thành bốn phần. Mỗi phần, không kể các điểm nằm trên các trục, là một **góc phần tư**. Các góc phần tư được đánh số I, II, III và IV. Góc phần tư I ở phía trên bên phải. Các số đi vòng quanh gốc tọa độ ngược chiều quay của kim đồng hồ: II ở phía trên bên trái, III ở phía dưới bên trái và IV ở phía dưới bên phải.
:::

@fig:quad-quadrants cho thấy bốn góc phần tư. Các chữ số La Mã là tên gọi thông thường. Khi nói, ta cũng nói “góc phần tư thứ nhất”, “góc phần tư thứ hai”, và cứ thế.

::: figure fig:quad-quadrants {fig=s10-quad-quadrants width=0.62}
Bốn góc phần tư và dấu của các tọa độ trong mỗi góc: I $(+, +)$, II $(-, +)$, III $(-, -)$, IV $(+, -)$. Các điểm $A(-3, 2)$ và $B(2, -1)$ nằm trong các góc phần tư II và IV. Điểm $C(3, 0)$ nằm trên trục $x$ và không thuộc góc phần tư nào.
:::

::: proposition prop:quad-signs (Dấu cho biết góc phần tư)
Cho $(a, b)$ là một điểm không nằm trên trục nào. Khi đó điểm nằm trong góc phần tư I khi $a > 0$ và $b > 0$, trong góc phần tư II khi $a < 0$ và $b > 0$, trong góc phần tư III khi $a < 0$ và $b < 0$, và trong góc phần tư IV khi $a > 0$ và $b < 0$. Một điểm có $a = 0$ hoặc $b = 0$ nằm trên một trục và không thuộc góc phần tư nào.
:::

::: proof
Trục $y$ là đường thẳng đứng gồm các điểm có tọa độ thứ nhất bằng 0. Các điểm ở bên phải nó có tọa độ thứ nhất dương, và các điểm ở bên trái nó có tọa độ thứ nhất âm. Trục $x$ là đường nằm ngang gồm các điểm có tọa độ thứ hai bằng 0. Các điểm ở phía trên nó có tọa độ thứ hai dương, và các điểm ở phía dưới nó có tọa độ thứ hai âm. Góc phần tư I là phần ở bên phải trục $y$ và phía trên trục $x$, nên các điểm của nó có $a > 0$ và $b > 0$. Ba góc phần tư còn lại suy ra tương tự từ vị trí của chúng. Một điểm có $a = 0$ nằm trên trục $y$, và một điểm có $b = 0$ nằm trên trục $x$. Các góc phần tư không chứa các trục, nên một điểm như vậy không thuộc góc phần tư nào.
:::

Mỗi điểm của mặt phẳng nằm ở đúng một trong sáu chỗ: một trong bốn góc phần tư, phần dương hoặc phần âm của một trục, hoặc gốc tọa độ. Trong chứng minh, mỗi số $a$ và $b$ là dương, âm hoặc bằng 0, nên có $3 \times 3 = 9$ trường hợp về dấu. Bốn trường hợp cho các góc phần tư, bốn trường hợp cho các nửa trục, và trường hợp $a = 0$, $b = 0$ cho gốc tọa độ.

::: example ex:quad-quadrant (Tìm góc phần tư)
1. $A(-3, 2)$: tọa độ thứ nhất âm và tọa độ thứ hai dương, nên $A$ nằm trong góc phần tư II.
2. $B(2, -1)$: dương, rồi âm, nên $B$ nằm trong góc phần tư IV.
3. $(-0.5, -7)$: cả hai đều âm, nên điểm nằm trong góc phần tư III.
4. $(\tfrac{1}{3}, 100)$: cả hai đều dương, nên điểm nằm trong góc phần tư I. Nó ở gần trục $y$ nhưng không nằm trên trục đó.
:::

::: example ex:quad-quadrant-non (Một ví dụ sai)
Tom nói rằng điểm $C(3, 0)$ nằm trong góc phần tư I, vì 3 là số dương và 0 “không âm”. Nhưng 0 không dương cũng không âm. Điểm $C$ nằm trên trục $x$, trên đường ranh giới giữa góc phần tư I và góc phần tư IV. Nó không thuộc góc phần tư nào.
:::

## Cách làm: tìm góc phần tư

::: example ex:quad-method-quadrant (Xác định góc phần tư từng bước)
Điểm $P(-1.2, -0.4)$ nằm trong góc phần tư nào?

Bước 1. Kiểm tra xem có số 0 không. Không tọa độ nào bằng 0, nên $P$ không nằm trên trục.

Bước 2. Viết dấu của tọa độ thứ nhất: $-1.2 < 0$, nên dấu là $-$. Điểm nằm bên trái trục $y$.

Bước 3. Viết dấu của tọa độ thứ hai: $-0.4 < 0$, nên dấu là $-$. Điểm nằm phía dưới trục $x$.

Bước 4. So cặp dấu $(-, -)$ với danh sách: I $(+, +)$, II $(-, +)$, III $(-, -)$, IV $(+, -)$. Vậy $P$ nằm trong góc phần tư III.
:::

Cách làm này cũng dùng được theo chiều ngược lại. Nếu một điểm nằm trong góc phần tư IV và tọa độ thứ nhất của nó là 5, thì tọa độ thứ hai của nó là số âm. Nó có thể là $-1$, $-\tfrac{1}{2}$ hoặc $-100$, nhưng không thể là 0 hay 2.

::: pitfall pit:quad-turn (Thứ tự của các góc phần tư)
Các góc phần tư được đánh số vòng quanh gốc tọa độ ngược chiều kim đồng hồ, bắt đầu từ phía trên bên phải. Chúng không được đánh số như các dòng của một cuốn sách, từ trái sang phải rồi xuống dưới. Theo thứ tự sai đó, phần dưới bên trái tình cờ vẫn là góc phần tư III, nhưng phần trên bên trái lại là góc phần tư I. Hãy nhớ rằng góc phần tư I là góc mà cả hai tọa độ đều dương.
:::

::: check chk:quad-quadrants
1. Gọi tên góc phần tư của $(5, -2)$, $(-5, -2)$ và $(-5, 2)$.
2. Trong những góc phần tư nào thì tọa độ thứ nhất là số âm?
3. Điểm $(0, -4)$ nằm ở đâu?
4. Một điểm nằm trong góc phần tư II và tọa độ thứ hai của nó là 6. Hãy cho hai giá trị có thể có của tọa độ thứ nhất.
:::
