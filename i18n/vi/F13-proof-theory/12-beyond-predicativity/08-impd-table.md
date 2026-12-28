---
title: "Một bảng các lý thuyết, và ý nghĩa của nó"
source: content/F13-proof-theory/12-beyond-predicativity/08-impd-table.md
source_hash: "26bab219"
translator: agent
reviewed_by: ""
---

Ta đặt các lý thuyết của tập sách này, và một số lý thuyết ở trên chúng, vào một bảng. Sau đó ta hỏi phần đã biết kết thúc ở đâu, và một bảng như vậy cho ta biết điều gì.

## Bảng

| Số thứ tự | Lý thuyết | Nguồn |
| --- | --- | --- |
| $\omega^\omega$ | $\mathsf{RCA}_0$, $\mathsf{WKL}_0$ | bài tổng quan, Định lý 5.10 |
| $\varepsilon_0$ | $\mathsf{PA}$, $\mathsf{ACA}_0$ | @cor:gent-ordinal-of-pa, @cor:soar-aca-ordinal |
| $\Gamma_0$ | $\mathsf{ATR}_0$; lý thuyết kiểu có các vũ trụ và không có kiểu W | bài tổng quan, Định lý 5.10; Rathjen, Định lý 7.1 |
| $\psi(\varepsilon_{\Omega + 1})$ | $\mathsf{ID}_1$; $\Pi^1_1\text{-}\mathsf{CA}_0$ không có tham số | @thm:impd-upper; Freund, Mục 7 |
| $\psi_0(\Omega_\omega)$ | $\Pi^1_1\text{-}\mathsf{CA}_0$, $\mathsf{ID}_{< \omega}$ | bài tổng quan, Định lý 5.13 |
| $\psi_0(\varepsilon_{\Omega_\omega + 1})$ | $\Pi^1_1\text{-}\mathsf{CA} + \mathsf{BI}$ | bài tổng quan, Định lý 5.13 |
| $\psi_0(\varepsilon_{\mathrm{I} + 1})$ | $\Delta^1_2\text{-}\mathsf{CA} + \mathsf{BI}$; lý thuyết kiểu có một vũ trụ và có các kiểu W | bài tổng quan, Định lý 5.14; Rathjen, Định lý 5.2 |

Bài tổng quan là [@rathjensieg2024], bài của Rathjen là [@rathjen2017], và bài của Freund là [@freund2022]. Cuốn sách này chứng minh cả hai cận cho $\varepsilon_0$, và cận dưới cho $\mathsf{ID}_1$ (@thm:impd-lower). Mọi cận khác đều lấy từ các nguồn và không được chứng minh ở đây. @fig:impd-table cho thấy thứ tự của chúng.

::: figure fig:impd-table {fig=f13-impd-table width=0.95}
Các số thứ tự của bảng, từ dưới lên. Mỗi thanh có các lý thuyết của nó. Hình không theo tỉ lệ: hữu hạn tổng và lũy thừa của $\omega$ không bao giờ dẫn từ một số thứ tự của bảng đến số kế tiếp trong bảng.
:::

Lý thuyết $\mathsf{PRA}$ không có biến tập hợp $X$ (@def:gent-pax), nên nó không có trong bảng. Theo @cor:soar-friedman, $\mathsf{WKL}_0$ không chứng minh được nhiều câu $\Pi_2$ hơn $\mathsf{PRA}$. Một lý thuyết không có chỉ số $0$ có quy nạp cho mọi công thức trong ngôn ngữ của nó. Ký hiệu $\mathsf{BI}$ chỉ quy nạp siêu hạn dọc theo mỗi thứ tự tốt cho mọi công thức. Và $\Delta^1_2\text{-}\mathsf{CA}$ là tiên đề nội hàm cho những công thức viết được cả với $\forall Z_1 \exists Z_2$ lẫn với $\exists Z_1 \forall Z_2$ ở phía trước. Chữ $\mathrm{I}$ thay cho một ký hiệu còn lớn hơn nữa, đóng dưới $\xi \mapsto \Omega_\xi$.

Các lý thuyết kiểu ở đây là của Martin-Löf, và Rathjen so sánh chúng với các lý thuyết tập hợp và với số học bậc hai. Khi không có kiểu W, ngay cả vô hạn vũ trụ cũng chỉ dẫn đến $\Gamma_0$. Tiên đề đơn trị không làm thay đổi điều này [@rathjen2017, Hệ quả 7.2]. Một kiểu W (@def:indt-w-type) là một định nghĩa quy nạp về các cây bị chặn dưới tốt. Một vũ trụ cùng với các kiểu W có cùng sức mạnh như $\Delta^1_2\text{-}\mathsf{CA} + \mathsf{BI}$, và cả hai chứng minh cùng những câu $\Pi_2$. Vậy chính các định nghĩa quy nạp, chứ không phải các vũ trụ, tạo ra sự khác biệt lớn.

## Phần đã biết kết thúc ở đâu

