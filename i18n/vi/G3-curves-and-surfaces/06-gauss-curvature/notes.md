---
title: Ghi chú
source: content/G3-curves-and-surfaces/06-gauss-curvature/notes.md
source_hash: "92a23335"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gauss trình bày cuốn Disquisitiones generales circa superficies curvas của mình trước Hội Khoa học Göttingen vào tháng 10 năm 1827 [@gauss1827]. Trong Mục 6 ông định nghĩa độ cong tích phân của một miền là diện tích của hình tương ứng trên mặt cầu bán kính đơn vị. Số đo độ cong tại một điểm là tỉ số diện tích của các phần tử nhỏ tương ứng. Ông gán cho nó dấu $+$ khi hình trên mặt cầu có vị trí tương tự và dấu $-$ khi hình đó có vị trí ngược lại. Ông chia một miền có cả hai loại điểm thành các phần rồi cộng chúng lại. Đây là @thm:gcv-area-ratio cùng với quy tắc dấu của @lem:gcv-normal-cross. Trong Mục 7 ông tính số đo độ cong của một mặt $z = z(x, y)$ là $(TV - U^2)/(1 + t^2 + u^2)^2$, chính là @prop:gcv-graph. Trong Mục 8 ông quay các trục và chứng tỏ rằng nó là tích của hai độ cong chính (@exr:gcv-gauss1827). Mục 9 có công thức đối xứng cho một mặt $W(x, y, z) = 0$ của @exr:gcv-level-set. Tên mà Gauss đặt cho tỉ số này, số đo độ cong, nay là độ cong Gauss.

Jakob Steiner đọc "Über parallele Flächen" tại Viện Hàn lâm Berlin ngày 14 tháng 5 năm 1840 [@steiner1840]. Ông lăn một quả cầu trên một khối đa diện lồi. Diện tích của mặt do tâm quả cầu vạch ra bằng diện tích của khối đa diện, cộng một số hạng từ các cạnh của nó, cộng một số hạng từ các đỉnh của nó. Ông gọi tổng theo các cạnh là độ cong cạnh và tổng theo các đỉnh là độ cong đỉnh. Với một mặt lồi trơn, cùng lập luận đó cho @eq:gcv-steiner-area, với các tích phân của $1/r + 1/r_1$ và $1/(rr_1)$. Steiner nhận xét rằng Gauss chỉ đặt tên độ cong toàn phần cho tích phân thứ hai. Ông cũng thấy rằng một mặt cực tiểu có diện tích lớn nhất trong số các mặt song song của nó (@exr:gcv-steiner1840). Dạng thể tích của @exr:gcv-steiner-polyhedron là khởi đầu của lý thuyết thể tích hỗn hợp của các vật lồi.

Khuyết góc có trước Gauss: Descartes đã biết rằng các khuyết góc của một khối đa diện lồi cộng lại bằng $4\pi$, theo lời ông là tám góc vuông. Meyer, Desbrun, Schröder và Barr [@meyer2003] đặt các toán tử rời rạc của @sec:gcv-discrete vào một khuôn khổ chung cho đồ họa máy tính. Họ dẫn ra công thức cotang như gradient của diện tích các tam giác tại một đỉnh, một công thức mà Pinkall và Polthier đã dùng năm 1993 để tính các mặt cực tiểu. Họ dùng khuyết góc cho $K$, và họ đưa vào diện tích Voronoi hỗn hợp để các công thức vẫn đúng trên các tam giác tù (@exr:gcv-meyer2003).

## Hướng phát triển

Chương 7 chứng minh định lý của Gauss rằng $K$ có thể tính được từ $E$, $F$, $G$ và các đạo hàm của chúng, như @prop:gcv-revolution gợi ý, và chứng tỏ rằng $H$ thì không. Chương 10 chứng minh định lý Gauss-Bonnet: độ cong toàn phần của một mặt compact bằng $2\pi$ nhân với đặc trưng Euler của nó, điều này giải thích các tổng $4\pi$ và $0$ của @prop:gcv-torus-total và của các lưới. Chương 11 xuất phát từ đạo hàm $-2\iint H\,dA$ của @eq:gcv-steiner-area và nghiên cứu các mặt có $H = 0$. Chương 12 chứng minh rằng một mặt compact có $K$ hằng hoặc có $K > 0$ và $H$ hằng là một mặt cầu, và nó dùng @thm:gcv-compact-elliptic và @prop:gcv-principal-from-kh. Trong xử lý hình học, các toán tử của @alg:gcv-discrete được dùng để làm trơn lưới, tìm các đường cong chính của chúng và tính các mặt cực tiểu.

## Sách khác

[@docarmo2016, Section 3-3] định nghĩa độ cong Gauss và độ cong trung bình là định thức và trừ một nửa vết của $d\mathbf{N}$, và tính chúng trong tọa độ địa phương. Sách chứng minh tỉ số diện tích và hình dạng địa phương gần các điểm eliptic và hyperbolic. Các bài tập của sách gồm cả các mặt song song. [@pressley2010, Chapter 8] có độ cong Gauss và độ cong trung bình, các mặt có độ cong Gauss hằng, các mặt phẳng dẹt, và mặt compact có một điểm với độ cong dương. Mathlib có định thức, vết và ma trận phụ hợp của các ma trận vuông là `Matrix.det`, `Matrix.trace` và `Matrix.adjugate` [@mathlib2026]. Nó không có độ cong Gauss hay độ cong trung bình của một mặt trong $\mathbb{R}^3$.
