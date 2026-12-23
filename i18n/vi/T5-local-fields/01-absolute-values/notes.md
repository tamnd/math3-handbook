---
title: "Ghi chú"
source: content/T5-local-fields/01-absolute-values/notes.md
source_hash: "5402d63b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1882, Dedekind và Weber nghiên cứu các hàm đại số theo cùng một cách với các số đại số [@dedekindweber1882]. Một điểm của đường cong trở thành một iđêan nguyên tố của trường hàm. Năm 1913, Kürschák định nghĩa các trường có giá trị tuyệt đối ở dạng tổng quát và xây dựng các bổ sung đầy đủ của chúng [@kurschak1913]. Cùng năm đó, Ostrowski trả lời một số câu hỏi từ công trình ấy [@ostrowski1913]. Năm 1916, ông tìm ra mọi giá trị tuyệt đối trên $\mathbb{Q}$ và mọi trường đầy đủ với một giá trị tuyệt đối Archimedes [@ostrowski1916]. Năm 1932, Krull thay các số thực bằng một nhóm có thứ tự bất kỳ [@krull1932]. Artin và Whaples lấy công thức tích làm tiên đề. Họ chứng tỏ rằng cùng với một điều kiện về các chỗ, công thức này chỉ đúng với các trường số và các trường hàm một biến [@artinwhaples1945].

## Đi tiếp từ đây

Chương 2 xây dựng bổ sung đầy đủ của $K$ tại một chỗ. Chương 5 thác triển một giá trị tuyệt đối lên một trường lớn hơn và đọc độ lớn của các nghiệm từ các góc của @fig:labs-gauss-norm. Chương 10 trở lại $\mathbb{F}_q((t))$. T6 dùng đồng thời mọi chỗ của một trường số, và T8 hỏi nghiệm của một bài toán xấp xỉ có thể nhỏ đến mức nào.

Trong phiên bản ngày 16 tháng 11 năm 2026, Mathlib [@mathlib2026] có sự tương đương của các giá trị tuyệt đối (`AbsoluteValue.isEquiv_iff_lt_one_iff`), xấp xỉ yếu (`AbsoluteValue.denseRange_algebraMap_pi`), chuẩn Gauss trên $K[x]$ (`Polynomial.gaussNorm_isAbsoluteValue`) và các chỗ của $k(t)$ (`RatFunc.valuation_isEquiv_infty_or_adic`). Về @thm:labs-archimedean, nó có Bước 3 và nửa đầu của Bước 4: một trường là một đại số định chuẩn trên $\mathbb{R}$ thì đẳng cấu với $\mathbb{R}$ hoặc $\mathbb{C}$ như một đại số (`NormedAlgebra.Real.nonempty_algEquiv_or`). Trong phiên bản đó, tệp chứa kết quả này ghi rằng định lý đầy đủ là việc còn phải làm.

## Sách khác

[@cassels1986] bắt đầu với nội dung này và có nhiều ứng dụng ngắn cho các phương trình. [@neukirch1999, Chương II] trình bày các định giá và các bổ sung đầy đủ trong các Mục 3 và 4. [@gouvea1997] là một giáo trình chậm rãi về $\mathbb{Q}_p$, giải thích hình học của các đĩa bằng nhiều bài tập.
