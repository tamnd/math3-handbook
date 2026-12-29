---
title: "Ghi chú"
source: content/D9-boolean-functions/02-influences/notes.md
source_hash: "be54a579"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phần ghi chú của Chương 2 trong [@odonnell2014] kể câu chuyện này. Nhà di truyền học L. S. Penrose đưa ra độ ảnh hưởng của một người bỏ phiếu năm 1946, và ông thấy rằng mỗi độ ảnh hưởng của $\mathrm{Maj}_n$ xấp xỉ $\sqrt{2/\pi} / \sqrt{n}$ [@penrose1946]. Luật sư J. Banzhaf tìm lại ý tưởng này năm 1965. Ông chứng minh rằng hệ thống bỏ phiếu của Hội đồng hạt Nassau ở New York cho một số thị trấn độ ảnh hưởng bằng không, và ông kiện Hội đồng này ra tòa. Vì vậy độ ảnh hưởng còn được gọi là chỉ số Banzhaf, chỉ số Penrose-Banzhaf hoặc chỉ số Banzhaf-Coleman, theo tên J. Coleman, người tìm ra nó lần thứ ba.

Trong khoa học máy tính, M. Ben-Or và N. Linial là những người đầu tiên nghiên cứu độ ảnh hưởng, vào năm 1985. Họ cũng đưa ra hàm bộ lạc như một hàm có phương sai lớn và các độ ảnh hưởng nhỏ. Các công thức Fourier cho độ ảnh hưởng có lẽ xuất hiện lần đầu trong công trình của B. Chor và M. Geréb-Graus năm 1987.

Tổng độ ảnh hưởng của một tập là kích thước biên cạnh của nó, và tổ hợp đã nghiên cứu nó từ lâu trước đó. L. Harper đưa ra chứng minh đầu tiên của bất đẳng thức đẳng chu theo cạnh năm 1964 [@harper1964]. M. Karpovsky năm 1976 đề xuất $\mathbf{I}[f]$ làm một số đo độ phức tạp của $f$, và S. Hurst, D. Miller và J. Muzio đưa ra công thức $\sum_S |S| \hat{f}(S)^2$ năm 1982. Tên Poincaré đến từ lý thuyết xích Markov: bất đẳng thức này nói rằng đồ thị $Q_n$ có khe phổ $2$ (xem phần ghi chú của Chương 2 trong [@odonnell2014]).

Phần ghi chú của Chương 8 trong [@odonnell2014] kể lịch sử của @sec:infl-product. B. Efron và C. Stein chứng minh $\operatorname{Var}(f) \le \mathbf{I}[f]$ cho các hàm đối xứng của những biến độc lập [@efronstein1981]. J. M. Steele mở rộng kết quả này cho các hàm không đối xứng [@steele1986].

## Đi tiếp từ đây

Chương 4 thêm nhiễu vào các đầu vào. Ở đó, tổng độ ảnh hưởng là đạo hàm của độ ổn định với nhiễu tại hệ số tương quan $1$. Chương 7 chứng minh định lý Kahn-Kalai-Linial: mọi hàm Boole có một độ ảnh hưởng nào đó ít nhất bằng một hằng số nhân với $\operatorname{Var}(f) \ln n / n$. Phương sai của các hàm bộ lạc dần tới $1$. Vậy các hàm bộ lạc trong @sec:infl-tribes là tốt nhất có thể, sai khác một hằng số. Chương 7 cũng chứng minh định lý Friedgut: một hàm có tổng độ ảnh hưởng nhỏ thì gần với một hàm của ít tọa độ. Chương 8 dùng độ ảnh hưởng trên các không gian tích trong @sec:infl-product cho các bit lệch trong công thức Margulis-Russo, và Chương 9 dùng chúng trong nguyên lý bất biến.

## Sách khác

[@odonnell2014, Chapter 2] bao quát độ ảnh hưởng, bất đẳng thức Poincaré, hàm đa số và hàm bộ lạc. Các Mục 8.1 đến 8.3 của sách đó bàn về các không gian tích. [@garbansteif2014, Chapter I] giới thiệu độ ảnh hưởng và độ nhạy với nhiễu, và các chương sau áp dụng chúng cho mô hình thấm. Cuốn sách thứ nhất và bản ghi bài giảng là nguồn của cuốn thứ hai có miễn phí trên arXiv.

Mathlib có `DependsOn` cho phát biểu rằng một hàm chỉ phụ thuộc vào một số tọa độ. Nó có tích hộp `SimpleGraph.boxProd` của các đồ thị, từ đó ta có thể dựng $Q_n$. Nó cũng có `Real.negMulLog` cho hàm $-t \log t$ trong @sec:infl-edges [@mathlib2026]. Độ ảnh hưởng, bất đẳng thức Poincaré trên hình lập phương và bất đẳng thức đẳng chu theo cạnh không có trong Mathlib.
