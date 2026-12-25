---
title: "Ghi chú"
source: content/T8-diophantine-approximation/07-siegels-lemma/notes.md
source_hash: "ffec52cf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thue chứng minh định lý của ông vào năm 1909 [@thue1909], và dùng nó cho các phương trình nay mang tên ông. Siegel hạ số mũ trong luận án năm 1920, in năm 1921 [@siegel1921a]. Năm 1929, ông phát biểu bổ đề của mình ở dạng mà ta dùng. Ông cũng chứng tỏ rằng một đường cong có giống ít nhất $1$ chỉ có hữu hạn điểm nguyên [@siegel1929]. Dyson [@dyson1947] và Gelfond [@gelfond1960] đạt đến $\sqrt{2n}$. Roth đạt đến $2$ vào năm 1955 [@roth1955]. Bombieri và Vaaler chứng minh dạng chặt nhất của bổ đề Siegel vào năm 1983 [@bombierivaaler1983].

## Đi tiếp từ đây

Chương 8 chứng minh định lý Roth bằng các đa thức nhiều biến. Chương 10 giải các phương trình Thue, và ở đó các đa thức tường minh của @sec:dsie-polynomial trở lại. Trong Mathlib [@mathlib2026], bổ đề Siegel là `Int.Matrix.exists_ne_zero_int_vec_norm_le` và định thức là `Polynomial.wronskian`; chỉ số và định lý Thue không có ở đó.

## Sách khác

Schmidt [@schmidt1980, Chapter V] chứng minh định lý Roth bằng chỉ số của chương này. Bombieri và Gubler [@bombierigubler2006, Chapters 2 and 6] trình bày bổ đề Siegel trên các trường số và định lý Roth với độ cao. Cassels [@cassels1957, Chapter VI] có một chứng minh ngắn của định lý Roth.
