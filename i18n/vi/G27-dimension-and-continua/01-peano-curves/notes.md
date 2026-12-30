---
title: "Ghi chú"
source: content/G27-dimension-and-continua/01-peano-curves/notes.md
source_hash: "062d0bad"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1878, Cantor chứng minh rằng một đoạn thẳng và một hình vuông có số điểm bằng nhau [@cantor1878]. Năm 1890, Peano đưa ra ánh xạ liên tục đầu tiên từ một đoạn thẳng lên một hình vuông, bằng các chữ số tam phân của tham số, và bài báo của ông không có hình vẽ nào [@peano1890b]. Năm 1891, Hilbert đưa ra đường cong của ông trong một ghi chú dài hai trang [@hilbert1891]. Ông cắt hình vuông và đoạn thẳng thành bốn phần, lặp đi lặp lại, và hình vẽ của ông là hình vẽ ở @fig:pean-hilbert. Năm 1903, Osgood dựng một đường cong đóng đơn có diện tích ngoài dương [@osgood1903]. Năm 1904, Lebesgue mô tả đường cong của @ex:pean-lebesgue-curve, bằng các chữ số của tập Cantor và các mảnh tuyến tính trên các khe hở [@lebesgue1904, pp. 44-45].

Năm 1914, Hahn công bố rằng một tập phẳng là một ảnh liên tục của một đoạn thẳng khi và chỉ khi nó bị chặn, đóng, liên thông và liên thông trong phạm vi nhỏ [@hahn1914]. Ông phác thảo chứng minh. Mazurkiewicz chứng minh cùng định lý này trong các bài báo tiếng Ba Lan năm 1913 và 1916, và ông trình bày nó một cách có hệ thống bằng tiếng Pháp trong tập đầu tiên của Fundamenta Mathematicae năm 1920 [@mazurkiewicz1920]. Trong bài báo của ông, một “ligne de Jordan” là một ảnh liên tục của một đoạn thẳng, không phải một đường cong đóng đơn. Định lý nói rằng mọi compactum là một ảnh của tập Cantor mang tên Alexandroff và Hausdorff. Chứng minh thứ hai trong @rem:pean-cantor-route là con đường của Mathlib.

Năm 1928, Sperner chứng minh bổ đề của ông, và ông dùng nó cho một chứng minh mới của tính bất biến của số chiều và của định lý bất biến miền [@sperner1928a]. Vậy Mục 1.7 trở lại mục đích của bổ đề, theo một con đường khác. Năm 1929, Knaster, Kuratowski và Mazurkiewicz suy ra định lý điểm bất động Brouwer cho đơn hình từ bổ đề Sperner, thông qua bổ đề phủ ở @lem:pean-kkm [@knaster1929]. Chứng minh của @thm:pean-domain từ định lý Brouwer theo một bài viết của Tao năm 2011 [@tao2011a]. Chứng minh của @thm:pean-arcwise theo Dudák và Vejnar [@dudak2023, Section 5]. Họ cũng chứng minh rằng cung có thể được chọn theo một cách Borel.

## Đi tiếp từ đây

Chương 4 định nghĩa chiều phủ, và Chương 6 dùng bổ đề KKM của Mục 1.6 để chứng minh rằng $I^n$ có chiều phủ $n$. Chương 5 đưa ra các chiều quy nạp, theo các biên. Chương 7 nhúng mỗi compactum có chiều $n$ vào $\mathbb{R}^{2n+1}$. Chương 9 nghiên cứu các co rút nói chung, sau các co rút của tập Cantor trong @lem:pean-cantor-retract. Chương 10 và Chương 11 nghiên cứu các continuum nói chung, và nhiều continuum trong số đó không liên thông địa phương, giống như đường cong sin. Chương 12 nghiên cứu khối lập phương Hilbert $Q$, một ảnh của $I$ theo @cor:pean-images-of-interval.

Trong Mathlib [@mathlib2026], tệp `Mathlib/Topology/MetricSpace/HausdorffAlexandroff.lean` chứng minh @thm:pean-alexandroff-hausdorff dưới tên `exists_nat_bool_continuous_surjective_of_compact`, trên không gian `ℕ → Bool` của các dãy nhị phân. Nó dùng `Real.fromBinary` cho ánh xạ nhị phân, `cantorToHilbert` cho ánh xạ lên $Q$, và `exists_retractionCantorSet` cho các tập đóng của không gian Cantor. Tệp `Counterexamples/PeanoCurve.lean` chứng minh `exists_peano_curve`: có một ánh xạ liên tục từ $I$ lên $I \times I$. Nó ánh xạ tập Cantor lên hình vuông, mở rộng ánh xạ lên $\mathbb{R}$ theo định lý Tietze, rồi thu hẹp nó về $I$. Đây là ý tưởng của đường cong Lebesgue, với phép mở rộng thay cho các mảnh tuyến tính. Mathlib chưa có đường cong Hilbert, chưa có continuum Peano và chưa có định lý bất biến miền. `IsAntichain.sperner` của nó là định lý Sperner về các họ tập hợp, không phải bổ đề của Mục 1.6.

## Sách khác

Nadler [@nadler1992] cho một giáo trình đầy đủ về các continuum, với continuum Peano, định lý Hahn-Mazurkiewicz, cung và đenđrit. Dudák và Vejnar đi theo chứng minh của Định lý 8.23 của ông và dẫn kết quả 8.22 của ông cho định lý về cung ở Mục 1.4 [@dudak2023]. Hurewicz và Wallman [@hurewicz1941] là cuốn sách kinh điển về chiều của các không gian mêtric khả li, và Engelking [@engelking1978] trình bày ba hàm chiều của các chương tiếp theo. Van Mill [@vanmill2001] trình bày các co rút tuyệt đối, khối lập phương Hilbert và các ví dụ vô hạn chiều.
