---
title: "Ghi chú"
source: content/G5-algebraic-topology/04-covering-spaces/notes.md
source_hash: "4182b132"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các không gian phủ bắt nguồn từ các mặt Riemann của các hàm đa trị, như $\sqrt{z}$ và $\log z$, những mặt nằm phía trên mặt phẳng thành từng lá. Poincaré định nghĩa nhóm cơ bản năm 1895 [@poincare1895], và ông dùng mối liên hệ giữa nhóm và các mặt này trong công trình về sự đều hóa. Cuốn sách năm 1913 của Weyl về mặt Riemann đưa ra định nghĩa cẩn thận đầu tiên của một mặt phủ, và của mặt phủ phổ dụng trong @thm:covr-universal.

Tietze mô tả các không gian thấu kính năm 1908 [@tietze1908], như những không gian chiều $3$ dán từ một thấu kính đặc, và hỏi liệu hai đa tạp đóng có cùng nhóm cơ bản có nhất thiết đồng phôi hay không. Năm 1919 Alexander chỉ ra rằng $L(5, 1)$ và $L(5, 2)$ không đồng phôi, dù cả hai đều có nhóm $\mathbb{Z}/5$. Phép phân loại năm 1935 của Reidemeister dùng một bất biến mới, độ xoắn. Whitehead phân loại chúng sai khác tương đương đồng luân năm 1941.

Năm 1921 Nielsen chứng minh rằng các nhóm con hữu hạn sinh của một nhóm tự do là tự do [@nielsen1921], và năm 1927 Schreier mở rộng điều này cho mọi nhóm con [@schreier1927], với các lớp kề và đồ thị của @prop:covr-schreier. Baer và Levi đưa ra chứng minh bằng không gian phủ năm 1936. Năm 1949 Hall đếm các nhóm con chỉ số hữu hạn của một nhóm tự do [@hall1949], qua các tác động bắc cầu trên $n$ điểm. Artin đưa ra các nhóm bện năm 1925 [@artin1925], và năm 1962 Fox và Neuwirth chỉ ra rằng chúng là nhóm cơ bản của các không gian cấu hình. Stallings đưa ra phép gấp năm 1983 [@stallings1983], và ông dùng nó chứng minh lại các định lý của Howson và của Marshall Hall trong @exr:covr-stallings-howson. Ngày nay phép gấp là một thuật toán tiêu chuẩn của lý thuyết nhóm tổ hợp.

## Đi tiếp từ đây

Chương 5 dựng $\mathbb{R}P^n$ và các không gian thấu kính như các phức CW, với một ô ở mỗi chiều. Chương 8 tính đồng điều của chúng từ các ô này, và đồng điều cũng không phân biệt được $L(7, 1)$ với $L(7, 2)$. Chương 9 tính đối đồng điều của chúng. Chương 10 chứng minh định lý Borsuk-Ulam ở mọi chiều, với phủ kép $S^n \to \mathbb{R}P^n$ và vành đối đồng điều của $\mathbb{R}P^n$. Các đồ thị phủ của @sec:covr-graphs dẫn tới lý thuyết các nhóm tác động lên cây.

Trong Mathlib [@mathlib2026], một ánh xạ phủ là `IsCoveringMap`. Tính duy nhất của phép nâng là `IsCoveringMap.eq_of_comp_eq`, phép nâng đồng luân là `IsCoveringMap.liftHomotopy`, và tiêu chuẩn nâng là `IsCoveringMap.existsUnique_continuousMap_lifts_of_range_le`. Tác động lên một thớ là `IsCoveringMap.monodromy`, và nhóm biến đổi phủ là `deck p`. Phần 3 của @thm:covr-orbit là `IsQuotientCoveringMap.fundamentalGroupEquiv`, phát biểu với nhóm đối $G^{\mathrm{op}} \cong G$. Mathlib chưa có phủ phổ dụng hay phép phân loại.

## Sách khác

Hatcher [@hatcher2002, Section 1.3] chứng minh tiêu chuẩn nâng và phép phân loại với cùng cách dựng phủ phổ dụng, và vẽ các không gian phủ $2$ lá và $3$ lá của hình số tám. Massey [@massey1991] trình bày đầy đủ các không gian phủ và các nhóm biến đổi phủ của chúng, với nhiều bài tập. Fulton [@fulton1995] bắt đầu từ các không gian phủ của mặt phẳng bỏ đi một điểm và từ các mặt Riemann, nguồn gốc của lý thuyết. Stillwell [@stillwell1993] trình bày các đồ thị phủ, định lý Nielsen-Schreier và các không gian thấu kính cùng lịch sử của chúng.
