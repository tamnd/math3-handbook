---
title: "Ghi chú"
source: content/D3-graph-theory/10-graphs-and-matrices/notes.md
source_hash: "e4d7921d"
translator: agent
reviewed_by: ""
---

## Lịch sử

G. Kirchhoff tìm ra định lý ma trận-cây năm 1847, khi nghiên cứu các dòng điện trong một mạng điện [@kirchhoff1847]. C. W. Borchardt dùng định thức để chứng minh công thức Cayley năm 1860 [@borchardt1860]. C. A. B. Smith và W. T. Tutte liên hệ các chu trình Euler với các cây năm 1941 [@smith1941]. T. van Aardenne-Ehrenfest và N. G. de Bruijn chứng minh định lý tổng quát năm 1951 [@vanaardenne1951], và bốn chữ cái đầu của tên bốn người cho định lý BEST cái tên của nó.

Tutte chứng minh định lý của ông về cặp ghép hoàn hảo năm 1947 bằng Pfaffian [@tutte1947]. L. Lovász biến nó thành một thuật toán ngẫu nhiên năm 1979 [@lovasz1979]. Cận cho các điểm ngẫu nhiên là của R. Zippel và của J. T. Schwartz [@zippel1979; @schwartz1980]. P. W. Kasteleyn, cùng H. N. V. Temperley với M. E. Fisher, đếm các cách lát domino năm 1961, cho một mô hình các phân tử trên một bề mặt [@kasteleyn1961; @temperley1961].

L. Collatz và U. Sinogowitz tìm ra cặp đồ thị đồng phổ của @fig:gmx-cospectral năm 1957. H. S. Wilf chứng minh $\chi \le 1 + \lambda_1$ năm 1967 [@wilf1967] và cận theo clique năm 1986 [@wilf1986]. A. J. Hoffman chứng minh cận dưới của ông năm 1970 [@hoffman1970]. V. Nikiforov chứng minh cận Turán dạng phổ năm 2002 [@nikiforov2002]. M. Fiedler đưa ra độ liên thông đại số năm 1973 [@fiedler1973]. N. Alon liên hệ các trị riêng với các đồ thị giãn nở năm 1986 [@alon1986].

## Đi tiếp từ đây

Chương 11 dùng ba trị riêng của một đồ thị chính quy mạnh, như trong @exr:gmx-three-eigenvalues, để chứng minh định lý tình bạn. D22 Lý thuyết đồ thị phổ và đồ thị giãn nở chứng minh bất đẳng thức Cheeger và dựng các đồ thị giãn nở. D2, Chương 2 đếm các họ đường đi bằng một định thức khác, bổ đề Lindström-Gessel-Viennot. A2 chứng minh định lý Perron và Frobenius cho mọi ma trận không âm, và xét Pfaffian cùng với các dạng thay phiên. D12 Thuật toán quay lại với các thuật toán ngẫu nhiên như phép thử của @alg:gmx-tutte-test.

## Sách khác

[@brouwer2012] là một cuốn sách đầy đủ về phổ của đồ thị, đọc miễn phí trên mạng. [@godsil2001, Chapters 9 and 13] trình bày tính đan xen và ma trận Laplace. [@aigner2018] cho bốn chứng minh của công thức Cayley, một trong số đó bằng định lý ma trận-cây. [@west2001, Section 2.2] chứng minh định lý ma trận-cây cho sinh viên.
