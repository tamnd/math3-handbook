---
title: "Kiểu quy nạp và hàm đệ quy nguyên thủy"
source: content/F7-type-theory/08-inductive-types/index.md
source_hash: "72c14bdd"
translator: agent
reviewed_by: ""
---

F4 gặp các kiểu quy nạp của Lean với tư cách người đọc các khai báo: một kiểu được cho bởi các hàm tạo của nó, và một hàm đi ra từ nó được cho bởi hàm đệ quy nguyên thủy của nó. Chương này biến việc đọc đó thành các quy tắc hình thành, đưa vào, khử và tính toán. Kiểu của hàm đệ quy nguyên thủy được đọc ra từ các hàm tạo, mỗi hàm tạo cho một trường hợp và mỗi đối số đệ quy cho một giả thiết quy nạp (@fig:indt-opening).

::: figure fig:indt-opening {fig=f7-indt-opening width=1.0}
Khai báo của cây nhị phân và kiểu của hàm đệ quy nguyên thủy của nó. Mỗi hàm tạo cho một trường hợp của hàm đệ quy nguyên thủy, và mỗi đối số có kiểu `Tree α` thêm một giả thiết quy nạp cho nó. Động cơ có thể phụ thuộc vào cây, nên cùng một hàm đệ quy nguyên thủy vừa định nghĩa hàm vừa chứng minh định lý.
:::

Chương bắt đầu từ Hệ T của Gödel, mà hàm đệ quy nguyên thủy của nó là trường hợp của ℕ. Sau đó chương chứng minh kiểu của hàm đệ quy nguyên thủy tổng quát là đúng và chỉ ra vì sao một hàm tạo không được nhận một đối số có kiểu mới ở bên trái một mũi tên. Chương dựng các kiểu khác từ các kiểu W của Martin-Löf. Các họ có chỉ số cho `Vec α n` và tính chẵn, và các cấu trúc là các kiểu quy nạp có một hàm tạo. Mục cuối theo dõi Lean khi nó biên dịch phép so khớp mẫu về hàm đệ quy nguyên thủy.

Gói Go `examples/F7/indt` kiểm tra tính dương ngặt, viết ra hàm đệ quy nguyên thủy và các quy tắc ι của nó từ một khai báo, và tính giá trị trong Hệ T kèm theo số bước. Lean 4.36.0 kiểm tra từng khai báo của chương, và các hàm đệ quy nguyên thủy của nó được so sánh với các hàm của chương trình.

## Mục tiêu

Sau chương này, bạn có thể:

- viết các hạng thức của Hệ T, đếm số bước của chúng, và chứng minh rằng chúng chuẩn hóa mạnh;
- đọc một khai báo quy nạp như các quy tắc, và viết hàm đệ quy nguyên thủy cùng các quy tắc ι của nó;
- dùng hàm đệ quy nguyên thủy vào `Prop` như phép quy nạp;
- kiểm tra tính dương ngặt, và nói vì sao một hàm tạo âm phá vỡ tính chuẩn hóa;
- viết ℕ, danh sách và cây dưới dạng các kiểu W, và nói ở đâu cần tính ngoại diên của hàm;
- phân biệt chỉ số với tham số, và đọc các cấu trúc như các kiểu quy nạp có một hàm tạo;
- đọc các hạng thức mà Lean tạo ra từ phép so khớp mẫu, với `brecOn` hoặc `WellFounded.fix`.

## Kiến thức cần có

Từ F4 bạn cần các kiểu quy nạp và các hàm đệ quy nguyên thủy của chúng trong Lean (@sec:typ-inductive, @def:typ-recursor, @thm:typ-nat-rec) và các cấu trúc ([[structure-type|kiểu cấu trúc]]). Từ Chương 2 bạn cần phương pháp của Tait (@sec:stlc-tait) và bước sang Hệ T (@sec:stlc-expressive). Từ Chương 7 bạn cần kiểu hàm phụ thuộc $(x : A) \to B$ (@def:dept-pi) và kiểu Σ (@def:dept-sigma), từ F1 phép đệ quy trên ℕ, và từ F3 các quan hệ bị chặn dưới tốt.
