---
title: Giới hạn của hàm số và tính liên tục
source: content/N1-calculus/05-continuity/index.md
source_hash: "a67a35e3"
translator: agent
reviewed_by: ""
---

Ở trường phổ thông, ta tìm giới hạn bằng cách thay số vào công thức, hoặc rút gọn trước khi công thức cho $0/0$. Hàm liên tục là hàm có đồ thị vẽ được mà không nhấc bút. Cả hai quy tắc đều đúng với các hàm ở phổ thông, nhưng đều sai với những hàm khác. @fig:cont-failures vẽ ba hàm mà các quy tắc này không xử lý được: một hàm có bước nhảy, một hàm có lỗ thủng, và một hàm dao động ngày càng nhanh.

::: figure fig:cont-failures {fig=n1-continuity-failures width=1}
Ba cách gián đoạn tại một điểm. (a) Một bước nhảy: hai giới hạn một phía tồn tại và khác nhau; dấu ngoặc nhọn đánh dấu bước nhảy. (b) Một điểm gián đoạn bỏ được: giới hạn tồn tại, nhưng giá trị của hàm nằm ở chỗ khác. (c) Một dao động: $\sin(1/x)$ (Chương 16 định nghĩa $\sin$) dao động giữa $-1$ và 1 ngày càng dày gần 0, và không có giới hạn một phía nào tại 0.
:::

Chương này định nghĩa giới hạn của hàm số bằng $\varepsilon$ và $\delta$, theo cách của giới hạn của dãy ở Chương 2. Trước hết là một hình vẽ: một hình chữ nhật quanh một điểm của đồ thị, có chiều cao là dung sai trên các giá trị và chiều rộng là dung sai trên các biến. Sau đó tiêu chuẩn dãy nối các giới hạn mới với các giới hạn cũ, nên các quy tắc cho tổng, tích và thương của dãy chuyển sang hàm số mà không cần chứng minh lại. Khi đã có giới hạn, định nghĩa tính liên tục rất ngắn, và các hàm liên tục gồm mọi đa thức, thương của các đa thức, các căn và hợp của chúng. Chương kết thúc với các cách một hàm có thể không liên tục, và với một bộ sưu tập các hàm dùng để thử định nghĩa. Sau đó Chương 6 chứng minh tính liên tục trên một khoảng cho ta điều gì: định lý giá trị trung gian và định lý giá trị lớn nhất nhỏ nhất.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh từ định nghĩa rằng một đa thức hay một hàm hữu tỉ có một giới hạn cho trước, bằng cách biến mỗi $\varepsilon$ thành một $\delta$;
- tính giới hạn một phía và giới hạn tại vô cùng, và dùng hai dãy để chỉ ra rằng một giới hạn không tồn tại;
- dùng tiêu chuẩn dãy để chuyển các kết quả về dãy thành các kết quả về hàm số;
- chứng minh rằng tổng, tích, thương và hợp của các hàm liên tục là hàm liên tục;
- phân loại một điểm gián đoạn là bước nhảy, gián đoạn bỏ được hay gián đoạn cốt yếu, và chứng minh rằng một hàm đơn điệu chỉ có các bước nhảy;
- giải thích hàm Dirichlet, hàm Thomae và $x \sin(1/x)$ liên tục tại những điểm nào.

## Kiến thức cần có

Bạn cần giới hạn của dãy theo $\varepsilon$ và $N$ (@def:sequence-limit), tính duy nhất của nó (@thm:limit-unique), các quy tắc tính giới hạn của tổng, tích và thương (@thm:limit-algebra), và định lý kẹp (@thm:squeeze) ở Chương 2. Từ Chương 1, bạn cần cận trên đúng (@def:reals-supremum), tính trù mật của các số hữu tỉ (@thm:reals-rationals-dense) và bất đẳng thức tam giác $|x + y| \le |x| + |y|$ (@thm:reals-triangle). Một chứng minh dùng sự kiện $\mathbb{Q}$ đếm được, ở Chương 10 của F1. Các hàm $\sin$ và $\sqrt{\phantom{x}}$ xuất hiện trong các ví dụ; Chương 16 định nghĩa $\sin$, còn Chương 1 chứng minh căn bậc hai tồn tại (@thm:reals-nth-root).
