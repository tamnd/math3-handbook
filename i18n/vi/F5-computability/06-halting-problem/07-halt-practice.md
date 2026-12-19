---
title: Tính dừng trong thực tế
source: content/F5-computability/06-halting-problem/07-halt-practice.md
source_hash: "ffb4915c"
translator: agent
reviewed_by: ""
---

Các lập trình viên gặp bài toán dừng hằng ngày, dưới một dạng yếu hơn. Một trình biên dịch muốn cảnh báo về một vòng lặp không bao giờ kết thúc, và một trợ lý chứng minh phải biết rằng một định nghĩa đệ quy định nghĩa một hàm toàn phần. @thm:halt-halting nói rằng không việc nào trong hai việc đó làm được một cách chính xác cho mọi chương trình. Thay vào đó, các công cụ trả lời cho một số chương trình và từ chối hoặc để ngỏ các chương trình còn lại.

## Các quy tắc về hình dạng

Cách thứ nhất là một quy tắc về hình dạng của mã, mà công cụ kiểm tra mà không chạy mã. Go từ chối một hàm có kết quả mà thân của nó có thể đi tới chỗ kết thúc mà không gặp `return`. Đặc tả của ngôn ngữ quyết định điều này bằng hình dạng của các câu lệnh: một vòng lặp `for` không có điều kiện và không có `break` được tính là một chỗ kết thúc, và một `if` trả về ở cả hai nhánh cũng được tính. Quy tắc này an toàn nhưng không đầy đủ: nó từ chối `for i := 0; i < 1; i++ { return i }` ở cuối một thân hàm, dù vòng lặp đó luôn trả về. Không quy tắc nào có thể vừa an toàn vừa đầy đủ, vì nó sẽ quyết định được chỗ kết thúc của một thân hàm có được đạt tới hay không sau bất kỳ chương trình nào đặt trước nó.

## Các bộ kiểm tra tính dừng

Cách thứ hai là một chứng minh. Lean chấp nhận một định nghĩa đệ quy khi phép đệ quy là cấu trúc, mỗi lời gọi được thực hiện trên một phần của đối số, hoặc khi định nghĩa nêu tên một độ đo với `termination_by` giảm ở mỗi lời gọi. Sự giảm đó phải được chứng minh, bởi phần tự động hóa của Lean hoặc bởi người dùng với `decreasing_by`. Một định nghĩa không được cho chứng minh nào có thể được đánh dấu là `partial def`, nếu kiểu kết quả của nó có một phần tử. Khi đó Lean biên dịch và chạy nó, nhưng xem hàm đó như một hằng mờ: không định lý nào có thể khai triển nó, vì phương trình $f(n) = f(n) + 1$ của một hàm không bao giờ dừng sẽ chứng minh $0 = 1$.

Các công cụ chứng minh tính dừng như AProVE tự tìm các độ đo như vậy [@giesl2017]. Câu trả lời là “có” kèm một chứng minh, “không” kèm một lần chạy không kết thúc, hoặc “có thể”. Theo @thm:halt-halting, câu trả lời thứ ba không thể bị loại bỏ, và một công cụ tốt hơn là công cụ đưa ra câu trả lời đó ít thường xuyên hơn.

## Một chương trình, một bài toán mở

Bài toán dừng nói về mọi chương trình. Một chương trình riêng lẻ cũng có thể khó như vậy. Lấy ánh xạ Collatz, ánh xạ gửi một $n$ chẵn tới $n / 2$ và một $n$ lẻ tới $3n + 1$, và chương trình lặp nó từ $n$ cho tới khi nó đạt tới $1$. Chương trình này có dừng trên mọi $n \ge 1$ hay không là bài toán Collatz, còn mở từ thập niên 1930 [@lagarias1985]. Tập dừng của riêng chương trình này hoặc là $\{ n : n \ge 1 \}$ hoặc không, và không ai biết là trường hợp nào.

@fig:halt-collatz cho thấy các lần chạy với $n \le 1000$. Tất cả đều dừng, và các máy tính đã kiểm tra những $n$ lớn hơn nhiều. Nhưng một phép kiểm tra hữu hạn đầu vào không chứng minh được gì về phần còn lại, như hải ly bận rộn cho thấy: một số chương trình chỉ dừng sau nhiều bước hơn mọi hàm tính được của kích thước của chúng. Conway đã chứng minh rằng các bài toán cùng loại, với $n$ được ánh xạ theo một quy tắc phụ thuộc vào $n$ modulo một số cố định, là không quyết định được khi xét như một lớp [@lagarias1985]. Vậy không có phương pháp chung, và mỗi ánh xạ là một bài toán riêng.

::: figure fig:halt-collatz {fig=f5-halt-collatz width=0.9}
Số bước của ánh xạ Collatz từ $n$ tới $1$, với $n = 1, \dots, 1000$. Mỗi điểm là một lần chạy dừng. Số bước lớn nhất là $178$, tại $n = 871$. Lần chạy từ $27$ tốn $111$ bước và leo lên tới $9232$ trên đường đi.
:::

::: check chk:halt-practice
1. Hãy theo ánh xạ Collatz từ $n = 6$ tới $1$. Nó tốn bao nhiêu bước?
2. Một hàm `f(n)` trong Go lặp khi `n > 0` và đặt `n = n - 1` trong thân, rồi trả về `0`. Nó có dừng trên mọi đầu vào không? Hãy nêu một độ đo mà một bộ kiểm tra tính dừng có thể dùng.
3. Vì sao một trợ lý chứng minh không thể chấp nhận mọi định nghĩa mà người dùng khẳng định là dừng, khi không có chứng minh?
:::
