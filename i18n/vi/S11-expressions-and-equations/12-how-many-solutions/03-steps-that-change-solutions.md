---
title: Những bước làm thay đổi nghiệm
source: content/S11-expressions-and-equations/12-how-many-solutions/03-steps-that-change-solutions.md
source_hash: "420b80ae"
translator: agent
reviewed_by: ""
---

Các phép biến đổi của Chương 5 giữ nguyên tập nghiệm: cộng cùng một số vào hai vế, hoặc nhân hai vế với một số khác $0$. Có những bước khác trông cũng an toàn, nhưng chúng có thể làm thay đổi tập nghiệm. Hãy bắt đầu với phép biến đổi mà định lý của Chương 5 không cho phép. Nhân cả hai vế của $x + 1 = 4$ với $0$. @fig:how-zero so sánh hai tập nghiệm.

::: figure fig:how-zero {fig=s11-how-zero width=0.85}
Tập nghiệm của $x + 1 = 4$ chỉ gồm một điểm $3$. Sau khi nhân cả hai vế với $0$, phương trình $0 \cdot (x + 1) = 0 \cdot 4$ đúng với mọi số, nên cả trục số được tô.
:::

Bước này đi từ một nghiệm đến mọi số đều là nghiệm. Nó đã thêm nghiệm. Một bước cũng có thể làm mất nghiệm. Mục này chỉ ra ba bước làm thay đổi tập nghiệm, và cho thấy việc thử lại phát hiện được một số lỗi nhưng không phải tất cả.

## Nhân với 0

Phương trình $0 \cdot (x + 1) = 0 \cdot 4$ nói rằng $0 = 0$. Mọi số đều thỏa mãn nó. Chiều đi tới là đúng: nếu $x + 1 = 4$ thì $0 \cdot (x + 1) = 0 \cdot 4$. Nhưng chiều quay lại thì không làm được, vì không có số nào hoàn tác được phép nhân với $0$. Vậy phương trình mới có nhiều nghiệm hơn phương trình ban đầu.

::: pitfall pit:how-times-zero (Đừng bao giờ nhân hai vế với 0)
Nhân hai vế với $0$ biến mọi phương trình thành $0 = 0$. Phương trình mới là một hằng đẳng thức, nên tập nghiệm của nó không cho bạn biết gì về phương trình ban đầu. Điều này cũng xảy ra khi bạn nhân với một biểu thức bằng $0$ tại một số nào đó. Hãy luyện tập điều này ở @exr:how-times-zero.
:::

## Chia cho một biểu thức chứa ẩn

Chia cả hai vế của $x^2 = 3x$ cho $x$, bạn được $x = 3$. Bạn đã gặp bước này ở Chương 5. @fig:how-divide thử cả hai phương trình với $x = -2$ đến $4$.

::: figure fig:how-divide {fig=s11-how-divide width=0.8}
Bảng giá trị của hai vế của $x^2 = 3x$ và của $x = 3$. Phương trình thứ nhất đúng ở hai cột, $x = 0$ và $x = 3$. Sau khi chia cho $x$, chỉ còn lại cột $x = 3$: nghiệm $0$ bị mất.
:::

Phép chia cho $x$ là phép chia cho $0$ khi $x = 0$. Định lý của Chương 5 chỉ cho phép một số khác $0$, nên nó không bao gồm bước này. Cách an toàn là chia lời giải thành hai trường hợp.

::: example ex:how-two-cases (Giải x^2 = 3x theo hai trường hợp)
Bước 1: trường hợp $x = 0$. Thay $0$ vào hai vế: $0^2 = 0$ và $3 \cdot 0 = 0$. Hai vế bằng nhau, nên $0$ là một nghiệm.

Bước 2: trường hợp $x \ne 0$. Lúc này $x$ là một số khác $0$, nên bạn được chia hai vế cho nó. Bạn được $x = 3$, và $3$ khác $0$, nên nó thuộc trường hợp này. Thử lại: $3^2 = 9$ và $3 \cdot 3 = 9$.

Bước 3: gộp các trường hợp. Mọi số đều hoặc bằng $0$ hoặc khác $0$, nên tập nghiệm là $\{0, 3\}$.
:::

::: pitfall pit:how-divide-by-x (Chia cho x có thể làm mất nghiệm)
Khi bạn chia hai vế cho một biểu thức chứa ẩn, bạn làm mất mọi số làm biểu thức đó bằng $0$, nếu số đó là một nghiệm. Trước khi chia, hãy hỏi: biểu thức bằng $0$ tại những số nào? Hãy thử những số đó vào phương trình ban đầu. Hãy luyện tập điều này ở @exr:how-lost-zero.
:::

::: example ex:how-safe-divide (Không phải ví dụ: một phép chia an toàn)
Giải $(x^2 + 1) \cdot x = (x^2 + 1) \cdot 5$. Biểu thức $x^2 + 1$ không bao giờ bằng $0$, vì $x^2$ lớn hơn hoặc bằng $0$, nên $x^2 + 1$ lớn hơn hoặc bằng $1$. Vậy bạn được chia hai vế cho $x^2 + 1$ với mọi số $x$. Bạn được $x = 5$, và không nghiệm nào bị mất. Tập nghiệm là $\{5\}$.
:::

