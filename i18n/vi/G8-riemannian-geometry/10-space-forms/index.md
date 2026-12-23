---
title: "Các không gian có độ cong hằng"
source: content/G8-riemannian-geometry/10-space-forms/index.md
source_hash: "373e9413"
translator: agent
reviewed_by: ""
---

Hãy lấy một khối mười hai mặt đều đặc và dán mỗi mặt với mặt đối diện. Ngũ giác đối diện quay về hướng ngược lại, nên cần một phép xoay, và phép xoay nhỏ nhất là $\frac{1}{10}$ vòng (@fig:scc-opening). Phép dán đưa ba cạnh lại với nhau ở mỗi chỗ. Nhưng góc nhị diện của khối mười hai mặt là $116.565°$, và ba góc như vậy cho $349.7°$. Vậy các góc không khép kín, và còn hở một khe nhỏ.

::: figure fig:scc-opening {fig=g8-scc-opening width=1.0}
(a) Một khối mười hai mặt đều. Mặt dưới được đưa lên dọc theo trục và xoay một góc $36°$, để nó khớp với mặt trên. Đỉnh $1$ của nó đi đến đỉnh $1'$. (b) Thiết diện của ba khối mười hai mặt tại một cạnh, với các góc $116.565°$ của $\mathbb{R}^3$. Chúng để lại một khe $10.3°$. Trong $S^3$ có một khối mười hai mặt với các góc $120°$, và khe được khép kín.
:::

Trên một mặt cầu, các góc lớn hơn. Trong $S^3$ có một khối mười hai mặt đều với các góc đúng bằng $120°$. Nếu ta dán các mặt của nó, kết quả là một đa tạp đóng có số chiều $3$, trong đó mỗi điểm có một lân cận đẳng cự với một hình cầu của $S^3$. Độ cong của nó là hằng số $1$, nhưng nó không phải là mặt cầu. Dấu của $R$ là dấu của cả cuốn sách, $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, nên các mặt cầu có độ cong dương.

Câu hỏi của chương này là: những đa tạp đầy đủ nào có độ cong hằng? Mục 10.2 biến nó thành một câu hỏi về nhóm. Mỗi đa tạp như vậy là thương của một mặt cầu, của $\mathbb{R}^n$ hoặc của $\mathbb{H}^n$ theo một nhóm các phép đẳng cự. Mục 10.3 tập hợp hình học của ba mô hình này. Các Mục 10.4 và 10.5 tìm các nhóm trên các mặt cầu, các Mục 10.6 và 10.7 tìm các nhóm trên $\mathbb{R}^n$. Với $\mathbb{H}^n$ thì không có danh sách nào. Mục 10.8 xây dựng các ví dụ từ các đa giác và các khối đa diện, và Mục 10.9 tính các đường trắc địa đóng của một ví dụ trong số đó.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một đa tạp đầy đủ có độ cong hằng dưới dạng một thương, và quyết định khi nào hai thương đẳng cự với nhau;
- giải tam giác trong cả ba hình học bằng một công thức;
- loại bỏ các nhóm hữu hạn không thể tác động tự do bằng các phép đẳng cự lên một mặt cầu;
- quyết định những không gian thấu kính nào đẳng cự với nhau;
- chứng minh rằng một đa tạp phẳng compact có một xuyến phẳng làm phủ hữu hạn;
- liệt kê các mặt compact có mêtric phẳng, và tìm điểm của nửa mặt phẳng trên ứng với một xuyến phẳng;
- kiểm tra rằng một phép dán các đa giác hoặc các khối đa diện cho một đa tạp có độ cong hằng;
- tính độ dài của các đường trắc địa đóng của một mặt hyperbolic bằng các số nguyên chính xác.

## Kiến thức cần có

Chương 1 của cuốn này: các mô hình, thương theo các nhóm và các xuyến phẳng. Các Chương 3 và 5: tính cứng của các phép đẳng cự, tập các điểm bất động, các trường Jacobi và các phép đẳng cự địa phương khi độ cong là hằng. Chương 6: các phép đẳng cự địa phương từ các đa tạp đầy đủ là các ánh xạ phủ. Chương 7: định lý Synge, để so sánh. Chương 8: trục của các phép đẳng cự. Từ G4: phủ hai lá $SU(2) \to SO(3)$. Từ G5: các phủ, các phép biến đổi phủ, phân loại các mặt và đồng điều của các đa tạp đóng.
