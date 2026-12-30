---
title: "Tổng và tích các nghiệm"
source: content/S15-polynomials-and-quadratic-equations/11-sum-product/index.md
source_hash: "ef780d66"
translator: agent
reviewed_by: ""
---

Hãy tìm hai số có tổng bằng 10 và tích bằng 21. Thử vài lần sẽ ra câu trả lời: $1 \cdot 9 = 9$, $2 \cdot 8 = 16$, $3 \cdot 7 = 21$. Hai số đó là 3 và 7. Nhưng không phải lúc nào thử cũng được. Hai số nào có tổng bằng 10 và tích bằng 20? Hai số nào có tổng bằng 10 và tích bằng 26?

Có một phương pháp không cần thử. Lấy một nửa của tổng, $5$, rồi bình phương nó: $25$. Trừ đi tích: $25 - 21 = 4$. Căn bậc hai của $4$ là $2$. Hai số đó là $5 + 2 = 7$ và $5 - 2 = 3$. @fig:vieta-opening cho thấy vì sao phương pháp này đúng. Cắt hình chữ nhật có các cạnh 7 và 3 ở khoảng cách 5 dọc theo cạnh dài của nó, rồi chuyển dải cắt ra. Kết quả là một hình vuông cạnh 5 bị thiếu một góc vuông cạnh 2.

::: figure fig:vieta-opening {fig=s15-vieta-opening width=1}
(a) Một hình chữ nhật có các cạnh 7 và 3, nên có nửa chu vi bằng 10 và diện tích bằng 21. Đường nét đứt cắt ra một dải 2 nhân 3. (b) Dải đó chuyển lên phía trên. Hình nhận được là một hình vuông cạnh 5 thiếu một hình vuông nhỏ cạnh 2 ở góc: $25 - 4 = 21$.
:::

Các thư lại ở Babylon đã giải những bài toán loại này khoảng 4000 năm trước, với cùng các bước lấy một nửa, bình phương và khai căn [@oconnor2000z]. Trong chương này ta nối những bài toán như vậy với phương trình bậc hai. Các số 3 và 7 là các nghiệm của $x^2 - 10x + 21 = 0$. Tổng $10$ và tích $21$ của chúng hiện ra trong các hệ số. Điều này đúng với mọi phương trình bậc hai, và nó cho nhiều kết quả mà không cần giải phương trình.

::: note {for=teachers}
Mục 1 chứng minh hệ thức Vi-ét theo hai cách và dạng tích $a(x - r)(x - s)$. Mục 2 đảo ngược các hệ thức: hai số có tổng và tích cho trước là các nghiệm của một phương trình. Mục 3 tính các biểu thức đối xứng như $r^2 + s^2$ từ các hệ số. Mục 4 đọc dấu của các nghiệm từ các hệ số và cho những cách kiểm tra nhanh một lời giải. Mục 5 xét các phương trình chứa tham số. Các hệ thức dễ phát biểu, và học sinh thích việc nhẩm nghiệm ở Mục 2. Lỗi thường gặp là quên rằng các hệ thức cần các nghiệm thực: luôn tính biệt thức trước. Hãy chọn từ Mục 5 tùy theo lớp học.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. phát biểu và chứng minh hệ thức Vi-ét, và viết một đa thức bậc hai dưới dạng $a(x - r)(x - s)$;
2. tìm hai số khi biết tổng và tích của chúng, và nhẩm nghiệm những phương trình đơn giản;
3. tính các biểu thức như $r^2 + s^2$ và $\frac1r + \frac1s$ từ các hệ số, mà không cần các nghiệm;
4. tìm dấu của các nghiệm mà không giải phương trình, và kiểm tra nhanh một lời giải;
5. giải các bài toán trong đó một điều kiện về các nghiệm quyết định một tham số.

## Kiến thức cần có

Từ Chương 4 bạn cần bình phương của một tổng (@thm:sp-square-sum). Từ Chương 6 bạn cần phương trình có các nghiệm cho trước (@prop:zp-given-roots). Từ Chương 8 bạn cần công thức nghiệm (@thm:qf-formula), biệt thức và số nghiệm (@thm:qf-discriminant), nghiệm kép (@def:qf-double-root) và biệt thức thu gọn (@def:qf-reduced). Từ Chương 10 bạn cần tích lớn nhất của hai số có tổng cho trước (@prop:mm-square-largest).
