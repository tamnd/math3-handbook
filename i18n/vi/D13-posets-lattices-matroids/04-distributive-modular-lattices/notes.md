---
title: "Ghi chú"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/notes.md
source_hash: "12cd3ec6"
translator: agent
reviewed_by: ""
---

## Lịch sử

R. Dedekind là người đầu tiên phát biểu luật môđula [@eommodular2026]. Với hai môđun con của một môđun, tổng và giao lại là các môđun con, và chúng tuân theo luật của @sec:dml-modular nhưng không phải lúc nào cũng tuân theo luật phân phối. Năm 1900, ông công bố một bài báo về dàn mà ba môđun sinh ra [@dedekind1900], tức là dàn 28 phần tử của @sec:dml-free. Tên của bài báo dùng từ *Dualgruppe* để chỉ một dàn. Sách giáo khoa của S. Burris và H. P. Sankappanavar đặt tên ông cho tiêu chuẩn của @thm:dml-pentagon [@burrissankappanavar1981, Theorem I.3.5].

Lĩnh vực này phát triển trong những năm 1930, chủ yếu qua công trình của G. Birkhoff và O. Ore. Tiêu chuẩn của @thm:dml-diamond mang tên Birkhoff [@burrissankappanavar1981, Theorem I.3.6]. Năm 1935, ông liên kết các dàn với sự phụ thuộc tuyến tính trừu tượng [@birkhoff1935], chủ đề của các Chương 8 và 9 của cuốn sách này. Cuốn sách *Lattice Theory* của ông ra đời năm 1940. Định lý về phân tích, @thm:dml-kurosh-ore, mang tên A. G. Kurosh và Ore.

Năm 1954, R. P. Dilworth chứng minh rằng trong một dàn môđula hữu hạn, với mỗi $k$, số phần tử phủ đúng $k$ phần tử bằng số phần tử bị phủ bởi đúng $k$ phần tử [@dilworth1954]. Trường hợp $k = 1$ là @exr:dml-dilworth.

## Đi tiếp từ đây

Chương 5 chứng minh định lý Birkhoff: mỗi dàn phân phối hữu hạn là dàn các tập dưới của tập sắp thứ tự gồm các phần tử bất khả quy đối với hội của nó. Chương 6 tính các hàm Möbius của các dàn, với các định lý của Weisner và Crapo. Chương 8 định nghĩa các matroid, và Chương 9 chỉ ra rằng các dàn các phẳng của chúng chính là các dàn nửa môđula hữu hạn đồng thời là dàn nguyên tử. Dàn phân hoạch $\Pi_n$ và các không gian con của $\mathbb{F}_q^n$ là các ví dụ chính ở đó.

Cuốn A14 xem các dàn là các đại số: các quan hệ tương đẳng, các đa tạp các đại số, các dàn tự do và các phép đối ngẫu của Stone và Priestley cho các dàn phân phối vô hạn.

## Sách khác

[@burrissankappanavar1981] có thể đọc miễn phí trên trang của tác giả thứ nhất. Chương I của sách là một giáo trình ngắn về dàn, với các tiêu chuẩn của @thm:dml-pentagon và @thm:dml-diamond. Sách này viết $M_5$ cho hình thoi $M_3$. [@gratzer2011] là một cuốn sách lớn về lý thuyết dàn. Chương 2 của sách trình bày các dàn phân phối, và Chương 5 trình bày các dàn môđula và nửa môđula. [@daveypriestley2002, Chapter 4] trình bày các dàn môđula, phân phối và Boole. [@stanley2012, Chapter 3] trình bày các dàn từ góc độ đếm, với các dàn nửa môđula và các dàn phân phối mà các Chương 5, 6 và 9 của cuốn sách này dùng.

Trong Mathlib [@mathlib2026], `DistribLattice` và `IsModularLattice` là hai luật của chương này. Lớp `IsUpperModularLattice` là điều kiện về quan hệ phủ của @def:dml-semimodular, và `infIccOrderIsoIccSup` là đẳng cấu của @thm:dml-transposition. Các tiêu chuẩn với $N_5$ và $M_3$ và bất đẳng thức về hạng chưa có trong phiên bản Mathlib mà ấn bản này dùng.
