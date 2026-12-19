---
title: Ghi chú
source: content/G4-manifolds/08-forms-on-manifolds/notes.md
source_hash: "69cca5eb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1844, Grassmann xây dựng đại số của các đại lượng mở rộng, với một phép nhân các đường thẳng và mặt phẳng đổi dấu khi đổi chỗ các thừa số [@grassmann1844]. Cuốn sách của ông khó đọc, và trong nhiều thập kỷ ít nhà toán học theo được nó. Các tensor thay phiên và tích ngoài của @sec:dfm-alternating là các phép nhân của ông dưới dạng hiện đại.

Tích phân bội dẫn tới các dạng theo một con đường khác. Trong một phép đổi biến, phần tử $dx \, dy$ thay đổi theo định thức Jacobi, kể cả dấu của nó, như trong @eq:dfm-top-change. Năm 1887, Poincaré nghiên cứu tích phân kép của các hàm hai biến phức, cùng với các điều kiện để một tích phân như vậy chỉ phụ thuộc vào biên của nó [@poincare1887]. Các điều kiện này là những trường hợp đầu tiên của mệnh đề nói rằng các dạng đóng là khớp trên một quả cầu.

Cartan đưa ra định nghĩa đầu tiên của dạng vi phân và của đạo hàm ngoài trong bài báo năm 1899 của ông về bài toán Pfaff [@cartan1899] (@exr:dfm-cartan1899). Ông viết $\omega'$ cho biểu thức dẫn xuất của $\omega$, tức là $d\omega$ của ta. Trong cuốn sách năm 1945, ông biến phép tính ngoài thành một công cụ cho các hệ phương trình vi phân và cho hình học [@cartan1945]. Công thức $\mathcal{L}_X = d \, i_X + i_X \, d$ mang tên ông, dù nó chỉ có dạng hiện nay sau khi đạo hàm Lie được định nghĩa vào thập niên 1930.

Năm 1865, Maxwell công bố các phương trình của trường điện từ [@maxwell1865] (@exr:dfm-maxwell1865). Ông viết chúng thành hai mươi phương trình cho các thành phần, và ông phát hiện ra rằng các trường có thể lan truyền thành sóng với tốc độ ánh sáng. Dạng của @sec:dfm-maxwell đến muộn hơn nhiều, với thuyết tương đối của Minkowski và Einstein, những người gộp không gian và thời gian thành một không gian, với điện trường và từ trường là một tensor.

Vào thập niên 1830, Hamilton viết cơ học với năng lượng là một hàm của các vị trí và các động lượng. Khoảng năm 1890, Poincaré nhận ra rằng tích phân của $\sum_i p_i \, dq^i$ trên một đường cong kín được dòng bảo toàn. Năm 1922, Cartan viết các bất biến tích phân như vậy bằng các dạng, và $\sum_i dq^i \wedge dp_i$ trở thành trung tâm của cơ học. Cuốn sách ngắn năm 1965 của Spivak đưa các dạng và định lý Stokes vào các khóa học đại học [@spivak1965].

## Đi tiếp từ đây

Chương 9 định hướng các đa tạp và lấy tích phân các dạng bậc cao nhất. Định lý Stokes của chương đó, $\int_M d\omega = \int_{\partial M} \omega$, chứa các tích phân của @prop:dfm-angle-form và cho diện tích $4\pi$ của $S^2$, điều này chỉ ra rằng dạng diện tích không khớp. Chương 10 biến thương của các dạng đóng theo các dạng khớp thành đối đồng điều de Rham, và tính nó cho đường tròn, mặt xuyến và các mặt cầu. Chương 12 tìm các dạng trên một nhóm Lie được các phép tịnh tiến trái của nó bảo toàn, chẳng hạn các dạng trên $SO(3)$ của @sec:dfm-forms. C8, Cơ học cổ điển, xây dựng cơ học Lagrange và cơ học Hamilton trên các dạng của @sec:dfm-symplectic. G16, Hình học symplectic, chứng minh định lý Darboux và nghiên cứu các đa tạp symplectic vì chính chúng.

## Sách khác

[@lee2013, Chapters 14 and 22] là nguồn gần nhất với chương này. Nó trình bày tensor thay phiên, dạng, đạo hàm ngoài, công thức Cartan, dạng đóng và dạng khớp, và đa tạp symplectic. [@spivak1965, Chapter 4] trình bày ngắn gọn các dạng trên $\mathbb{R}^n$ và tích phân của chúng.

Mathlib có ánh xạ thay phiên là `AlternatingMap`, phiên bản liên tục của chúng là `ContinuousAlternatingMap`, và đại số ngoài `ExteriorAlgebra` của một môđun [@mathlib2026]. Một dạng vi phân trên một không gian định chuẩn $E$ là một ánh xạ `E → E [⋀^Fin k]→L[ℝ] ℝ`, với đạo hàm ngoài `extDeriv`. Các định lý `extDeriv_extDeriv` và `extDeriv_extDeriv_apply` cho $d \circ d = 0$ (@exr:dfm-lean), và `extDeriv_pullback` cho tính giao hoán với phép kéo lùi trên các không gian định chuẩn. Mathlib chưa có dạng vi phân trên đa tạp, chưa có công thức Cartan và chưa có dạng symplectic.
