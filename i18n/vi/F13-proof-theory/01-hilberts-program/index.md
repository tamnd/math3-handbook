---
title: "Chương trình Hilbert và những gì còn lại"
source: content/F13-proof-theory/01-hilberts-program/index.md
source_hash: "1748897d"
translator: agent
reviewed_by: ""
---

Toán học có chứng minh được rằng chính nó không có mâu thuẫn hay không? Trong những năm 1920, Hilbert tin là có. Ông muốn viết toán học thành các xâu ký hiệu với những quy tắc chính xác, rồi chứng minh bằng các phương tiện hữu hạn rằng những quy tắc ấy không bao giờ dẫn tới $0 = 1$. Vài năm sau, Gödel chỉ ra rằng việc này không thể thực hiện theo cách Hilbert đã dự định.

Chương này kể cả hai phần của câu chuyện với các định nghĩa chính xác và các chứng minh đầy đủ. Sau đó chương đặt câu hỏi còn lại những gì. Câu trả lời là một danh sách các câu hỏi mà ta có thể đặt ra cho bất kỳ lý thuyết nào, và lý thuyết chứng minh nghiên cứu các câu hỏi đó. Phần còn lại của cuốn sách làm việc này cho số học.

@fig:hilp-opening cho thấy một hệ thống thuộc loại này, nhỏ đến mức ta có thể hiểu nó hoàn toàn.

::: figure fig:hilp-opening {fig=f13-hilp-opening width=1.0}
Phép suy dẫn của $SS0 + SS0 = SSSS0$ dưới dạng cây. Kết luận đứng ở dưới cùng. Phía trên mỗi vạch ngang là các đẳng thức mà một quy tắc sử dụng, và tên của quy tắc ở bên phải. Ba lá là các trường hợp riêng của hai quy tắc về tổng.
:::

@sec:hilp-opening bắt đầu với một phép tính gồm tám quy tắc, trong đó ta nhìn thấy được mọi thứ: phép suy dẫn của $2 + 2 = 4$ và một chứng minh rằng $0 = S0$ không có phép suy dẫn nào. @sec:hilp-program giải thích Hilbert muốn gì và vì sao như thế là đủ. @sec:hilp-pra đưa ra một dạng chính xác của “phương tiện hữu hạn”, đó là lý thuyết $\mathsf{PRA}$. @sec:hilp-arithmetization biến các chứng minh thành số và chỉ ra rằng $\mathsf{PRA}$ theo dõi được các tính toán của chính nó. @sec:hilp-second chứng minh định lý bất toàn thứ hai cho mọi lý thuyết chứa $\mathsf{PRA}$, và cho thấy kết quả phụ thuộc nhiều đến mức nào vào công thức nói “là một chứng minh”. @sec:hilp-relative mang tin vui: $\mathsf{PRA}$ thường chứng minh được rằng một lý thuyết phi mâu thuẫn nếu một lý thuyết khác phi mâu thuẫn. @sec:hilp-speedup chỉ ra rằng một lý thuyết mạnh hơn có những chứng minh ngắn hơn nhiều, ngay cả với những câu mà lý thuyết yếu hơn chứng minh được. @sec:hilp-questions liệt kê các câu hỏi của cuốn sách, và @sec:hilp-computing có một chương trình kiểm tra các chứng minh.

Hai mục đầu cần ít chuẩn bị. Trung tâm của chương là @thm:hilp-provable-completeness cùng với hệ quả của định lý này, và Chương 4 và 8 dùng cả hai.

## Mục tiêu

Sau chương này bạn có thể:

- nói được chương trình Hilbert đòi hỏi điều gì, và định lý Gödel loại trừ phần nào của chương trình đó;
- tiến hành các chứng minh trong $\mathsf{PRA}$ bằng quy nạp cho các công thức không có lượng từ;
- chứng minh ba điều kiện suy dẫn được trong $\mathsf{PRA}$, và suy ra định lý bất toàn thứ hai từ các điều kiện đó;
- giải thích vì sao một khẳng định về tính phi mâu thuẫn phụ thuộc vào công thức nói “là một chứng minh”;
- biến một phép diễn giải của một lý thuyết thành một chứng minh trong $\mathsf{PRA}$ của tính phi mâu thuẫn tương đối;
- chứng minh rằng thêm một tiên đề mới có thể rút ngắn các chứng minh nhiều hơn mọi hàm tính được;
- kể ra năm câu hỏi của lý thuyết chứng minh và các câu trả lời cho $\mathsf{PA}$.

## Kiến thức cần có

Từ F2 bạn cần suy diễn tự nhiên (@def:fnd-derivable), các tiên đề của $\mathsf{Q}$ và $\mathsf{PA}$ (@def:pa-robinson, @def:pa-peano-arithmetic) và phép mã hóa các công thức và các phép suy dẫn (@def:inc-godel-number). Bạn cũng cần phát biểu của các định lý bất toàn (@thm:inc-first, @thm:inc-second). Từ F5 bạn cần các hàm đệ quy nguyên thủy cùng các tính chất đóng của chúng (@def:prec-primitive-recursive, @thm:prec-closure, @prop:prec-course-of-values). Bạn cũng cần định lý dạng chuẩn Kleene (@thm:murec-normal-form), các công thức $\Sigma_1$ (@def:ginc-sigma-one) và định lý Löb (@thm:ginc-lob). Từ F7, sẽ có ích nếu bạn biết cách so sánh các lý thuyết theo độ mạnh (@sec:tstr-ways).
