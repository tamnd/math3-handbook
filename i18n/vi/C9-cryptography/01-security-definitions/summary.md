---
title: "Tóm tắt"
source: content/C9-cryptography/01-security-definitions/summary.md
source_hash: "0bb4c15e"
translator: agent
reviewed_by: ""
---

- Một hệ mã đối xứng là một bộ ba $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ (@def:secd-cipher), và chỉ khóa của nó là bí mật (@def:secd-kerckhoffs). Đếm chữ cái phá được hệ mã thay thế với $26!$ khóa của nó, và chỉ số trùng hợp tìm ra chu kỳ của một văn bản Vigenère (@alg:secd-coincidence).
- Độ mật hoàn hảo nói rằng thông điệp và bản mã độc lập, hay các bản mã của hai thông điệp bất kỳ có cùng một phân phối (@prop:secd-perfect-forms).
- Đệm dùng một lần trên một nhóm hữu hạn có độ mật hoàn hảo (@thm:secd-one-time-pad). Mọi hệ mã có độ mật hoàn hảo có số khóa không ít hơn số thông điệp (@thm:secd-shannon).
- Một trò chơi an toàn ấn định kẻ tấn công được làm gì, thấy gì và khi nào nó thắng (@def:secd-game). Lợi thế của một phép đoán là nửa hiệu giữa hai thế giới (@prop:secd-two-forms).
- Bộ phân biệt tốt nhất của hai phân phối có lợi thế bằng khoảng cách biến phân toàn phần (@prop:secd-tv-optimal), và không ánh xạ nào làm nó tăng (@prop:secd-tv-map).
- Trong một lập luận lai có $k$ bước, một bước nào đó có ít nhất $1/k$ lợi thế, và một bước ngẫu nhiên có trung bình đúng bằng số này (@thm:secd-hybrid).
- Hiệu quả nghĩa là có thời gian đa thức theo $\lambda$, và không đáng kể nghĩa là rốt cuộc nhỏ hơn mỗi $\lambda^{-c}$ (@def:secd-efficient, @def:secd-negligible). Các tổng cần một chặn chung (@prop:secd-negligible-rules).
- Một phép quy dẫn biến một kẻ tấn công thành một thuật toán giải một bài toán khác, với một chi phí và một độ hao hụt (@def:secd-reduction). Sự an toàn cho một thông điệp cho độ an toàn ngữ nghĩa với độ hao hụt 2 (@thm:secd-semantic).
- Hai trò chơi giống nhau ở ngoài $F$ khác nhau không quá $\Pr[F]$ (@lem:secd-difference).
- Đa số của $\log(1/\delta)/(2\varepsilon^2)$ lần chạy làm cho một phép đoán đúng, chỉ trừ một xác suất không quá $\delta$ (@thm:secd-amplify).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ | một hệ mã, với các thuật toán tạo khóa, mã hóa và giải mã của nó | @sec:secd-opening |
| $x \leftarrow S$ | một lựa chọn ngẫu nhiên, đều từ một tập hữu hạn $S$ | @sec:secd-opening |
| $m \oplus k$ | phép xor của hai xâu cùng độ dài, tổng modulo 2 của chúng theo từng bit | @sec:secd-perfect |
| $\Pr[A]$ | xác suất của một biến cố trong một trò chơi an toàn | @sec:secd-games |
| $\mathsf{G}$ | một trò chơi an toàn | @sec:secd-reductions |
| $\mathcal{A}$, $\mathcal{C}$ | một kẻ tấn công và người thách đấu của một trò chơi an toàn | @sec:secd-games |
| $\mathrm{Adv}(\mathcal{A})$ | lợi thế của một kẻ tấn công hoặc của một bộ phân biệt | @sec:secd-games |
| $\Delta(X, Y)$ | khoảng cách biến phân toàn phần của hai phân phối | @sec:secd-distinguish |
| $H_i$ | các biến lai $H_0, \ldots, H_k$ của một lập luận lai | @sec:secd-distinguish |
| $\lambda$, $1^\lambda$ | tham số an toàn, và xâu gồm $\lambda$ số 1 mà mọi thuật toán nhận | @sec:secd-efficient |
| $\mathcal{B}$ | một phép quy dẫn, tức một kẻ tấn công chạy một kẻ tấn công khác | @sec:secd-reductions |
