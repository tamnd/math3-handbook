---
title: Ghi chú
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/notes.md
source_hash: "40ef4528"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1857 Riemann đếm số nhát cắt làm cho một mặt trở thành đơn liên [@riemann1857]. Với một mặt đóng định hướng được, cấp liên thông này bằng hai lần giống. Năm 1863 Möbius chỉ ra rằng mỗi mặt đóng định hướng được trong không gian có liên hệ với một mặt cầu có các quai [@mobius1863]. Listing và Möbius tìm ra dải một phía vào khoảng cùng thời gian, và Listing tổng quát hóa công thức Euler $V - E + F = 2$ cho các phức trong không gian [@listing1862].

Năm 1907 Dehn và Heegaard viết bài về giải tích vị trí (analysis situs) cho bộ bách khoa của Klein [@dehn1907]. Họ dựng các phức từ các ô, dán đa giác của một mặt, và rút gọn từ của nó về một dạng chuẩn tắc bằng cách cắt và dán, như trong @sec:cw-classification. Năm 1921 Brahana đưa ra chứng minh đầy đủ đầu tiên cho phép rút gọn đó [@brahana1921], với các số Betti và các hệ số xoắn làm bất biến. Các bất biến này là hạng và phần xoắn của abel hóa trong @prop:cw-surface-groups. Cuốn sách năm 1923 của Kerékjártó [@kerekjarto1923] là cuốn sách đầu tiên về tôpô, và nó cũng phân loại các mặt mở. Năm 1925 Radó chứng minh rằng mỗi mặt có một phép tam giác phân [@rado1925], lấp đi lỗ hổng cuối cùng trong sự phân loại mọi mặt đóng.

Năm 1949 Whitehead định nghĩa phức CW [@whitehead1949]. Chữ C là viết tắt của closure finite (hữu hạn bao đóng): mỗi ô đóng chỉ gặp hữu hạn ô. Chữ W là viết tắt của weak topology, tôpô yếu của điều kiện 3 trong @def:cw-complex. Ông chứng minh rằng một ánh xạ giữa các phức CW cảm sinh các đẳng cấu trên mọi nhóm đồng luân là một tương đương đồng luân. Các phức CW trở thành các không gian chuẩn của lý thuyết đồng luân.

## Đi tiếp từ đây

Chương 6 dựng đồng điều từ các đơn hình, và các ví dụ đầu tiên của nó là mặt xuyến, $\mathbb{R}P^2$ và chai Klein của @sec:cw-surfaces, được cắt thành các tam giác. Chương 6 cũng chứng minh rằng $H_1$ là abel hóa của $\pi_1$, nên @prop:cw-surface-groups tính được $H_1$ của mỗi mặt đóng. Chương 8 tính đồng điều từ các ô của một phức CW, với một phần tử sinh tự do cho mỗi ô. Ở đó các số đếm ô trở thành đặc trưng Euler của một phức CW hữu hạn bất kỳ, và $\mathbb{R}P^n$, $\mathbb{C}P^n$ cùng các mặt đóng là các ví dụ chính. Chương 11 chứng minh đối ngẫu Poincaré cho các đa tạp đóng, và các mặt của @thm:cw-classification là phép thử đầu tiên của nó.

Trong Mathlib [@mathlib2026], một phức CW trong một không gian tôpô là `Topology.CWComplex`, một trường hợp riêng của khái niệm tương đối `Topology.RelCWComplex`. Các khung là `RelCWComplex.skeleton` và `skeletonLT`, và các phức con là `RelCWComplex.Subcomplex`. Một phức hữu hạn là `RelCWComplex.Finite`, với `finite_iff_finite_cells`, và `isCompact_closedCell` là sự kiện của @exr:cw-lean-closed-cell. Phạm trù các không gian có phiên bản trừu tượng riêng của nó, `TopCat.CWComplex`. Tính chất mở rộng đồng luân của @thm:cw-hep và sự phân loại các mặt chưa có trong Mathlib.

## Sách khác

Massey [@massey1991, Chapter 1] chứng minh sự phân loại bằng cách cắt và dán, như chương này làm, và cũng xét các mặt có biên. Hatcher [@hatcher2002, Chapter 0] giới thiệu các phức CW với nhiều hình vẽ, và Phụ lục của ông chứng minh các tính chất tôpô của chúng, trong đó có tính Hausdorff và tính co rút được địa phương. Stillwell [@stillwell1993] kể lịch sử của chủ đề này qua các từ của đa giác và các nhóm của các mặt.
