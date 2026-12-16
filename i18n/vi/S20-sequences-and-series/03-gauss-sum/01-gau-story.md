---
title: "Câu chuyện và mẹo"
source: content/S20-sequences-and-series/03-gauss-sum/01-gau-story.md
source_hash: "356b8765"
translator: agent
reviewed_by: ""
---

Carl Friedrich Gauss sinh ngày 30 tháng 4 năm 1777 ở Brunswick, miền bắc nước Đức. Ông trở thành một nhà toán học nổi tiếng, và ông nghiên cứu về các số, về thiên văn học và về hình dạng của Trái Đất [@oconnor1996b]. Câu chuyện về tổng của ông được kể theo nhiều cách. Ta bắt đầu với bản cổ nhất mà ta có.

## Bản ghi chép cổ nhất

Gauss mất ở Göttingen năm 1855. Năm sau, Wolfgang Sartorius von Waltershausen, người quen biết ông ở Göttingen, xuất bản một cuốn sách ngắn để tưởng nhớ ông [@sartorius1856, pp. 12 and 13]. Cuốn sách kể rằng Gauss vào trường của một thầy giáo tên là Büttner năm 1784, sau sinh nhật thứ bảy của ông. Khoảng một trăm trẻ em ngồi trong một căn phòng thấp, và thầy giáo đi lại giữa các em với một cây roi trong tay.

Sau hai năm, Gauss vào lớp học số học. Büttner vừa ra xong một bài tính tổng của một cấp số cộng thì Gauss đã đặt tấm bảng đá của mình lên bàn và nói, bằng phương ngữ Brunswick, “Ligget se’”: nó nằm đó. Tấm bảng đá của ông chỉ có một số, và số đó đúng. Nhiều đáp số của những học sinh khác thì sai. Cuốn sách nói rằng khi về già, Gauss thường kể lại câu chuyện này một cách thích thú.

Cuốn sách không nói cả lớp phải cộng những số nào, và nó không nói Gauss đã tìm tổng như thế nào. Các cuốn sách về sau thêm các chi tiết này. Nhiều cuốn nói rằng các số là từ 1 đến 100, và Gauss đã cộng chúng thành 50 cặp, mỗi cặp bằng 101 [@oconnor1996b]. Brian Hayes đã thu thập nhiều dị bản của câu chuyện [@hayes2006]. Các số, tuổi của Gauss và phương pháp thay đổi từ dị bản này sang dị bản khác, nên ta không thể biết điều gì đã xảy ra trong căn phòng. @fig:gau-timeline xếp các mốc thời gian theo thứ tự.

::: figure fig:gau-timeline {fig=s20-gau-timeline width=1}
Các mốc thời gian của câu chuyện. Gauss sinh năm 1777, vào trường của Büttner năm 1784 và vào lớp số học khoảng hai năm sau đó. Ông mất năm 1855, và cuốn hồi ký của Sartorius von Waltershausen kể câu chuyện năm 1856. Năm 2006, Hayes so sánh các dị bản của nó.
:::

## Mẹo ghép cặp

Mẹo của câu chuyện dùng được cho mọi số lượng số là số chẵn. @fig:gau-pairs (a) cho thấy mẹo này với các số từ 1 đến 10. Số đầu tiên và số cuối cùng cho $1 + 10 = 11$. Khi ta đi vào một bước từ mỗi đầu, số bên trái tăng 1 và số bên phải giảm 1, nên tổng của cặp vẫn là 11. 10 số tạo thành 5 cặp, và tổng là $5 \cdot 11 = 55$.

::: figure fig:gau-pairs {fig=s20-gau-pairs width=1}
(a) Các số từ 1 đến 10 tạo thành 5 cặp, và mỗi cặp có tổng 11. (b) Các số từ 1 đến 9 tạo thành 4 cặp có tổng 10, và số ở giữa là 5 không có số nào ghép cặp.
:::

Với số lượng số là số lẻ, còn lại một số ở giữa. @fig:gau-pairs (b) cho thấy các số từ 1 đến 9: bốn cặp có tổng 10 và số ở giữa là 5, nên tổng là $4 \cdot 10 + 5 = 45$. Cách này dùng được, nhưng ta phải xử lý hai trường hợp theo hai cách khác nhau. Một mẹo tốt hơn xử lý chúng theo cùng một cách.

## Mẹo hai hàng

Viết tổng hai lần, một lần theo chiều xuôi và một lần theo chiều ngược, như trong @fig:gau-rows. Mỗi cột chứa một số và số ghép cặp với nó, nên mỗi cột có cùng một tổng.

::: figure fig:gau-rows {fig=s20-gau-rows width=1}
Tổng $1 + 2 + \dots + 9$ viết theo chiều xuôi và chiều ngược. Mỗi cột trong 9 cột có tổng 10, nên hai hàng chứa $9 \cdot 10 = 90$, và một hàng chứa 45.
:::

::: proposition prop:gau-first-n (Tổng của $n$ số tự nhiên đầu tiên)
Với mọi số tự nhiên $n \ge 1$,
$$ 1 + 2 + 3 + \dots + n = \frac{n(n + 1)}{2}. $$
:::

::: proof
Gọi tổng là $S$. Viết nó theo chiều xuôi và chiều ngược:
$$ S = 1 + 2 + \dots + (n - 1) + n, \qquad S = n + (n - 1) + \dots + 2 + 1. $$
Cộng hai dòng theo từng cột. Ở cột $k$, số ở trên là $k$ và số ở dưới là $n + 1 - k$, nên cột có tổng $n + 1$. Có $n$ cột, nên $2S = n(n + 1)$. Chia cho 2.
:::

Chứng minh không cần biết $n$ chẵn hay lẻ. Tích $n(n + 1)$ luôn là số chẵn, vì một trong hai số liền nhau là số chẵn, nên công thức luôn cho một số tự nhiên.

::: example ex:gau-thousand (Các tổng lớn hơn)
Với $n = 100$, công thức cho $\frac{100 \cdot 101}{2} = 5050$, số của câu chuyện. Với $n = 1000$, nó cho $\frac{1000 \cdot 1001}{2} = 500\,500$.

Tổng $51 + 52 + \dots + 100$ bằng tổng đến 100 trừ tổng đến 50: $5050 - \frac{50 \cdot 51}{2} = 5050 - 1275 = 3775$. Hai hàng cũng cho kết quả này. Có 50 số, và mỗi cột có tổng $51 + 100 = 151$, nên tổng là $\frac{50 \cdot 151}{2} = 3775$.
:::

::: pitfall pit:gau-odd-pairs (Ghép cặp khi số lượng số là số lẻ)
Tom cộng $1 + 2 + \dots + 99$ theo từng cặp: “Mỗi cặp có tổng 100, và 99 số tạo thành 50 cặp, nên tổng là 5000.” Nhưng 99 số tạo thành 49 cặp và một số ở giữa là 50. Tổng là $49 \cdot 100 + 50 = 4950$. Công thức cho $\frac{99 \cdot 100}{2} = 4950$ mà không cần đếm cặp nào.
:::

::: check chk:gau-story
1. Bản ghi chép cổ nhất của câu chuyện nói gì về các số mà cả lớp phải cộng?
2. Tìm $1 + 2 + \dots + 60$.
3. Tìm $101 + 102 + \dots + 200$ bằng hai cách.
4. Trong chứng minh của @prop:gau-first-n, hai số nào đứng ở cột 7 khi $n = 20$?
:::
