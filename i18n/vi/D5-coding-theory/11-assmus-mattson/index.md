---
title: "Thiết kế từ mã: định lý Assmus-Mattson"
source: content/D5-coding-theory/11-assmus-mattson/index.md
source_hash: "e2038c1a"
translator: agent
reviewed_by: ""
---

Bảy người muốn lập các đội ba người. Mỗi hai người trong số họ phải ở chung đúng một đội. Có phương án nào như vậy không? Và liệu 24 người có thể lập các đội tám người, sao cho mỗi năm người bất kỳ ở chung đúng một đội?

::: figure fig:asm-opening {fig=d5-asm-opening width=1}
Bảy từ mã trọng số 3 của mã Hamming $[7, 4]$ và tập các vị trí khác không của chúng, được vẽ thành sáu đoạn thẳng và một đường tròn. Mỗi hai điểm nằm trong đúng một tập. Các chữ cái đánh dấu cùng một tập trong cả hai hình.
:::

Phương án thứ nhất có trong @fig:asm-opening. Phương án thứ hai nằm trong mã Golay độ dài 24. Trong chương này, ta chứng minh rằng một mã cho các phương án như vậy nếu mã đối ngẫu của nó có ít trọng số khác nhau.

## Mục tiêu

Sau chương này, bạn có thể:

- tính các số của một thiết kế, và loại trừ các bộ tham số bằng tính chia hết và bằng bất đẳng thức Fisher;
- tìm các thiết kế từ một nhóm đối xứng của một mã;
- phát biểu và chứng minh định lý Assmus-Mattson, và áp dụng nó cho một phân bố trọng số;
- dựng các hệ Steiner của các mã Golay;
- giải thích các mã đã giúp chỉ ra rằng không có mặt phẳng xạ ảnh cấp 10 bằng cách nào.

## Kiến thức cần có

Bạn cần mã đối ngẫu (@def:lcod-dual), các mã Hamming và Golay của Chương 3, các trọng số của chúng (@prop:macw-golay-weights), và đồng nhất thức MacWilliams cùng các mômen của nó (@thm:macw-identity, @prop:macw-pless). Từ D1, bạn cần phép đếm bằng hai cách (@thm:double-counting) và nguyên lý bao hàm và loại trừ (@thm:inclusion-exclusion). Từ A1, bạn cần hạng của một ma trận, và từ A3, các quỹ đạo của một tác động nhóm.
