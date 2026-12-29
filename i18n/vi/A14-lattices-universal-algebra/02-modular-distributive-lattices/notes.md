---
title: "Ghi chú"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/notes.md
source_hash: "3c784e4f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Dedekind nghiên cứu dàn mà ba môđun sinh ra trong một bài báo năm 1900 [@dedekind1900]. Burris và Sankappanavar đặt tên tiêu chuẩn của @sec:mdi-dedekind theo tên ông [@burrissankappanavar1981, Theorem I.3.5]. Họ cũng nói rằng mô tả dàn môđula tự do trên ba phần tử sinh, với $28$ phần tử của nó, là của ông [@burrissankappanavar1981, Recent Developments and Open Problems, Section 3]. Họ đặt tên tiêu chuẩn của @sec:mdi-birkhoff-criterion theo tên Birkhoff [@burrissankappanavar1981, Theorem I.3.6].

Stone viết rằng Birkhoff đã tìm ra và công bố năm 1933 phép biểu diễn mỗi dàn phân phối bằng các tập [@stone1938, pp. 1-2]. Chú thích của ông ở đó dẫn Định lý 25.2 trong bài báo của Birkhoff [@birkhoff1933]. Stone cũng viết rằng chứng minh đầu tiên của ông cho định lý iđêan nguyên tố, về những nét chính, là của Birkhoff [@stone1938, Theorem 6]. Chú thích của ông ở đó dẫn Định lý 21.1 trong cùng bài báo. Chúng tôi chưa mở bài báo của Birkhoff, và chúng tôi ghi số hiệu các định lý của nó theo cách Stone dẫn. Trong một chú thích, Stone cũng nói rằng tên gọi “dàn phân phối” (distributive lattice) là của MacNeille, còn Birkhoff và Ore dùng các tên gọi khác. Bài báo của Stone chứng minh định lý iđêan nguyên tố và phép biểu diễn ở dạng của @sec:mdi-prime-ideals và @sec:mdi-representation [@stone1938, Theorems 6 and 13]. Sau đó bài báo thêm một tôpô trên tập các iđêan nguyên tố. Stanley gọi dạng hữu hạn, @prop:mdi-finite-birkhoff, là định lý cấu trúc của Birkhoff [@stanley1972, p. 198].

Chúng tôi chưa mở bài báo năm 1941 của Whitman. Chúng tôi đọc nó qua bài nhận xét của G. Köthe trong Jahrbuch über die Fortschritte der Mathematik, theo bản mà zbMATH Open đưa ra. Quy tắc đệ quy và các hạng thức ngắn nhất trong @sec:mdi-next dựa theo bài nhận xét đó [@whitman1941].

Số Dedekind thứ chín được tìm ra năm 2023 bằng hai phép tính độc lập [@jakel2023; @vanhirtum2023].

## Đi tiếp từ đây

Chương 3 nghiên cứu các đại số Boole, tức là các dàn phân phối có phần bù của @exr:mdi-boolean. Chương 4 trang bị cho tập $\operatorname{PF}(L)$ của @thm:mdi-representation một tôpô và một thứ tự, và nó dựng lại $L$ từ chúng nhờ @thm:mdi-prime-ideal. Chương 5 dùng @prop:mdi-cancellation để chứng minh rằng dàn của một nhóm sắp thứ tự dàn là phân phối. Chương 9 dùng @thm:mdi-birkhoff-criterion và các dàn $N_5$ và $M_3$ để tìm các đa tạp dàn nằm ngay trên đa tạp các dàn phân phối. Chương 12 trở lại các hàm Boole đơn điệu trong dàn Post.

Ngoài cuốn sách này, cuốn sách về tập sắp thứ tự, dàn và matroid (D13) nghiên cứu các dàn môđula, nửa môđula và phân phối có độ dài hữu hạn bằng các công cụ của tổ hợp. Cuốn sách đó chứng minh dạng hữu hạn của phép biểu diễn như một định lý riêng.

## Sách khác

Burris và Sankappanavar chứng minh các tiêu chuẩn của Dedekind và Birkhoff trong Mục I.3. Các bài tập của họ ở đó yêu cầu chứng minh phép biểu diễn hữu hạn và các dàn môđula của các nhóm con chuẩn tắc, các iđêan và các môđun con [@burrissankappanavar1981, Section I.3 and its exercises]. Trong Mathlib, các lớp là `IsModularLattice` và `DistribLattice`, và phép biểu diễn hữu hạn là `exists_birkhoff_representation` [@mathlib2026].
