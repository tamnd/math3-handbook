---
title: Ghi chú
source: content/P3-probability-theory/04-strong-law/notes.md
source_hash: "f3018207"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1909, Émile Borel chứng minh luật mạnh cho đồng xu cân đối, dưới dạng: hầu hết mọi số đều có tần suất $\frac12$ cho mỗi chữ số nhị phân [@borel1909]. Năm 1917, Francesco Paolo Cantelli mở rộng nó cho các biến độc lập có mômen bậc bốn bị chặn [@cantelli1917]. Năm 1924, Aleksandr Khinchin tìm ra cỡ chính xác của các dao động của bước ngẫu nhiên tung đồng xu, đó là luật lôgarit lặp đầu tiên [@khinchin1924].

Năm 1925, Khinchin và Andrey Kolmogorov chứng minh rằng một chuỗi các biến độc lập quy tâm có tổng các phương sai hữu hạn thì hội tụ hầu chắc chắn [@khinchinkolmogorov1925]. Năm 1928, Kolmogorov chứng minh bất đẳng thức cực đại của ông và định lý ba chuỗi [@kolmogorov1928], và trong một ghi chú năm 1930, ông chứng minh luật mạnh của mình cho các biến có $\sum_n \operatorname{Var}(X_n) / n^2 < \infty$ [@kolmogorov1930]. Trong cùng ghi chú đó, ông công bố luật mạnh cho các biến độc lập cùng phân phối có kỳ vọng hữu hạn, và chứng minh nó cùng với chiều đảo trong cuốn Grundbegriffe năm 1933 [@kolmogorov1933]. Năm 1941, Philip Hartman và Aurel Wintner mở rộng luật lôgarit lặp cho mọi dãy độc lập cùng phân phối có phương sai hữu hạn [@hartmanwintner1941].

Năm 1933, Valery Glivenko chứng minh rằng hàm phân phối thực nghiệm của một mẫu từ một phân phối liên tục hội tụ đều, và cùng năm đó Cantelli bỏ được giả thiết liên tục [@glivenko1933; @cantelli1933]. Năm 1948, Claude Shannon định nghĩa entropy của một nguồn và dùng các dãy điển hình để chỉ ra rằng entropy là tốc độ mà nguồn có thể được mã hóa [@shannon1948]. Năm 1981, Nasrollah Etemadi đưa ra chứng minh ngắn của luật mạnh với tính độc lập từng đôi [@etemadi1981].

## Đi tiếp từ đây

Chương 7 chứng minh định lý giới hạn trung tâm của Lindeberg và Feller, định lý cho cỡ $\sqrt{n}$ của $S_n$ với mỗi $n$ cố định. Chương này cho cỡ của $S_n / n$ dọc theo toàn bộ quỹ đạo. Chương 10 mở rộng bất đẳng thức cực đại của @thm:slaw-maximal thành bất đẳng thức Doob cho martingale, với cùng lập luận về lần thoát đầu tiên. Chương 11 chứng minh rằng một martingale bị chặn trong $L^2$ hội tụ hầu chắc chắn. Kết quả này chứa @thm:slaw-variance-series, vì các tổng riêng của các số hạng độc lập quy tâm lập thành một martingale. Các martingale ngược của Chương 11 cho một chứng minh thứ ba của luật mạnh. P4 trình bày lý thuyết đổi mới xa hơn tốc độ của @prop:slaw-renewal, và chứng minh luật lôgarit lặp thông qua chuyển động Brown.

## Sách khác

Rick Durrett (2019) chứng minh luật mạnh, định lý ba chuỗi, bổ đề Kronecker và định lý đổi mới cho số đếm [@durrett2019, Sections 2.4 and 2.5]. Mục 2.5 của ông cũng có luật Marcinkiewicz và Zygmund của @exr:slaw-marcinkiewicz. David Williams (1991) trình bày các định lý về chuỗi thông qua martingale [@williams1991, Chapter 12]. Patrick Billingsley (1995) trình bày các bất đẳng thức Kolmogorov, ba chuỗi và luật lôgarit lặp [@billingsley1995, Sections 9 and 22], và chứng minh định lý Glivenko-Cantelli trong Mục 20.

## Lean

Trong Mathlib, luật mạnh là `ProbabilityTheory.strong_law_ae` trong `Mathlib.Probability.StrongLaw`. Đó là dạng của Etemadi cho các biến độc lập từng đôi, cùng phân phối, khả tích, nhận giá trị trong một không gian Banach, và `ProbabilityTheory.strong_law_ae_real` là trường hợp thực. `ProbabilityTheory.strong_law_Lp` cho sự hội tụ trong $L^p$. Bất đẳng thức cực đại của @thm:slaw-maximal là một trường hợp của bất đẳng thức Doob `MeasureTheory.maximal_ineq` cho martingale dưới. Bổ đề Kronecker, định lý ba chuỗi và chiều đảo của @thm:slaw-converse chưa được tìm thấy trong Mathlib. @exr:slaw-lean dùng `iIndepFun.comp`, `iIndepFun.indepFun` và `IdentDistrib.comp` để chuyển luật mạnh từ $X_n$ sang $X_n^2$.
