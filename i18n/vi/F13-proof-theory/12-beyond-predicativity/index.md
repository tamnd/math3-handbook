---
title: "Vượt ra ngoài tính vị từ: một phác thảo"
source: content/F13-proof-theory/12-beyond-predicativity/index.md
source_hash: "cb9f4e76"
translator: agent
reviewed_by: ""
---

Một tin đồn bắt đầu từ người 1. Người $n$ gọi cho người $2n$ và người $3n + 1$. Những người này lại gọi cho người khác theo cùng quy tắc, và cứ thế tiếp tục. Những ai nghe được tin đồn?

Một câu trả lời đi theo từng vòng. Ở vòng 0, người 1 biết tin đồn, ở vòng 1, những người 2 và 4 nghe được, ở vòng 2 là những người 7, 8 và 13. @fig:impd-opening cho thấy những ai trong số những người từ 1 đến 30 nghe được tin đồn.

::: figure fig:impd-opening {fig=f13-impd-opening width=0.95}
Những ai nghe được tin đồn trong số những người từ 1 đến 30. Mỗi hàng là một vòng, và mỗi mũi tên là một cuộc gọi. Một người không có mũi tên nào đi xuống thì chỉ gọi cho những người có số lớn hơn 30.
:::

Câu trả lời kia không cần đến các vòng. Ta gọi một nhóm người là *đóng* nếu nhóm ấy chứa 1 và, cùng với mỗi người $n$ trong nhóm, cũng chứa $2n$ và $3n + 1$. Những người nghe được tin đồn tạo thành nhóm đóng nhỏ nhất. Câu trả lời này ngắn và chính xác. Nhưng nó nói về *mọi* nhóm đóng, và một trong số đó chính là nhóm mà ta muốn định nghĩa. Trong Chương 11, một định nghĩa như vậy không được phép dùng.

Bây giờ ta cho phép điều đó, một lần. Ta lấy số học Peano và, với mỗi quy tắc thuộc loại này, thêm một ký hiệu cho tập nhỏ nhất đóng dưới quy tắc ấy. Số thứ tự của lý thuyết này lớn hơn $\Gamma_0$. Để đặt tên cho nó, ta lấy một số thứ tự $\Omega$ quá lớn, không thể nào đạt tới được, dùng nó để dựng các tên, rồi để một hàm $\psi$ biến các tên này thành tên của những số thứ tự nhỏ.

Chương này là một phác thảo. Việc lý thuyết này đạt tới mỗi số thứ tự nhỏ hơn số thứ tự của nó được chứng minh đầy đủ. Việc nó không đi xa hơn thì chỉ được phát biểu, cùng với ý tưởng của chứng minh và nguồn.

@sec:impd-opening và @sec:impd-inductive dẫn đến lý thuyết $\mathsf{ID}_1$. @sec:impd-collapsing định nghĩa $\psi$, và @sec:impd-notation làm cho các tên trở thành hữu hạn. @sec:impd-upper nói về cận trên và @sec:impd-lower nói về cận dưới. @sec:impd-pi11 xét một lý thuyết mạnh hơn, @sec:impd-table đặt các lý thuyết của cuốn sách này lên một đường thẳng, và @sec:impd-computing có các chương trình.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các giai đoạn của một định nghĩa quy nạp, và chứng minh một điều bằng quy nạp theo định nghĩa ấy;
- tính các giá trị của $\psi$, và so sánh hai ký hiệu số thứ tự có $\Omega$ và $\psi$;
- giải thích vì sao phép khử cắt của Chương 4 không dùng được cho một điểm bất động nhỏ nhất, và điều gì thay thế nó;
- chứng minh quy nạp siêu hạn trong $\mathsf{ID}_1$ ở dưới số thứ tự Bachmann-Howard;
- nói được phân tích bằng số thứ tự cho bạn biết những gì về một lý thuyết, và những gì nó không cho biết.

## Kiến thức cần có

Bạn cần cận dưới của Chương 4 cùng với bước nhảy của nó (@lem:gent-jump, @thm:gent-lower), và cần @sec:pdic-veblen và @sec:pdic-codes của Chương 11. Từ F3 bạn cần dạng chuẩn Cantor (@thm:oar-cantor-normal-form) và số thứ tự không đếm được đầu tiên. @sec:impd-upper dùng các phép suy dẫn vô hạn của @sec:gent-omega-rule, và @sec:impd-pi11 dùng các lý thuyết của @sec:soar-five.
