---
title: Ghi chú
source: content/P6-stochastic-calculus/01-quadratic-variation/notes.md
source_hash: "d0f1ac56"
translator: agent
reviewed_by: ""
---

## Lịch sử

Norbert Wiener (1923) dựng độ đo trên các quỹ đạo liên tục mà ngày nay ta gọi là chuyển động Brown [@wiener1923]. Paul Lévy phát hiện rằng các tổng bình phương số gia của một quỹ đạo Brown trên các phân hoạch ngày càng mịn dần tới độ dài của khoảng thời gian. Cuốn sách năm 1948 của ông chứa kết quả này cùng nhiều điều khác về các quỹ đạo [@levy1948]. Joseph Doob (1953) tách một martingale dưới trong thời gian rời rạc thành một martingale và một quá trình tăng khả đoán [@doob1953].

Paul-André Meyer (1962, 1963) chứng minh dạng thời gian liên tục của phép tách này cho các martingale trên thuộc lớp D, cùng với tính duy nhất của nó [@meyer1962; @meyer1963]. Với một martingale bình phương khả tích $M$, nó cho quá trình tăng $\langle M \rangle$ sao cho $M^2 - \langle M \rangle$ là một martingale. Kiyosi Itô và Shinzo Watanabe (1965) đưa ra các martingale địa phương, là những quá trình trở thành martingale sau khi dừng [@itowatanabe1965]. Hiroshi Kunita và Shinzo Watanabe (1967) dựng biến phân bậc hai chéo $\langle M, N \rangle$, chứng minh bất đẳng thức của @thm:qvs-kunita-watanabe, và dùng không gian các martingale bình phương khả tích cùng chuẩn của nó để định nghĩa tích phân ngẫu nhiên [@kunitawatanabe1967].

Chứng minh của @thm:qvs-bracket trong chương này tránh phép phân tích tổng quát của Meyer. Với các quỹ đạo liên tục, một cận cho các mômen bậc hai của các tổng bình phương và bất đẳng thức Doob là đủ.

## Đi tiếp từ đây

Chương 2 dựng tích phân ngẫu nhiên $\int H \, dM$ trên $\mathbb{H}^2$, với móc là thước đo độ lớn của nó, rồi mở rộng nó cho các martingale địa phương liên tục và các semimartingale liên tục bằng phép địa phương hóa. Chương 3 chứng minh công thức Itô, trong đó móc cho số hạng bậc hai. Chương 4 cho một martingale địa phương liên tục chạy theo đồng hồ $\langle M \rangle$ và tìm thấy một chuyển động Brown. Cuốn sách này không xét các martingale có bước nhảy, ở đó hai móc của @sec:qvs-poisson khác nhau. Lý thuyết của P4, Chương 12, với các thời điểm dừng và định lý dừng tùy chọn, là nền tảng của mọi chứng minh ở đây.

## Sách khác

Cuốn sách của Ioannis Karatzas và Steven Shreve chứng minh phân tích Doob-Meyer trước rồi nhận được móc từ đó [@karatzasshreve1991, Chapter 1]. Cuốn sách của Daniel Revuz và Marc Yor trình bày sâu về các martingale địa phương liên tục và móc của chúng, với nhiều bài tập [@revuzyor1999, Chapter IV]. Cuốn sách của Jean-François Le Gall đi theo một con đường gần với con đường ở đây, với móc nhận được từ các tổng bình phương [@legall2016, Chapter 4].

## Lean

Mathlib có chuyển động Brown dưới dạng một vị từ, `ProbabilityTheory.IsBrownianReal`, các thời điểm dừng (`MeasureTheory.IsStoppingTime`), các quá trình được dừng (`MeasureTheory.stoppedProcess`) và các martingale (`MeasureTheory.Martingale`). Nó có các dãy địa phương hóa và phiên bản địa phương của một tính chất của các quá trình (`ProbabilityTheory.IsLocalizingSequence`, `ProbabilityTheory.Locally`), và các quá trình khả đoán (`MeasureTheory.IsStronglyPredictable`). Theo như ta biết, Mathlib chưa có phiên bản nào của lớp các martingale địa phương liên tục, của móc $\langle M \rangle$, của không gian $\mathbb{H}^2$ hay của các semimartingale liên tục [@mathlib2026].
