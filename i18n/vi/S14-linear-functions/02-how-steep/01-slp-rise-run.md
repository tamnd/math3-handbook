---
title: Độ dời dọc và độ dời ngang
source: content/S14-linear-functions/02-how-steep/01-slp-rise-run.md
source_hash: "4bc44b01"
translator: agent
reviewed_by: ""
---

Một con kiến bò trên một lưới từ điểm $P = (1, 2)$ đến điểm $Q = (5, 4)$. Ta có thể mô tả chuyến đi của nó thành hai phần. Trước hết nó đi 4 đơn vị sang phải, từ tọa độ thứ nhất 1 đến tọa độ thứ nhất 5. Sau đó nó đi 2 đơn vị lên trên, từ tọa độ thứ hai 2 đến tọa độ thứ hai 4. @fig:slp-rise-run cho thấy hai phần này là hai cạnh góc vuông của một tam giác vuông nằm dưới đoạn thẳng $PQ$.

::: figure fig:slp-rise-run {fig=s14-slp-rise-run width=0.6}
Từ $P = (1, 2)$ đến $Q = (5, 4)$. Cạnh góc vuông nằm ngang của tam giác tô màu là độ dời ngang, bằng 4. Cạnh góc vuông thẳng đứng là độ dời dọc, bằng 2. Hệ số góc từ $P$ đến $Q$ là $2 \div 4 = \tfrac{1}{2}$.
:::

Con kiến lên cao 2 đơn vị khi đi ngang 4 đơn vị, nên nó lên cao $\tfrac{1}{2}$ đơn vị với mỗi đơn vị theo chiều ngang. Như với các đường dốc ở đầu chương, [[unit-rate|tỉ suất đơn vị]] này đo độ dốc của đường đi. Trong mục này, ta đặt tên cho ba con số đó.

## Độ dời dọc, độ dời ngang và hệ số góc

Sự thay đổi theo chiều ngang và sự thay đổi lên trên là hiệu của các tọa độ. Ta cho phép chúng âm, để chúng cũng cho biết hướng đi.

::: definition def:slp-rise-run (Độ dời dọc và độ dời ngang) {lean="none: the school names for the differences of the coordinates of two points; Mathlib writes them as q.1 - p.1 and q.2 - p.2"}
Cho $P = (x_1, y_1)$ và $Q = (x_2, y_2)$ là hai điểm của mặt phẳng tọa độ. **Độ dời ngang** từ $P$ đến $Q$ là sự thay đổi của tọa độ thứ nhất, $x_2 - x_1$. **Độ dời dọc** từ $P$ đến $Q$ là sự thay đổi của tọa độ thứ hai, $y_2 - y_1$.
:::

Các số nhỏ dưới các chữ cái là nhãn. Điểm $P$ có các tọa độ $x_1$ và $y_1$, và điểm $Q$ có các tọa độ $x_2$ và $y_2$. Ta đọc $x_1$ là “x một” và $x_2$ là “x hai”.

Độ dời ngang dương nghĩa là ta đi sang phải, và độ dời ngang âm nghĩa là ta đi sang trái. Độ dời dọc dương nghĩa là ta đi lên, và độ dời dọc âm nghĩa là ta đi xuống. Độ dời dọc bằng 0 nghĩa là hai điểm ở cùng một độ cao.

::: definition def:slp-slope (Hệ số góc giữa hai điểm) {lean="none: the quotient of the rise by the run; Mathlib has slope f a b for a function f, and the school form for two points is the same quotient"}
Cho $P = (x_1, y_1)$ và $Q = (x_2, y_2)$ là hai điểm với $x_1 \neq x_2$. **Hệ số góc** từ $P$ đến $Q$ là độ dời dọc chia cho độ dời ngang:
$$\text{hệ số góc} = \frac{\text{độ dời dọc}}{\text{độ dời ngang}} = \frac{y_2 - y_1}{x_2 - x_1}.$$
:::

