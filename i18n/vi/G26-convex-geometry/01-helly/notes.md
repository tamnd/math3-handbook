---
title: "Ghi chú"
source: content/G26-convex-geometry/01-helly/notes.md
source_hash: "d98174d2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Carathéodory chứng minh rằng một điểm của bao lồi của một tập hữu hạn trong $\mathbb{R}^d$ là một tổ hợp lồi của nhiều nhất $d + 1$ điểm của tập đó [@caratheodory1907; @deloera2019, Section 3.1]. Steinitz chứng minh dạng với $2d$ điểm cho các điểm trong [@steinitz1913; @deloera2019, Section 3.1]. Radon chứng minh bổ đề của ông vào năm 1921 và dùng nó trong chứng minh định lý Helly của ông [@radon1921; @baranysoberon2018, Section 1.1]. Chứng minh của chính Helly dùng sự tách các tập lồi compact và quy nạp theo số chiều, và ngày nay chứng minh bằng bổ đề Radon là chứng minh phổ biến nhất [@helly1923; @deloera2019, Section 3.2].

Định lý Jung có trong [@jung1901], và ta phát biểu nó như trong [@limmccann2021, Theorem A.1]. De Loera và các đồng tác giả giải thích cách đưa định lý Kirchberger [@kirchberger1903] về định lý Helly [@deloera2019, Section 1.1]. Rado là người đầu tiên chứng minh định lý điểm trung tâm, vào năm 1947 [@deloera2019, Section 7.4]. Định lý Carathéodory tô màu là của Bárány [@barany1982], và De Loera và các đồng tác giả đưa ra chứng minh bằng khoảng cách nhỏ nhất [@deloera2019, Section 3.1].

Định lý Tverberg có trong [@tverberg1966]. Birch chứng minh trường hợp $d = 2$ vào năm 1959 và đưa ra giả thuyết cho trường hợp tổng quát. Tverberg đến với định lý này từ định lý điểm trung tâm [@baranysoberon2018, Section 1.1]. Chứng minh trong @sec:cvxh-tverberg là mẹo tích tensor của Sarkaria [@baranysoberon2018, Section 1.2].

## Định lý Tverberg tôpô

Bárány và Soberón phát biểu nó như sau, với các ký hiệu của họ [@baranysoberon2018, Theorem 2.2]. Cho $N = (r - 1)(d + 1)$, cho $r$ là một lũy thừa của số nguyên tố, và cho $f$ là một ánh xạ liên tục từ khung $d$ chiều của đơn hình $\Delta_N$ có số chiều $N$ vào $\mathbb{R}^d$. Khi đó có các mặt rời nhau $F_1, \dots, F_r$ của $\Delta_N$ sao cho các ảnh $f(F_j)$ có một điểm chung. Sau định lý, họ thuật lại những điều sau. Bárány, Shlosman và Szűcs chứng minh trường hợp $r$ nguyên tố vào năm 1981, và Özaydin chứng minh trường hợp lũy thừa của số nguyên tố vào năm 1987. Frick tìm được các phản ví dụ cho mỗi $r$ không phải là lũy thừa của số nguyên tố. Ví dụ của ông có $r = 6$ và $d = 19$.

## Đi tiếp từ đây

Các chương sau của tập sách này thường dùng sự tách và siêu phẳng tựa. Mathlib có `convexHull`, `Convex.radon_partition`, `Convex.helly_theorem`, `Convex.helly_theorem_compact`, `closure_convexHull_extremePoints` và `geometric_hahn_banach_compact_closed` [@mathlib2026].

## Sách khác

Rockafellar trình bày đầy đủ phần trong tương đối và sự tách [@rockafellar1970]. Matoušek giải thích các phương pháp tôpô đứng sau định lý Tverberg tôpô [@matousek2003]. Trong bộ sách này, C4 Chương 1 trình bày tập lồi và sự tách, D11 Chương 10 trình bày hình học tổ hợp, và N7 chứng minh định lý Krein-Milman.
