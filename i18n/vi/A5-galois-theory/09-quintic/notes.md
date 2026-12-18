---
title: Ghi chú
source: content/A5-galois-theory/09-quintic/notes.md
source_hash: "10014c92"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1771, Lagrange chỉ ra vì sao các công thức cho bậc 3 và bậc 4 hiệu quả, và nghi ngờ rằng có một công thức cho bậc 5. Ruffini [@ruffini1799] đưa ra chứng minh đầu tiên về tính bất khả năm 1799, trong hai tập dày hơn 500 trang, và quay lại với nó nhiều lần. Lập luận của ông đếm các giá trị mà một hàm của năm nghiệm nhận dưới các hoán vị. Ít người đọc chấp nhận nó, và nó có một lỗ hổng: nó giả sử rằng mỗi căn trong một công thức là một hàm hữu tỉ của các nghiệm (@exr:quin-ruffini1799). Năm 1815, Cauchy chứng minh rằng một hàm của năm biến nhận ít hơn năm giá trị thì nhận một hoặc hai giá trị, đây là một phần của lập luận của Ruffini.

Abel chứng minh định lý trong một tập sách nhỏ năm 1824 và chứng minh đầy đủ trong tập đầu tiên của tạp chí Crelle [@abel1826b], lấp lỗ hổng đó (@exr:quin-abel1826b). Ông mất năm 1829. Galois [@galois1846] gắn một nhóm với mỗi phương trình, chứng minh tiêu chuẩn của Chương 8, và đưa ra phép thử của @thm:quin-galois-prime cho bậc nguyên tố. Bản luận văn của ông được Liouville công bố năm 1846. Sturm [@sturm1835] tìm ra các dãy của ông năm 1829, như một phương pháp tách các nghiệm thực của một phương trình bằng số.

Năm 1786, Bring đưa phương trình bậc năm về dạng $x^5 + x + a$. Công trình của ông bị lãng quên, và Jerrard tìm lại phép đưa về này năm 1834. Năm 1858, Hermite [@hermite1858], Kronecker và Brioschi giải dạng Bring bằng các hàm modular eliptic. Klein [@klein1884] đặt các lời giải này vào một bức tranh chung, với nhóm quay của khối hai mươi mặt ở trung tâm. Tignol [@tignol2016] kể câu chuyện từ Lagrange đến Galois với các lập luận gốc.

## Đi tiếp về đâu

Chương 10 tính các nhóm Galois. Biệt thức quyết định nhóm có nằm trong $A_n$ không, các giải thức tìm ra nhóm của một đa thức bậc bốn, và phép rút gọn modulo các số nguyên tố cho ra các kiểu chu trình. Với các công cụ này, nhóm của $x^5 - x - 1$ và của $x^5 - 5x + 12$ được tính ra là $S_5$ và $D_5$. Bài toán ngược hỏi những nhóm nào xuất hiện trên $\mathbb{Q}$. Mọi nhóm đối xứng đều xuất hiện, theo định lý bất khả quy Hilbert áp dụng cho đa thức tổng quát của @sec:quin-general.

Gói `quintic` đếm chính xác các nghiệm thực bằng dãy Sturm trên $\mathbb{Q}$, kiểm tra tiêu chuẩn Eisenstein, và tìm kiếm trong các tam thức $x^5 + ax + b$ (@exr:quin-compute-search). Nó tính cấp của một nhóm từ các phần tử sinh bằng thuật toán Schreier-Sims của A3. Nó kiểm tra cấp và tính giải được của năm nhóm con bắc cầu của $S_5$ bằng dãy dẫn xuất của gói `radicals`.

Trong Mathlib [@mathlib2026], `Equiv.Perm.not_isSolvable` nói rằng $S_X$ không giải được khi $X$ có ít nhất năm phần tử, và `solvableByRad` cùng `isSolvable_gal_of_irreducible` cho một chiều của tiêu chuẩn Galois. Kết hợp lại, chúng cho thấy không có nghiệm nào của một đa thức bất khả quy có nhóm $S_n$, $n \ge 5$, giải được bằng căn thức. Bổ đề `Equiv.Perm.closure_prime_cycle_swap` là @prop:quin-cycle-transposition, và `Equiv.Perm.closure_cycle_adjacent_swap` là trường hợp kề nhau của nó với mọi $n$. Bổ đề `Equiv.Perm.subgroup_eq_top_of_swap_mem` giả thiết $p$ chia hết $\lvert H\rvert$ thay cho tính bắc cầu, và nó kéo theo @exr:quin-transitive-transposition. Bổ đề `Polynomial.Gal.card_complex_roots_eq_card_real_add_card_not_gal_inv` đếm các nghiệm mà phép liên hợp phức di chuyển, như trong @prop:quin-conjugation. `Polynomial.Gal.galActionHom_bijective_of_prime_degree` là @thm:quin-prime-two-nonreal: với $f$ bất khả quy trên $\mathbb{Q}$ có bậc nguyên tố và đúng hai nghiệm không thực, tác động của nhóm lên các nghiệm là toàn bộ $S_p$. Dạng có dấu phẩy của nó giả thiết từ một đến ba nghiệm không thực, và theo tính chẵn lẻ, điều đó nghĩa là hai. Nhóm của đa thức tổng quát và các nhóm con bắc cầu của $S_5$ chưa có trong Mathlib.

## Sách khác

[@dummitfoote2004, Sections 14.6 and 14.7] tính nhóm Galois của đa thức tổng quát và chứng minh rằng đa thức bậc năm tổng quát không giải được bằng căn thức. Họ xử lý $x^5 - 6x + 3$ như ta xử lý $x^5 - 4x + 2$. Tignol [@tignol2016] đi theo Lagrange, Ruffini, Abel và Galois bằng chính thuật ngữ của họ. Các bài giảng của Klein [@klein1884] vẫn là trình bày kinh điển về phương trình bậc năm và khối hai mươi mặt.
