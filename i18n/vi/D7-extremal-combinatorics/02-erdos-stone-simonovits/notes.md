---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/notes.md
source_hash: "df14ec71"
translator: agent
reviewed_by: ""
---

## Lịch sử

P. Turán chứng minh định lý của ông năm 1941, và trong cùng bài báo ông hỏi về các siêu đồ thị lớn nhất không chứa một siêu đồ thị con đầy đủ [@turan1941]. P. Erdős và A. H. Stone chứng minh định lý của họ năm 1946 [@erdosstone1946], với các phần có kích thước tăng chậm theo $n$. Hai mươi năm sau, Erdős và M. Simonovits nhận ra rằng định lý đó cho mật độ của mọi đồ thị [@erdossimonovits1966]. Họ tìm ra các đồ thị cực trị chính xác cho khối bát diện năm 1971 [@erdossimonovits1971].

B. Bollobás và Erdős chỉ ra năm 1973 rằng các phần có thể có kích thước cấp $\log n$ [@bollobaserdos1973]. V. Chvátal và E. Szemerédi tìm ra kích thước này phụ thuộc như thế nào vào phần mật độ dư $\varepsilon$ [@chvatalszemeredi1981]. V. Nikiforov chứng minh năm 2008 rằng có nhiều clique là đủ [@nikiforov2008], và @lem:esst-covered dùng ý tưởng của ông ở một dạng đơn giản.

Erdős chứng minh định lý về các siêu đồ thị $k$-phần đầy đủ năm 1964 [@erdos1964a]. Việc nghiên cứu siêu bão hòa một cách có hệ thống bắt đầu với bài báo năm 1983 của Erdős và Simonovits [@erdossimonovits1983]. D. de Caen đưa ra cận của ông cho các siêu đồ thị đầy đủ năm 1983 [@decaen1983]. P. Frankl và V. Rödl chỉ ra năm 1984 rằng với siêu đồ thị, không phải mọi số đều là điểm nhảy [@franklrodl1984], và điều này trả lời một câu hỏi của Erdős. R. Baber và J. Talbot tìm ra các điểm nhảy lớn hơn $\frac{2}{9}$ năm 2011 [@babertalbot2011]. A. V. Kostochka tìm ra nhiều siêu đồ thị tốt ngang với cách dựng Turán [@kostochka1982].

## Đi tiếp từ đây

Chương 3 nghiên cứu $\operatorname{ex}(n, H)$ cho các đồ thị hai phía, khi đó mật độ Turán bằng 0 và không cho biết gì về cấp. Chương 5 cho một chứng minh thứ hai của định lý Erdős-Stone từ bổ đề chính quy, và trình bày bổ đề xóa bỏ. Chương 10 giới thiệu các đại số cờ, công cụ biến các phép lấy trung bình của @sec:esst-density thành một phương pháp cho máy tính. Các cận cho $K_4^{(3)}$ nhỏ hơn $0.57$ có được từ phương pháp này.

## Sách khác

Bài tổng quan của P. Keevash [@keevash2011] là tài liệu chuẩn về các bài toán Turán cho siêu đồ thị, và @sec:esst-density, @sec:esst-blowup và @sec:esst-tetrahedron trình bày một phần nhỏ của nó. Y. Zhao [@zhao2023, Chapter 1] chứng minh định lý Erdős-Stone theo cùng con đường, với siêu bão hòa và cận cho các siêu đồ thị $k$-phần. R. Diestel [@diestel2017, Chapter 7] dùng bổ đề chính quy.

Mathlib có mật độ Turán của một đồ thị và chứng minh rằng giới hạn tồn tại, trong các tệp `TuranDensity.lean` và `ErdosStoneSimonovits.lean` của `Mathlib/Combinatorics/SimpleGraph/Extremal` [@mathlib2026]. Phiên bản mà ta dùng có định lý Erdős-Stone với một cận cho bậc nhỏ nhất. @exr:esst-lean-density cho thấy còn thiếu gì để có dạng với số cạnh. Các kết quả của chương này về siêu đồ thị không có trong phiên bản đó.
