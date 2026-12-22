---
title: "Các quy tắc và tiên đề về đường tròn"
source: content/S16-euclidean-geometry/11-constructions/01-cns-rules.md
source_hash: "fea88fa6"
translator: agent
reviewed_by: ""
---

## Các dụng cụ được phép làm gì

S12, Chương 3, đã định nghĩa một phép dựng hình bằng thước thẳng và compa. Ta nhắc lại các quy tắc ở đây, vì trong chương này chúng là chính xác. Lúc bắt đầu, một số điểm được cho trước. Sau đó, mỗi bước làm một trong các việc sau:

1. vẽ đường thẳng đi qua hai điểm mà ta đã có (thước không có vạch chia, nên nó chỉ vẽ đường thẳng);
2. vẽ đường tròn có tâm là một điểm ta đã có và bán kính bằng khoảng cách giữa hai điểm ta đã có;
3. đánh dấu một điểm là giao điểm của hai trong các đường thẳng và đường tròn đã vẽ.

Chỉ các điểm ở bước 3 là các điểm mới mà ta có thể dùng về sau. Ta cũng có thể chọn một điểm “tùy ý” trên một đường thẳng hoặc đường tròn, hoặc trong mặt phẳng, khi kết quả không phụ thuộc vào cách chọn. Một phép dựng hình kết thúc sau hữu hạn bước. Dựng một hình là đưa ra các bước như vậy, rồi chứng minh rằng kết quả có tính chất cần có.

Quy tắc thứ hai cho phép compa mang một độ dài từ chỗ này sang chỗ khác. Tiên đề thứ ba của Euclid chỉ vẽ một đường tròn có tâm cho trước đi qua một điểm cho trước. Người đọc thường nói rằng compa của ông “sụp lại” khi rời khỏi mặt giấy [@joyce1996i2]. Mệnh đề thứ hai của ông chỉ ra rằng những chiếc compa sụp như vậy vẫn mang được một độ dài, nên hai bộ quy tắc dựng được cùng các điểm. Ta dùng quy tắc hiện đại.

Bước 3 ẩn chứa một câu hỏi: khi nào hai đường tròn cắt nhau? Với một đường thẳng và một đường tròn, Chương 8 đã cho câu trả lời bằng định lý Pythagore. Một đường thẳng cách tâm của một đường tròn bán kính $r$ một khoảng $d$ cắt đường tròn tại hai điểm khi $d < r$ (@prop:cir-line-distance). Đặc biệt, một đường thẳng đi qua một điểm nằm trong đường tròn cắt đường tròn tại hai điểm. Với hai đường tròn, ta lấy câu trả lời làm tiên đề.

## Tiên đề về đường tròn

::: definition def:cns-axiom-circles (Tiên đề 8: hai đường tròn)
Cho hai đường tròn có tâm $A$ và $B$ và bán kính $r$ và $s$, và đặt $d = AB$. Nếu
$$ |r - s| < d < r + s , $$
thì hai đường tròn có một điểm chung ở mỗi phía của đường thẳng $AB$.
:::

Điều kiện này nói rằng ba số $d$, $r$ và $s$ thỏa mãn bất đẳng thức tam giác: mỗi số nhỏ hơn tổng của hai số kia. Thật vậy, $|r - s| < d$ nghĩa là $r < s + d$ và $s < r + d$. @fig:cns-two-circles cho thấy tiên đề và hai cách mà nó có thể không áp dụng được.

::: figure fig:cns-two-circles {fig=s16-cns-two-circles width=0.95}
Hai đường tròn có tâm $A$ và $B$, bán kính $r$ và $s$, và $d = AB$. (a) Hai đường tròn ở quá xa nhau: $d > r + s$. (b) Ở đây $|r - s| < d < r + s$, và tiên đề cho các điểm chung $P$ và $Q$, mỗi điểm ở một phía của $AB$. (c) Một đường tròn nằm trong đường tròn kia: $d < |r - s|$.
:::

::: proposition prop:cns-two-circles (Khi nào hai đường tròn cắt nhau)
Cho hai đường tròn có tâm $A \ne B$, bán kính $r$ và $s$, và đặt $d = AB$.

(a) Nếu $|r - s| < d < r + s$ thì hai đường tròn có đúng hai điểm chung, mỗi điểm ở một phía của đường thẳng $AB$.

