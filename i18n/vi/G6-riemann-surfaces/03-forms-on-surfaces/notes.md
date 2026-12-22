---
title: "Ghi chú"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/notes.md
source_hash: "4413ae37"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tích phân của các hàm đại số có trước các mặt. Trong một tiểu luận trình lên Viện Hàn lâm Paris năm 1826 và được in năm 1841 [@abel1841], Abel nghiên cứu các tổng tích phân $\int f(x, y) \, dx$, trong đó $x$ và $y$ thỏa mãn một phương trình đa thức. Ông chứng minh rằng một tổng gồm bao nhiêu tích phân như vậy với cùng $f$ cũng rút gọn được về một tổng gồm một số cố định các tích phân đó, cộng với các số hạng đại số và logarit. Jacobi đặt tên các tích phân này theo Abel [@jacobi1832], và đặt vấn đề tìm hàm ngược của các tổng của chúng.

Riemann đặt các tích phân lên một mặt vào năm 1857 [@riemann1857]. Ba loại trong @exr:sdf-three-kinds là các loại tích phân trong lý thuyết này. Gauss đã tìm ra hệ thức @eq:sdf-agm-period giữa trung bình cộng-nhân và một tích phân eliptic vào năm 1799. Cox kể lại lịch sử này [@cox1984].

Toán tử $\bar{\partial}$ mang tên Dolbeault, người vào năm 1953 đã xây dựng từ nó một đối đồng điều trên các đa tạp phức số chiều bất kỳ [@dolbeault1953]. Các chu kỳ của các đường cong Fermat trong @exr:sdf-fermat-periods nằm trong một phụ lục của Rohrlich cho một bài báo của Gross [@rohrlich1978].

## Đi tiếp từ đây

Chương 4 làm đầy đủ tích trong của Mục 3.7 thành một không gian Hilbert, và tìm một dạng điều hòa trong mỗi lớp đối đồng điều. Điều này cho các hàm và các vi phân có cực điểm cho trước trên mọi mặt compact, nên giả thiết của @thm:sdf-degree không còn cần nữa. Chương 4 chứng minh $\dim \Omega(X) = g$. Chương 7 gom các chu kỳ của một cơ sở của $\Omega(X)$ thành một lưới trong $\mathbb{C}^g$, giống như $\Lambda$ đến từ $dz$ trên một xuyến.

Trong Mathlib [@mathlib2026], tích phân của một hàm dọc một đường tròn là `circleIntegral`, với ký hiệu `∮ z in C(c, R), f z`. Chu kỳ của $dz/z$ trong @exr:sdf-lean là `circleIntegral.integral_sub_inv_of_mem_ball`. Các dạng vi phân trên một không gian định chuẩn có đạo hàm ngoài `extDeriv`. Chúng tôi không tìm thấy dạng vi phân trên đa tạp trong Mathlib.

## Sách khác

Springer [@springer1957] trình bày chi tiết các vi phân, các chu kỳ của chúng và các định lý tồn tại. Forster [@forster1981] phát triển phép tính với $\partial$ và $\bar{\partial}$ cùng định lý thặng dư trong các Mục 9 và 10 của ông.
