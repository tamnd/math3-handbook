---
title: Ghi chú
source: content/G4-manifolds/10-de-rham/notes.md
source_hash: "e3cf85bd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Poincaré định nghĩa các số Betti của một đa tạp trong công trình Analysis Situs năm 1895 [@poincare1895]. Ông đặt tên chúng theo Betti, người đã đếm các vết cắt mà một mặt cho phép. Trong cùng công trình đó, ông phát biểu tính đối ngẫu $b_k = b_{n-k}$ cho một đa tạp đóng được định hướng. Chứng minh đầu tiên của ông có lỗ hổng, và ông đưa ra một chứng minh thứ hai bằng các phức tế bào đối ngẫu trong các phần bổ sung tiếp theo.

Năm 1929, Cartan nghiên cứu tích phân của các dạng bất biến trên các không gian thuần nhất compact, trong đó có các nhóm Lie compact [@cartan1929]. Ông phỏng đoán rằng các dạng đóng modulo các dạng khớp cho các số Betti, và rằng một dạng đóng có các chu kỳ bằng $0$ thì khớp. De Rham chứng minh các phát biểu này trong luận án năm 1931 của ông [@derham1931], bằng các phép tam giác phân và các chu kỳ của dạng (@exr:drc-derham1931). Tên gọi “đối đồng điều de Rham” xuất hiện muộn hơn, khi các lý thuyết đối đồng điều của những năm 1930 và 1940 được so sánh với nhau.

Năm 1911, Brouwer định nghĩa bậc của một ánh xạ giữa các đa tạp cùng số chiều, và chứng minh rằng nó không thay đổi qua đồng luân [@brouwer1911]. Với công cụ đó, ông mở rộng định lý quả cầu lông từ $S^2$ cho mọi mặt cầu chẵn chiều. Năm 1927, Hopf chứng minh rằng tổng các chỉ số của một trường vectơ bằng đặc trưng Euler [@hopf1927]. Một năm trước đó, ông đã chỉ ra rằng bậc của ánh xạ Gauss của một siêu mặt có số chiều chẵn bằng một nửa đặc trưng Euler, tức là số nguyên của @sec:drc-link-g3 [@hopf1926].

Năm 1952, Weil đưa ra chứng minh định lý de Rham bằng một phủ tốt [@weil1952], qua phức kép của các dạng trên các giao của các tập mở. Bott và Tu lấy phương pháp này làm nền tảng cho cuốn sách của họ [@bott1982], cuốn sách chứng minh tính hữu hạn chiều, định lý Künneth, đối ngẫu Poincaré và định lý de Rham bằng một phép quy nạp duy nhất trên một phủ tốt (@exr:drc-bott1982).

## Đi tiếp từ đây

Chương 11 nghiên cứu các phân bố và các phân lá, nơi các dạng đóng xuất hiện trở lại: một trường mặt phẳng $\ker\theta$ là khả tích khi $\theta \wedge d\theta = 0$. Chương 12 phát biểu rằng các nhóm de Rham của một nhóm Lie compact liên thông đến từ các dạng bất biến của nó, như Cartan đã tìm ra, và tính chúng cho $T^n$ và $S^3$. Định lý Hodge nói rằng mỗi lớp của một đa tạp Riemann compact có đúng một dạng điều hòa. G8, về hình học Riemann, phát biểu định lý này và chứng minh rằng mỗi lớp có nhiều nhất một dạng như vậy. Tập G15, đang được dự kiến, chứng minh phần còn lại. G11 dùng các lớp de Rham của các dạng độ cong, tức là các lớp đặc trưng, và tổng quát hóa của @eq:drc-gauss-bonnet-class cho mọi số chiều chẵn.

## Sách khác

[@lee2013, Chapters 17 and 18] là nguồn gần nhất. Chương 17 chứng minh tính bất biến đồng luân, dãy Mayer-Vietoris, đối đồng điều bậc cao nhất và lý thuyết bậc. Chương 18 chứng minh định lý de Rham bằng các xích kỳ dị. [@bott1982] đi xa hơn, với giá compact, đẳng cấu Thom và dãy phổ. [@tu2011, Chapters 24 to 26] là một con đường ngắn hơn đến dãy Mayer-Vietoris. [@guillemin1974, Chapter 3] trình bày bậc qua lý thuyết giao, và [@milnor1965] chứng minh định lý quả cầu lông và công thức bậc trong vài trang. [@hatcher2002] trình bày đồng điều kỳ dị và đồng điều đơn hình của @alg:drc-betti.

Mathlib phát biểu tính hằng của một hàm có đạo hàm $0$ dưới dạng `IsOpen.is_const_of_deriv_eq_zero` (@exr:drc-lean) và `isLocallyConstant_of_fderiv_eq_zero`, với `IsLocallyConstant.apply_eq_of_isPreconnected` cho các tập liên thông [@mathlib2026]. Nó có các đồng luân giữa các ánh xạ liên tục dưới dạng `ContinuousMap.Homotopy`, và đồng điều kỳ dị dưới dạng `AlgebraicTopology.singularHomologyFunctor`. Mathlib chưa có các nhóm de Rham của một đa tạp.
