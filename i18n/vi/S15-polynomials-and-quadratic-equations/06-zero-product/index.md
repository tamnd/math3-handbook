---
title: "Khi nào một tích bằng không? Giải phương trình bằng cách phân tích thành nhân tử"
source: content/S15-polynomials-and-quadratic-equations/06-zero-product/index.md
source_hash: "317ddeba"
translator: agent
reviewed_by: ""
---

Một hình chữ nhật có diện tích 24 mét vuông, và một cạnh dài hơn cạnh kia 2 m. Các cạnh dài bao nhiêu? Nếu cạnh ngắn hơn là $x$ mét, thì cạnh dài hơn là $x + 2$ mét, và diện tích cho phương trình
$$ x(x + 2) = 24. $$
Bạn có thể tìm một đáp số bằng cách thử các số tự nhiên: $4 \times 6 = 24$, nên $x = 4$ thỏa mãn (@fig:zp-opening). Nhưng việc thử không cho lí do để dừng lại. Có hình chữ nhật thứ hai có cùng tính chất không, có thể với các cạnh không phải là số tự nhiên? Và ta làm gì khi diện tích là 30 mét vuông, khi không có cặp số tự nhiên nào thỏa mãn?

::: figure fig:zp-opening {fig=s15-zp-opening width=1}
Một hình chữ nhật có diện tích 24 mét vuông, có chiều dài hơn chiều rộng 2 m. (a) Các cạnh là $x$ và $x + 2$. (b) Với $x = 4$, hình chữ nhật chứa $4 \times 6 = 24$ hình vuông 1 mét vuông.
:::

Phương trình $x(x + 2) = 24$ không phải là phương trình bậc nhất: khi khai triển vế trái, ta được $x^2 + 2x$, có bình phương của ẩn. Các phương pháp của S11 không giải được nó. Chương này đưa ra một phương pháp giải được nó, và phương pháp đó cũng chứng minh rằng ta đã tìm được mọi nghiệm. Phương pháp dựa trên một sự kiện về số 0: một tích của hai số bằng 0 chỉ khi một trong hai số bằng 0. Với sự kiện đó, và với cách phân tích thành nhân tử của Chương 5, ta viết
$$ x^2 + 2x - 24 = (x - 4)(x + 6) = 0, $$
và ta đọc ra các nghiệm $x = 4$ và $x = -6$. Chỉ nghiệm thứ nhất có thể là một độ dài, nên các cạnh là 4 m và 6 m, và không có hình chữ nhật nào khác.

## Mục tiêu

Sau chương này, bạn có thể:

1. phát biểu và chứng minh tính chất tích bằng không, cho hai nhân tử và cho nhiều hơn;
2. nhận ra một phương trình bậc hai, và viết nó ở dạng chuẩn $ax^2 + bx + c = 0$;
3. giải một phương trình bậc hai bằng cách phân tích thành nhân tử, và thử lại các nghiệm;
4. chứng minh rằng một phương trình bậc hai có nhiều nhất hai nghiệm;
5. tránh các bước làm mất nghiệm (chia cho một ẩn) hoặc làm thêm nghiệm (bình phương hai vế);
6. chuyển một bài toán về diện tích, về số hoặc về chuyển động thành một phương trình bậc hai, và chỉ giữ lại các nghiệm trả lời được bài toán;
7. giải các phương trình bậc cao hơn phân tích được thành nhân tử, và viết một phương trình có các nghiệm cho trước.

## Kiến thức cần có

Bạn cần phân tích các đa thức bậc hai thành nhân tử như ở Chương 5: nhân tử chung, các tam thức như $x^2 - x - 6 = (x - 3)(x + 2)$, và các hằng đẳng thức đáng nhớ của Chương 4, như $x^2 - 16 = (x - 4)(x + 4)$. Bạn cần các từ của S11, Chương 5 về phương trình: một phương trình, các nghiệm của nó, tập nghiệm của nó, và các bước cho phương trình tương đương. S11, Chương 12 đã cho thấy một số bước có thể làm thay đổi tập nghiệm (@sec:steps-that-change-solutions); Mục 3 của chương này gặp lại các bước như vậy. Ở Mục 3, bạn cần căn bậc hai của Chương 2. Các đồ thị trong chương này là đồ thị của hàm số như ở S14, Chương 1: các điểm $(x, y)$ với $y$ được tính từ $x$.

::: note {for=teachers}
Chương này nói về một định lí, tính chất tích bằng không, và về cách dùng nó cho đúng. Chứng minh ở Mục 1 chỉ dùng số nghịch đảo của một số khác 0, và học sinh cần có khả năng nhắc lại nó. Mục 2 định nghĩa phương trình bậc hai và các nghiệm, và chứng minh rằng một phương trình bậc hai có nhiều nhất hai nghiệm bằng một phép tính ngắn không cần công thức nghiệm. Mục 3 là chỗ của khó khăn thường gặp trong tập này: phép chia cho một ẩn có thể bằng 0. Từ $x^2 = 3x$, nhiều học sinh chia cho $x$ và làm mất nghiệm 0 (@pit:zp-divide). Lỗi thứ hai là xem $(x - 2)(x + 3) = 6$ như thể vế phải bằng 0 (@pit:zp-not-zero). Hãy yêu cầu học sinh chuyển mọi hạng tử về một vế trước khi phân tích thành nhân tử, và thử lại từng nghiệm trong phương trình ban đầu. Mục 4 nói về mô hình hóa, và Mục 5 nói về các phương trình bậc ba và bậc bốn phân tích được thành nhân tử. Các phương trình không phân tích được thành nhân tử trên tập số nguyên sẽ được học ở Chương 7 và Chương 8.
:::