Hệ số góc là độ dời dọc ứng với mỗi đơn vị độ dời ngang. Khi hệ số góc là $\tfrac{1}{2}$, đường đi lên cao $\tfrac{1}{2}$ đơn vị với mỗi đơn vị theo chiều ngang. Khi hệ số góc là $-3$, nó xuống thấp 3 đơn vị với mỗi đơn vị theo chiều ngang.

Ta cần $x_1 \neq x_2$, vì ta không thể chia cho 0. Khi hai điểm có cùng tọa độ thứ nhất, điểm này nằm thẳng phía trên điểm kia. Độ dời ngang bằng 0, và không có hệ số góc từ điểm này đến điểm kia.

::: example ex:slp-first (Hệ số góc từ tọa độ)
1. Từ $(1, 2)$ đến $(5, 4)$: độ dời ngang là $5 - 1 = 4$ và độ dời dọc là $4 - 2 = 2$. Hệ số góc là $\tfrac{2}{4} = \tfrac{1}{2}$.
2. Từ $(0, 3)$ đến $(2, -1)$: độ dời ngang là $2 - 0 = 2$ và độ dời dọc là $(-1) - 3 = -4$. Hệ số góc là $\tfrac{-4}{2} = -2$. Đường đi đi xuống về bên phải.
3. Từ $(-2, 5)$ đến $(4, 5)$: độ dời ngang là $4 - (-2) = 6$ và độ dời dọc là $5 - 5 = 0$. Hệ số góc là $\tfrac{0}{6} = 0$. Đường đi nằm ngang.
4. Từ $(3, -1)$ đến $(3, 6)$: độ dời ngang là $3 - 3 = 0$. Không có hệ số góc, vì đường đi đi thẳng lên trên.
:::

Trường hợp cuối là phản ví dụ của định nghĩa. Một đường đi thẳng lên trên là dốc nhất có thể, nhưng phép chia cho 0 không cho một số nào. Vì vậy ta nói rằng nó không có hệ số góc. Nói rằng hệ số góc của nó bằng 0 là sai. Hệ số góc 0 thuộc về đường đi nằm ngang ở trường hợp 3.

## Thứ tự của hai điểm

Ta có thể đi từ $P$ đến $Q$ hoặc từ $Q$ đến $P$. Độ dời ngang và độ dời dọc đổi dấu. Hệ số góc có thay đổi không?

::: proposition prop:slp-order (Thứ tự không quan trọng)
Cho $P$ và $Q$ là hai điểm có tọa độ thứ nhất khác nhau. Hệ số góc từ $P$ đến $Q$ bằng hệ số góc từ $Q$ đến $P$.
:::

::: proof
Cho $P = (x_1, y_1)$ và $Q = (x_2, y_2)$. Từ $Q$ đến $P$, độ dời ngang là $x_1 - x_2 = -(x_2 - x_1)$, và độ dời dọc là $y_1 - y_2 = -(y_2 - y_1)$. Vậy cả độ dời ngang và độ dời dọc đều là số đối của độ dời ngang và độ dời dọc từ $P$ đến $Q$. Khi ta chia một số cho một số, và đổi dấu cả hai số, thương không thay đổi: $\frac{-a}{-c} = \frac{a}{c}$. Vậy hai hệ số góc bằng nhau.
:::

Vậy ta có thể nói về hệ số góc giữa $P$ và $Q$, theo thứ tự nào cũng được. Trong @fig:slp-rise-run, con kiến bò ngược lại từ $Q$ về $P$: độ dời ngang là $-4$, độ dời dọc là $-2$, và hệ số góc vẫn là $\frac{-2}{-4} = \tfrac{1}{2}$. Hai dấu cho ta biết con kiến đi sang trái và đi xuống. Hệ số góc cho ta biết đường đi dốc đến mức nào, và điều đó không phụ thuộc vào hướng đi.

Điều ta không được làm là lấy các điểm theo một thứ tự ở tử số và theo thứ tự kia ở mẫu số. Thương $\frac{y_2 - y_1}{x_1 - x_2}$ có dấu sai. Hãy lấy cả hai hiệu từ cùng một điểm bắt đầu.

::: example ex:slp-method (Tìm hệ số góc từng bước)
Tìm hệ số góc giữa $A = (-3, 4)$ và $B = (5, -2)$.

