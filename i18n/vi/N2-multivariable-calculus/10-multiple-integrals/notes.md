---
title: Ghi chú
source: content/N2-multivariable-calculus/10-multiple-integrals/notes.md
source_hash: "bd8f6175"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thể tích đã được tính bằng các lát cắt từ rất lâu trước khi có tích phân. Archimedes tìm thể tích hình cầu bằng cách cân bằng các lát cắt của nó với các lát cắt của một hình trụ và một hình nón. Bonaventura Cavalieri phát biểu nguyên lý của @eq:mult-slices năm 1635: hai khối có các lát cắt ở mỗi độ cao có diện tích bằng nhau thì có thể tích bằng nhau. Euler và Lagrange tính tích phân kép như tích phân lặp và tự do đổi thứ tự, mà không có chứng minh rằng thứ tự không quan trọng. Năm 1814, Cauchy nhận thấy rằng với một số hàm, hai thứ tự cho hai số khác nhau, hiện tượng của @pit:mult-fubini-unbounded.

Một lý thuyết tích phân trên một miền cần một lý thuyết về diện tích của một miền. Camille Jordan xây dựng nó năm 1892 [@jordan1892]. Ông phủ một tập bằng các ô vuông của một lưới, so sánh các ô vuông nằm trong tập với các ô vuông gặp tập, và gọi tập là đo được khi hai tổng có cùng giới hạn. Đây là điều kiện của @def:jordan-measurable rằng biên có thể tích không. Jordan cũng chứng minh rằng tích phân kép của một hàm trên một tập như vậy bằng tích phân lặp.

Henri Lebesgue đo các tập bằng đếm được các hộp trong luận án năm 1902 của ông [@lebesgue1902], và chứng minh tiêu chuẩn của @rem:mult-measure-zero. Guido Fubini chứng minh năm 1907 rằng một hàm khả tích theo nghĩa Lebesgue trên một tích có các tích phân lặp theo cả hai thứ tự, và chúng bằng nhau [@fubini1907]. Leonida Tonelli bổ sung phiên bản cho các hàm không âm năm 1909.

Phương pháp Monte Carlo được Nicholas Metropolis và Stanislaw Ulam đặt tên và lần đầu mô tả trên ấn phẩm năm 1949 [@metropolis1949]. Nó ra đời từ các tính toán cho những vũ khí hạt nhân đầu tiên, nơi các tích phân nhiều chiều mô tả đường đi của các neutron. Chứng minh $\sum 1/n^2 = \pi^2/6$ trong @exr:mult-basel là của Frits Beukers, Eugenio Calabi và Johan Kolk [@beukers1993].

## Đi tiếp từ đây

Chương 11 đổi biến trong một tích phân bội, với giá trị tuyệt đối của định thức Jacobi làm thừa số, và tính các tích phân trên hình tròn và hình cầu trong tọa độ cực và tọa độ cầu. Chương 12 và 13 lấy tích phân trên các đường cong và mặt cong. Tập N6 Độ đo xây dựng tích phân Lebesgue (@rem:mult-lebesgue) và chứng minh đầy đủ các định lý Fubini và Tonelli. Xác suất dùng tích phân bội cho các vectơ ngẫu nhiên có mật độ, trong đó kỳ vọng của một hàm của vectơ là một tích phân bội. Việc tính tích phân trong số chiều lớn là một chủ đề rộng: phương pháp tựa Monte Carlo dùng các điểm phân bố đều hơn các điểm ngẫu nhiên, và lưới thưa dùng ít điểm hơn nhiều so với một công thức tích.

## Sách khác

[@spivak1965, Chapter 3] xây dựng tích phân trên các hộp, thể tích không, tập đo được Jordan và định lý Fubini theo cùng thứ tự như chương này, một cách ngắn gọn. [@lebl2023, Chapter 10] trình bày dài hơn với nhiều bài tập, và cũng chứng minh tiêu chuẩn Lebesgue. Mathlib không định nghĩa tích phân Riemann trên các hộp như một tích phân riêng: nó làm việc với tích phân Lebesgue, trong đó định lý Fubini là `MeasureTheory.integral_prod` [@mathlib2026].
