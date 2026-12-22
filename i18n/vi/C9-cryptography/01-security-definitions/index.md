---
title: "Định nghĩa an toàn và phép quy dẫn"
source: content/C9-cryptography/01-security-definitions/index.md
source_hash: "17ea5073"
translator: agent
reviewed_by: ""
---

Làm sao bạn chắc được rằng không ai đọc được một thông điệp? Hãy thay mỗi chữ cái của một văn bản bằng một chữ cái khác, theo một bảng chữ cái bí mật. Có $26! \approx 2^{88.4}$ bảng chữ cái như vậy, và một máy thử $10^{18}$ bảng mỗi giây cần hơn mười hai năm. Nhưng số lần xuất hiện của các chữ cái vẫn còn nguyên, chỉ đổi thứ tự, như @fig:secd-letters cho thấy. Ai chịu đếm thì đọc được thông điệp trong một giờ. Số khóa lớn không chứng minh được gì.

::: figure fig:secd-letters {fig=c9-secd-letters width=1.0}
Số lần xuất hiện của các chữ cái từ A đến Z trong (a) một văn bản gồm 541 chữ cái, (b) cùng văn bản đó dưới một hệ mã thay thế, và (c) cùng văn bản đó dưới một đệm dùng một lần. Đường đứt nét là số lần trung bình. Các con số là các chỉ số trùng hợp của @sec:secd-opening. Phép thay thế dời chỗ các cột và giữ nguyên chiều cao của chúng. Đệm dùng một lần làm cho mọi cột gần như cao bằng nhau.
:::

Chương này nói an toàn nghĩa là gì, trước khi cuốn sách dựng một hệ mã. Một định nghĩa nêu rõ kẻ tấn công là ai, nó thấy gì và khi nào nó thắng. Định nghĩa của Shannon chặn được mọi kẻ tấn công, nhưng nó cần một khóa dài bằng thông điệp. Vì vậy ta giới hạn thời gian của kẻ tấn công và biến sự an toàn thành một trò chơi mà nó chỉ có một lợi thế nhỏ. Khi đó mới có thể chứng minh sự an toàn: ai thắng trò chơi thì cũng giải được một bài toán khó.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả một hệ mã bằng ba thuật toán của nó, và phá các hệ mã dịch chuyển, thay thế và Vigenère bằng cách đếm chữ cái;
- chứng minh rằng đệm dùng một lần có độ mật hoàn hảo, và chứng minh chặn của Shannon cho số khóa của nó;
- viết một định nghĩa an toàn dưới dạng một trò chơi, và tính lợi thế của một kẻ tấn công;
- tính lợi thế tốt nhất giữa hai phân phối dưới dạng một khoảng cách biến phân toàn phần, và chia nhỏ một lợi thế bằng lập luận lai;
- quyết định xem một hàm có không đáng kể hay không, và dùng tính không phân biệt được về mặt tính toán;
- biến một kẻ tấn công thành một thuật toán giải một bài toán khác, với chi phí và độ hao hụt chính xác;
- nâng một lợi thế nhỏ lên gần như chắc chắn bằng cách bỏ phiếu theo đa số, và nói cần bao nhiêu lần chạy.

## Kiến thức cần có

Từ P1 bạn cần [[conditional-probability|xác suất có điều kiện]] (@def:conditional-probability), công thức xác suất toàn phần (@thm:total-probability), công thức Bayes (@thm:bayes) và [[independent-random-variables|các biến ngẫu nhiên độc lập]]. Bạn cũng cần cận hợp (@thm:union-bound), bất đẳng thức Hoeffding (@thm:hoeffding) và [[total-variation-distance|khoảng cách biến phân toàn phần]] (@def:total-variation, @prop:markov-tv-formula). Từ A3 bạn cần định nghĩa của một [[group|nhóm]]. Từ D1 bạn cần [[running-time|thời gian chạy]] của một thuật toán (@def:running-time) và [[big-o-notation|O lớn]] (@def:big-o). Trong cuốn sách này, $\Pr$ là xác suất mà P1 viết là $\mathbb{P}$, và $\Delta$ là khoảng cách mà P1 viết là $d_{TV}$.
