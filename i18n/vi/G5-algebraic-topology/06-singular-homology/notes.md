---
title: Ghi chú
source: content/G5-algebraic-topology/06-singular-homology/notes.md
source_hash: "9902c0fd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler phát biểu $V - E + F = 2$ cho các khối đa diện lồi vào năm 1758 [@euler1758]. Năm 1857, Riemann đếm số nhát cắt làm cho một mặt trở thành đơn liên [@riemann1857], và bậc liên thông này là bất biến đồng điều đầu tiên. Năm 1871, Betti mở rộng phép đếm cho các không gian có số chiều bất kỳ [@betti1871]. Ông định nghĩa bậc liên thông ở mỗi số chiều là số các đa tạp con đóng mà cùng nhau không là biên của gì cả.

Poincaré đặt nền móng cho ngành này trong công trình Analysis situs năm 1895 [@poincare1895]. Ông định nghĩa các đồng điều giữa các đa tạp con đóng, với hệ số nguyên, và định nghĩa các số Betti là hạng của chúng. Heegaard chỉ ra một lỗ hổng trong chứng minh định lý đối ngẫu, và Poincaré trả lời trong phần bổ sung thứ nhất năm 1899 [@poincare1899b]. Ở đó ông cắt một đa tạp thành các ô và tính các số Betti từ các ma trận liên thuộc với các phần tử $0$ và $\pm 1$, khá giống như trong @sec:shom-simplicial. Trong phần bổ sung thứ hai năm 1900 [@poincare1900], ông tìm ra các hệ số xoắn là các nhân tử bất biến lớn hơn $1$ của các ma trận này, như trong @thm:shom-snf-homology. Mặt phẳng xạ ảnh và chai Klein nằm trong số các ví dụ của ông.

Với Poincaré, các con số này đến từ một cách cắt thành ô đã chọn. Việc chúng không phụ thuộc vào cách cắt vẫn còn là câu hỏi mở. Năm 1915, Alexander chứng minh rằng các số Betti và các hệ số xoắn của một phức đơn hình chỉ phụ thuộc vào không gian của nó [@alexander1915]. Chứng minh của ông dùng xấp xỉ đơn hình và phép chia nhỏ. Năm 1925, Noether nhận xét rằng các con số này là bất biến của các nhóm, tức là các nhóm đồng điều [@noether1925]. Quan điểm của bà lan rộng qua các học trò của bà và qua Hopf và Alexandroff. Chỉ trong vài năm, các số Betti đã trở thành hạng của các nhóm, và các hệ số xoắn trở thành cấp của các hạng tử cyclic của chúng.

Đồng điều kỳ dị loại bỏ cách cắt khỏi định nghĩa. Lefschetz làm việc với các xích kỳ dị trong những năm 1930, và năm 1944 Eilenberg đưa ra định nghĩa của @def:shom-singular, với các đơn hình có thứ tự và biên đan dấu [@eilenberg1944]. Ngay từ năm 1895, Poincaré đã thấy rằng các đồng điều giữa các vòng đến từ nhóm cơ bản được làm cho giao hoán. Năm 1935, Hurewicz định nghĩa ánh xạ của @def:shom-hurewicz ở mọi bậc, như một phần trong công trình của ông về các nhóm đồng luân bậc cao. Dieudonné kể lại lịch sử của những ý tưởng này từ 1900 đến 1960 trong cuốn sách của ông [@dieudonne1989].

## Đi tiếp từ đây

Định lý so sánh @thm:shom-simplicial-singular được phát biểu ở đây và được chứng minh trong Mục 7.3, bằng định lý cắt bỏ và dãy khớp dài của một cặp. Chương 7 cũng tính đồng điều của các mặt cầu, điều mà chương này chỉ tìm được ở bậc $0$ và $1$. Chương 8 dựng đồng điều ô, với một phần tử sinh cho mỗi ô của một phức CW. Ở đó các không gian xạ ảnh, các không gian thấu kính và các mặt đóng nhận được toàn bộ đồng điều của chúng với ít ô, và đặc trưng Euler trở thành một bất biến của mỗi phức CW hữu hạn. Chương 9 đối ngẫu hóa phức xích thành các đối xích, với cùng các ma trận biên được chuyển vị, và các số Betti mod $2$ của @exr:shom-poincare1900 xuất hiện trở lại ở đó.

Trong Mathlib [@mathlib2026], một phức xích là một `HomologicalComplex`, và `HomologicalComplex.homology` là đồng điều của nó. Một đồng luân xích là một `Homotopy`, và `Homotopy.homologyMap_eq` là @prop:shom-chain-homotopy. Các tập đơn hình của `SSet` tổng quát hóa các phức Delta, và `AlgebraicTopology.alternatingFaceMapComplex` dựng phức xích với biên đan dấu của @eq:shom-boundary. Các phức đơn hình trong một không gian vectơ là `Geometry.SimplicialComplex`. Đồng điều kỳ dị là `AlgebraicTopology.singularChainComplexFunctor` theo sau bởi phép lấy đồng điều, được đóng gói thành `AlgebraicTopology.singularHomologyFunctor`. Nó dùng `TopCat.toSSet`, tập đơn hình kỳ dị của @sec:shom-singular, cùng với `SSet.toTop` và `SimplexCategory.toTop` theo chiều ngược lại. Các sự kiện của @thm:shom-h0, @thm:shom-point và @thm:shom-homotopy-invariance là `TopCat.singularHomology₀Iso`, `AlgebraicTopology.isZero_singularHomologyFunctor_of_totallyDisconnectedSpace` và `TopCat.Homotopy.congr_homologyMap_singularChainComplexFunctor`. Phần đại số của @thm:shom-snf-homology là `Submodule.smithNormalForm` và `Module.equiv_free_prod_directSum`. Định lý Hurewicz chưa có trong Mathlib.

## Sách khác

Hatcher [@hatcher2002, Section 2.1] dựng đồng điều đơn hình và đồng điều kỳ dị từ các phức Delta, như chương này làm, và chứng minh tính bất biến đồng luân bằng cùng một lăng trụ. Mục 2.A của ông chứng minh định lý Hurewicz cho $H_1$. Eilenberg và Steenrod [@eilenbergsteenrod1952] đặc trưng đồng điều bằng các tiên đề, và cuốn sách của họ có một cách trình bày cẩn thận về các phức đơn hình và về bước chuyển từ đồng điều đơn hình sang đồng điều kỳ dị. Dieudonné [@dieudonne1989] kể lại lịch sử một cách chi tiết, với các nguồn gốc.
