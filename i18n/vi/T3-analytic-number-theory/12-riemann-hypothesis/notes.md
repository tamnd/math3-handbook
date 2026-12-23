---
title: "Ghi chú"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/notes.md
source_hash: "963d21ba"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1912, Littlewood chứng minh sự tương đương với một cận cho $M(x)$ [@littlewood1912]. Hai kết quả năm 1914 nói về chính các không điểm. Hardy chứng minh rằng có vô hạn không điểm nằm trên đường tới hạn [@hardy1914], còn Bohr và Landau chứng minh rằng hầu hết các không điểm nằm gần đường này [@bohrlandau1914]. Chứng minh của chính Hardy dùng hàm theta (@exr:anrh-hardy-theta). Chứng minh trong chương này là một trong số các chứng minh ở [@titchmarsh1986, Chương 10].

Backlund tìm ra mối liên hệ giữa câu hỏi của Lindelöf và các không điểm [@backlund1919]. Năm 1921, Carlson là người đầu tiên giảm được một lũy thừa của $T$ [@carlson1921], và năm 1930, Hoheisel áp dụng một cận như vậy cho các số nguyên tố [@hoheisel1930]. Turing công bố phép thử của ông để tìm các không điểm bị bỏ sót vào năm 1953 [@turing1953]. Trong nửa thế kỷ, số mũ $\frac{12}{5}$ của Huxley [@huxley1972] là số mũ tốt nhất cho các số nguyên tố trong các khoảng ngắn. Guth và Maynard cải thiện nó vào năm 2026 [@guthmaynard2026].

## Đi tiếp từ đây

Đây là chương cuối cùng của tập này. Tập T18 (Hàm zeta Riemann), một tập đã có trong kế hoạch, tiếp tục với các không điểm trên đường tới hạn, các mômen và các giá trị lớn (@sec:anrh-t18-link).

## Sách khác

Cuốn [@titchmarsh1986] là cuốn sách chuẩn. Các Chương 9, 10, 13 và 14 của cuốn đó thuộc về các chủ đề ở đây. Cuốn [@edwards1974, Chương 6 đến 9] giải thích các phép tính và độ lớn của $S(T)$. Cuốn [@iwanieckowalski2004, Chương 10] chứng minh các định lý mật độ mạnh hơn, và Chương 24 bàn về các không điểm trên đường tới hạn. Cuốn [@montgomery1971] có các giá trị lớn của đa thức Dirichlet.

Mathlib [@mathlib2026] có khẳng định `RiemannHypothesis`, nhưng không có chứng minh nào cho nó hay cho phủ định của nó. Tập mọi không điểm là `riemannZetaZeros`. Hàm `hardyZ` là $Z(t)$, với định lý `hardyZ_eq_zero_iff`. Ta không tìm thấy định lý Hardy, bổ đề Littlewood hay một ước lượng mật độ ở đó. Một mô-đun Lean cho chương này sẽ là `Math3/T3/Ch12RiemannHypothesis.lean`. Những kết quả mới trong đó sẽ là @thm:anrh-mobius, @thm:anrh-hardy và @lem:anrh-littlewood.
