---
title: Ghi chú
source: content/F1-proofs/03-proofs/notes.md
source_hash: "b710ae71"
translator: agent
reviewed_by: ""
---

## Lịch sử

Người Hy Lạp phát hiện ra rằng cạnh và đường chéo của một hình vuông không có độ đo chung. Theo cách nói của chúng ta: $\sqrt2$ không phải là một phân số. Phát hiện này có từ trường phái Pythagoras vào thế kỷ thứ năm trước Công nguyên. Aristotle (384 đến 322 trước Công nguyên) nhắc đến một chứng minh rằng đường chéo không có độ đo chung với cạnh, “vì khi đó các số lẻ sẽ bằng các số chẵn”. Đây là chứng minh dựa vào tính chẵn lẻ ở @thm:no-rational-square-two. Heath kể lại câu chuyện và đưa ra các nguồn [@heath1921v1].

Người Hy Lạp cũng đưa ra những chứng minh đầu tiên theo nghĩa hiện đại: các chuỗi lý lẽ xuất phát từ định nghĩa và tiên đề, như trong bộ Cơ sở của Euclid (khoảng năm 300 trước Công nguyên) [@heath1921v1]. Các từ axiom (tiên đề), theorem (định lý) và lemma (bổ đề) đều có gốc Hy Lạp, và mọi dạng chứng minh trong chương này đều đã có trong toán học Hy Lạp.

Đa thức $n^2 + n + 41$ là của Leonhard Euler, năm 1772 [@ribenboim1996]. Ribenboim bàn về nó và nhiều công thức khác cho những dãy dài các số nguyên tố. Dov Jarden công bố chứng minh của @exr:pf-irrational-power năm 1953 [@jarden1953]. Đó là một ví dụ chuẩn về một chứng minh chỉ ra rằng một đối tượng tồn tại mà không nói đối tượng đó là gì.

## Đi tiếp từ đây

Mỗi chương sau của cuốn sách này đều dùng các dạng chứng minh của chương này. Chương 7 thêm một dạng nữa, chứng minh bằng quy nạp, cho các mệnh đề về mọi số tự nhiên. Chương 8 chứng minh phép chia có dư, mà chương này dùng như một sự thật từ trường phổ thông. Chương 9 chứng minh rằng $\sqrt{p}$ là số vô tỉ với mỗi số nguyên tố $p$, bằng phương pháp của @thm:no-rational-square-two. Chương 12 quay lại với Lean và viết những chứng minh dài hơn với các tactic của @sec:proofs-in-lean.

## Sách khác

[@hammack2018] dành một chương cho mỗi dạng chứng minh: chứng minh trực tiếp ở Chapter 4, phản đảo ở Chapter 5 và phản chứng ở Chapter 6, với nhiều bài tập về số nguyên chẵn và lẻ. [@velleman2019, Chapter 3] cho thấy dạng của mệnh đề gợi ý dạng của chứng minh như thế nào. [@macbeth2023] dạy cùng những chứng minh này bằng Lean, với các tactic như `intro` và `obtain` ngay từ những chương đầu.
