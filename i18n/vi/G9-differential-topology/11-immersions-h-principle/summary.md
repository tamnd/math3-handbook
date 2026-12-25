---
title: "Tóm tắt"
source: content/G9-differential-topology/11-immersions-h-principle/summary.md
source_hash: "deac534c"
translator: agent
reviewed_by: ""
---

- Một đồng luân chính quy là một đồng luân trơn qua các phép dìm. Một phép dìm hình thức là một ánh xạ cùng với các ánh xạ tuyến tính đơn ánh của các không gian tiếp xúc, mà các ánh xạ tuyến tính này không nhất thiết là vi phân của nó (@def:hpri-regular-homotopy, @def:hpri-formal-immersion).
- Hai đường cong đóng chính quy trong mặt phẳng đồng luân chính quy với nhau khi và chỉ khi chúng có cùng chỉ số quay (@thm:hpri-whitney-graustein). Trong $\mathbb{R}^n$ với $n \geq 3$, mọi đường cong như thế đồng luân chính quy với nhau (@prop:hpri-space-curves cho $n = 3$, @exr:hpri-space-classes cho mọi $n$).
- Một quan hệ cấp một là một tập các jet. Nó thỏa mãn nguyên lý h nếu mỗi nghiệm hình thức biến dạng được thành một nghiệm (@def:hpri-relation, @def:hpri-h-principle).
- Nếu $g$ thuộc phần trong của bao lồi của một tập mở liên thông thì nó là trung bình của một vòng trơn trong tập đó. Các vòng có thể phụ thuộc trơn vào các tham số và luôn là hằng ở nơi điểm xuất phát là $g$ (@lem:hpri-loop).
- Một phép tạo nếp gợn thay đổi một ánh xạ một lượng $O(1/N)$. Đạo hàm theo một hướng trở thành một giá trị của một vòng, và các đạo hàm khác thay đổi một lượng $O(1/N)$ (@prop:hpri-corrugation).
- Một quan hệ mở và dồi dào thỏa mãn nguyên lý h, với kết quả gần ánh xạ ban đầu theo khoảng cách, có tham số, và với các giá trị cố định ở gần một tập đóng (@def:hpri-ample, @thm:hpri-ample).
- Với $m < n$, các phép dìm từ $M$ vào $N$, sai khác đồng luân chính quy, được phân loại bởi các lớp đồng luân của các đồng cấu phân thớ đơn ánh (@prop:hpri-immersions-ample, @thm:hpri-smale-hirsch).
- Mọi phép dìm từ $S^2$ vào $\mathbb{R}^3$ đồng luân chính quy với nhau, nên có thể lộn mặt trong của mặt cầu ra ngoài (@cor:hpri-smale-sphere, @thm:hpri-eversion). Với mặt cầu $S^n$ trong $\mathbb{R}^{n+1}$, điều này chỉ làm được khi $n = 0, 2, 6$ (@thm:hpri-which-spheres).
- Trên các đa tạp mở, nguyên lý h đúng cho nhiều quan hệ mà không cần tính dồi dào (@thm:hpri-open-manifolds). Các phép nhúng đẳng cự thuộc lớp $C^1$ cũng mềm dẻo (@thm:hpri-nash-kuiper).
- Có một phép lộn mặt cầu bằng công thức, và số học khoảng chứng minh rằng một giai đoạn không có nếp gãy (@prop:hpri-explicit, @lem:hpri-clear, @alg:hpri-crease-test).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{tn}(c)$ | chỉ số quay của đường cong đóng chính quy $c$ | @sec:hpri-regular |
| $\mathcal{R}$ | một quan hệ cấp một, một tập con của đa tạp các 1-jet | @sec:hpri-relations |
| $\operatorname{conv} S$ | bao lồi của tập $S$ | @sec:hpri-loops |
| $\overline{\gamma}$ | trung bình của vòng $\gamma$ trên một chu kỳ | @sec:hpri-loops |
