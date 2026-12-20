---
title: Ghi chú
source: content/T4-elliptic-curves/08-complex-tori/notes.md
source_hash: "7375bfa1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Abel và Jacobi đã lật ngược các tích phân eliptic của Legendre. Abel nghịch đảo tích phân vào năm 1827 và tìm ra những hàm có hai chu kỳ độc lập [@abel1827b], chính là bước của @exr:ctor-abel1827b. Jacobi xây dựng cùng lý thuyết đó bằng các hàm theta của ông trong *Fundamenta nova* [@jacobi1829]. Eisenstein dựng các hàm eliptic từ các tổng trên dàn mà nay mang tên ông [@eisenstein1847]. Weierstrass đưa ra hàm $\wp$ trong các bài giảng của ông ở Berlin. Việc mọi đường bậc ba trên $\mathbb{C}$ đều đến từ một dàn, tức @thm:ell-uniformization, dựa trên hàm modular $j$.

Gauss đã gặp AGM và đường lemniscate vào năm 1799, khi ông nhận thấy $M(\sqrt2, 1)$ bằng $\pi$ chia cho hằng số lemniscate $\varpi$. Thuật toán của @sec:ctor-periods là của ông.

## Đi tiếp từ đây

Chương 9 nghiên cứu các ánh xạ của @thm:ctor-maps như các ánh xạ hữu tỉ giữa các đường cong, tức các đẳng giống, trên một trường bất kỳ. Chương 10 nghiên cứu các dàn có ánh xạ bổ sung, khi $\tau$ là số bậc hai ảo và $j(\tau)$ là một số nguyên đại số. Chương 12 dùng chu kỳ thực $\Omega_E$ trong giả thuyết Birch và Swinnerton-Dyer, bên cạnh regulator của Chương 4.

Tác động Galois của @prop:ctor-galois-torsion dẫn tới định lý ảnh mở của Serre (1972). Với một đường cong trên $\mathbb{Q}$ không có nhân phức, $\rho_\ell$ là toàn ánh với mọi số nguyên tố $\ell$ trừ một số hữu hạn.

## Sách khác

[@silverman2009, Chapter VI] trình bày nội dung chương này sâu hơn. [@mckeanmoll1997] xây dựng lý thuyết từ phía các hàm, với AGM và nhóm modular. [@cremona1997, Chapter 3] đưa ra các thuật toán AGM cho các chu kỳ và lôgarit eliptic.

Trong Mathlib [@mathlib2026], `PeriodPair` là một dàn cho bởi một cơ sở, còn `PeriodPair.weierstrassP` và `PeriodPair.derivWeierstrassP` là $\wp$ và $\wp'$.

## Liên kết

N5, Chương 13 xây dựng $\wp$ và mặt xuyến như một đường cong (@prop:ell-torus-curve). N2, Chương 14 tham số hóa mặt xuyến tròn xoay (@eq:surf-torus). G3, Chương 10 định nghĩa giống (@def:ggb-genus), được dùng trong mục cuối.
