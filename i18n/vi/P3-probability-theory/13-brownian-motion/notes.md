---
title: Ghi chú
source: content/P3-probability-theory/13-brownian-motion/notes.md
source_hash: "d0fe3a37"
translator: agent
reviewed_by: ""
---

## Lịch sử

Louis Bachelier mô hình hóa giá trên sở giao dịch Paris bằng một giới hạn của các trò chơi công bằng năm 1900, và tìm ra các số gia chuẩn và phân phối của cực đại [@bachelier1900]. Albert Einstein giải thích chuyển động Brown bằng các va chạm phân tử năm 1905 [@einstein1905]. Norbert Wiener dựng độ đo trên các quỹ đạo liên tục năm 1923 [@wiener1923]. Raymond Paley, Wiener và Antoni Zygmund chứng minh năm 1933 rằng các quỹ đạo không có đạo hàm [@paley1933b]. Paul Lévy đưa ra cách dựng bằng trung điểm và môđun liên tục trong cuốn sách năm 1948 của ông [@levy1948]. Monroe Donsker chứng minh nguyên lý bất biến năm 1951 [@donsker1951]. Aryeh Dvoretzky, Paul Erdős và Shizuo Kakutani tìm ra chứng minh ngắn cho tính không đâu khả vi năm 1961 [@dvoretzky1961].

## Đi tiếp từ đây

P4 dựng chuyển động Brown trong trường hợp tổng quát, chứng minh tính Markov mạnh, nguyên lý phản xạ cho chính chuyển động Brown, luật Blumenthal và định lý Donsker, và giới thiệu bước đầu các quá trình Lévy. P6 xây dựng tích phân Itô dựa trên @thm:brown-quadratic-variation và nghiên cứu các quá trình khuếch tán. P7 dùng cầu Brown cho kiểm định Kolmogorov-Smirnov, P8 nghiên cứu cận trên đúng của các quá trình Gauss, và N16 nghiên cứu phép dịch trên độ đo Wiener.

## Sách khác

Peter Mörters và Yuval Peres (2010) là một giáo trình đầy đủ về chuyển động Brown, bắt đầu từ cách dựng của Lévy, như chương này [@morters2010, Chapters 1 and 2]. Rick Durrett (2019) trình bày chuyển động Brown và các mối liên hệ của nó với bước ngẫu nhiên trong một chương [@durrett2019]. Patrick Billingsley (1999) chứng minh định lý Donsker và nghiên cứu không gian $C[0, 1]$ [@billingsley1999]. William Feller (1968) trình bày nguyên lý phản xạ và các luật arcsin cho bước ngẫu nhiên [@feller1968, Chapter III].

## Lean

Mathlib có chuyển động Brown trong `Mathlib/Probability/BrownianMotion/Basic.lean`. `ProbabilityTheory.IsPreBrownianReal` là phần 1 của @def:brown-brownian, và `IsBrownianReal` thêm điều kiện quỹ đạo liên tục. `IsPreBrownianReal.hasIndepIncrements` và `HasIndepIncrements.isPreBrownianReal_of_hasLaw` là hai chiều của @prop:brown-increments. `IsPreBrownianReal.covariance_eval` cho hiệp phương sai $\min(s, t)$. Với các chuyển động tiền Brown, `neg`, `smul`, `shift` và `inv` là bốn phần của @thm:brown-invariance, trong đó tính liên tục tại $0$ của phép nghịch đảo thời gian bị bỏ qua. `ProbabilityTheory.IsGaussianProcess` là @def:brown-gaussian-process, và các phân phối Gauss là `ProbabilityTheory.gaussianReal` và `multivariateGaussian`. Cách dựng của Lévy, biến phân bậc hai, tính không đâu khả vi và nguyên lý phản xạ cho bước ngẫu nhiên (@thm:brown-levy-construction, @thm:brown-quadratic-variation, @thm:brown-nowhere-differentiable, @thm:brown-walk-reflection) chưa có trong Mathlib.
