---
title: "Lý thuyết Hamilton-Jacobi"
source: content/C8-classical-mechanics/09-hamilton-jacobi/index.md
source_hash: "ada12618"
translator: agent
reviewed_by: ""
---

Với dao động tử, Chương 8 đã tìm được các tọa độ chính tắc $(\varphi, I)$ mà trong đó $H = I$ (@ex:cano-polar). Khi đó $I$ không đổi, $\varphi$ tăng với tốc độ không đổi, và không còn gì phải giải. Làm thế nào tìm được các tọa độ chính tắc mà trong đó $H$ chỉ phụ thuộc các động lượng mới?

@fig:hjac-opening cho thấy ý tưởng này với một điểm trong một trường đều. Các chuyển động đi lên của nó có cùng một năng lượng và cùng một động lượng ngang là các tia của một hàm $S$ duy nhất. Chúng cắt các đường mức của $S$ theo góc vuông, như các tia sáng cắt các mặt sóng.

::: figure fig:hjac-opening {fig=c8-hjac-opening width=0.8}
Một khối lượng đơn vị trong thế năng $U = y$, với $E = 1$ và động lượng ngang $0.8$. Các chuyển động đi lên (màu nhấn) là các tia của $S = 0.8x - \frac13(1.36 - 2y)^{3/2}$. Các đường cong đen là các đường mức $S = -1.2, -0.8, \dots, 2.4$. Các chuyển động quay lại tại đường thẳng nét đứt $y = 0.68$, nơi hàm $S$ này kết thúc.
:::

Một hàm của $n$ biến và $n$ hằng số chứa mọi chuyển động ở gần một điểm. Nó là nghiệm của một phương trình đạo hàm riêng cấp một, phương trình Hamilton-Jacobi. Với một số bài toán nổi tiếng, phương trình này tách thành các phương trình mỗi phương trình một biến, và các tích phân giải chúng. Vậy ta giải bài toán Kepler lần thứ hai, rồi giải bài toán về một điểm bị hai tâm cố định hút.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng một ánh xạ chính tắc từ một hàm;
- viết phương trình Hamilton-Jacobi của một hệ, và kiểm tra xem một nghiệm có phải là một tích phân đầy đủ hay không;
- tìm các chuyển động từ một tích phân đầy đủ bằng định lý Jacobi;
- tính tác dụng như một hàm của điểm cuối;
- tách biến cho các trường xuyên tâm, cho bài toán Kepler và cho hai tâm cố định;
- tính các biến Delaunay của một quỹ đạo;
- giải thích các mặt sóng và các tia.

## Kiến thức cần có

Từ Chương 8 bạn cần các ánh xạ chính tắc (@def:cano-canonical-transformation, @prop:cano-fields), và từ Chương 7 [[hamiltonian-function|hàm Hamilton]] và các phương trình Hamilton (@def:hmec-hamiltonian-function, @thm:hmec-hamilton-equations). Từ Chương 1 bạn cần bài toán Kepler (@thm:nwtn-kepler-orbit, @prop:nwtn-kepler-equation). Mục 9.3 dùng biến phân thứ nhất của tác dụng (@thm:varp-first-variation), và Mục 9.7 dùng mêtric Jacobi (@def:varp-jacobi-metric). Từ G4 ta dùng dạng chính tắc $\omega$ (@thm:dfm-symplectic-canonical) và bổ đề Poincaré (@thm:drc-poincare-lemma). Từ N2 ta dùng định lý hàm ngược (@thm:inverse-function) và định lý hàm ẩn (@thm:implicit-function).
