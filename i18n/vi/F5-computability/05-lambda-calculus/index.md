---
title: "Phép tính lambda như một mô hình tính toán"
source: content/F5-computability/05-lambda-calculus/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Các chương 1 đến 4 đã dựng ba mô hình tính toán: máy thanh ghi, máy Turing và hàm đệ quy bộ phận. Chương này thêm một mô hình hoàn toàn không có bộ nhớ. Một λ-hạng thức là một hàm được viết như một quy tắc, và bước tính toán duy nhất là áp dụng một quy tắc cho một đối số: $(\lambda x.\, M) N$ trở thành $M$ với $N$ thay cho $x$. Church dựng phép tính này vào khoảng năm 1932 làm nền tảng cho logic, và nó trở thành mô hình đầu tiên trong đó tính không quyết định được của một bài toán được chứng minh.

Các số được mã hóa thành các hạng thức lặp một hàm, sao cho $2$ là “áp dụng $f$ hai lần”. Phép đệ quy đến từ một hạng thức $\mathsf{Y}$ với $\mathsf{Y} F = F (\mathsf{Y} F)$. Với hai cách mã hóa này, phép tính định nghĩa được đúng các hàm đệ quy bộ phận. Điều này khép kín vòng tròn của Chương 4, được vẽ lại trong @fig:lcalc-opening, ở đó các mũi tên nét đứt của @fig:murec-opening nay là nét liền.

::: figure fig:lcalc-opening {fig=f5-lcalc-opening width=1.0}
Bốn mô hình của tập sách. Một mũi tên từ một mô hình tới một mô hình khác nghĩa là mọi hàm bộ phận tính được trong mô hình thứ nhất cũng tính được trong mô hình thứ hai; nhãn của mũi tên cho biết bằng cách nào. Hai mũi tên giữa các hàm đệ quy bộ phận và phép tính λ là @prop:lcalc-recursive-definable và nửa sau của @thm:lcalc-equivalence của chương này.
:::

Các bước có thể được thực hiện theo bất kỳ thứ tự nào. Định lý Church-Rosser nói rằng kết quả không phụ thuộc vào thứ tự, và định lý chuẩn hóa nói rằng một thứ tự cố định tìm ra kết quả mỗi khi kết quả tồn tại.

Gói Go `examples/F5/lambda` phân tích cú pháp và rút gọn các hạng thức, đếm số bước và dịch các hạng thức thành tổ hợp tử, để bạn có thể tự kiểm tra các con số của chương.

## Mục tiêu

Sau chương này, bạn có thể:

- thế trong λ-hạng thức mà không bắt biến, và rút gọn chúng theo thứ tự chuẩn và thứ tự áp dụng;
- chứng minh định lý Church-Rosser bằng phép rút gọn song song, và suy ra dạng chuẩn là duy nhất;
- tính toán với số Church, giá trị chân lý và cặp, và định nghĩa phép đệ quy bằng điểm bất động;
- chứng minh rằng các hàm λ-định nghĩa được chính là các hàm đệ quy bộ phận;
- dịch λ-hạng thức thành các tổ hợp tử $\mathsf{S}$ và $\mathsf{K}$.

## Kiến thức cần có

Bạn cần biến ràng buộc từ F1 (@sec:for-all-there-exists), và phép thế cùng hiện tượng bắt biến từ F2 (@def:fol-term-substitution, @def:fol-substitutable). Từ tập sách này, bạn cần hàm bộ phận (@def:rgm-partial-function), phép đệ quy nguyên thủy và cách mã hóa dãy (@def:prec-primitive-recursive, @prop:prec-coding), và dạng chuẩn Kleene (@thm:murec-normal-form).