(b) Nếu $d > r + s$ hoặc $d < |r - s|$ thì hai đường tròn không có điểm chung.
:::

::: proof
(a) Theo tiên đề, có ít nhất một điểm chung ở mỗi phía của $AB$. Giả sử $P$ và $Q$ là hai điểm chung nằm cùng phía. Hai tam giác $ABP$ và $ABQ$ có $AP = AQ = r$, $BP = BQ = s$ và cạnh chung $AB$, nên theo trường hợp c.c.c (@thm:cgr-sss), $\angle BAP = \angle BAQ$. Hai tia $AP$ và $AQ$ nằm cùng phía đối với đường thẳng $AB$, nên theo tiên đề thước đo góc, chúng là cùng một tia. Trên tia này chỉ có một điểm cách $A$ một khoảng $r$, theo tiên đề thước thẳng. Vậy $P = Q$. Một điểm chung $X$ nằm trên đường thẳng $AB$ cũng không thể có. Đặt thước trên đường thẳng này với $A$ ở số 0 và $B$ ở số $d$. Khi đó $X$ ứng với một số $x$ với $|x| = r$ và $|x - d| = s$, và do đó $d = r + s$ hoặc $d = |r - s|$.

(b) Gọi $X$ là một điểm chung, sao cho $XA = r$ và $XB = s$. Nếu $X$ không nằm trên đường thẳng $AB$ thì bất đẳng thức tam giác và @cor:iso-difference trong tam giác $ABX$ cho $|r - s| < d < r + s$. Nếu $X$ nằm trên đường thẳng $AB$ thì thước cho $d = r + s$ hoặc $d = |r - s|$, như trong (a). Trong cả hai trường hợp, $|r - s| \le d \le r + s$, trái với giả thiết của (b). Vậy không có điểm chung nào.
:::

Trong các trường hợp $d = r + s$ và $d = |r - s|$, mà mệnh đề bỏ qua, hai đường tròn tiếp xúc nhau tại một điểm của đường thẳng $AB$ (@exr:cns-touching).

::: remark rem:cns-axiom-provable (Vì sao là một tiên đề?)
Euclid dùng việc hai đường tròn cắt nhau mà không nói một lời nào. Hệ tiên đề của Hilbert năm 1899 [@hilbert1902] không cho ra điều đó nếu không có thêm một tiên đề về tính liên tục [@greenberg2010]. Hệ tiên đề của chúng ta mạnh hơn, vì tiên đề thước thẳng đưa vào tất cả các số thực. Thật ra, với tiên đề thước thẳng, đường vuông góc và định lý Pythagore, Tiên đề 8 có thể chứng minh được, theo cách mà @prop:cir-line-distance đã được chứng minh cho một đường thẳng: @exr:cns-prove-axiom chỉ ra cách làm. Ta vẫn liệt kê nó là một tiên đề, để chương này bắt đầu từ cùng các quy tắc như các phép dựng hình của Euclid, và để các chứng minh phép dựng hình không phụ thuộc vào phép tính dài đó.
:::

## Mệnh đề đầu tiên của Euclid

Mệnh đề đầu tiên trong bộ *Cơ sở* của Euclid dựng một tam giác đều trên một đoạn thẳng cho trước, như ở @fig:cns-triangles (a).

::: proposition prop:cns-equilateral (Một tam giác đều trên một đoạn thẳng)
Cho $AB$ là một đoạn thẳng. Vẽ đường tròn tâm $A$ đi qua $B$ và đường tròn tâm $B$ đi qua $A$, và gọi $C$ là một điểm chung của hai đường tròn. Khi đó $ABC$ là một tam giác đều.
:::

::: figure fig:cns-triangles {fig=s16-cns-triangles width=0.85}
(a) Phép dựng hình đầu tiên của Euclid: hai đường tròn bán kính $AB$ cắt nhau tại $C$. (b) Một tam giác từ ba độ dài. Đường tròn tâm $B$ bán kính $c$ cắt đường tròn tâm $C$ bán kính $b$ tại $A$, và tại một điểm thứ hai $A'$ ở phía bên kia của $BC$.
:::

