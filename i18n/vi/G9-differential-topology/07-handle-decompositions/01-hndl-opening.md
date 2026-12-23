---
title: "Xây bằng những viên gạch"
source: content/G9-differential-topology/07-handle-decompositions/01-hndl-opening.md
source_hash: "0220f0e5"
translator: agent
reviewed_by: ""
---

Tại một điểm tới hạn có chỉ số $\lambda$, một ô có số chiều $\lambda$ được thêm vào, sai khác một đồng luân (@thm:mrse-cell). Một ô thì mỏng, còn một đa tạp thì dày. Vậy ta làm cho ô dày lên: viên gạch ứng với chỉ số $\lambda$ trong số chiều $n$ là tích $D^\lambda \times D^{n-\lambda}$, và nó được dán dọc theo $S^{\lambda-1} \times D^{n-\lambda}$.

## Các viên gạch của một mặt

Trong số chiều $2$ có ba loại viên gạch. Một đĩa $D^0 \times D^2$ được đặt lên bàn. Một dải $D^1 \times D^1$ được dán ở hai đầu $S^0 \times D^1$. Một nắp $D^2 \times D^0$ được dán dọc theo toàn bộ mép $S^1$ của nó.

Hãy lấy một đĩa, dán một dải vào mép của đĩa, rồi đậy kín bằng các nắp. Có hai cách dán dải, như với hai dải giấy của @fig:tubn-opening. Nếu dải không bị xoắn, đĩa và dải tạo thành một hình vành khăn, có hai mép. Hai nắp đậy kín nó, và kết quả là mặt cầu $S^2$. Nếu dải bị xoắn nửa vòng, đĩa và dải tạo thành một dải Möbius, có một mép. Một nắp đậy kín nó, và kết quả là mặt phẳng xạ ảnh.

| Mặt | Số đĩa | Số dải | Số nắp | $\chi$ |
| --- | --- | --- | --- | --- |
| mặt cầu, xây từ một đĩa và một nắp | $1$ | $0$ | $1$ | $2$ |
| mặt cầu, xây với một dải không xoắn | $1$ | $1$ | $2$ | $2$ |
| mặt phẳng xạ ảnh | $1$ | $1$ | $1$ | $1$ |
| mặt xuyến | $1$ | $2$ | $1$ | $0$ |

Đặc trưng Euler bằng số đĩa, trừ đi số dải, cộng với số nắp. Mặt cầu có hai danh sách trong bảng này. Danh sách thứ hai có thêm một dải và một nắp, và hai viên gạch này khử lẫn nhau.

## Các câu hỏi của chương này

1. Kết quả của phép dán phụ thuộc vào điều gì? Mép của viên gạch có các góc, và dải có thể bị xoắn. @sec:hndl-handles trả lời cả hai điểm này.
2. Những đa tạp nào có thể được xây như thế? Mọi đa tạp compact đều xây được, vì mỗi đa tạp compact có một hàm Morse. @sec:hndl-morse biến một điểm tới hạn thành một viên gạch và một viên gạch thành một điểm tới hạn.
3. Ta có thể chọn thứ tự không? Ta có thể dán tất cả các đĩa trước, rồi tất cả các dải, và cứ như thế (@sec:hndl-order). Đọc từ trên xuống, một nắp là một đĩa và một đĩa là một nắp.
4. Những số nào mô tả danh sách này? Mỗi viên gạch chỉ số $\lambda + 1$ chạy qua mỗi viên gạch chỉ số $\lambda$ một số lần nào đó. Các số này tạo thành các ma trận, và từ các ma trận này ta biết được đồng điều (@sec:hndl-complex).
5. Những thay đổi nào của danh sách giữ nguyên đa tạp? Một dải có thể trượt qua một dải khác (@sec:hndl-slides). Chừng đó đã đủ để tìm ra mọi mặt đóng (@sec:hndl-surfaces), và đó là một ngôn ngữ tốt trong các số chiều $3$ và $4$ (@sec:hndl-low).

Hình vẽ một dải trên một đĩa che giấu hai điều: phần được dán $S^{\lambda-1} \times D^{n-\lambda}$ xoay quanh mặt cầu $S^{\lambda-1}$ như thế nào, và mặt cầu này có thể bị thắt nút.

::: check chk:hndl-opening
1. Hai dải được dán cạnh nhau vào một đĩa, và cả hai đều không bị xoắn. Cần bao nhiêu nắp để đậy kín mặt này, và đó là mặt nào?
2. Hai dải không xoắn được dán vào một đĩa sao cho các đầu của chúng xen kẽ nhau dọc theo mép. Kết quả có bao nhiêu mép?
3. Xem như một không gian, $D^\lambda \times D^{n-\lambda}$ là gì? Các viên gạch ứng với hai giá trị khác nhau của $\lambda$ khác nhau ở điểm nào?
4. Hãy xây một hình vành khăn và một dải Möbius mà không dùng nắp. Trong mỗi trường hợp $\chi$ bằng bao nhiêu?
:::