## Bình phương hai vế

Bình phương hai vế của $x = 3$, bạn được $x^2 = 9$. Ở Chương 5 bạn đã tìm tập nghiệm của $x^2 = 9$: đó là $\{-3, 3\}$. @fig:how-square đánh dấu cả hai tập nghiệm. Bước này đã thêm nghiệm $-3$.

::: figure fig:how-square {fig=s11-how-square width=0.85}
Phương trình $x = 3$ có một nghiệm. Sau khi bình phương hai vế, $x^2 = 9$ có hai nghiệm. Điểm $-3$ được khoanh tròn là nghiệm mới.
:::

Bình phương giữ lại mọi nghiệm cũ. Đó là nội dung của mệnh đề sau, trong đó $A$ và $B$ là hai vế của một phương trình.

::: proposition prop:how-square-keeps (Bình phương giữ lại các nghiệm cũ)
Cho phương trình $A = B$. Mọi nghiệm của $A = B$ cũng là nghiệm của $A^2 = B^2$.
:::

::: proof
Lấy một nghiệm của $A = B$. Tại số này, $A$ và $B$ có cùng giá trị. Bình phương của hai số bằng nhau thì bằng nhau. Vậy $A^2$ và $B^2$ có cùng giá trị tại số này, và số đó thỏa mãn $A^2 = B^2$.
:::

::: lean prop:how-square-keeps
:::

Chiều ngược lại thì sai. Từ $A^2 = B^2$, bạn chỉ biết rằng $A = B$ hoặc $A = -B$, vì một số và số đối của nó có cùng bình phương. Những số có $A = -B$ là các nghiệm mới. @fig:how-parabola cho thấy điều này trên đồ thị.

::: figure fig:how-parabola {fig=s11-how-parabola width=0.8}
(a) Đường thẳng $y = x$ cắt đường thẳng $y = 3$ tại một điểm, nên $x = 3$ có một nghiệm. (b) Đường cong $y = x^2$ cắt đường thẳng $y = 9$ tại hai điểm, nên $x^2 = 9$ có hai nghiệm.
:::

::: example ex:how-square-check (Bình phương, rồi thử lại)
Một bạn bình phương hai vế của $x - 2 = 3$.

Bước 1: bình phương. Phương trình mới là $(x - 2)^2 = 9$.

Bước 2: giải. Số $x - 2$ có bình phương là $9$, nên $x - 2 = 3$ hoặc $x - 2 = -3$. Từ đó $x = 5$ hoặc $x = -1$.

Bước 3: thử lại vào phương trình ban đầu. Với $x = 5$: $5 - 2 = 3$, đúng. Với $x = -1$: $-1 - 2 = -3$, và $-3 \ne 3$, sai.

Vậy $-1$ là một nghiệm mới do phép bình phương thêm vào. Tập nghiệm của $x - 2 = 3$ là $\{5\}$.
:::

::: pitfall pit:how-square-adds (Bình phương có thể thêm nghiệm)
Sau khi bạn bình phương hai vế, có thể có đáp số không thỏa mãn phương trình ban đầu. Hãy luôn thay mỗi đáp số trở lại phương trình ban đầu, không phải vào phương trình đã bình phương. Hãy luyện tập điều này ở @exr:how-square-adds.
:::

## Thử lại phát hiện được gì

Thử lại là thay mỗi đáp số trở lại phương trình ban đầu. Việc này phát hiện được một đáp số do các bước thêm vào, vì đáp số đó làm phương trình ban đầu sai, như $-1$ với $x - 2 = 3$. Thử lại không phát hiện được một nghiệm mà các bước đã làm mất. Một nghiệm bị mất không có trong danh sách của bạn, nên bạn không bao giờ thử nó. Với $x^2 = 3x$, đáp số $3$ qua được phép thử, và không có gì báo cho bạn biết rằng $0$ bị thiếu.

Vậy hai loại lỗi cần hai cách phòng khác nhau:

- chống thêm nghiệm: thử lại mọi đáp số vào phương trình ban đầu;
- chống mất nghiệm: đừng chia cho một biểu thức có thể bằng $0$, hoặc xét riêng những số làm nó bằng $0$ thành một trường hợp.

::: check chk:how-steps
1. Bước nào làm thay đổi tập nghiệm của $x - 5 = 1$: cộng $5$ vào hai vế, nhân hai vế với $0$, hay chia hai vế cho $2$?
2. Giải $x^2 = 7x$ theo hai trường hợp.
3. Bình phương hai vế của $x = -4$. Nghiệm mới nào xuất hiện?
4. Một bạn chia cho $x$ và được một đáp số, đáp số này qua được phép thử. Liệu vẫn có thể bị thiếu một nghiệm không? Hãy giải thích.
:::