::: proof
Đặt $d = AB$. Cả hai đường tròn đều có bán kính $d$, và $|d - d| = 0 < d < 2d$. Vậy theo Tiên đề 8, chúng có một điểm chung $C$, ở phía nào của $AB$ cũng được, và $C$ không nằm trên đường thẳng $AB$ (@fig:cns-triangles (a)). Vì $C$ nằm trên đường tròn thứ nhất nên $AC = AB$. Vì nó nằm trên đường tròn thứ hai nên $BC = BA$. Vậy $AB = BC = CA$.
:::

::: pitfall pit:cns-euclid-gap (Lỗ hổng đầu tiên của Euclid)
Chứng minh của Euclid là chứng minh ở trên mà không có câu thứ hai. Ông lấy điểm $C$ từ hình vẽ. Một hình vẽ không thể chứng minh rằng hai đường tròn cắt nhau. Sau đây là một “mặt phẳng” trong đó chúng không cắt nhau: chỉ lấy các điểm $(x, y)$ có cả hai tọa độ là phân số, với khoảng cách thông thường. Các đường tròn bán kính 1 có tâm $(0, 0)$ và $(1, 0)$ lẽ ra cắt nhau tại $(\frac12, \frac{\sqrt3}{2})$, nhưng điểm này không thuộc mặt phẳng đó, vì $\frac{\sqrt3}{2}$ không phải là một phân số. Nhiều sự kiện về đường thẳng vẫn đúng trong mặt phẳng phân số này. Vậy một chứng minh rằng hai đường tròn cắt nhau phải dùng thêm một điều gì đó, và với chúng ta, đó là Tiên đề 8. Đừng đọc giao điểm từ hình vẽ: hãy nói tiên đề hoặc định lý nào cho ra nó.
:::

Cùng ý tưởng đó dựng được một tam giác từ ba độ dài cho trước. Chương 4 đã chứng minh rằng các cạnh của một tam giác thỏa mãn bất đẳng thức tam giác, và đã hứa rằng chiều đảo cần đến tiên đề về đường tròn. Đây là chiều đảo đó.

::: proposition prop:cns-sss-exists (Một tam giác từ ba cạnh)
Cho $a$, $b$ và $c$ là các số dương, mỗi số nhỏ hơn tổng của hai số kia. Cho $BC$ là một đoạn thẳng có độ dài $a$. Vẽ đường tròn tâm $B$ bán kính $c$, và đường tròn tâm $C$ bán kính $b$. Chúng cắt nhau tại một điểm $A$, và $ABC$ là một tam giác với $BC = a$, $CA = b$ và $AB = c$. Mọi tam giác có các cạnh này đều bằng $ABC$.
:::

::: proof
Điều kiện $b < a + c$ và $c < a + b$ cho $|b - c| < a$, và $a < b + c$ đã cho. Vậy với $d = BC = a$ và các bán kính $c$ và $b$, Tiên đề 8 cho một điểm chung $A$ không nằm trên đường thẳng $BC$ (@fig:cns-triangles (b)). Khi đó $AB = c$ và $AC = b$, và $A$, $B$, $C$ không thẳng hàng, nên $ABC$ là một tam giác có các cạnh cần có. Mọi tam giác khác có các cạnh $a$, $b$ và $c$ đều bằng nó theo trường hợp c.c.c.
:::

Nếu một trong ba số không nhỏ hơn tổng của hai số kia thì không có tam giác nào có các cạnh này, theo bất đẳng thức tam giác. Vậy dấu hiệu ở Chương 4 giờ đã đầy đủ: ba độ dài tạo thành một tam giác khi và chỉ khi độ dài lớn nhất nhỏ hơn tổng của hai độ dài kia. Phép dựng cho hai điểm, $A$ và $A'$, mỗi điểm ở một phía của $BC$. Hai tam giác $ABC$ và $A'BC$ bằng nhau, nên hai điểm cho “cùng một” tam giác ở hai vị trí.

::: check chk:cns-rules
1. Hai đường tròn có bán kính 7 và 4. Chúng có bao nhiêu điểm chung khi khoảng cách giữa hai tâm là 2, 12, 5?
2. Trong @prop:cns-two-circles, vì sao hai điểm chung khác nhau không thể nằm cùng phía đối với $AB$?
3. Các độ dài 3, 4 và 8 có tạo thành một tam giác không? Còn 5, 5 và 9 thì sao?
:::