Bước 1. Chọn điểm bắt đầu. Ta bắt đầu ở $A$, nên $x_1 = -3$, $y_1 = 4$, $x_2 = 5$ và $y_2 = -2$.

Bước 2. Tìm độ dời ngang: $x_2 - x_1 = 5 - (-3) = 8$.

Bước 3. Tìm độ dời dọc: $y_2 - y_1 = (-2) - 4 = -6$.

Bước 4. Chia và rút gọn: $\frac{-6}{8} = -\tfrac{3}{4}$.

Bước 5. Kiểm tra với thứ tự kia. Từ $B$ đến $A$, độ dời ngang là $(-3) - 5 = -8$ và độ dời dọc là $4 - (-2) = 6$. Hệ số góc là $\frac{6}{-8} = -\tfrac{3}{4}$. Hai đáp số khớp nhau. Đường đi từ $A$ đến $B$ xuống thấp $\tfrac{3}{4}$ đơn vị với mỗi đơn vị theo chiều ngang.
:::

## Trở lại với các đường dốc

Giờ ta có thể so sánh hai đường dốc ở phần mở đầu bằng các từ mới. Đặt chân của mỗi đường dốc ở gốc tọa độ. Đường dốc A đi từ $(0, 0)$ đến $(5, 2)$, nên độ dời ngang của nó là 5, độ dời dọc là 2, và hệ số góc là $\tfrac{2}{5}$. Đường dốc B đi từ $(0, 0)$ đến $(8, 3)$, nên hệ số góc của nó là $\tfrac{3}{8}$.

Để so sánh hai phân số, ta viết chúng với mẫu số chung 40: $\tfrac{2}{5} = \tfrac{16}{40}$ và $\tfrac{3}{8} = \tfrac{15}{40}$. Vậy đường dốc A có hệ số góc lớn hơn. Nó dốc hơn, một chút. Ở nhiều nước, một đường dốc cho xe lăn phải có hệ số góc nhiều nhất là $\tfrac{1}{12}$. Cả hai đường dốc đều quá dốc so với quy định đó. Một đường dốc có hệ số góc $\tfrac{1}{12}$ lên cao 2 m cần độ dời ngang 24 m.

Trong đời sống, độ dốc của một con đường thường được cho bằng phần trăm. Một biển báo ghi 8 % nghĩa là con đường lên cao 8 m với mỗi 100 m theo chiều ngang, tức là hệ số góc $\tfrac{8}{100} = 0.08$. Một đường dốc có hệ số góc $\tfrac{1}{12}$ có độ dốc khoảng 8 %.

::: pitfall pit:slp-swap (Độ dời ngang chia cho độ dời dọc)
Mai tìm hệ số góc từ $(1, 2)$ đến $(5, 4)$ là $\frac{5 - 1}{4 - 2} = 2$. Bạn ấy đã chia độ dời ngang cho độ dời dọc. Con số của bạn ấy nói rằng đường đi sang ngang 2 với mỗi đơn vị đi lên, đó là một điều khác. Hệ số góc luôn có sự thay đổi của tọa độ thứ hai ở tử số: lên và xuống ở trên, sang ngang ở dưới. Một cách thử nhanh là so sánh với hệ số góc 1. Đường đi trong @fig:slp-rise-run ít dốc hơn một đường đi có hệ số góc 1, nên hệ số góc của nó phải nhỏ hơn 1.
:::

::: check chk:slp-rise-run
1. Tìm độ dời ngang, độ dời dọc và hệ số góc từ $(2, 1)$ đến $(6, 9)$.
2. Tìm hệ số góc giữa $(-1, 3)$ và $(3, -5)$. Sau đó tìm lại với hai điểm theo thứ tự kia.
3. Giữa hai điểm nào trong các điểm sau thì không có hệ số góc: $(4, 2)$, $(4, -7)$, $(0, 2)$? Giữa hai điểm nào thì hệ số góc bằng 0?
4. Một con đường lên cao 30 m trên 400 m theo chiều ngang. Tìm hệ số góc của nó dưới dạng phân số và dưới dạng phần trăm.
:::
