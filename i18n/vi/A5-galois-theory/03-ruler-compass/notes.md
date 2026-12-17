---
title: Ghi chú
source: content/A5-galois-theory/03-ruler-compass/notes.md
source_hash: "aff16fa9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ba bài toán này đến từ Hy Lạp. Heath [@heath1921v1, Chapter VII] tập hợp các lời giải cổ đại, và tất cả đều vượt ra ngoài thước và compa. Menaechmus gấp đôi khối lập phương bằng các đường conic, và Archimedes chia ba góc bằng một thước có vạch, tức phép neusis của @fig:rcc-neusis. Dinostratus cầu phương hình tròn bằng đường cầu phương của Hippias, một đường cong vạch ra bởi một đường thẳng chuyển động. Người Hy Lạp dường như tin rằng thước và compa không làm được những việc này, nhưng họ không có cách nào để chứng minh điều đó.

Chứng minh đến từ đại số. Năm 1796, khi 18 tuổi, Gauss [@gauss1801] chỉ ra rằng đa giác đều 17 cạnh dựng được. Phần cuối của Disquisitiones Arithmeticae của ông giải $x^n - 1 = 0$ bằng một chuỗi các phương trình bậc thấp, tức các chu kỳ của @exr:rcc-gauss. Ông phát biểu điều kiện của @thm:rcc-polygon-necessary và khẳng định rằng nó cũng là điều kiện cần. Wantzel [@wantzel1837] đưa ra chứng minh đầu tiên vào năm 1837. Ông chỉ ra rằng một số dựng được thỏa một phương trình bất khả quy có bậc là một lũy thừa của 2. Từ đó ông giải quyết bài toán khối lập phương, bài toán góc và bài toán đa giác chỉ trong vài trang.

Bài toán hình tròn mất nhiều thời gian hơn, vì chứng minh của nó cần nhiều hơn đại số. Năm 1882, Lindemann [@lindemann1882] chứng minh rằng $\pi$ là số siêu việt, dựa trên chứng minh của Hermite cho $e$. Với kết quả đó, $\sqrt\pi$ không phải là số đại số, nên không dựng được.

## Hướng phát triển

Chương 6 chứng minh tiêu chuẩn đầy đủ của @sec:rcc-converse: một số đại số dựng được đúng khi trường phân rã của đa thức tối tiểu của nó có bậc là một lũy thừa của 2. Chứng minh dùng định lý cơ bản và sự kiện rằng một nhóm cấp $2^n$ có một chuỗi các nhóm con chỉ số 2. Chương 7 chỉ ra rằng nhóm Galois của $\mathbb{Q}(\zeta_n)$ có cấp $\varphi(n)$, và điều này hoàn tất định lý về đa giác. Chương 8 thay căn bậc hai bằng căn bậc tùy ý, để nghiên cứu việc giải bằng căn thức, và Chương 10 tính nhóm Galois của $x^4 - x - 1$.

Gói `construct` trở lại ở Chương 7 cho các đa giác. Mathlib [@mathlib2026] không có khái niệm số dựng được. Nó có hàm Euler dưới tên `Nat.totient` và các số $2^{2^n} + 1$ dưới tên `Nat.fermatNumber`. Công thức góc gấp ba là `Real.cos_three_mul`, và một đa thức bậc ba không có nghiệm là bất khả quy theo `Polynomial.irreducible_of_degree_le_three_of_not_isRoot`. Tính siêu việt là `Transcendental`.

## Các sách khác

[@dummitfoote2004, Section 13.3] chứng minh rằng không thể gấp đôi khối lập phương và chia ba góc bằng cùng phép đếm bậc này, và để bài toán đa giác lại cho chương về trường chia đường tròn.
