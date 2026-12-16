---
title: "Dự án PFR"
source: content/F4-formal-mathematics/10-large-projects/04-blue-pfr.md
source_hash: "15674fdc"
translator: agent
reviewed_by: ""
---

Liquid Tensor Experiment mất một năm rưỡi. Ba năm sau, một chứng minh mới của một giả thuyết nổi tiếng được kiểm tra trong ba tuần, trước khi bài báo được gửi tới một tạp chí.

## Giả thuyết

Cho $A$ là một tập hữu hạn các vectơ trong $\mathbb{F}_2^n$, các vectơ có độ dài $n$ trên trường có hai phần tử. Tập tổng $A + A$ là tập mọi tổng $a + b$ với $a, b \in A$. Nếu $A$ là một không gian con, thì $A + A = A$. Freiman và Ruzsa hỏi về chiều ngược lại: nếu $A + A$ nhỏ, thì $A$ có gần một không gian con không? Katalin Marton đưa ra một dạng mạnh của giả thuyết, nay gọi là giả thuyết Freiman-Ruzsa đa thức, hay PFR. Nếu $\lvert A + A \rvert \le K \lvert A \rvert$, thì $A$ được phủ bởi nhiều nhất $2K^{12}$ bản tịnh tiến của một không gian con có nhiều nhất $\lvert A \rvert$ phần tử. Số mũ 12 không phải là điều chính: điều chính là cận này là một lũy thừa của $K$.

Ngày 9 tháng 11 năm 2023 Tim Gowers, Ben Green, Freddie Manners và Terence Tao đăng một chứng minh [@gowers2025]. Chứng minh ngắn, 33 trang, và nó dùng entropy của các biến ngẫu nhiên thay cho kích thước của các tập hợp.

## Ba tuần

Ngày 12 tháng 11 Tao khởi đầu một dự án Lean với một bản thiết kế của chứng minh [@pfr2023]. Yaël Dillies giúp ông dựng nó. Tao viết bản thiết kế theo văn phong của bài báo, nhưng mỗi bước là một bổ đề có nhãn và có `\uses`. Ông mô tả dự án trên blog của mình ngày 18 tháng 11 [@tao2023]. Hơn 20 người nhận các nút, và họ trao đổi trên kênh chat Zulip của Lean. Ngày 5 tháng 12 đồ thị phụ thuộc đã xanh: mọi nút đều đã được chứng minh, và định lý chính có một chứng minh không có `sorry`.

@fig:blue-pfr-nodes cho thấy công việc theo từng ngày. Có hai điều nổi bật. Thứ nhất, bản thiết kế chưa xong khi công việc bắt đầu: nó tăng thêm 41 nút trong hai tuần đầu, khi các bước của bài báo được tách thành nhiều bổ đề hơn. Thứ hai, công việc nhanh lúc đầu và chậm lúc cuối. Một nửa trong 94 nút cuối cùng đã được chứng minh sau chín ngày, nhưng năm nút cuối mất một tuần.

::: figure fig:blue-pfr-nodes {fig=f4-blue-pfr-nodes width=1.0}
Các nút của bản thiết kế PFR theo từng ngày, từ 15 tháng 11 tới 5 tháng 12 năm 2023: mọi nút (nét đứt) và các nút đã chứng minh (nét liền). Bản thiết kế tăng từ 53 lên 94 nút trong khi công việc tiếp diễn. Dữ liệu lấy từ các dấu `\leanok` trong lịch sử của kho mã, vào cuối mỗi ngày theo giờ UTC.
:::

## Công việc đã được cắt ra thế nào

Chứng minh PFR cần một lý thuyết mà Mathlib chưa có: entropy của các biến ngẫu nhiên có hữu hạn giá trị. Bản thiết kế bắt đầu bằng lý thuyết này. Các nút đầu tiên của nó định nghĩa entropy, entropy có điều kiện và thông tin tương hỗ, và chứng minh các luật cơ bản của chúng. Tầng thứ hai định nghĩa khoảng cách Ruzsa giữa hai biến ngẫu nhiên và chứng minh các luật của nó. Chứng minh của bài báo nằm trên cùng. Mỗi tầng có thể bắt đầu ngay khi các phát biểu của tầng bên dưới đã có trong Lean, vì các chứng minh có thể chờ phía sau `sorry`.

Chương trình của Mục 10.2 có thể đọc đồ thị cuối cùng, với 94 nút và 191 cung. Đường đi dài nhất của nó có 17 nút. Với mỗi người làm một nút một ngày, 8 người làm cần 17 ngày, 4 người làm cần 24 ngày và 2 người làm cần 47 ngày. Dự án thật có nhiều người hơn, nhưng các nút của nó khác nhau nhiều về kích thước, và đồ thị của nó thay đổi trong khi họ làm việc.

Chứng minh hình thức cũng tìm ra một lỗi. Một phát biểu trong phiên bản đầu của bài báo có một dấu sai, và phiên bản thứ hai của bài báo cảm ơn việc hình thức hóa vì điều đó. Lỗi nhỏ, và chứng minh vẫn đúng. Nhưng đó là loại sơ suất mà một người phản biện có thể bỏ sót còn một bộ kiểm tra chứng minh thì không.

::: check chk:blue-pfr
1. Nội dung của PFR là gì khi $A$ là một không gian con?
2. Vì sao công việc về khoảng cách Ruzsa có thể bắt đầu trước khi mọi luật của entropy được chứng minh?
3. Vì sao 17 ngày là một cận dưới cho kế hoạch của dự án, với bất kỳ số người làm nào?
:::
