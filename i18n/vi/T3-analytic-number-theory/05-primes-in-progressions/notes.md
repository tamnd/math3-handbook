---
title: "Ghi chú"
source: content/T3-analytic-number-theory/05-primes-in-progressions/notes.md
source_hash: "e3499de4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Legendre dùng định lý này trong công trình của ông về luật thuận nghịch và đã thử chứng minh nó, nhưng lập luận của ông dựa vào một nhận xét không có chứng minh. Dirichlet tìm ra chứng minh vào năm 1837 [@dirichlet1837]. Với các môđun hợp số, chứng minh của ông cho $L(1, \chi) \ne 0$ dùng số lớp của các dạng toàn phương. Năm 1896, Ch.-J. de la Vallée Poussin chứng minh rằng các lớp có tỉ lệ bằng nhau [@vallee1896]. Chứng minh thứ hai trong Mục 5.4 dùng một định lý của E. Landau từ năm 1905 [@landau1905]. Năm 1950, A. Selberg đưa ra một chứng minh sơ cấp của định lý số nguyên tố cho cấp số cộng [@selberg1950].

Chebyshev nhận thấy độ lệch trong cuộc đua modulo 4 vào năm 1853. Năm 1914, J. E. Littlewood chứng minh rằng cả hai lớp dẫn đầu vô hạn lần [@littlewood1914; @granvillemartin2006]. Năm 1994, M. Rubinstein và P. Sarnak giải thích độ lệch này với hai giả thiết [@rubinsteinsarnak1994]. Năm 1944, Yu. V. Linnik cho một cận của số nguyên tố nhỏ nhất trong một lớp [@linnik1944].

## Đi tiếp từ đây

Chương 6 dùng @thm:anpr-lower-bound để giữ một không điểm thực ở xa điểm 1. Chương 7 viết $\psi(x; q, a)$ theo các không điểm của các hàm $L(s, \chi)$. Chương 8 cho $q$ tăng cùng với $x$, và ở đó các đặc trưng thực lại là trường hợp khó. Cuốn A5 phát biểu định lý Chebotarev nhưng không chứng minh.

## Sách khác

Cuốn [@davenport2000, Các chương 1, 4, 6 và 7] bắt đầu bằng chứng minh của chính Dirichlet cho một môđun nguyên tố. Cuốn [@montgomeryvaughan2007, Mục 4.3] chứng minh định lý bằng các tổng của $\frac{\Lambda(n)}{n}$, như chúng tôi làm ở đây. Cuốn [@serre1973, Chương VI] ngắn gọn và dùng tích của mọi hàm L với bổ đề Landau. Bài [@granvillemartin2006] kể lại câu chuyện về các cuộc đua với nhiều bảng số.

Mathlib [@mathlib2026] có định lý này là `Nat.infinite_setOfPred_prime_and_eq_mod`, và sự phân kỳ của tổng các $\frac1p$ trên một lớp là `ArithmeticFunction.vonMangoldt.not_summable_residueClass_prime_div`. Kết quả không có không điểm trên đường thẳng (@thm:anpr-line) là `DirichletCharacter.LFunction_ne_zero_of_one_le_re`, và công thức tiệm cận là `Nat.isEquivalent_card_prime_modEq`. Chúng tôi không tìm thấy ở đó cận dưới nào của $L(1, \chi)$.
