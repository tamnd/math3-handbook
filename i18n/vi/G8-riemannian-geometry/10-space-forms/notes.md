---
title: "Ghi chú"
source: content/G8-riemannian-geometry/10-space-forms/notes.md
source_hash: "1022e373"
translator: agent
reviewed_by: ""
---

## Lịch sử

Clifford đã tìm ra một mặt đóng với $K = 0$ trong không gian elliptic $S^3/\{\pm 1\}$. Mặt xuyến của @fig:scc-clifford thuộc loại này. Killing kể lại rằng Clifford đã mô tả nó trong một bài giảng không được in, và Klein đã phát triển ý tưởng này [@killing1891]. Hopf viết rằng Klein đã đặt ra bài toán tìm mọi loại đa tạp đóng có độ cong hằng [@hopf1926b]. Killing xét bài toán này trong $n$ chiều, cả với các đa tạp không đóng, và đưa nó về các nhóm phép dời hình không có điểm bất động. Ông đề nghị tên gọi “các dạng không gian Clifford-Klein”. Hopf chứng minh kết quả bằng phủ phổ dụng, và ông đưa ra vô hạn dạng không gian cầu có nhóm không cyclic.

Threlfall và Seifert nghiên cứu các nhóm hữu hạn trên $S^3$ và các ô của chúng [@seifertthrelfall1931]. Trước đó Poincaré đã tìm ra một đa tạp có đồng điều của $S^3$ và có một nhóm không tầm thường [@poincare1904]. Weber và Seifert chứng minh rằng nó là khối mười hai mặt cầu có các mặt được dán với nhau. Trong cùng bài báo đó, họ tìm ra đa tạp hyperbolic, và họ chứng minh rằng điều kiện tại các cạnh là đủ [@weberseifert1933].

Năm 1900, Hilbert hỏi rằng có phải chỉ có hữu hạn nhóm phép dời hình của $\mathbb{R}^n$ có ô compact không. Bieberbach chứng minh @thm:scc-bieberbach [@bieberbach1911] và tính hữu hạn [@bieberbach1912]. Trong bài báo thứ hai, ông viết rằng Frobenius đã đơn giản hóa các chứng minh của ông. Vì lý do này, @lem:scc-frobenius mang tên của Frobenius. Chứng minh trong Mục 10.6 được sắp xếp cho cuốn sách này. Buser đưa ra một chứng minh hình học [@buser1985]. Hantzsche và Wendt tìm ra mọi đa tạp phẳng compact có số chiều $3$ [@hantzschewendt1935]. Conway và Rossetti mô tả mười đa tạp này bằng các hình vẽ và các tên gọi, và gọi đa tạp của @prop:scc-hantzsche-wendt là didicosm [@conwayrossetti2003].

## Đi tiếp từ đây

Chương 11 trở lại với các mặt cầu và các không gian hyperbolic như các không gian đối xứng, và với một không gian thấu kính như một thương của một không gian đối xứng. Các nhóm của mặt phẳng có thương compact là 17 nhóm hình nền của G2. G31 nghiên cứu các nhóm rời rạc của $\mathbb{H}^3$, và G18 chứng minh rằng các đa tạp hyperbolic đóng có số chiều $n \ge 3$ được xác định bởi các nhóm của chúng.

## Sách khác

[@docarmo1992, Chapter 8] chứng minh định lý của Killing và Hopf bằng định lý của Cartan và bàn về các phép đẳng cự của $\mathbb{H}^n$. Định lý này cũng có trong [@lee2018, Chapter 12] và trong [@petersen2016, Chapter 5]. [@wolf2011] là cuốn sách chuẩn về chủ đề này, với phân loại mọi dạng không gian cầu. [@ratcliffe2019] dựng các đa tạp hyperbolic bằng cách dán các khối đa diện, cả các khối đa diện không compact, và chứng minh ba định lý của Bieberbach.

Mathlib có các ánh xạ phủ, các nhóm trực giao và nhóm $SL(2, \mathbb{Z})$ với miền cơ bản của nó trong nửa mặt phẳng trên. Nó chưa có các dạng không gian hay các định lý của Bieberbach [@mathlib2026].
