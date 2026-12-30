---
title: "Ghi chú"
source: content/A18-noncommutative-rings/05-primitive-rings-density/notes.md
source_hash: "8020fe5a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1945, N. Jacobson công bố ba bài báo mà chương này dùng. Trong “The radical and semi-simplicity for arbitrary rings”, ông định nghĩa căn của một vành mà không cần đến điều kiện dây chuyền và nghiên cứu các vành nửa nguyên thủy, mà ông gọi là semi-simple [@jacobson1945]. Định lý trù mật xuất hiện trong bài báo “Structure theory of simple rings without finiteness assumptions” của ông [@jacobson1945b]. Trong “Structure theory for algebraic algebras of bounded degree”, ông chứng minh rằng một vành mà trong đó mọi $x$ thỏa $x^{n(x)} = x$ là giao hoán [@jacobson1945c]. Một số tác giả gọi định lý trù mật là định lý trù mật Chevalley-Jacobson; L. Rowen dùng tên này cho một chứng minh ngắn của định lý, công bố năm 1978 [@rowen1978].

Năm 1956, S. A. Amitsur chứng minh rằng căn Jacobson của một đại số trên một trường lớn là nil [@amitsur1956]. Năm 1964, G. M. Bergman công bố ví dụ của ông về một vành chỉ nguyên thủy ở một phía [@bergman1964]. Một danh sách đính chính cho bài báo của ông đã được in trong cùng tập đó.

Vành của @exr:prmt-cube thỏa $x^3 = x$, và chứng minh ở đó là một chuỗi các đẳng thức. Kế hoạch của Tập A14 dành chỗ cho các chứng minh như vậy trong Mục 7.7 của tập đó, về logic đẳng thức, với một bài tập suy ra tính giao hoán từ $x^3 = x$.

## Đi tiếp từ đây

Chương 8 áp dụng @thm:prmt-structure cho các vành nguyên thủy trái thỏa một đồng nhất thức đa thức và chứng minh định lý Kaplansky. Chương 12 quay lại căn Jacobson của các đại số trên các trường lớn khi nghiên cứu bài toán Köthe. Các đại số Weyl của Chương 1 và các đại số tự do là các vành nguyên thủy trái không Artin trái.

## Sách khác

[@lam2001, Sections 11 and 12] trình bày các vành nguyên thủy, định lý trù mật, tích trực tiếp con và các định lý về tính giao hoán. [@herstein1994] xây dựng lý thuyết cấu trúc của các vành từ căn Jacobson và định lý trù mật. Mathlib có một dạng của định lý trù mật cho các môđun nửa đơn, `jacobson_density` [@mathlib2026]. Nó không có tên cho các vành nguyên thủy.
