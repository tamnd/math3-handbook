---
title: "Định lý Zaslavsky"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/index.md
source_hash: "cf80e227"
translator: agent
reviewed_by: ""
---

Một sắp xếp siêu phẳng thực cắt không gian thành các phần mở và lồi, gọi là các miền của nó. Định lý Zaslavsky đếm các miền này bằng đa thức đặc trưng của Chương 12: giá trị tại $-1$ đếm mọi miền, còn giá trị tại $1$ đếm các miền bị chặn. Chứng minh thêm vào từng siêu phẳng một, và phép đếm tuân theo quy tắc xóa và hạn chế. Sau đó định lý đếm các định hướng không chu trình của một đồ thị, các mặt có từng số chiều, và các miền của sắp xếp bện, sắp xếp Shi (Shi arrangement) và sắp xếp Catalan. Bất biến beta (beta invariant) của một matroid đếm các miền bị chặn khi một siêu phẳng đi ra vô cực. Sắp xếp Shi có số miền bằng số hàm đỗ xe (parking function), và một cách gán nhãn của Pak và Stanley cho mỗi miền tương ứng với một hàm đỗ xe. Mục cuối xét các sắp xếp phức. @fig:zsl-seven cho thấy hai trường hợp mở đầu chương.

::: figure fig:zsl-seven {fig=d13-zsl-seven width=0.9}
Bên trái: ba đường thẳng ở vị trí tổng quát cắt mặt phẳng thành $7$ phần, và chỉ có phần $1$ (được tô màu) là bị chặn. Bên phải: ba đường thẳng đi qua một điểm cắt mặt phẳng thành $6$ phần, và không phần nào bị chặn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả các miền của một sắp xếp thực bằng các vectơ dấu, và quyết định xem những miền nào bị chặn hay bị chặn tương đối;
- chứng minh định lý Zaslavsky bằng phép xóa và phép hạn chế, và dùng định lý này để đếm các miền của các sắp xếp trong Chương 12;
- cho các miền của sắp xếp của một đồ thị tương ứng với các định hướng không chu trình của đồ thị đó, và đếm các mặt của một sắp xếp bằng hàm Möbius;
- tính bất biến beta của một matroid, và dùng nó để đếm các miền bị chặn sau khi một siêu phẳng đi ra vô cực;
- đếm các hàm đỗ xe nhờ một bãi đỗ xe hình tròn, và phát biểu cách gán nhãn các miền của sắp xếp Shi bằng các hàm đỗ xe.

## Kiến thức cần có

Từ Chương 12, bạn cần các sắp xếp cùng phép xóa và phép hạn chế của chúng (@def:har-arrangement, @def:har-deletion-restriction). Bạn cũng cần đa thức đặc trưng và các tổng của nó, dạng cốt yếu và nón (@eq:har-characteristic, @prop:har-whitney, @eq:har-recursion, @prop:har-essential, @prop:har-cone, @prop:har-geometric), và các đa thức của sắp xếp Shi và sắp xếp Catalan (@eq:har-shi, @eq:har-catalan). Từ Chương 9, bạn cần đa thức đặc trưng của một matroid (@def:glt-characteristic, @eq:glt-subsets). Từ Chương 6, bạn cần dấu của hàm Möbius (@thm:mfl-sign). @sec:zsl-beta dùng tổng trực tiếp, matroid liên thông và hạng của một phép co từ Chương 10 (@def:mdm-direct-sum, @def:mdm-connected, @prop:mdm-components, @thm:mdm-connected, @eq:mdm-contraction-rank). @sec:zsl-orientations dùng các phép đổi chỗ của Chương 2 (@prop:lnx-swaps). Từ Chương 9 của D2, bạn cần hệ thức truy hồi của hàm Möbius (@eq:mob-recursion). Từ A1, bạn cần hạng và nghiệm của các hệ phương trình tuyến tính (@thm:rank-nullity, @thm:rank-nullity-maps, @cor:consistency, @thm:solution-structure). @sec:zsl-shi dùng công thức Cayley của D1 (@thm:cayley-formula), và @exr:zsl-catalan dùng các số Catalan của D1 (@thm:catalan-formula).
