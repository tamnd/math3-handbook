---
title: "Ghi chú"
source: content/P4-stochastic-processes/12-continuous-martingales/notes.md
source_hash: "4478f55a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn sách của Joseph Doob (1953) trình bày martingale trong thời gian rời rạc và thời gian liên tục, cùng các quỹ đạo của chúng và phép dừng tùy chọn [@doob1953]. Paul Lévy nghiên cứu cực đại, các thời điểm chạm mức và các không điểm của chuyển động Brown qua các quỹ đạo của nó. Cuốn sách năm 1948 của ông chứa các luật arcsin [@levy1948].

Tính Markov tại những thời điểm ngẫu nhiên đặc biệt đã được dùng từ những năm 1930. Gilbert Hunt (1956) và, một cách độc lập, Eugene Dynkin đưa ra các chứng minh chặt chẽ [@hunt1956; @morters2010]. Robert Blumenthal (1957) công bố một bài báo về tính chất này [@blumenthal1957]. Shizuo Kakutani (1944) gắn chuyển động Brown phẳng với các hàm điều hòa [@kakutani1944]. Công thức của @thm:ctm-dynkin mang tên Eugene Dynkin. Cuốn sách năm 1959 của ông về các quá trình Markov có bản tiếng Anh năm 1961 [@dynkin1961].

## Đi tiếp từ đây

Chương 13 chứng tỏ rằng các bước ngẫu nhiên hội tụ tới chuyển động Brown theo nghĩa cả quỹ đạo. Khi đó phân phối của cực đại và của không điểm cuối cùng chuyển sang được cho các bước ngẫu nhiên với bước tổng quát. P6 thay $\frac12 \Delta$ bằng các toán tử khác, và thay tích phân trong công thức Dynkin bằng một tích phân ngẫu nhiên. Ở đó, ta lấy tích phân theo các martingale của chương này với quỹ đạo càdlàg.

## Sách khác

Cuốn sách của Peter Mörters và Yuval Peres trình bày tính Markov mạnh, các không điểm và bài toán Dirichlet trong nhiều chiều [@morters2010]. Cuốn sách của Rick Durrett có cùng các kết quả với nhiều bài tập [@durrett2019].

## Lean

Mathlib có các bộ lọc và các thời điểm dừng cho tập chỉ số tổng quát (`MeasureTheory.Filtration`, `MeasureTheory.IsStoppingTime`). Nó cũng có các bộ lọc liên tục phải (`MeasureTheory.Filtration.IsRightContinuous`) và các hàm càdlàg (`IsCadlag`). Định lý dừng tùy chọn có ở đó cho các tập chỉ số đếm được (`MeasureTheory.Martingale.stoppedValue_ae_eq_condExp_of_le`), và bất đẳng thức cực đại Doob có cho thời gian rời rạc (`MeasureTheory.maximal_ineq`). Chuyển động Brown là một vị từ, `ProbabilityTheory.IsBrownianReal`, cùng với các quy tắc bất biến. Theo chúng tôi biết, Mathlib chưa có phiên bản nào của bản sửa đổi càdlàg, tính Markov mạnh, nguyên lý phản xạ hay công thức Dynkin [@mathlib2026].
