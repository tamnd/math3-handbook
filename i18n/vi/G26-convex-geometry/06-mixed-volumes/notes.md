---
title: "Ghi chú"
source: content/G26-convex-geometry/06-mixed-volumes/notes.md
source_hash: "50815437"
translator: agent
reviewed_by: ""
---

## Lịch sử

Steiner tìm ra công thức của @sec:mixv-steiner vào năm 1840 cho các khối đa diện lồi [@steiner1840]. Ông lăn một quả cầu bán kính $h$ trên bề mặt. Tâm của quả cầu vạch ra một mặt song song gồm các bản sao của các mặt, các mảnh hình trụ dọc theo các cạnh và các mảnh mặt cầu tại các đỉnh. Vậy thể tích giữa hai mặt là một đa thức theo $h$. Các hệ số của nó là tổng của các cạnh nhân với các góc nhị diện ngoài của chúng và tổng của các góc khối cực tại các đỉnh. Đây là phép tính của @ex:mixv-tetrahedron. Sau đó Steiner chuyển sang các mặt cong với các bán kính cong chính, như trong @exr:mixv-curvatures.

Hug và Weil nói rằng Minkowski là người đầu tiên chứng minh bất đẳng thức của @thm:mixv-first, bất đẳng thức mang tên ông [@hugweil2011, Theorem 3.4.3]. Trong cuốn sách trước đó của ông về hình học các số, Minkowski nghiên cứu các điểm nguyên cùng với các vật thể lồi và thấy rằng mỗi vật thể lồi có tâm cho một chuẩn [@minkowski1896]. Chúng tôi không mở bài báo năm 1903 của ông về thể tích và diện tích mặt, nên chương này không nói bài báo đó chứa gì.

Bonnesen và Fenchel tổng kết lý thuyết các vật thể lồi như nó có vào năm 1934 [@bonnesenfenchel1934]. Mondal kể tên Kushnirenko, Bernstein và Khovanskii là những người mở đường trong thập niên 1970 cho việc đếm các không điểm trên xuyến [@mondal2021, Preface]. Sách của ông chứng minh định lý Bernstein trên mọi trường đóng đại số [@mondal2021, Theorem VII.5].

## Đi tiếp từ đây

Chương 7 chứng minh bất đẳng thức Alexandrov-Fenchel cho các thể tích hỗn hợp. Chương đó dùng @thm:mixv-area-measure, @thm:mixv-smooth và biệt thức hỗn hợp của @def:mixv-mixed-discriminant. Chương 8 so sánh diện tích mặt $S(K)$ với dung lượng Minkowski và chứng minh bất đẳng thức Urysohn cho bề rộng trung bình. Tập G39 về các đa tạp toric trở lại với @thm:mixv-bernstein. Với các tập trơn, công thức Steiner có chỗ của nó trong tập N20.

Mathlib [@mathlib2026] có vĩnh thức `Matrix.permanent`, các đa thức thuần nhất `MvPolynomial.IsHomogeneous`, độ đo Haar `MeasureTheory.Measure.haarMeasure` và thể tích của hình cầu `EuclideanSpace.volume_ball`. Tìm trong bản Mathlib đã cố định các từ mixed volume, Steiner, Kubota, quermass và intrinsic volume không thấy từ nào. Vậy @exr:mixv-lean-polar chứng minh phần đại số của phép phân cực ở bậc $2$.

## Sách khác

Hug và Weil cũng viết các bài giảng mở cho Đại học Karlsruhe [@hugweil2011]. Chúng tôi đã mở bản sửa đổi ngày 24 tháng 1 năm 2011. Họ chứng minh định lý đa thức cho các đa diện lồi ở Theorem 3.3.3, cùng với công thức nghịch đảo ở Corollary 3.3.4, và cho các vật thể lồi ở Theorem 3.3.5. Công thức Steiner là Theorem 3.3.6 của họ, và các độ đo diện tích hỗn hợp là Theorem 3.5.2 của họ. Theorem 4.2.1 của họ là công thức Cauchy và Kubota. Họ chứng minh trường hợp các siêu phẳng bằng công thức Steiner trong số chiều thấp hơn một, như trong @sec:mixv-projections, và đi tới các không gian con nhỏ hơn bằng một phép đệ quy. Lemma 4.1.1 của họ xây dựng một độ đo xác suất bất biến trên các phép quay có định thức $1$ bằng quá trình Gram-Schmidt, áp dụng cho $n$ vectơ đơn vị ngẫu nhiên. @lem:mixv-rotation-measure áp dụng cùng quá trình đó cho một ma trận ngẫu nhiên lấy từ một hình cầu. Cuốn sách của họ [@hugweil2020] là một giáo trình nhập môn về các vật thể lồi.

Mục 15.2 trong chương sổ tay của Henk, Richter-Gebert và Ziegler [@henkrichtergebertziegler2017] phát biểu công thức tổng của Schneider ở Theorem 15.2.3. Công thức này viết một thể tích hỗn hợp của các đa diện lồi dưới dạng một tổng trên các tổng của các mặt, và các tổng của các mặt này cắt $P_1 + \dots + P_r$ thành các mảnh, như các ô hỗn hợp của @sec:mixv-examples. Cũng mục đó cho công thức của @thm:mixv-zonotope cho thể tích của một zonotope.

Mondal [@mondal2021] cho các chứng minh đầy đủ của định lý Bernstein và của mở rộng của nó lên không gian afin.
