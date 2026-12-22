---
title: "Ghi chú"
source: content/A7-commutative-algebra/11-regular-local-rings/notes.md
source_hash: "d39e4174"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1938 của Krull viết về lý thuyết chiều của các vành địa phương [@krull1938], và khái niệm vành địa phương chính quy bắt nguồn từ ông. Bài báo năm 1947 của Zariski viết về khái niệm điểm đơn của một đa tạp đại số trừu tượng [@zariski1947]. Trên một trường không hoàn chỉnh, một điểm chính quy có thể không qua được phép thử bằng đạo hàm (@exr:rlr-zariski). Năm 1959, Auslander và Buchsbaum chứng minh rằng mọi vành địa phương chính quy đều là miền phân tích duy nhất [@auslanderbuchsbaum1959]. Cuốn sách năm 1962 của Nagata dành riêng cho các vành địa phương [@nagata1962]. Có thể thay một đa tạp có điểm kỳ dị bằng một đa tạp chính quy trùng với nó ở ngoài các điểm ấy không? Năm 1964, Hironaka chứng minh rằng có thể, trên mọi trường có đặc số $0$ [@hironaka1964].

## Đi tiếp từ đây

Chương 12 so sánh chiều của một vành với chiều của các thớ của một ánh xạ phẳng. A16 chứng minh hai định lý mà @sec:rlr-regular-rings phát biểu. Ở đó một vành địa phương Noether là chính quy đúng khi mọi môđun hữu hạn sinh có một giải thức tự do hữu hạn. G7 định nghĩa không gian tiếp xúc của một đa tạp là đối ngẫu của $\mathfrak{m}/\mathfrak{m}^2$, và gọi một điểm là trơn khi ma trận của @thm:rlr-jacobian có hạng $n - d$ tại đó. G7 dùng @thm:rlr-domain để chứng tỏ rằng một điểm trơn chỉ nằm trên một thành phần. Các vành địa phương chính quy có chiều $1$ là các vành địa phương của các đường cong trơn và của các vành số nguyên.

Trong Mathlib [@mathlib2026], không gian đối tiếp xúc là `IsLocalRing.CotangentSpace`, một trường hợp của `Ideal.Cotangent`. Phần 1 của @prop:rlr-dim-edim là `IsLocalRing.spanFinrank_maximalIdeal_eq_finrank_cotangentSpace`, và phần 2 là `ringKrullDim_le_spanFinrank_maximalIdeal`. Một vành địa phương chính quy là `IsRegularLocalRing`. Thư viện so sánh chiều với số phần tử sinh ít nhất của $\mathfrak{m}$, như trong `isRegularLocalRing_iff`, và `IsRegularLocalRing.iff_finrank_cotangentSpace` cho định nghĩa của chúng tôi. Phép thử nêu sau @def:rlr-regular-local là `IsRegularLocalRing.of_spanFinrank_maximalIdeal_le`. Các trường hợp chiều nhúng bằng $0$ và không quá $1$ là `IsLocalRing.finrank_cotangentSpace_eq_zero_iff` và `IsLocalRing.finrank_cotangentSpace_le_one_iff`. Một vành chính quy là `IsRegularRing`, được định nghĩa bằng mọi iđêan nguyên tố như ở đây. Một vành địa phương mà chính quy theo nghĩa của vành là một vành địa phương chính quy, theo `IsRegularLocalRing.of_isRegularRing_of_isLocalRing`. Điều ngược lại là định lý Serre. @prop:rlr-polynomial là `Polynomial.isRegularRing_of_isRegularRing`, và là `MvPolynomial.isRegularRing_of_isRegularRing` cho hữu hạn biến. Thư viện cũng có một instance làm cho mọi miền Dedekind là một vành chính quy. Định lý `Ideal.subset_union_prime` của thư viện cho phép hai iđêan trong họ không nguyên tố, nên @lem:rlr-avoid suy ra trực tiếp từ nó. Phiên bản mà chúng tôi đã kiểm tra có vành địa phương chính quy trong hai tệp, gồm các định nghĩa và các vành đa thức. @thm:rlr-domain, @thm:rlr-graded, @prop:rlr-quotient và @thm:rlr-jacobian không có trong số các phát biểu của chúng.

## Sách khác

Chương cuối của [@atiyahmacdonald1969], về lý thuyết chiều, trình bày các vành địa phương chính quy qua vành phân bậc. [@matsumura1986] chứng minh định lý Serre và định lý Auslander và Buchsbaum bằng các phương pháp đồng điều. [@eisenbud1995] có nhiều ví dụ từ hình học.
