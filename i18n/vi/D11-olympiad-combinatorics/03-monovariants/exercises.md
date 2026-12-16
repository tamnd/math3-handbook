---
title: Bài tập
source: content/D11-olympiad-combinatorics/03-monovariants/exercises.md
source_hash: "8b433a7b"
translator: agent
reviewed_by: ""
---

::: exercise exr:mono-ht {level=1}
Một hàng đồng xu có các mặt H và T. Một nước đi chọn hai đồng xu cạnh nhau có mặt H rồi T, từ trái sang phải, và lật cả hai, sao cho HT trở thành TH. Chứng minh rằng quá trình dừng, và số nước đi không phụ thuộc vào các lựa chọn.
:::

::: exercise exr:mono-signs-run {level=1}
Chạy quá trình đổi dấu của Mục 1 trên bảng có các hàng $2, -3, 1$ và $-1, -1, 1$. Lấy một hàng có tổng âm khi có, và nếu không thì lấy một cột. Đưa ra tổng sau mỗi nước đi, và so sánh số nước đi với cận của @prop:mono-signs.
:::

::: exercise exr:mono-pentagon-run {level=1}
Chạy quá trình ngũ giác từ $-1, 0, 0, 2, 0$, luôn tại số âm đầu tiên. Đưa ra $f$ sau mỗi bước, và kiểm tra rằng mỗi bước làm nó giảm $2 \lvert y \rvert S$.
:::

::: exercise exr:mono-bag-which {level=1}
Trong cái túi của Mục 4, đại lượng nào sau đây không bao giờ tăng: số quả bóng, tổng các nhãn, số quả bóng có nhãn 3, danh sách $(c_3, c_2, c_1)$ theo thứ tự từ điển? Đại lượng nào giảm ở mọi nước đi?
:::

::: exercise exr:mono-conway-rows {level=1}
Tính trọng số của nửa mặt phẳng dưới đường thẳng khi mục tiêu ở hàng 4, ở hàng 3, ở hàng 2 và ở hàng 1. Giải thích vì sao chứng minh của @prop:mono-conway không nói gì về các hàng này.
:::

::: exercise exr:mono-parliament {level=2}
Trong một quốc hội, mỗi thành viên có nhiều nhất ba kẻ thù, và quan hệ thù địch là hai chiều. Chứng minh rằng có thể chia các thành viên thành hai viện sao cho mỗi thành viên có nhiều nhất một kẻ thù trong cùng viện. (Đếm các cặp kẻ thù trong cùng một viện.)
:::

::: exercise exr:mono-sort-any {level=2}
Một hàng chứa các số $1, \dots, n$ theo một thứ tự nào đó. Một nước đi chọn hai vị trí bất kỳ $i < j$, không chỉ các vị trí cạnh nhau, với số lớn hơn ở $i$, và đổi chỗ hai số. Chứng minh rằng mọi nước đi đều làm giảm số nghịch thế, và do đó quá trình dừng.
:::

::: exercise exr:mono-gcd-lcm {level=2}
Một tấm bảng chứa hữu hạn số nguyên dương. Một nước đi chọn hai số $a$ và $b$ trên bảng, không số nào chia hết số kia, xóa chúng đi và viết $\gcd(a, b)$ và $\operatorname{lcm}(a, b)$. Chứng minh rằng quá trình dừng. (Xét tổng các số, và bội chung nhỏ nhất của các số lúc bắt đầu.)
:::

::: exercise exr:mono-lex-words {level=2}
So sánh các từ gồm các chữ cái a và b trước hết theo độ dài, và các từ cùng độ dài theo thứ tự từ điển. Chứng minh rằng không có chuỗi giảm vô hạn các từ theo thứ tự này. Sau đó chứng minh rằng quá trình “thay một ba nào đó bằng ab” dừng, từ mọi từ.
:::

::: exercise exr:mono-oslo-small {level=2}
Lấy $n = 2$ trong bài toán Ngân hàng Oslo. Liệt kê sáu hàng ban đầu, và với mỗi $k$ từ 1 tới 4, quyết định xem mọi hàng có đạt tới hai đồng xu cùng loại ở bên trái không. So sánh với @prop:mono-oslo.
:::

