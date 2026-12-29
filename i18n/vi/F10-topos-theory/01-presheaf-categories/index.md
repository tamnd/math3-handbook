---
title: "Phạm trù các tiền bó, vũ trụ của các tập biến thiên"
source: content/F10-topos-theory/01-presheaf-categories/index.md
source_hash: "9a3dfd35"
translator: agent
reviewed_by: ""
---

Một tập hợp của toán học không thay đổi. Nhưng nhiều thứ mà toán học nghiên cứu thì thay đổi. Chẳng hạn, các thành viên của một câu lạc bộ, các nghiệm của một phương trình trên một vành lớn dần, và một đồ thị. @fig:pshf-opening cho thấy một sổ tên trong hai ngày. Nếu ta hỏi vào ngày thứ nhất “tên này có phải là một thành viên không?”, thì câu hỏi có ba câu trả lời chứ không phải hai: bây giờ, ngày mai và không bao giờ.

::: figure fig:pshf-opening {fig=f10-pshf-opening width=0.8}
Sổ tên hôm nay và ngày mai. Mỗi mũi tên đưa một tên của hôm nay tới mục của nó ngày mai, và các mũi tên từ Ann và Bo gặp nhau. Các thành viên được tô màu. Bên trái là câu trả lời cho câu hỏi “tên này có phải là một thành viên không?”, hỏi vào hôm nay.
:::

Chương này xem xét nghiêm túc các tập biến thiên như thế. Chúng là các tiền bó trên một phạm trù nhỏ, và chúng tạo thành một thế giới trong đó ta làm được gần như toàn bộ lý thuyết tập hợp. Ở đó có tích, tập con, tập các hàm và tập các tập con, và có một vật $\Omega$ các giá trị chân lý. Điều thay đổi là logic: logic ấy là logic trực giác, và nó chỉ là logic cổ điển khi mỗi thay đổi đều đảo ngược được.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một tiền bó như một tập biến thiên theo các giai đoạn, và vẽ các tiền bó biểu diễn được của một phạm trù nhỏ;
- tính giới hạn, ảnh và tiền bó con theo từng giai đoạn, và kiểm tra xem một ánh xạ giữa các tiền bó có phải là đơn cấu hay toàn cấu không;
- liệt kê các sàng (sieve) của một phạm trù hữu hạn, và tính $\Omega$ và ánh xạ phân loại của một tiền bó con;
- tính một vật lũy thừa và một vật tập lũy thừa của các tiền bó nhỏ;
- tính giá trị của một phép kéo theo và một phép phủ định theo từng giai đoạn, và chứng minh rằng logic là cổ điển khi và chỉ khi phạm trù là một grupoit;
- mô tả một phạm trù lát cắt của các tiền bó như các tiền bó trên một phạm trù các phần tử, và tính ba hàm tử của một phép đổi giai đoạn.

## Kiến thức cần có

Từ F6 bạn cần các tiền bó và bổ đề Yoneda (@thm:yon-lemma), và phạm trù các phần tử (@def:yon-elements). Bạn cũng cần giới hạn trong các phạm trù hàm tử (@thm:lim-pointwise), phép liên hợp (@def:adj-adjunction) và vật lũy thừa của các tiền bó (@thm:mcc-presheaf-ccc). Các mở rộng Kan (@thm:kan-adjoint) chỉ xuất hiện trong một nhận xét. Từ F2 bạn cần các đại số Boole (@def:bool-algebra), và từ A3 bạn cần tác động nhóm (@def:act-action).
