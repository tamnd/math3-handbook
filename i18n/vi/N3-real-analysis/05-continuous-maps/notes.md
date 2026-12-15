---
title: Ghi chú
source: content/N3-real-analysis/05-continuous-maps/notes.md
source_hash: "e861d28d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tính liên tục với $\varepsilon$ và $\delta$ ra đời trước hết cho các hàm thực, trong công trình của Cauchy, Bolzano và Weierstrass, và N1 kể câu chuyện đó. Bước chuyển sang các ánh xạ giữa các không gian mêtric đến cùng với chính các không gian ấy. Trong luận án năm 1906 của ông [@frechet1906], Maurice Fréchet định nghĩa các hàm liên tục trên các không gian trừu tượng của ông bằng dãy, theo dạng của @prop:mcont-sequential. Ở đó ông chứng minh rằng một hàm thực liên tục trên một tập compact thì bị chặn và đạt các chặn của nó, kết quả của @thm:mcont-extreme-value. Felix Hausdorff xét các ánh xạ liên tục giữa các không gian tô pô trong cuốn sách năm 1914 của ông [@hausdorff1914], cùng với các ánh xạ liên tục theo cả hai chiều, các phép đồng phôi. Dạng bằng tập mở của @thm:mcont-open-preimage trở thành định nghĩa khi tô pô vượt ra ngoài các không gian mêtric.

Tính liên tục đều có cùng nguồn gốc với tính compact. Peter Gustav Lejeune Dirichlet chứng minh trong các bài giảng năm 1862 của ông rằng một hàm liên tục trên một khoảng đóng bị chặn thì liên tục đều [@oconnor2006h], và Eduard Heine công bố một chứng minh năm 1872 [@heine1872]. Tên của Georg Cantor cũng được gắn với @thm:mcont-heine-cantor.

Rudolf Lipschitz dùng chặn $|f(x + h) - f(x)| \le B h^\alpha$ năm 1864, trong một bài báo bằng tiếng Latinh về sự hội tụ của chuỗi Fourier [@lipschitz1864]. Dưới chặn này, chuỗi Fourier của $f$ hội tụ tới $f$. Trường hợp $\alpha = 1$ ngày nay mang tên ông. Otto Hölder dùng chặn với $0 < \alpha < 1$ trong luận án năm 1882 của ông về thế vị của một khối lượng có mật độ [@holder1882]. Ông chỉ ra rằng thế vị có các đạo hàm cấp hai liên tục khi mật độ thỏa mãn một chặn như vậy, điều này không còn đúng với các mật độ chỉ liên tục.

Georg Cantor chỉ ra năm 1878 rằng một đoạn thẳng và một hình vuông có số điểm như nhau [@cantor1878]. Song ánh của ông không liên tục, và @thm:mcont-compact-bijection chỉ ra rằng không có song ánh liên tục nào tồn tại, bằng lập luận của @exr:mcont-hilbert-curve. Tuy vậy, Giuseppe Peano tìm ra năm 1890 một ánh xạ liên tục từ khoảng lên hình vuông [@peano1890b], được định nghĩa bằng các chữ số tam phân của tham số. David Hilbert đưa ra cách dựng của @exr:mcont-hilbert-curve một năm sau, với một hình vẽ các hình vuông lồng nhau [@hilbert1891].

Heinrich Tietze chứng minh năm 1915 rằng một hàm thực liên tục trên một tập đóng của một không gian mêtric thác triển được lên toàn không gian [@tietze1915]. Brouwer và Lebesgue đã chứng minh các trường hợp riêng trong không gian Euclid. Pavel Urysohn về sau mở rộng cả hàm tách của @prop:mcont-urysohn lẫn định lý Tietze cho các không gian tô pô mà ở đó các tập đóng rời nhau có các lân cận mở rời nhau. G. H. Hardy chứng minh năm 1916 rằng các tổng có dạng của hàm $W$ của @exr:mcont-modulus-compute, với vô hạn số hạng, không có đạo hàm tại điểm nào [@hardy1916].

## Đi tiếp từ đây

Chương 6 chứng minh rằng một ánh xạ liên tục biến các tập liên thông thành các tập liên thông, điều này cho định lý giá trị trung gian trong các không gian mêtric. Chương 7 chỉ ra rằng một ánh xạ tuyến tính giữa các không gian định chuẩn là liên tục khi và chỉ khi nó là một ánh xạ Lipschitz. Chương 8 nghiên cứu các ánh xạ Lipschitz với hằng số nhỏ hơn $1$, các ánh xạ co, và chứng minh rằng mỗi ánh xạ như vậy trên một không gian đầy đủ có đúng một điểm bất động. Chương 9 dùng định lý Baire để chỉ ra rằng hầu hết các hàm liên tục trên $[0, 1]$ không có đạo hàm tại điểm nào. Chương 10 đòi hỏi một môđun liên tục chung cho cả một họ hàm, và tính đồng liên tục này là điều kiện của định lý Arzelà và Ascoli. Chương 14 xấp xỉ các hàm liên tục trên một không gian compact bằng đa thức. Trên kệ G, tập sách về tô pô lấy dạng bằng tập mở làm định nghĩa, và chứng minh bổ đề Urysohn và định lý Tietze cho các không gian chuẩn tắc.

## Sách khác

[@rudin1976, Chapter 4] trình bày tính liên tục trong các không gian mêtric, cùng với tính compact, tính liên tục đều và tính liên thông trong một chương. [@pugh2015, Chapter 2] có cùng nội dung với nhiều hình vẽ. [@tao2016b, Chapter 2] chứng minh cẩn thận các kết quả về ánh xạ liên tục giữa các không gian mêtric, ở mức của cuốn sách này. [@searcoid2006] dành các chương riêng cho tính liên tục và tính liên tục đều, với nhiều ví dụ. [@munkres2000, Chapter 2] định nghĩa tính liên tục bằng tập mở trong các không gian tô pô, và chứng minh bổ đề Urysohn và định lý Tietze cho các không gian chuẩn tắc trong Chương 4. Mathlib phát biểu tính liên tục là `Continuous`, với `Metric.continuous_iff` cho dạng với $\varepsilon$ và $\delta$ và `continuous_iff_seqContinuous` cho dạng bằng dãy. Nó có `Homeomorph` cho các phép đồng phôi, `IsCompact.image` và `IsCompact.exists_isMaxOn` cho ảnh compact và giá trị lớn nhất, và `Continuous.homeoOfEquivCompactToT2` cho @thm:mcont-compact-bijection. Tính liên tục đều là `UniformContinuous`, với `CompactSpace.uniformContinuous_of_continuous` cho @thm:mcont-heine-cantor, và các ánh xạ Lipschitz và Hölder là `LipschitzWith` và `HolderWith` [@mathlib2026].
