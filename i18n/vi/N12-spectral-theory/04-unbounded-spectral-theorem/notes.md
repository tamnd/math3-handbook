---
title: "Ghi chú"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/notes.md
source_hash: "5b65574e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Von Neumann chứng minh định lý phổ cho các toán tử tự liên hợp không bị chặn trong một bài báo năm 1930, bài báo cũng đưa ra không gian Hilbert trừu tượng và sự phân biệt giữa toán tử đối xứng và toán tử tự liên hợp [@vonneumann1930]. Phép chứng minh của ông đi qua phép biến đổi Cayley, như trong @thm:spub-spectral. Định lý trở thành nền tảng cho cuốn sách của ông về cơ học lượng tử [@vonneumann1932]. Ở đó các đại lượng quan sát được là các toán tử tự liên hợp, và độ đo phổ $\mu_x$ của một vectơ đơn vị là luật xác suất của một phép đo trong trạng thái $x$. Cuốn sách năm 1932 của Stone phát triển lý thuyết một cách độc lập [@stone1932]. Nó chứa công thức của @exr:spub-stieltjes, công thức khôi phục các phép chiếu phổ từ giải thức.

Năm 1936 F. Riesz và Lorch cho một phép chứng minh tránh phép biến đổi Cayley. Họ áp dụng định lý phổ bị chặn cho $(I + A^2)^{-1}$ và cho $A (I + A^2)^{-1}$, con đường mà @thm:spub-multiplication-form đi với $h(A)$. Các cuốn sách sau này thường ưa cách đó hơn, vì nó mở rộng trực tiếp cho các toán tử chuẩn tắc. Cuốn sách của Riesz và Sz.-Nagy trình bày lý thuyết các họ phổ ở dạng cổ điển [@riesznagy1955].

Bài báo của Nelson về các vectơ giải tích cho ví dụ của @exr:spub-nelson và kết quả khẳng định được nhắc trong @sec:spub-commuting [@nelson1959]. Nó cũng chứng minh rằng một toán tử đối xứng với một tập trù mật các vectơ giải tích là tự liên hợp cốt yếu.

## Đi tiếp từ đây

Chương 5 chứng minh định lý Stone, nói rằng mọi nhóm unita liên tục mạnh là $e^{-itA}$ với một toán tử tự liên hợp $A$. Chương 6 dựng các toán tử tự liên hợp từ các dạng toàn phương, và Chương 7 chứng minh rằng $-\Delta + V$ tự liên hợp với các thế thích hợp, để định lý áp dụng được cho các toán tử Schrödinger. Tiêu chuẩn của @thm:spub-compact-resolvent trở lại trong Chương 8 với phổ cốt yếu, trong Chương 9 với nguyên lý min-max, và trong Chương 11, nơi đếm các trị riêng của toán tử Laplace Dirichlet trên một miền bị chặn. Các ví dụ của @sec:spub-examples đến từ N8, và các toán tử Sturm-Liouville của N4 có giải thức compact như trong @ex:spub-dirichlet-interval.

## Sách khác

[@reedsimon1972, Sections VIII.3 to VIII.5] chứng minh định lý trước hết ở dạng nhân, qua định lý bị chặn cho các giải thức, và xét các toán tử giao hoán mạnh và phép tính hàm. [@schmudgen2012, Chapters 4 and 5] chứng minh nó bằng phép biến đổi Cayley và bằng các biến đổi bị chặn, cho các toán tử tự liên hợp và chuẩn tắc, và bàn về ví dụ của Nelson. [@teschl2014, Chapter 3] cho một phép chứng minh ngắn qua phép biến đổi Borel của độ đo phổ, như trong @exr:spub-stieltjes, hướng tới các toán tử Schrödinger. [@rudin1991, Chapter 13] chứng minh định lý cho các toán tử chuẩn tắc không bị chặn từ trường hợp bị chặn, qua toán tử $(I + T^* T)^{-1}$.

Mathlib có các toán tử không bị chặn dưới dạng `LinearPMap`, với toán tử liên hợp `LinearPMap.adjoint` và tính tự liên hợp `IsSelfAdjoint` cho các ánh xạ riêng phần. Phép tính hàm liên tục `cfc` bao gồm các toán tử bị chặn. Nó không có độ đo giá trị phép chiếu và không có định lý phổ cho các toán tử không bị chặn [@mathlib2026].
