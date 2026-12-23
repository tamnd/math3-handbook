---
title: Ghi chú
source: content/P4-stochastic-processes/11-brownian-paths/notes.md
source_hash: "3b1527c3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Alexander Khinchin tìm ra luật lôgarit lặp cho phép tung đồng xu năm 1924 [@khinchin1924]. Mörters và Peres ghi công môđun liên tục chính xác cho cuốn sách năm 1937 của Paul Lévy [@levy1937; @morters2010], và cuốn sách năm 1948 của ông bàn về chuyển động Brown [@levy1948]. Raymond Paley, Norbert Wiener và Antoni Zygmund chứng minh năm 1933 rằng hầu như không quỹ đạo nào có đạo hàm [@paley1933b]. Aryeh Dvoretzky, Paul Erdős và Shizuo Kakutani công bố định lý về các điểm tăng năm 1961 [@dvoretzky1961]. Luật 0-1 của Mục 11.2 mang tên Robert Blumenthal [@blumenthal1957].

## Đi tiếp từ đây

Chương 12 mở rộng tính Markov cho các thời điểm dừng. Chương đó tìm phân phối của giá trị lớn nhất và chứng minh rằng hầu chắc chắn không có không điểm nào cô lập. Chương 13 chuyển luật lôgarit lặp sang tổng các biến i.i.d. P6 xây dựng tích phân theo $B$.

## Sách khác

Peter Mörters và Yuval Peres (2010) trình bày phần lớn các chủ đề của chương này và cả cỡ của các tập thời điểm ngoại lệ [@morters2010]. Rick Durrett (2019) có một chương về chuyển động Brown [@durrett2019].

## Lean

Mathlib chứng minh rằng quá trình co giãn, quá trình phản xạ và quá trình dịch chuyển đều là chuyển động Brown: `ProbabilityTheory.IsBrownianReal.smul`, `ProbabilityTheory.IsBrownianReal.neg` và `ProbabilityTheory.IsBrownianReal.shift`. Tính độc lập của quá trình dịch chuyển với quá khứ tính đến một thời điểm cố định là `ProbabilityTheory.IsPreBrownianReal.indepFun_shift` [@mathlib2026]. Định lý này được phát biểu cho quá khứ tính đến $s$, chứ không cho $\mathcal{F}_{s+}$.