::: exercise exr:mono-process-code {level=2 compute=true}
Sửa chương trình examples/D11/process để nó tìm, với mỗi $n$ tới 12, giá trị lớn nhất của $L$ và mọi trạng thái đầu đạt tới giá trị đó. Sau đó chạy quá trình ngũ giác từ mọi trạng thái đầu có các phần tử từ $-4$ tới $4$ và tổng dương, và tìm lần chạy dài nhất cùng các trạng thái đầu cho ra nó.
:::

::: exercise exr:mono-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, phát biểu @thm:mono-stops cho một quan hệ `step` trên một kiểu trạng thái và một hàm `f` vào các số tự nhiên với `f t < f s` mỗi khi `step s t`. Chứng minh rằng không có hàm `s : ℕ → σ` nào với `step (s n) (s (n + 1))` với mọi `n`. Sau đó tìm phát biểu trong Mathlib rằng thứ tự từ điển trên các cặp số tự nhiên là được sắp tốt (well-founded).
:::

::: exercise exr:mono-ngon {level=3}
Đặt các số nguyên có tổng dương $S$ tại các đỉnh của một đa giác có $m \ge 3$ đỉnh, và dùng các bước của bài toán ngũ giác. Một cung là một dãy từ $1$ tới $m - 1$ đỉnh cạnh nhau. Gọi $g$ là tổng, trên mọi cung, của giá trị tuyệt đối của tổng các số trên cung. Chứng minh rằng một bước tại $y < 0$ làm $g$ giảm $(S - y) - \lvert S + y \rvert \ge 2$, và kết luận rằng quá trình dừng với mọi $m$.
:::

::: exercise exr:mono-ducci {level=3}
Bốn số nguyên $a, b, c, d$ đứng trên một đường tròn. Một bước thay chúng bằng $\lvert a - b \rvert$, $\lvert b - c \rvert$, $\lvert c - d \rvert$, $\lvert d - a \rvert$. Chứng minh rằng sau hữu hạn bước cả bốn số đều bằng 0. (Chứng minh rằng số lớn nhất không bao giờ tăng, và sau bốn bước cả bốn số đều chẵn.)
:::

::: exercise exr:mono-bath-max {level=3}
Trong bài toán đồng xu của IMO 2019, chứng minh rằng giá trị lớn nhất của $L(C)$ trên các trạng thái đầu gồm $n$ đồng xu là $n(n + 1)/2$, và đúng một trạng thái đầu đạt tới nó. Tìm trạng thái đầu này với $n = 5$ và $n = 6$.
:::

::: exercise exr:mono-signs-real {level=3}
Chứng minh rằng quá trình đổi dấu của Mục 1 dừng với mọi bảng số thực. Kết luận rằng với mọi bảng số thực, ta có thể đổi dấu một số hàng và một số cột sao cho mọi tổng hàng và mọi tổng cột đều ít nhất bằng 0.
:::

::: exercise exr:mono-bulgarian {level=4 source=brandt1982}
Một bộ bài gồm $n = 1 + 2 + \dots + k$ lá được chia thành các chồng. Một nước đi lấy một lá từ mỗi chồng và gộp các lá này thành một chồng mới. Trạng thái là [[integer-partition|phân hoạch]] của $n$ cho bởi kích thước các chồng. Chứng minh rằng từ mọi trạng thái đầu, quá trình đạt tới phân hoạch $k, k - 1, \dots, 1$, và ở lại đó.
:::

## Cùng trao đổi

- Một bất biến nói “không bao giờ”, và một đơn biến nói “không mãi mãi”. Lấy ba quá trình từ chương này và từ Chương 2, và thảo luận với một người bạn xem mỗi quá trình cần loại đại lượng nào, và vì sao.
- Trọng số của những người lính của Conway đến từ việc yêu cầu một nước đi giữ trọng số cố định. Hãy nói về các bài toán khác mà đại lượng đúng đến từ việc yêu cầu một nước đi đơn lẻ giữ nó cố định.
- Dạy trò chơi ngũ giác cho một người bạn chưa từng thấy nó. Để họ chạy quá trình từ vài trạng thái đầu trước, và yêu cầu họ đoán một đại lượng giảm dần. Sau đó cho thấy tổng bình phương các hiệu xuất hiện thế nào từ việc thử vài phỏng đoán.
- Một dự án nhỏ: viết một chương trình cho trò xếp bài Bulgaria. Với mỗi $n$ tới 30, tìm các chu trình mà quá trình đạt tới và độ dài của chúng, và xem điều gì xảy ra khi $n$ không có dạng $1 + 2 + \dots + k$.