Đối với tiên đề nội hàm cho mọi công thức $\Pi^1_2$, có những phân tích bằng số thứ tự của Rathjen, và Arai đã tìm ra những con đường khác đến các lý thuyết ở trên $\Delta^1_2\text{-}\mathsf{CA}$ [@rathjensieg2024, Phụ lục D.2]. Tên của các số thứ tự ở đó cần nhiều quy tắc mới. Đối với số học bậc hai đầy đủ, có tiên đề nội hàm cho mọi công thức, bài tổng quan nói: “Mục tiêu đưa ra một phân tích bằng số thứ tự cho số học bậc hai đầy đủ vẫn chưa đạt được” [@rathjensieg2024, Mục 5.3.2]. Đây là văn bản của bản sửa đổi tháng 2 năm 2024.

Có những tuyên bố mới hơn. T. Arai đưa ra một phân tích bằng số thứ tự cho một lý thuyết tập hợp có tiên đề thu thập cho các công thức $\Pi_N$, với mỗi $N$ cố định [@arai2023]. Trong Định lý 1.4 của mình, ông lấy giới hạn theo mọi $N$ và phát biểu một số thứ tự của số học bậc hai đầy đủ. H. Towsner thông báo một phân tích cho toàn bộ số học bậc hai [@towsner2024]. Văn bản ấy được ghi là công việc đang tiến hành, và nó chưa tính ra các cận. Một văn bản thứ hai xét một phần gần với tiên đề nội hàm cho các công thức $\Pi^1_2$ không có tham số [@towsner2025]. Vào ngày 28 tháng 12 năm 2026, cả ba đều là bản thảo, và ta không tìm thấy bản nào của chúng đã qua phản biện. Không kết quả nào của cuốn sách này dựa vào chúng.

## Một số thứ tự cho ta biết điều gì

Một phân tích bằng số thứ tự cho một lý thuyết $T$ thường cho nhiều hơn một con số. Ta đã thấy mọi phần của nó đối với $\mathsf{PA}$.

- *Tính phi mâu thuẫn.* Chỉ cần một nguyên lý vượt ra ngoài các phương pháp hữu hạn luận: một dãy giảm nhất định gồm các tên phải kết thúc (@thm:gent-consistency).
- *Hàm.* Ta nói được những chương trình nào được $T$ chứng minh là toàn phần. Đối với $\mathsf{PA}$, đó là các hàm ở dưới một $F_\alpha$ nào đó với $\alpha < \varepsilon_0$ (@thm:ptot-classification).
- *Giới hạn.* Số thứ tự cho ta hai con đường đến một mệnh đề đúng mà $T$ không chứng minh. Một mệnh đề như vậy có thể kéo theo, và điều này chứng minh được trong $T$, rằng số thứ tự của $T$ được sắp thứ tự tốt, như định lý Kruskal và định lý có khe hở. Hoặc mệnh đề ấy có thể cho ta một chương trình mà $T$ không chứng minh được là toàn phần, như trò chơi của Hercules.

Số thứ tự *không* cho ta biết điều gì? Nó không làm cho một lý thuyết trở nên chắc chắn. Nói rằng $\varepsilon_0$ được sắp thứ tự tốt cũng là một khẳng định, và ai nghi ngờ $\mathsf{PA}$ thì cũng có thể nghi ngờ khẳng định này. Cái lợi là ở chỗ một câu hỏi về mọi chứng minh trở thành một câu hỏi về một thứ tự cụ thể. Đối với những cái tên có $\Omega$, điều này khó thấy hơn: chứng minh của ta rằng chúng được sắp thứ tự tốt dùng một tập không đếm được (@thm:impd-notation).

Và số thứ tự không xác định lý thuyết. Lý thuyết $\mathsf{PA}$ thêm mọi câu đúng của số học làm tiên đề mới vẫn có số thứ tự $\varepsilon_0$ (@sec:gent-boundedness). Lý thuyết ấy chứng minh được nhiều chương trình hơn hẳn là toàn phần. Hai lý thuyết $\mathsf{RCA}_0$ và $\mathsf{WKL}_0$ có cùng số thứ tự, nhưng chỉ một trong hai chứng minh định lý Heine và Borel. Vậy bảng này sắp thứ tự các lý thuyết theo một thước đo, chứ không theo độ lớn của chúng. Và nó dừng lại ở rất xa phía dưới các tiên đề thông thường của lý thuyết tập hợp.

::: check chk:impd-table

1. Những hàng nào nằm giữa lý thuyết kiểu có các vũ trụ và không có kiểu W và lý thuyết kiểu có một vũ trụ và có các kiểu W?
2. Cuốn sách này chứng minh đầy đủ, với cả hai cận, những hàng nào của bảng?
3. Vì sao số thứ tự của $\mathsf{PA}$ không đổi nếu ta thêm câu $\mathrm{Con}_{\mathsf{PA}}$, mặc dù lý thuyết mới chứng minh được nhiều hơn?
:::
