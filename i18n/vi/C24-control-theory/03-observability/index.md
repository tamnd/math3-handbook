---
title: "Tính quan sát được và tính đối ngẫu"
source: content/C24-control-theory/03-observability/index.md
source_hash: "23040eb7"
translator: agent
reviewed_by: ""
---

Chương 2 đã hỏi một điều khiển có thể tới được những trạng thái nào. Chương này hỏi câu hỏi ngược lại: ta biết được gì về trạng thái khi ta chỉ nhìn thấy một đầu ra $y = Cx + Du$? Với hệ tuyến tính $x' = Ax + Bu$, câu trả lời một lần nữa phụ thuộc vào hạng của một ma trận, lần này với các khối $C, CA, \dots, CA^{n-1}$. Ví dụ mở đầu là một vệ tinh mà một trạm theo dõi từ mặt đất. Một trạm đo góc nhìn thấy toàn bộ trạng thái, còn một trạm đo khoảng cách thì không.

::: figure fig:obsv-satellite {fig=c24-obsv-satellite width=0.5}
Vị trí theo kế hoạch $P$ chuyển động trên đường tròn bán kính $1$. Vệ tinh $Q$ có sai số $r$ của bán kính và sai số $s$ của góc. Một trạm đo góc $s$, trạm kia đo khoảng cách, và do đó đo sai số $r$ của bán kính.
:::

## Mục tiêu

Sau chương này bạn có thể:

- quyết định tính quan sát được bằng hạng của ma trận với các khối $C, CA, \dots, CA^{n-1}$, và khôi phục điểm xuất phát từ đầu ra bằng ma trận Gram của tính quan sát được;
- biến mỗi mệnh đề về tính quan sát được thành một mệnh đề về tính điều khiển được và ngược lại;
- quyết định tính phát hiện được (detectability) bằng các trị riêng của $A$ và hạng của ma trận với các khối $\lambda I - A$ và $C$;
- tính ma trận hữu tỉ $G(s) = C(sI - A)^{-1} B + D$ của một hệ, và tìm một thể hiện có số chiều nhỏ nhất;
- dựng một mô hình từ các số $CA^{k-1} B$ bằng các ma trận Hankel khối, và quyết định khi nào các mẫu của đầu ra là đủ.

## Kiến thức cần có

Từ Chương 1 bạn cần các điều khiển chấp nhận được và các phương trình tuyến tính với công thức biến thiên hằng số (@def:fbck-admissible, @prop:fbck-linear). Từ Chương 2 bạn cần ma trận Gram và không gian tới được (@def:ctrb-gramian, @thm:ctrb-image), năng lượng nhỏ nhất (@thm:ctrb-energy) và điều kiện hạng (@thm:ctrb-kalman). Bạn cũng cần phép phân tích và tiêu chuẩn Hautus (@thm:ctrb-decomposition, @thm:ctrb-hautus) và dạng điều khiển được (@thm:ctrb-companion). Từ A1 và A2 bạn cần hạng, định lý Rayleigh (@thm:rayleigh), phân tích giá trị kỳ dị (@thm:svd) và định lý Cayley-Hamilton (@thm:minp-cayley-hamilton). Bạn cũng cần các không gian riêng suy rộng và tiêu chuẩn ổn định (@thm:jor-decomposition, @cor:jor-stability) và chuỗi Neumann (@prop:man-neumann). Từ N1, N2 và N4 bạn cần chuỗi lũy thừa (@cor:ps-uniqueness), định lý hàm ngược (@thm:inverse-function) và hàm mũ ma trận (@prop:lsys-exp-derivative). @sec:obsv-observability và @sec:obsv-duality dùng không gian $L^2$ của N6 và bất đẳng thức Hölder (@thm:lsp-holder).
