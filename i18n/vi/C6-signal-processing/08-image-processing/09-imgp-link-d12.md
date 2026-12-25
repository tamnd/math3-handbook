---
title: "Các mã có độ dài thay đổi"
source: content/C6-signal-processing/08-image-processing/09-imgp-link-d12.md
source_hash: "520d154c"
translator: agent
reviewed_by: ""
---

@alg:imgp-jpeg ghi các số đã làm tròn vào tệp, và hầu hết chúng là $0$. Ta nối bước cuối, tức là mã của chúng bằng các bit, với D12.

## Bước cuối của JPEG {#sec:imgp-d12-link link=D12}

Một [[prefix-code|mã tiền tố]] gán cho mỗi chữ cái của một bảng chữ cái một từ gồm các bit, sao cho không từ nào bắt đầu bằng một từ khác (@def:grd-prefix-code). Vì vậy người đọc không cần dấu ngăn cách giữa các từ. Các độ dài $\ell_1, \dots, \ell_n$ phải thỏa mãn $\sum_i 2^{-\ell_i} \le 1$ (@prop:grd-kraft).

Thuật toán Huffman (@alg:grd-huffman) tìm các độ dài tốt nhất cho các số lần xuất hiện đã cho (@thm:grd-huffman). Chẳng hạn, giả sử $100$ hệ số đã làm tròn có các giá trị và số lần xuất hiện trong bảng này.

| Giá trị | $0$ | $1$ | $-1$ | $2$ | $-2$ |
| --- | --- | --- | --- | --- | --- |
| Số lần | $50$ | $20$ | $20$ | $5$ | $5$ |

Thuật toán ghép hai chữ cái có số lần $5$ trước, rồi đến một chữ cái có số lần $20$, rồi chữ cái kia, và rồi chữ cái $0$. Các độ dài là $1, 2, 3, 4, 4$. Chi phí là $50 \cdot 1 + 20 \cdot 2 + 20 \cdot 3 + 5 \cdot 4 + 5 \cdot 4 = 190$ bit. Một mã dùng ba bit cho mỗi giá trị cần $300$ bit.

JPEG cải thiện điều này nhờ thứ tự của các số [@wallace1992]. Nó đọc một khối theo các đường chéo, từ các côsin chậm đến các côsin nhanh. Vì vậy các số không đến thành những đoạn dài, và một chữ cái duy nhất mô tả một đoạn số không cùng với cỡ của số tiếp theo. Một chữ cái khác nói rằng sau đó chỉ còn các số không. Hệ số đầu tiên của một khối gần với hệ số đầu tiên của khối trước, nên tệp chứa hiệu của chúng.

::: check chk:imgp-link-d12
1. Tính $\sum_i 2^{-\ell_i}$ cho mã của ví dụ.
2. Cả năm giá trị của một bảng chữ cái có cùng số lần xuất hiện $20$. Thuật toán Huffman cần bao nhiêu bit cho $100$ số?
3. Tỉ lệ trong @alg:imgp-jpeg tăng lên. Vì sao các tệp nhỏ đi, dù mã vẫn như cũ?
:::
