---
title: "Giải mã mã Reed-Solomon: thuật toán Berlekamp-Welch"
source: content/D5-coding-theory/08-berlekamp-welch/index.md
source_hash: "632bb7a8"
translator: agent
reviewed_by: ""
---

Một gói gồm 255 byte được gửi tới, và 16 byte trong số đó bị sai. Không ai cho biết đó là những byte nào. Mã bảo đảm rằng chỉ có một từ mã ở gần đến thế. Làm sao bên nhận tìm ra từ mã đó thật nhanh, khi 16 vị trí kia có thể được chọn theo khoảng $10^{25}$ cách?

::: figure fig:bwd-opening {fig=d5-bwd-opening width=0.62}
Chín giá trị nhận được trên $\mathbb{F}_{13}$. Sáu giá trị trong số đó nằm trên đồ thị của một đa thức bậc 2. Ba giá trị còn lại bị sai, và các điểm rỗng cho thấy giá trị đã được gửi tại đó.
:::

@fig:bwd-opening cho thấy một trường hợp nhỏ. Ý tưởng của chương này là biến các vị trí sai thành các không điểm của một đa thức chưa biết. Khi đó đa thức này thỏa mãn các phương trình tuyến tính.

## Mục tiêu

Sau chương này, bạn có thể:

- giải mã một mã Reed-Solomon tới một nửa khoảng cách tối thiểu của nó bằng một hệ tuyến tính, và chứng minh rằng kết quả là đúng;
- phát biểu phương trình khóa cho các hội chứng, và giải nó bằng một ma trận, bằng thuật toán Euclid và bằng một thanh ghi dịch;
- tính các giá trị lỗi bằng công thức Forney;
- xử lý lỗi xóa và mã BCH bằng cùng các bộ giải mã đó.

## Kiến thức cần có

Bạn cần việc giải mã tới một nửa khoảng cách tối thiểu (@thm:chan-correct-detect), thuật toán Euclid cùng các bậc (@prop:ffc-euclid-degrees) và phép biến đổi (@def:ffc-fourier). Từ Chương 7, bạn cần mã Reed-Solomon theo các điểm và theo các không điểm (@def:rsb-rs, @thm:rsb-cyclic-rs) và mã BCH (@def:rsb-bch). Từ A5, bạn cần đạo hàm hình thức (@def:sepn-formal-derivative).

Trong chương này, đa thức 0 có bậc $-\infty$.
