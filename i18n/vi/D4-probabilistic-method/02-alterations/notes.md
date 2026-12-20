---
title: Ghi chú
source: content/D4-probabilistic-method/02-alterations/notes.md
source_hash: "df0e8af6"
translator: agent
reviewed_by: ""
---

## Lịch sử

P. Erdős đưa ra cách tô màu ngẫu nhiên cho các số Ramsey năm 1947 [@erdos1947]. Năm 1959, ông chứng minh định lý về chu vi vòng và sắc số bằng cách xóa một đỉnh khỏi mỗi chu trình ngắn [@erdos1959], và đây là lần đầu tiên phương pháp xóa được dùng. Năm 1966, P. Erdős và A. Hajnal mở rộng nó cho các siêu đồ thị đều [@erdoshajnal1966]. Dạng xóa của cận Ramsey, với thừa số $1/e$, là ví dụ đầu tiên trong chương về sửa đổi của [@alon2016, Chapter 3]. Với $R(3, k)$, Erdős đạt bậc $(k / \ln k)^2$ năm 1961 bằng một phép xóa tinh tế hơn, và J. Spencer tìm ra cùng bậc đó bằng bổ đề địa phương năm 1977 [@spencer1977]. Năm 1995, J. H. Kim tìm ra bậc đúng $k^2 / \ln k$, và T. Bohman tìm lại nó bằng quá trình không chứa tam giác [@bohman2009].

Cận cho tập thống trị được V. I. Arnautov tìm ra năm 1974 và C. Payan tìm ra năm 1975. L. Lovász chứng minh cận cho phủ tham lam của một siêu đồ thị năm 1975 [@lovasz1975b], và một lập luận tham lam tương tự cho một cận cùng loại với @prop:altr-greedy-dominating. Năm 1990, N. Alon chỉ ra rằng cận này là chặt [@alon1990].

M. Ajtai, V. Chvátal, M. Newborn và E. Szemerédi chứng minh bổ đề giao cắt năm 1982 [@ajtai1982], và F. T. Leighton tìm ra nó một cách độc lập năm 1983 cho việc thiết kế chip. Chứng minh bằng một đồ thị con cảm sinh ngẫu nhiên được tìm ra muộn hơn, và nó thuộc về B. Chazelle, M. Sharir và E. Welzl. Năm 1983, E. Szemerédi và W. T. Trotter chứng minh định lý của họ về liên thuộc [@szemereditrotter1983], bằng một lập luận dài với các ô. Năm 1997, L. A. Székely nhận ra rằng bổ đề giao cắt cho định lý đó chỉ trong vài dòng [@szekely1997]. E. N. Gilbert chứng minh cận cho mã năm 1952 [@gilbert1952], và R. R. Varshamov chứng minh nó cho mã tuyến tính năm 1957.

## Đi tiếp từ đây

Chương 3 chặn xác suất để một số đếm bằng không bằng phương sai của nó, và qua đó chỉ ra rằng các đối tượng ngẫu nhiên có những phần xấu mà trung bình dự đoán. Chương 5 chứng minh bổ đề địa phương, bổ đề này cải thiện các cận của @sec:altr-opening và @sec:altr-limits. Chương 11 biến tập thống trị ngẫu nhiên thành một thuật toán tất định bằng phương pháp kỳ vọng có điều kiện. Bổ đề giao cắt có nhiều ứng dụng trong hình học rời rạc, cho các khoảng cách đơn vị, cho tổng và tích của các tập số, và cho liên thuộc của các đường cong. D5 Lý thuyết mã trình bày đầy đủ mã và các cận của @sec:altr-codes, cùng với mã tuyến tính. D3, Chương 5 và 8, đã cho các ví dụ đầu tiên của phương pháp và chặn của Caro và Wei, còn D1, Chương 13, đã cho công thức Euler.

## Sách khác

[@alon2016, Chapter 3] trình bày phương pháp xóa với số Ramsey, tập độc lập và chu vi vòng, và [@alon2016, Chapter 1] có các tập thống trị. [@molloy2002] dùng phép xóa và kỹ thuật nibble cho tô màu đồ thị. [@west2001, Section 3.1] xem tập thống trị như một tham số của đồ thị. [@diestel2017, Chapter 11] trình bày định lý Erdős về chu vi vòng với cùng chứng minh như D3.
