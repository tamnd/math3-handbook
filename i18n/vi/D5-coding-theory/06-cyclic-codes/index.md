---
title: "Mã cyclic"
source: content/D5-coding-theory/06-cyclic-codes/index.md
source_hash: "6b493697"
translator: agent
reviewed_by: ""
---

Hãy viết bảy bit của một từ mã thuộc mã Hamming $[7, 4]$ lên một đường tròn, theo một thứ tự tốt của các vị trí. Quay đường tròn đi một bước (@fig:cycc-opening). Từ mới lại là một từ mã. Vì sao vậy?

::: figure fig:cycc-opening {fig=d5-cycc-opening width=0.8}
Từ mã $1101000$ trên một đường tròn có 7 vị trí, theo chiều kim đồng hồ từ đỉnh, và từ $0110100$ sau một bước quay. Các điểm tô đậm là các chữ số 1. Cả hai từ đều thuộc mã trong @ex:cycc-seven.
:::

Câu trả lời biến các từ thành đa thức. Một mã đóng với phép quay là một iđêan của một vành, và một đa thức duy nhất mô tả nó. Từ đa thức này ta đọc ra một ma trận kiểm tra và một bộ mã hóa nhanh bằng phần cứng.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả một mã cyclic bằng đa thức sinh, đa thức kiểm tra, các không điểm hoặc lũy đẳng của nó, và chuyển từ cách mô tả này sang cách khác;
- liệt kê mọi mã cyclic độ dài $n$ trên $\mathbb{F}_q$ khi $\gcd(n, q) = 1$;
- mã hóa và tính hội chứng bằng một thanh ghi dịch;
- chứng minh rằng một mã cyclic phát hiện mọi cụm lỗi ngắn;
- dựng các mã thặng dư bậc hai nhị phân và chứng minh cận căn bậc hai.

## Kiến thức cần có

Từ A4, bạn cần [[quotient-ring|vành thương]], iđêan, phép chia trong $F[x]$ (@thm:pring-division) và định lý phần dư Trung Hoa cho vành (@thm:rcrt-crt). Từ Chương 2, bạn cần mã đối ngẫu và hội chứng, và từ Chương 3, các mã Hamming và Golay. Từ Chương 5, bạn cần các lớp kề chia đường tròn cùng các nhân tử của $x^n - 1$ (@thm:ffc-xn-factor) và phép biến đổi $V_j = v(\alpha^j)$ (@def:ffc-fourier).
