---
title: Ghi chú
source: content/S12-geometry-and-transformations/08-root-two/notes.md
source_hash: "db426564"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các nhà chép sổ ở Babylon đã biết một giá trị tốt của $\sqrt{2}$ gần 4000 năm trước. Tấm đất sét YBC 7289 cho giá trị đó đến khoảng sáu chữ số [@oconnor2000py]. Nhưng không có gì trên các tấm đất sét hỏi liệu giá trị đó có thể chính xác hay không.

Người Hy Lạp đã đặt câu hỏi này. Những người theo Pythagore tin rằng tỉ số của hai độ dài luôn là tỉ số của hai số tự nhiên. Vào khoảng thế kỷ 5 trước Công nguyên, một người trong số họ phát hiện ra rằng đường chéo và cạnh của một hình vuông không có tỉ số như vậy. Người Hy Lạp nói rằng hai độ dài này là “vô ước”: không có độ dài nhỏ nào, dù nhỏ đến đâu, nằm vừa một số tự nhiên lần trong cả hai. Các tác giả đời sau kể một câu chuyện rằng một người theo Pythagore tên là Hippasus bị dìm chết ngoài biển vì ông đã công bố sự kiện này. Câu chuyện có thể không có thật. Aristotle mô tả chứng minh bằng số lẻ và số chẵn mà bạn đọc trong @sec:irr-proof [@heath1921v1].

Hình vuông gấp đôi của @sec:irr-doubled-square đến từ cuộc đối thoại *Meno* của Plato. Trong một cuộc đối thoại thứ hai, *Theaetetus*, Plato kể rằng thầy của ông là Theodorus xứ Cyrene đã chứng minh $\sqrt{3}$, $\sqrt{5}$ và các căn khác đến $\sqrt{17}$ là số vô tỉ, từng trường hợp một. Theodorus không có kết quả tổng quát. Người học trò trẻ của ông là Theaetetus sau đó đã tìm một quy tắc bao gồm mọi trường hợp cùng một lúc [@oconnor1999th]. @thm:irr-whole-root là một quy tắc như vậy.

::: note {for=history}
Bạn có biết? Chứng minh $\pi$ là số vô tỉ khó hơn nhiều so với chứng minh cho $\sqrt{2}$. Johann Heinrich Lambert đưa ra chứng minh đầu tiên trong một bài báo năm 1768 [@oconnor2004l]. Ivan Niven tìm ra một chứng minh ngắn năm 1947, trên một trang, nhưng nó dùng giải tích của những cuốn sách sau [@niven1947].
:::

Simon Stevin đề xuất phân số thập phân năm 1585. Số thập phân cho mỗi điểm của trục số một cái tên, kể cả các điểm vô tỉ. Nhưng một định nghĩa rõ ràng của các số thực chỉ đến vào thế kỷ 19. Richard Dedekind tìm ra định nghĩa của ông năm 1858 và công bố nó năm 1872 [@oconnor2005a; @dedekind1872]. Ông bắt đầu từ các lỗ hổng giữa các phân số, như trong @fig:irr-closer.

## Đi tiếp đến đâu

Chương 9 chứng minh định lý Pythagore. Nó cho đường chéo của mọi hình chữ nhật, và nhiều độ dài trong số đó là số vô tỉ. Chương 10 tìm khoảng cách giữa các điểm trong mặt phẳng tọa độ, và đó thường là các căn như $\sqrt{13}$. Trong S15, cùng chứng minh đó cho thấy nhiều căn là căn thức vô tỉ, và các quy tắc cho căn thức dùng @prop:irr-sum. Một cuốn sách đại số sau chứng minh một phép thử tổng quát cho nghiệm hữu tỉ của các phương trình. Các sách giải tích xây dựng các số thực từ các số hữu tỉ, và chúng chứng minh rằng trục số không có lỗ hổng.

Trong thư viện Lean Mathlib, một số thực $x$ là `Irrational x` khi nó không phải là ảnh của một số hữu tỉ. Định lý `irrational_sqrt_two` là @thm:irr-root-two, và `irrational_sqrt_natCast_iff` nói rằng $\sqrt{n}$ là số vô tỉ đúng khi $n$ không phải là số chính phương, như trong @thm:irr-whole-root [@mathlib2026].

## Các sách khác

Kodaira [@kodaira1992b] giới thiệu số vô tỉ ở lớp 9 của Nhật Bản cùng với căn bậc hai. Hardy và Wright [@hardy2008] cho nhiều chứng minh rằng $\sqrt{2}$ là số vô tỉ, và định lý tổng quát cho các căn, dành cho những bạn đọc muốn đi xa hơn nhiều.
