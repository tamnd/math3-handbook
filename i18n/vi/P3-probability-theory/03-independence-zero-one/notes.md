---
title: Ghi chú
source: content/P3-probability-theory/03-independence-zero-one/notes.md
source_hash: "6db75bb6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1909, Émile Borel chứng minh rằng hầu hết mọi số đều chuẩn tắc [@borel1909]. Trên đường đi, ông chỉ ra rằng vô hạn biến cố trong một dãy biến cố độc lập xảy ra khi tổng các xác suất của chúng vô hạn, và chỉ hữu hạn biến cố xảy ra khi tổng này hữu hạn. Năm 1917, Francesco Paolo Cantelli nhận thấy rằng nửa thứ hai không cần tính độc lập [@cantelli1917]. Kolmogorov dựng các độ đo trên tích vô hạn trong cuốn Grundbegriffe năm 1933, bằng định lý mở rộng của ông, và chứng minh luật 0-1 trong phụ lục của cuốn sách [@kolmogorov1933].

Năm 1959, Paul Erdős và Alfréd Rényi chứng minh rằng bổ đề thứ hai vẫn đúng khi các biến cố chỉ độc lập đôi một, trong một bài báo về chuỗi Cantor [@erdosrenyi1959]. Năm 1970, họ phát hiện rằng chuỗi mặt ngửa liên tiếp dài nhất trong $n$ lần tung đồng xu cân đối có độ dài gần $\log_2 n$ [@erdosrenyi1970]. Năm 1981, Nasrollah Etemadi chứng minh rằng tính độc lập đôi một cũng đủ cho luật mạnh [@etemadi1981]. Năm 1955, Edwin Hewitt và Leonard Savage chứng minh luật 0-1 của họ, trong một bài báo về các độ đo đối xứng mở rộng định lý de Finetti [@hewittsavage1955]. Năm 1957, Simon Broadbent và John Hammersley đưa ra mô hình thấm [@broadbent1957], và năm 1980 Harry Kesten tìm ra giá trị tới hạn của nó trên lưới vuông [@kesten1980].

Các bit độc lập đôi một tạo từ một vài bit ngẫu nhiên trở thành một công cụ của khoa học máy tính trong thập niên 1980. Chúng tiết kiệm bit ngẫu nhiên trong các thuật toán như lát cắt lớn của @ex:indep-max-cut, và chúng là khởi đầu của việc nghiên cứu khử ngẫu nhiên.

## Đi tiếp từ đây

Chương 4 chứng minh luật mạnh số lớn trong trường hợp tổng quát và định lý ba chuỗi Kolmogorov, định lý này quyết định sự hội tụ của chuỗi ngẫu nhiên trong @ex:indep-sign-series. Các biến cố của chúng là biến cố đuôi, nên chương này nói rằng xác suất bằng $0$ hoặc $1$, còn Chương 4 nói là giá trị nào. Chương 9 định nghĩa kỳ vọng có điều kiện, và các luật 0-1 trở lại trong Chương 11 dưới dạng các định lý về martingale. Luật 0-1 Lévy nói rằng $\mathbb{P}(A \mid X_1, \ldots, X_n) \to \mathbf{1}_A$, và nó cho một chứng minh thứ hai của luật Kolmogorov. Chứng minh luật mạnh bằng martingale ngược dùng luật Hewitt-Savage để chỉ ra rằng giới hạn là một hằng số. Chương 13 phát biểu luật 0-1 Blumenthal cho chuyển động Brown, một luật 0-1 cho phần đầu của quỹ đạo. P4 chứng minh định lý mở rộng Kolmogorov.

## Sách khác

Rick Durrett (2019) trình bày tính độc lập, các bổ đề Borel và Cantelli, và cả hai luật 0-1 trong chương thứ hai và chương thứ tư của ông [@durrett2019, Sections 2.1, 2.3, 2.5 and 4.1]. Chuỗi mặt ngửa liên tiếp dài nhất là một trong các ví dụ của ông. David Williams (1991) trình bày ngắn gọn và rõ ràng bổ đề π-hệ, tính độc lập và luật Kolmogorov [@williams1991, Chapter 4]. Patrick Billingsley (1995) dựng các dãy vô hạn biến độc lập trên khoảng đơn vị và chứng minh cả hai bổ đề và luật 0-1 với nhiều ví dụ về chuỗi liên tiếp [@billingsley1995, Sections 4 and 5].

## Lean

Trong Mathlib, `ProbabilityTheory.Indep m₁ m₂ μ` nói rằng hai σ-đại số độc lập, và `ProbabilityTheory.iIndep m μ` nói điều đó cho một họ. Với biến cố và hàm, các tên là `IndepSet`, `iIndepSet`, `IndepFun` và `iIndepFun`, và `iIndepSet_iff_iIndep` biến các biến cố độc lập thành các σ-đại số độc lập. Tiêu chuẩn π-hệ của @thm:indep-pi-system là `ProbabilityTheory.IndepSets.indep`. Quy tắc cho kỳ vọng của một tích trong @prop:indep-mean-product là `ProbabilityTheory.IndepFun.integral_mul_eq_mul_integral`.

Luật 0-1 Kolmogorov nằm trong `Mathlib.Probability.Independence.ZeroOne`. Ở đó `indep_limsup_atTop_self` nói rằng σ-đại số đuôi `limsup m atTop` độc lập với chính nó, `measure_eq_zero_or_one_of_indepSet_self` biến điều này thành hai giá trị $0$ và $1$, và `measure_zero_or_one_of_measurableSet_limsup_atTop` là toàn bộ luật; @exr:indep-lean dùng các tên này. Các bổ đề Borel và Cantelli là `MeasureTheory.measure_limsup_atTop_eq_zero` và, với các biến cố độc lập, `ProbabilityTheory.measure_limsup_eq_one`.
