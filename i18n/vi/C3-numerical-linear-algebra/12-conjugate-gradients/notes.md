---
title: Ghi chú
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/notes.md
source_hash: "7350a86c"
translator: agent
reviewed_by: ""
---

## Lịch sử

M. R. Hestenes và E. Stiefel công bố CG năm 1952 [@hestenes1952], cùng với tính cực tiểu theo chuẩn năng lượng, sự kết thúc hữu hạn và sự giảm theo chuẩn 2 của @exr:cgm-hestenes. Cũng trong năm đó, C. Lanczos [@lanczos1952] giải các hệ tuyến tính bằng quá trình trong bài báo năm 1950 của ông [@lanczos1950], và @thm:cgm-lanczos-cg nói rằng hai phương pháp là một. Các đa thức có nguồn gốc từ P. L. Chebyshev [@chebyshev1854]. S. Kaniel [@kaniel1966] và J. W. Daniel [@daniel1967] chứng minh cận của @cor:cgm-kappa-bound trong những năm 1960.

Trong hai mươi năm, CG được xem là một phương pháp trực tiếp thất bại trong số học dấu phẩy động. Việc dùng nó như một phương pháp lặp phát triển trong những năm 1970, cùng với ma trận thưa và các bộ tiền điều kiện. C. C. Paige và M. A. Saunders đưa ra SYMMLQ và MINRES năm 1975 [@paige1975] và LSQR năm 1982 [@paige1982]. A. van der Sluis và H. A. van der Vorst [@vandersluisvandervorst1986] giải thích sự hội tụ siêu tuyến tính qua các giá trị Ritz năm 1986. A. Greenbaum [@greenbaum1989] chứng minh @thm:cgm-greenbaum năm 1989. Z. Strakoš và P. Tichý [@strakostichy2002] chỉ ra rằng ước lượng của @thm:cgm-error-estimate cũng đúng trong số học dấu phẩy động, và G. Meurant cùng Strakoš [@meurantstrakos2006] tổng quan toàn bộ chủ đề này.

## Đi tiếp từ đây

Chương 13 thay đổi $\kappa$ bằng tiền điều kiện, đó là cách CG được dùng trong thực tế. Khi đó @prop:cgm-steps đếm số bước cho ma trận đã tiền điều kiện. Trong C4 Tối ưu hóa, các phương pháp gradient tăng tốc đạt cùng tốc độ $\sqrt{\kappa}$ cho các hàm lồi trơn, và CG phi tuyến mở rộng phương pháp ra ngoài các hàm bậc hai. C10 dùng CG và phương pháp đa lưới để giải các hệ tuyến tính đến từ các phương trình đạo hàm riêng. C26 giải các bài toán bình phương tối thiểu lớn với các phép phác họa ngẫu nhiên làm bộ tiền điều kiện.

## Sách khác

Greenbaum [@greenbaum1997] chứng minh cẩn thận các cận và các kết quả về số học dấu phẩy động của chương này. Liesen và Strakoš [@liesen2013] phát triển CG qua các mômen và cầu phương Gauss. Saad [@saad2003] trình bày các thuật toán cùng nhiều biến thể. Björck [@bjorck1996] xét CGLS và LSQR cho các bài toán bình phương tối thiểu. Golub và Van Loan [@golubvanloan2013] cùng Trefethen và Bau [@trefethenbau1997] trình bày ngắn gọn hơn, và Higham [@higham2002] bàn về sai số làm tròn của các phương pháp lặp.
