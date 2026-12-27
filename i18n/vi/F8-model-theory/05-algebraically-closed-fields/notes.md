---
title: "Ghi chú"
source: content/F8-model-theory/05-algebraically-closed-fields/notes.md
source_hash: "0f353179"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert chứng minh định lý không điểm cho các đa thức thuần nhất năm 1893, bằng phép khử với các kết thức, như một công cụ để tìm các phần tử sinh của các vành bất biến [@hilbert1893]. Rabinowitsch suy ra dạng mạnh từ dạng yếu bằng một biến thêm vào, trong một bài báo dài một trang [@rabinowitsch1930]. Stevens so sánh các chứng minh này và những chứng minh khác của thời kỳ đầu [@stevens2023]. Cuốn sách năm 1951 của Tarski đưa ra một thủ tục quyết định mỗi phát biểu của đại số sơ cấp và hình học sơ cấp trên các số thực [@tarski1951]. Chương 6 trở lại thủ tục này.

Năm 1968, Ax nhận xét rằng một ánh xạ đa thức đơn ánh từ một đa tạp đại số vào chính nó là toàn ánh [@ax1968]. Bài báo năm 1969 của ông đưa ra một chứng minh ngắn bằng phép chuyển từ các trường hữu hạn, và mở rộng kết quả cho các lược đồ kiểu hữu hạn [@ax1969]. Serre viết [@serre2009, Mục 3] rằng Ax và Grothendieck tìm ra định lý này một cách độc lập, và nêu Mục 10.4.11 của [@grothendieck1966]. Kết quả về điểm bất động trong @exr:acfm-fixed-point là Định lý 1.2 của cùng bài báo ấy của Serre.

Về nội dung cơ bản trong bài tổng quan của mình, Marker nói rằng phần lớn là của Tarski hoặc của Abraham Robinson [@marker2000]. Ông gọi tính đầy đủ của $\operatorname{ACF}_p$ là một dạng của nguyên lý Lefschetz. Bài báo “Sharp effective Nullstellensatz” năm 1988 của Kollár [@kollar1988] xét các cận của @cor:acfm-degree-bound.

Bài báo năm 1983 của Poizat ghi công Shelah về cấu trúc $\mathfrak{M}^{\mathrm{eq}}$ [@poizat1983]. Bài báo so sánh tập định nghĩa nhỏ nhất của một công thức với trường định nghĩa của một iđêan. Sau đó bài báo phát biểu chính xác việc các trường đóng đại số “khử các phần tử ảo” nghĩa là gì.

## Đi tiếp từ đây

Chương 6 làm công việc tương tự cho các trường đóng thực. Chương 10 dùng các tập con hữu hạn hoặc có phần bù hữu hạn của đường thẳng trong @cor:acfm-line, và Chương 12 dùng các mã của Mục 5.7. A7 chứng minh định lý không điểm bằng đại số, và G7 chứng minh @thm:acfm-projection bằng số chiều.

## Sách khác

- Các trường đóng đại số, một trong các ví dụ đại số của một giáo trình sau đại học [@marker2002, Chương 3].
- Phép khử phần tử ảo và $T^{\mathrm{eq}}$ [@tentziegler2012, Mục 8.4].
- Một bài tổng quan dài 22 trang lấy các trường đóng đại số làm ví dụ chính [@marker2000].
- Một giáo trình sau đại học về lý thuyết mô hình [@poizat2000].
- Lý thuyết `FirstOrder.Language.Theory.ACF`, tính đầy đủ `FirstOrder.Field.ACF_isComplete` của lý thuyết này, nguyên lý `FirstOrder.Field.ACF_zero_realize_iff_infinite_ACF_prime_realize`, định lý `ax_grothendieck_zeroLocus` và định lý không điểm `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical` [@mathlib2026].
