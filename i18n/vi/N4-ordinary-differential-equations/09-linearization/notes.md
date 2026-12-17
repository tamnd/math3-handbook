---
title: "Ghi chú"
source: content/N4-ordinary-differential-equations/09-linearization/notes.md
source_hash: "2a0b326c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tiểu luận của Henri Poincaré về các đường cong xác định bởi một phương trình vi phân [@poincare1881a] nghiên cứu phương trình $\frac{dx}{X} = \frac{dy}{Y}$ trong mặt phẳng thông qua các điểm kỳ dị của nó, tức là các không điểm của $X$ và $Y$. Ông phân loại chúng theo các số hạng tuyến tính thành các loại mà ông gọi là cols, nœuds, foyers và centres, tức là điểm yên ngựa, điểm nút, điểm tiêu và tâm của chúng ta. Ông nhận xét rằng tại một tâm các số hạng tuyến tính không quyết định được, đó là vấn đề của @prop:lzn-center-fails. Luận án năm 1892 của A. M. Lyapunov, điểm xuất phát của Chương 10, đã chứng minh rằng dấu của phần thực của các trị riêng quyết định tính ổn định khi không có trị riêng nào có phần thực bằng $0$. Định lý đa tạp ổn định bắt nguồn từ J. Hadamard (1901) và O. Perron (1928), những người đã chứng minh nó bằng hai phương pháp của chương này. Hadamard di chuyển các đồ thị theo dòng, như trong @fig:lzn-graph-transform. Perron dùng một phương trình tích phân cho các nghiệm bị chặn, như trong chứng minh của @prop:lzn-planar-saddle.

@thm:lzn-hartman-grobman được tìm ra độc lập bởi D. M. Grobman [@grobman1959] trong một ghi chú ngắn trên tạp chí Doklady và bởi Philip Hartman [@hartman1960]. Hartman chứng minh nó trước cho các ánh xạ gần một điểm bất động rồi sau đó cho các dòng, và @exr:lzn-hartman-paper đi theo bài báo của ông. Eberhard Hopf chứng minh định lý về sự ra đời của các quỹ đạo tuần hoàn năm 1942, cho các hệ với số chiều bất kỳ, sau các trường hợp phẳng của Poincaré và của A. A. Andronov. Bài báo của ông được dịch, kèm các ghi chú về những phát triển về sau, trong cuốn sách của Marsden và McCracken [@marsden1976].

W. O. Kermack và A. G. McKendrick [@kermack1927] viết ra mô hình SIR năm 1927. Bài báo của họ cho phép các tốc độ phụ thuộc vào thời gian kể từ khi bị nhiễm. Trong trường hợp các tốc độ không đổi, nó chứng minh định lý ngưỡng. Một dịch bệnh chỉ lan rộng khi mật độ những người dễ nhiễm vượt quá $\gamma / \beta$. Khi đó nó để lại dưới ngưỡng khoảng chừng ấy người như số người đã ở trên ngưỡng. Họ so sánh mô hình với số ca tử vong trong trận dịch hạch ở Bombay năm 1905-06 (@exr:lzn-kermack-paper).

## Đi tiếp từ đây

Chương 10 thay tuyến tính hóa bằng các hàm Lyapunov, chúng xử lý được những điểm cân bằng như ở @prop:lzn-center-fails, và ước lượng kích thước của miền hút mà @thm:lzn-attracting để ngỏ. Chương 11 vẽ chân dung pha của các hệ phẳng, ở đó các đa tạp ổn định và không ổn định của các điểm yên ngựa phân tách các miền có số phận khác nhau, như trong @fig:lzn-competition và @fig:lzn-stable-manifold. Chương 12 nghiên cứu các quỹ đạo tuần hoàn, chẳng hạn những quỹ đạo sinh ra trong một rẽ nhánh Hopf, và tính ổn định của chúng. N10 mở rộng tính hyperbolic từ các điểm cân bằng sang các quỹ đạo tuần hoàn và các tập bất biến có động lực hỗn loạn, ở đó các đa tạp ổn định và không ổn định của một điểm yên ngựa có thể cắt nhau. Nó cũng phát triển lý thuyết rẽ nhánh xa hơn. Các công cụ của chương này đến từ các tập trước. A2 cho phân tích Jordan và các chuẩn gần bán kính phổ, N2 cho ma trận Jacobi và định lý hàm ẩn, và N3 cho nguyên lý ánh xạ co.

## Sách khác

[@teschl2012, Chapter 9] trình bày dáng điệu địa phương gần các điểm bất động. Mục 9.1 chứng minh tính ổn định của các hệ tuyến tính. Mục 9.2 chứng minh định lý đa tạp ổn định trong $\mathbb{R}^n$ bằng một phương trình tích phân Lyapunov-Perron, như trong @prop:lzn-planar-saddle. Mục 9.3 chứng minh định lý Hartman-Grobman thông qua ánh xạ thời gian $1$, như @exr:lzn-hartman-paper phác thảo.

Mathlib có đạo hàm `fderiv` của một ánh xạ giữa các không gian định chuẩn, và các quy tắc để dựng nó, chẳng hạn `HasFDerivAt.prodMk` cho một ánh xạ có hai thành phần, mà @exr:lzn-lean dùng cùng với `HasDerivAt.comp_hasFDerivAt` và `Real.hasDerivAt_sin`. Nó định nghĩa các dòng trên không gian tô pô, `Flow`, cùng các nửa liên hợp và các nhân tử giữa chúng, `Flow.IsSemiconjugacy` và `Flow.IsFactorOf`, trong đó một liên hợp là trường hợp của một phép đồng phôi. Nó không có định lý tuyến tính hóa cho các điểm cân bằng, không có định lý Hartman-Grobman và không có định lý đa tạp ổn định [@mathlib2026].
