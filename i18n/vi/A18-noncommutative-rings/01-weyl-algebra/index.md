---
title: "Đại số Weyl và vành các toán tử vi phân"
source: content/A18-noncommutative-rings/01-weyl-algebra/index.md
source_hash: "7fb30ded"
translator: agent
reviewed_by: ""
---

Phép lấy đạo hàm và phép nhân với $x$ không giao hoán: đạo hàm của $x f$ là $f + x f'$. Chỉ một sự kiện này, viết thành $\partial x = x \partial + 1$, đã xác định một vành. Chương này nghiên cứu vành đó và các dạng của nó với $n$ biến. Chúng là những ví dụ đầu tiên của cuốn sách, và chúng thử mọi định lý trong sách. Ở cuối chương, ta gặp một bài toán cũ của Dixmier và chứng minh rằng nó gắn với giả thuyết Jacobi. Sau đó một ánh xạ được thông báo vào tháng 7 năm 2026 giải quyết bài toán này với ba biến trở lên.

::: figure fig:weya-opening {fig=a18-weya-opening width=0.8}
Phép viết lại $\partial^2 x^2$ theo thứ tự chuẩn, với mọi $x$ đứng bên trái mọi $\partial$. Mỗi bước thay một cặp $\partial x$ bằng $x \partial + 1$. Các từ rẽ nhánh, và các lá gộp lại thành $x^2 \partial^2 + 4 x \partial + 2$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính toán trong đại số Weyl $A_n(k)$ với cơ sở gồm các đơn thức $x^a \partial^b$, và nói những sự kiện nào phụ thuộc vào đặc số của $k$;
- định nghĩa vành lọc, tính ký hiệu đối với lọc theo cấp và lọc Bernstein, và dùng vành phân bậc liên kết để chứng minh rằng $A_n(k)$ là một miền Noether;
- chứng minh rằng trong đặc số 0, $A_n(k)$ là vành đơn với tâm $k$, và tìm tâm cùng hạng của vành trên tâm trong đặc số $p$;
- định nghĩa vành các toán tử vi phân của một đại số giao hoán, và đồng nhất nó với $A_n(k)$ khi đại số là một vành đa thức trong đặc số 0;
- chứng minh rằng giả thuyết Dixmier cho $A_n$ kéo theo giả thuyết Jacobi trong chiều $n$, và kiểm tra bằng tay ánh xạ bác bỏ cả hai giả thuyết với $n \geq 3$;
- nêu những gì đã biết và những gì còn mở về các đại số Weyl vào ngày 2026-12-29.

## Kiến thức cần có

Bạn cần [[ring|vành]], [[ideal|iđêan]] và [[quotient-ring|vành thương]] (@def:rquo-quotient-ring, @prop:rquo-universal) cùng [[polynomial-ring|vành đa thức]] nhiều biến từ A4. Bạn cần [[left-module|môđun trái]] (@def:lmod-left-module), [[weyl-algebra|đại số Weyl]] $A_1(k)$ của A6 (@def:lmod-weyl-algebra) và [[free-algebra|đại số tự do]] (@def:talg-free-algebra). @sec:weya-noetherian dùng các điều kiện dây chuyền của A4 và A6 (@thm:noeth-equivalent, @def:flen-left-artinian). [[characteristic|Đặc số]] của một trường lấy từ A2. Mục 1.8 dùng định thức Jacobi của một ánh xạ đa thức như một đối tượng hình thức: ta lấy đạo hàm riêng của các đa thức, và không dùng giải tích.
