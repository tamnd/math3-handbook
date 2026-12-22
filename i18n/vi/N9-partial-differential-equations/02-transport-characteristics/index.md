---
title: "Phương trình vận chuyển và phương pháp đường đặc trưng"
source: content/N9-partial-differential-equations/02-transport-characteristics/index.md
source_hash: "cdc97762"
translator: agent
reviewed_by: ""
---

Một nhà máy thả ra một làn khói, và một luồng gió đều 3 m/s mang nó đi dọc một con đường thẳng. Một trạm đo đặt cách nhà máy 900 m trên con đường đo nồng độ khói. Cái nó đo bây giờ là khói mà nhà máy thả ra 300 giây trước. Nồng độ $u(x, t)$ phụ thuộc vào hai biến, và nó thỏa mãn một phương trình đạo hàm riêng, $u_t + 3u_x = 0$. Nhưng một người quan sát đi theo gió thì không thấy thay đổi nào cả. @fig:pfo-opening cho thấy cả hai góc nhìn.

::: figure fig:pfo-opening {fig=n9-pfo-opening width=0.95}
(a) Một biên dạng $g$ di chuyển sang phải với tốc độ $b = 1$ và không đổi hình dạng; các thời điểm là $0$, $1$ và $2$. (b) Mặt phẳng $(x, t)$. Nghiệm $u(x, t) = g(x - bt)$ là hằng dọc theo mỗi đường thẳng $x = \xi + bt$, và đường đậm mang đỉnh của biên dạng.
:::

Chương này giải các phương trình cấp một theo cách đó. Một phương trình như vậy cho trước đạo hàm của $u$ dọc theo một họ đường cong, nên trên mỗi đường cong nó là một phương trình vi phân thường. N4 cho sự tồn tại của các đường cong này và sự phụ thuộc trơn của chúng vào điểm xuất phát.

Bây giờ cho tốc độ phụ thuộc vào chính $u$: các giá trị lớn đi nhanh hơn các giá trị nhỏ. Các đường cong vẫn là đường thẳng, nhưng chúng không còn song song, và hai đường có thể gặp nhau. Với dữ kiện ban đầu trơn $u(x, 0) = \frac{1}{1 + x^2}$ và phương trình $u_t + uu_x = 0$, nghiệm trơn tồn tại đến $t = \frac{8}{3\sqrt3} = 1.5396$ và không xa hơn. Làm thế nào tìm ra con số này, và điều gì hỏng ở đó? Định lý trung tâm của chương trả lời cả hai câu hỏi.

## Mục tiêu

Sau chương này bạn có thể:

- giải $u_t + b \cdot \nabla u = f - cu$ với $b$ và $c$ là hằng, và giải thích công thức bằng cách đi theo một điểm chuyển động;
- giải một phương trình vận chuyển có vận tốc biến thiên qua dòng của trường vận tốc;
- lập hệ đặc trưng của một phương trình tựa tuyến tính, và quyết định dữ kiện trên một đường cong hay một mặt có xác định một nghiệm gần một điểm hay không;
- tìm thời điểm nghiệm của $u_t + a(u)u_x = 0$ bị vỡ, và chứng minh rằng không có nghiệm $C^1$ nào đi xa hơn;
- giải phương trình liên tục bằng định thức Jacobi của một dòng, và tìm tốc độ tăng trưởng của một quần thể có cấu trúc tuổi;
- nói $g(x - bt)$ là nghiệm của phương trình vận chuyển theo nghĩa nào khi $g$ có bước nhảy;
- lập trình lược đồ ngược gió, chứng minh chặn sai số của nó, và chọn bước thời gian cho nó.

## Kiến thức cần có

Từ Chương 1 bạn cần các khái niệm tuyến tính và tựa tuyến tính (@def:pcl-order-linear) và cách rút ra phương trình vận chuyển từ một định luật cân bằng (@sec:pcl-models).

Từ N4 bạn cần các dòng (@def:exu-flow, @thm:exu-flow), tính duy nhất cho bài toán giá trị ban đầu (@lem:exu-uniqueness), và sự phụ thuộc trơn của nghiệm vào giá trị ban đầu (@cor:dep-ck). Bạn cũng cần công thức Liouville (@thm:dep-liouville). Từ N2 bạn cần quy tắc dây chuyền và định lý hàm ngược (@thm:inverse-function). @sec:pfo-continuity dùng phép đổi biến của N6 (@thm:cvar-change-of-variables), và @sec:pfo-generalized dùng [[mollifier|các hàm làm trơn]] (@prop:lsp-mollify). Định lý Fubini, định lý hội tụ bị trội, bất đẳng thức Grönwall và @lem:li-differentiate-under cũng được dùng đến.

Các điểm của $\mathbb{R}^n$ được viết bằng chữ nghiêng thường, như trong mọi cuốn sách về sau, và $\nabla u$ là gradient chỉ theo các biến không gian $x$. Mọi hàm đều là hàm thực.

Ta nói $u$ thuộc lớp $C^1$ trên $\mathbb{R}^n \times [0, T)$ nếu mọi đạo hàm riêng cấp một của nó tồn tại và liên tục ở đó, với đạo hàm theo $t$ tại $t = 0$ là đạo hàm phải. Một hàm như vậy có một mở rộng lớp $C^1$ sang $t < 0$, cho bởi $u(x, -t) = 2u(x, 0) - u(x, t)$ với $0 < t < T$. Vậy quy tắc dây chuyền đúng đến tận $t = 0$. Trên $[0, \infty) \times [0, \infty)$, ta hiểu cùng điều đó ở cả hai cạnh.
