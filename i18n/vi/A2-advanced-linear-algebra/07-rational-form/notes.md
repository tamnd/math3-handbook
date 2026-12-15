---
title: Ghi chú
source: content/A2-advanced-linear-algebra/07-rational-form/notes.md
source_hash: "46333514"
translator: agent
reviewed_by: ""
---

## Lịch sử

Henry Smith tìm ra dạng chéo của một ma trận nguyên vào năm 1861 [@smith1861]. Ông nghiên cứu các hệ phương trình tuyến tính với hệ số nguyên. Ông chỉ ra rằng các phép biến đổi hàng và cột trên $\mathbb{Z}$ đưa mọi ma trận nguyên về một ma trận chéo có các phần tử chia hết nhau, và các phần tử này là thương của các ước chung lớn nhất của các định thức con.

Ferdinand Georg Frobenius thực hiện cùng các bước đó trên đa thức vào năm 1879 [@frobenius1879]. Ông áp dụng chúng cho ma trận $xI - A$ và gọi các phần tử trên đường chéo là các nhân tử bất biến. Ông chứng minh rằng $A$ và $B$ đồng dạng khi và chỉ khi $xI - A$ và $xI - B$ tương đương, và ông viết dạng chuẩn với các khối đồng hành. Nhiều sách gọi dạng này là dạng chuẩn Frobenius. Chữ "hữu tỉ" nói rằng dạng này chỉ cần các phép toán hữu tỉ của trường, và không cần nghiệm của đa thức.

Các ước sơ cấp có từ trước đó. Karl Weierstrass dùng chúng vào năm 1868 cho các chùm dạng song tuyến tính trên số phức [@weierstrass1868], như ghi chú của Chương 6 đã kể. Frobenius chỉ ra cách chúng đến từ các nhân tử bất biến trên mỗi trường.

Góc nhìn môđun đến sau. Emmy Noether và trường phái của bà xem một không gian vectơ cùng một toán tử như một môđun trên $F[x]$, và họ chứng minh định lý cấu trúc cho môđun trên một miền iđêan chính [@noether1927]. Với góc nhìn này, dạng hữu tỉ, dạng Jordan và sự phân loại các nhóm abel hữu hạn là ba trường hợp của cùng một định lý. Phần lớn sách đại số hiện đại dùng góc nhìn này [@lang2002].

## Đi tiếp từ đây

Cuốn A4 chứng minh định lý cấu trúc cho các môđun hữu hạn sinh trên một miền iđêan chính, ở Chương 9. Ví dụ đầu tiên của nó là môđun $V_T$ của chương này. Dạng Smith trên $\mathbb{Z}$ của @exr:rcf-smith-integers phân loại các nhóm abel hữu hạn trong A3. Trong C1, các nghiệm của một đa thức $p$ là các trị riêng của ma trận đồng hành $C(p)$ của nó, và các chương trình tính nghiệm theo cách này. Chương 9 của cuốn sách này đưa ra dạng Schur, dạng mà các chương trình số dùng thay cho dạng Jordan và dạng hữu tỉ.

## Sách khác

[@hoffmankunze1971, Chapter 7] chứng minh dạng hữu tỉ bằng định lý phân tích xyclic và các không gian con chấp nhận được, và rút ra các nhân tử bất biến từ đó. [@roman2008, Chapter 7] làm việc với môđun trên $F[x]$ ngay từ đầu, như chương này. [@lang2002, Chapter XIV] đưa ra định lý cấu trúc trên một miền iđêan chính và áp dụng nó cho ma trận. [@hornjohnson2013, Section 3.3] trình bày ma trận đồng hành và đa thức tối tiểu cho ma trận phức. Trong mathlib, định lý cấu trúc cho môđun trên một miền iđêan chính nằm trong `Mathlib/Algebra/Module/PID.lean` [@mathlib2026].
