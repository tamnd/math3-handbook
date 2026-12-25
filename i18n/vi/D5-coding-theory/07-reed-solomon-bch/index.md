---
title: "Mã Reed-Solomon và mã BCH"
source: content/D5-coding-theory/07-reed-solomon-bch/index.md
source_hash: "5e3cd736"
translator: agent
reviewed_by: ""
---

Một vết bẩn che mất một góc của mã QR, nhưng điện thoại vẫn đọc được nó. Một vết xước chạy ngang đĩa compact, nhưng bản nhạc vẫn tiếp tục phát. Trong cả hai trường hợp, một số chữ cái của một từ mã bị sai hoặc bị mất. Làm sao phần còn lại trả lại được thông điệp?

::: figure fig:rsb-opening {fig=d5-rsb-opening width=0.62}
Mười hai giá trị của đa thức $f = x^3 + 3x^2 + 1$ trên $\mathbb{F}_{13}$ tại $x = 1, \dots, 12$. Hai giá trị trong số đó đã bị thay đổi trên đường truyền. Các điểm rỗng là các giá trị đã được gửi tại hai vị trí đó.
:::

Thông điệp là một đa thức, và từ mã là danh sách các giá trị của nó (@fig:rsb-opening). Một đa thức bậc nhỏ có ít nghiệm, nên hai danh sách như vậy khác nhau ở nhiều chỗ. Chỉ riêng sự kiện này đã cho ta các mã Reed-Solomon. Khoảng cách của chúng là lớn nhất mà cận Singleton cho phép.

## Mục tiêu

Sau chương này, bạn có thể:

- mã hóa bằng một mã Reed-Solomon theo các giá trị và theo phép chia, và chứng minh rằng hai cách cho cùng một mã;
- tìm mã đối ngẫu của một mã Reed-Solomon tổng quát;
- chứng minh cận BCH, và dựng một mã BCH với một khoảng cách được hứa trước;
- chuyển từ một mã trên một trường lớn sang một mã trên một trường nhỏ, và mô tả mã đối ngẫu bằng vết;
- ghép hai mã bằng phép nối tiếp, và trải một cụm lỗi ra bằng phép xen kẽ.

## Kiến thức cần có

Từ A4, bạn cần cận cho số nghiệm của một đa thức (@thm:pring-roots), và từ A2, bạn cần phép nội suy Lagrange (@prop:dual-lagrange). Từ Chương 4, bạn cần cận Singleton và các mã MDS. Từ Chương 5, bạn cần vết và phép biến đổi $V_j = v(\alpha^j)$ (@def:ffc-fourier), và từ Chương 6, bạn cần tập xác định của một mã cyclic (@thm:cycc-zeros).
