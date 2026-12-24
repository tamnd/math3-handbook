---
title: "Poset forcing, tập trù mật và bộ lọc generic"
source: content/F9-forcing/04-forcing-posets/index.md
source_hash: "dbca62d9"
translator: agent
reviewed_by: ""
---

Bạn biết một danh sách các tập số tự nhiên, và bạn muốn có một tập không nằm trong danh sách. Bạn có thể dựng tập này từ những mẩu nhỏ. Mỗi mẩu là hữu hạn, và mỗi mẩu làm cho tập mới khác thêm một tập nữa của danh sách. @fig:fpos-opening cho thấy những bước đầu tiên với một danh sách bắt đầu bằng tập rỗng, tập $\omega$, các số chẵn, các số nguyên tố và các số chính phương.

::: figure fig:fpos-opening {fig=f9-fpos-opening width=0.95}
Các mẩu hữu hạn của một tập $b \subseteq \omega$. Dấu 1 ở vị trí $k$ nói rằng $k$ thuộc $b$, dấu 0 nói rằng $k$ không thuộc $b$, và một ô trống nói rằng chưa có gì được quyết định. Mỗi hàng thêm những gì mà một yêu cầu cần đến, được tô màu: tập $b$ phải khác tập $a_n$ của danh sách. Vòng tròn đánh dấu vị trí khác nhau. Hai yêu cầu cuối đã được mẩu thứ ba đáp ứng.
:::

Nếu một mô hình $M$ của lý thuyết tập hợp là đếm được, thì nhìn từ bên ngoài, các tập số tự nhiên trong $M$ tạo thành một danh sách như vậy. Cùng phương pháp đó dựng được một tập $b$ không thuộc $M$. Nhưng ta muốn nhiều hơn. Ta muốn thêm $b$ vào $M$ và nhận được một mô hình lớn hơn của ZFC. Muốn vậy, tập $b$ phải có càng ít tính chất đặc biệt càng tốt. Chương này làm cho câu vừa rồi trở nên chính xác.

Mục 4.1 hỏi một tập đáp ứng một danh sách đếm được các yêu cầu thì trông như thế nào. Mục 4.2 biến các mẩu thành các điều kiện của một poset, và biến các yêu cầu thành các tập trù mật. Mục 4.3 định nghĩa các bộ lọc generic. Với một mô hình đếm được, các bộ lọc này tồn tại, và chúng không thuộc mô hình nếu mỗi điều kiện có hai mở rộng không tương thích. Mục 4.4 xem các bộ lọc generic cho ta những gì: một số thực mới, một ánh xạ từ $\omega$ lên một số thứ tự lớn, hoặc nhiều số thực khác nhau. Mục 4.5 so sánh việc này với định lý phạm trù Baire. Mục 4.6 đặt mỗi poset vào trong một đại số Boole đầy đủ, và Mục 4.7 cho biết khi nào hai poset làm cùng một việc. Mục 4.8 xét các poset có nhiều đối xứng, và Mục 4.9 giao trường hợp hữu hạn cho một chương trình.

## Mục tiêu

Sau chương này bạn có thể:

- kiểm tra rằng một tập là trù mật, mở trù mật hoặc tiền trù mật trong một poset, và tìm các phản xích tối đại;
- chứng minh rằng có một bộ lọc gặp mỗi tập của một họ đếm được các tập trù mật;
- nói được bộ lọc generic trên một mô hình bắc cầu đếm được là gì, và chứng minh rằng bộ lọc này không thuộc mô hình nếu mỗi điều kiện có hai mở rộng không tương thích;
- chọn một poset mà bộ lọc generic của nó cho một hàm bạn muốn có;
- đọc định lý phạm trù Baire và định lý Cantor về các thứ tự trù mật đếm được như những phát biểu về bộ lọc;
- tìm đại số Boole đầy đủ của một poset;
- chuyển các bộ lọc generic qua một phép nhúng trù mật;
- tìm các tự đẳng cấu làm cho hai điều kiện trở nên tương thích.

## Kiến thức cần có

Bạn cần các mô hình bắc cầu đếm được (@def:absm-ctm, @thm:absm-ctm) và các công thức tuyệt đối (@thm:absm-delta-zero, @prop:absm-basic-notions) từ Chương 1. Từ F3, bạn cần tiên đề chọn cùng với bổ đề Zorn (@thm:cho-zorn) và tiên đề chọn phụ thuộc (@def:cho-dependent-choice). Mục 4.6 dùng các đại số Boole từ F2 (@def:bool-algebra), và dùng bao đóng và phần trong của một tập từ G1 (@def:tsp-closure, @def:tsp-interior). Mục 4.5 dùng tôpô của $2^\omega$ và định lý phạm trù Baire (@thm:baire-category). Không cần đến Chương 2 và Chương 3.
