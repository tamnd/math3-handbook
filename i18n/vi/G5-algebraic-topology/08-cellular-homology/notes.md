---
title: "Ghi chú"
source: content/G5-algebraic-topology/08-cellular-homology/notes.md
source_hash: "86afe4cd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler phát biểu $V - E + F = 2$ cho các khối đa diện lồi năm 1758 [@euler1758], như một hệ thức giữa các góc khối, các cạnh và các mặt. Trong một thế kỷ, công thức này là một sự kiện về các vật thể. Các ngoại lệ của nó, chẳng hạn một khung có một lỗ, đã dẫn tới những phép đếm độ liên thông đầu tiên.

Poincaré biến phép đếm này thành một định lý về các ô vào năm 1895 và 1899 [@poincare1895; @poincare1899b]. Ông cắt một đa tạp thành các ô và viết các số liên thuộc của các ô thành các ma trận với các phần tử $0$ và $\pm 1$. Ông chứng tỏ rằng tổng đan dấu số các ô bằng tổng đan dấu các số Betti. Đây là @thm:cell-euler-invariance theo ngôn ngữ của ông. Chứng minh của ông rằng các số Betti không phụ thuộc vào cách cắt có những lỗ hổng, mà về sau phép xấp xỉ đơn hình đã lấp đầy.

Brouwer định nghĩa bậc của một ánh xạ giữa các đa tạp đóng có cùng số chiều vào năm 1911 [@brouwer1911]. Ông dùng phép xấp xỉ đơn hình và đếm các đơn hình của ảnh có tính dấu. Với bậc, ông chứng minh định lý điểm bất động cho quả cầu trong mọi số chiều, và định lý rằng một mặt cầu chẵn chiều không có trường tiếp xúc nào không có không điểm.

Hopf đã đưa bậc đi xa hơn nhiều. Năm 1926, ông chứng tỏ rằng bậc của ánh xạ Gauss của một siêu mặt đóng có số chiều chẵn bằng một nửa đặc trưng Euler [@hopf1926]. Năm 1927, ông chứng minh rằng tổng chỉ số của một trường vectơ có các không điểm cô lập trên một đa tạp đóng bằng đặc trưng Euler [@hopf1927], tức định lý của @exr:cell-hopf1927. Trong cùng những năm đó, ông chứng minh rằng bậc phân loại các ánh xạ $S^n \to S^n$ sai khác đồng luân. Năm 1935, ông chứng minh rằng một đường cong phẳng đóng đơn có chỉ số quay $\pm 1$ [@hopf1935], tức Umlaufsatz mà mục cuối của chương này đọc như một mệnh đề về bậc.

Đồng điều tế bào ở dạng của chương này, với các nhóm $H_n(X^n, X^{n-1})$ và các ánh xạ nối của các khung, ra đời cùng với các phức CW. Whitehead đưa ra các phức CW năm 1949 [@whitehead1949], với tính hữu hạn bao đóng và tôpô yếu, hai tính chất đặt tên cho chúng. Ông chứng minh định lý xấp xỉ tế bào ở đó, và ông tính đồng điều và đồng luân từ các ô.

## Đi tiếp từ đây

Chương 9 đối ngẫu hóa phức xích tế bào thành phức đối xích tế bào, với các ma trận biên chuyển vị, và tìm đối đồng điều của $\mathbb{R}P^n$ và của các không gian thấu kính từ các ô của @sec:cell-computations. Ở đó phép nâng và phép mở rộng qua các ô cũng chứng tỏ rằng $H^1(X; \mathbb{Z})$ là nhóm các lớp đồng luân của các ánh xạ $X \to S^1$. Chương 10 đặt một phép nhân lên đối đồng điều và tìm vành của $\mathbb{C}P^n$, mà các nhóm của nó đến từ @prop:cell-cpn. Chương 11 chứng minh đối ngẫu Poincaré cho các đa tạp đóng, điều giải thích tính đối xứng của các số Betti của các mặt và của các không gian xạ ảnh có số chiều lẻ. Chương 12 chứng minh định lý điểm bất động Lefschetz, trong đó số Lefschetz của ánh xạ đồng nhất là đặc trưng Euler của @def:cell-euler, và nó chứng minh @cor:cell-spheres-homotopy bằng xấp xỉ đơn hình.

Trong Mathlib [@mathlib2026], `HomologicalComplex.eulerChar` là tổng đan dấu các hạng của một phức xích hữu hạn các môđun, tức đặc trưng Euler của @def:cell-euler áp dụng cho phức xích tế bào với hệ số hữu tỉ. Tổng đan dấu các hạng của đồng điều là `HomologicalComplex.homologyEulerChar`, cả hai đều nằm trong tệp `Algebra/Homology/EulerCharacteristic.lean`. Bước đi từ cái này sang cái kia là định lý hạng và số khuyết, `LinearMap.finrank_range_add_finrank_ker`, mà @exr:cell-lean-rank-nullity dùng đến. Các phức CW là `Topology.RelCWComplex` và `Topology.CWComplex`. Bậc của một ánh xạ giữa các mặt cầu, đồng điều tế bào và định lý xấp xỉ tế bào hiện chưa có trong Mathlib.

## Sách khác

Hatcher [@hatcher2002, Section 2.2] trình bày bậc và đồng điều tế bào như chương này, với nhiều ví dụ hơn về cấu trúc ô, và chứng minh định lý xấp xỉ tế bào ở Mục 4.1 của ông. Massey [@massey1991] xây dựng toàn bộ đồng điều từ các phức CW và các xích tế bào, và sách của ông có nhiều phép tính với các ô. Milnor [@milnor1965] định nghĩa bậc của một ánh xạ trơn bằng cách đếm có tính dấu các nghịch ảnh của một giá trị chính quy, như trong @lem:cell-local-sum. Sau đó ông chứng minh các định lý của Hopf về trường vectơ và về bậc với rất ít công cụ.
