---
title: Hạng tử đồng dạng và tính chất phân phối
source: content/S11-expressions-and-equations/03-like-terms/index.md
source_hash: "3d1ebbe2"
translator: agent
reviewed_by: ""
---

Đổ một túi thẻ ra bàn. Có thẻ dài và có thẻ là ô vuông nhỏ. Có thẻ có màu và có thẻ màu trắng với viền nét đứt, và một thẻ trắng triệt tiêu một thẻ màu cùng hình dạng. Các thẻ trên bàn cộng lại được bao nhiêu? Trước hết hãy phân loại chúng, như @fig:lik-opening. Sau đó ghép mỗi thẻ trắng với một thẻ màu cùng hình dạng, rồi bỏ cả hai đi. Còn lại hai thẻ dài và hai ô vuông nhỏ.

::: figure fig:lik-opening {fig=s11-lik-opening width=0.85}
Một đống thẻ đại số, được phân loại theo hình dạng. Một thẻ dài là $x$, một ô vuông nhỏ là $1$, còn một thẻ trắng nét đứt là số đối của thẻ màu. Các cặp được khoanh lại triệt tiêu nhau, và còn lại $2x + 2$.
:::

Trong chương này, bạn học cách làm điều tương tự với biểu thức. Bạn phân loại các phần của một biểu thức, gộp các phần cùng loại lại với nhau, và phá ngoặc. Kết quả là một biểu thức ngắn hơn có cùng giá trị với mọi số.

::: note {for=teachers}
Chương này dạy hai công cụ dùng trong mọi bài làm sau này với biểu thức: thu gọn các hạng tử đồng dạng, và tính chất phân phối cùng chiều ngược lại của nó, đặt nhân tử chung. Thẻ đại số và mô hình diện tích cho mỗi quy tắc một hình vẽ. Hãy chú ý bốn lỗi thường gặp. Người học viết $3(x + 2)$ thành $3x + 2$, chỉ nhân với hạng tử đầu tiên. Người học viết $2x + 3y$ thành $5xy$. Người học viết $x + x$ thành $x^2$. Người học viết $-(x - 4)$ thành $-x - 4$. Hãy yêu cầu người học kiểm tra mỗi bước bằng một số, như ở @sec:simplifying. Wu [@wu2020] xem tính chất phân phối là nền tảng của các quy tắc đại số.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- gọi tên các hạng tử, các hệ số và hạng tử tự do của một biểu thức;
- thu gọn các hạng tử đồng dạng, kể cả các hạng tử âm, và giải thích vì sao bằng thẻ;
- khai triển một tích có dấu ngoặc, và giải thích vì sao bằng mô hình diện tích;
- phân tích một biểu thức thành nhân tử bằng cách đặt nhân tử chung;
- thu gọn một biểu thức bậc nhất và kiểm tra kết quả bằng các số.

## Trước khi bắt đầu

Bạn cần [[variable|biến]] và [[expression|biểu thức]] ở Chương 1, cách tìm [[value-of-expression|giá trị của biểu thức]], và cách lập [[table-of-values|bảng giá trị]]. Bạn cũng cần các quy tắc dấu với số âm: $-(-4) = 4$ và $(-2) \cdot 3 = -6$.
