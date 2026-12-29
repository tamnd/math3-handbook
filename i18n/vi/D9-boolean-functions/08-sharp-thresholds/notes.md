---
title: "Ghi chú"
source: content/D9-boolean-functions/08-sharp-thresholds/notes.md
source_hash: "1c903eec"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ghi chú này dựa theo các ghi chú của Chương 8 và Chương 10 của [@odonnell2014]. Theo các ghi chú đó, Margulis chứng minh công thức của @thm:shth-margulis-russo năm 1974, và Russo chứng minh lại nó một cách độc lập, trong công trình của ông về mô hình thấm [@russo1981]. Russo cũng nghiên cứu độ ảnh hưởng trên các bit lệch và mối liên hệ của chúng với các ngưỡng [@russo1982]. Các ghi chú đó cũng nói rằng hai bài báo này đã chứa mầm mống của ý tưởng rằng các hàm đơn điệu có độ ảnh hưởng nhỏ thì có ngưỡng sắc. Các ghi chú ghi công bất đẳng thức của @exr:shth-isoperimetric cho Russo, và cũng cho Kahn và Kalai, những người tìm ra nó một cách độc lập [@kahnkalai2007].

Talagrand phát triển giải tích Fourier trên các bit lệch cho các bài toán ngưỡng, và chứng minh định lý Kahn-Kalai-Linial trong bối cảnh này [@talagrand1994]. Friedgut và Kalai thu được các kết quả tương tự nhờ một định lý trước đó của Bourgain, Kahn, Kalai, Katznelson và Linial trên các không gian tích [@friedgutkalai1996]. Tiêu đề bài báo của hai ông nói rằng mọi tính chất đồ thị đơn điệu đều có ngưỡng sắc. Ở đó từ “sắc” nói về độ dài của cửa sổ. Vì $\lambda_c \ln(1/\lambda_c) \le 1/e$, @eq:shth-fk cho $W(\varepsilon) \le 118 \ln(1/\varepsilon)/\ln n$ với mỗi tính chất đồ thị tăng không tầm thường trên $n \ge 3$ đỉnh, nên $W(\varepsilon) \to 0$. Tam giác phù hợp với điều này, vì $p_c$ của nó cũng dần tới $0$. Để có một cửa sổ ngắn so với $p_c$ thì cần nhiều hơn. Ở dạng của [@odonnell2014, Theorem 10.29], kết quả cần $p_c$ không quá nhỏ, như @cor:shth-graphs cần, và tam giác cho thấy cần một điều kiện nào đó như vậy. Các hằng số $\frac{1}{40}$ và $320$ đến từ chứng minh của chúng tôi và còn rất xa các hằng số tốt nhất. Các ghi chú đó cũng nói rằng Bollobás và Thomason chứng minh các kết quả ngưỡng yếu bằng định lý Kruskal-Katona thay cho bất đẳng thức Poincaré [@bollobasthomason1987].

Friedgut chứng minh định lý của ông cho các tính chất đồ thị và siêu đồ thị năm 1999 [@friedgut1999]. Theo sách của O'Donnell, Bourgain đưa ra một chứng minh ngắn hơn của một kết luận yếu hơn cho mọi không gian tích, và Hatami mở rộng công trình của Bourgain [@hatami2012]. Giả thuyết Friedgut cho mọi hàm đơn điệu còn mở khi O'Donnell viết sách. Bản thảo [@liumeng2026] năm 2026 tuyên bố chứng minh nó, và vào ngày kiểm tra của chúng tôi, ngày 29 tháng 12 năm 2026, bản thảo chưa được bình duyệt. Bài báo [@keevashlifshitzlongminzer2023] thêm các công cụ cho các hàm toàn cục.

## Đi tiếp từ đây

D4 là nguồn của các đồ thị ngẫu nhiên và của xác suất tới hạn. Chương 4 của nó chứng minh các ngưỡng của tam giác và của tính liên thông, và Chương 12 chứng minh định lý Park-Pham [@parkpham2024]. D18 đi tiếp với các ngưỡng của $G(n, p)$ và với các công thức ngẫu nhiên. P10 dùng công thức Margulis-Russo để tìm độ rộng của cửa sổ tới hạn của mô hình thấm. Chương 9 của cuốn sách này nghiên cứu trường hợp mọi độ ảnh hưởng đều nhỏ.

## Sách khác

Sách của O'Donnell bàn về các bit lệch và công thức Margulis-Russo trong Chương 8 [@odonnell2014]. Sách bàn về định lý Friedgut-Kalai và các định lý của Friedgut và Bourgain trong Chương 10. Tổng độ ảnh hưởng của sách bằng $4p(1 - p)$ nhân với tổng độ ảnh hưởng của chúng tôi (@pit:shth-normalization).

Mathlib có độ đo `ProbabilityTheory.setBernoulli`, theo đó mỗi phần tử thuộc một tập ngẫu nhiên với xác suất $p$, và phân phối `PMF.bernoulli` của một bit lệch [@mathlib2026]. Nó có bất đẳng thức Harris cho $p = \frac{1}{2}$ ở dạng đếm `IsUpperSet.le_card_inter_finset`. Một lần tìm kiếm trong mã nguồn của nó không tìm thấy dạng nào của công thức Margulis-Russo, của cơ sở Fourier lệch hay của một định lý ngưỡng sắc.
