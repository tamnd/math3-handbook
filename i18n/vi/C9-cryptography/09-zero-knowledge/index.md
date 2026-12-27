---
title: "Chứng minh không tiết lộ tri thức"
source: content/C9-cryptography/09-zero-knowledge/index.md
source_hash: "c0ab3b1a"
translator: agent
reviewed_by: ""
---

Liệu bạn có thể thuyết phục một người rằng một mệnh đề là đúng mà không cho người đó biết thêm điều gì khác? Lấy hai đồ thị $G_0$ và $G_1$ trên cùng các đỉnh, và giả sử rằng bạn biết một cách đánh nhãn lại $\sigma$ của các đỉnh, biến $G_0$ thành $G_1$. Nếu bạn đưa ra $\sigma$ thì bên kia bị thuyết phục, nhưng bên đó cũng có được $\sigma$. Thay vào đó, hãy đánh nhãn lại $G_0$ một cách ngẫu nhiên và chỉ đưa ra kết quả $H$, như trong @fig:zkpf-isomorphism. Khi đó bên kia yêu cầu một cách đánh nhãn lại biến $G_0$ hoặc $G_1$ thành $H$, tùy bên đó chọn, và bạn đưa ra cách được yêu cầu. Nếu bạn biết $\sigma$, bạn trả lời được cả hai câu hỏi. Nếu hai đồ thị không đẳng cấu, bạn trả lời được nhiều nhất là một trong hai câu. Hơn nữa, mỗi câu trả lời là một cách đánh nhãn lại ngẫu nhiên có phân phối đều, mà bên kia có thể tự chọn lấy, không cần đến bạn.

::: figure fig:zkpf-isomorphism {fig=c9-zkpf-isomorphism width=1.0}
Các đồ thị $G_0$ và $G_1 = \sigma(G_0)$ trên các đỉnh từ 0 đến 4, với $\sigma = (2, 4, 1, 0, 3)$. Cách đánh nhãn lại này đưa đỉnh $i$ tới số ở vị trí $i$ của bộ, đếm từ 0. Bên chứng minh gửi bản sao $H = \pi(G_0)$ với $\pi = (2, 4, 0, 1, 3)$. Cách đánh nhãn lại $\pi$ đưa $G_0$ tới $H$, và $\pi \circ \sigma^{-1} = (1, 0, 2, 3, 4)$ đưa $G_1$ tới $H$. Mỗi câu trả lời, khi xét riêng, là một cách đánh nhãn lại ngẫu nhiên có phân phối đều.
:::

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa một chứng minh tương tác bằng tính đầy đủ và sai số đúng đắn của nó, và giảm sai số bằng cách lặp lại;
- định nghĩa một chứng minh không tiết lộ tri thức bằng một bộ mô phỏng, và chứng minh rằng chứng minh tương tác cho đẳng cấu đồ thị là không tiết lộ tri thức hoàn hảo;
- định nghĩa một lược đồ cam kết, chứng minh rằng cam kết Pedersen che giấu hoàn hảo và ràng buộc khi bài toán lôgarit khó, và chứng minh rằng không cam kết nào làm được cả hai điều này một cách hoàn hảo;
- chứng minh một mệnh đề về một cách tô 3 màu mà không tiết lộ tri thức, và tính số vòng cần cho một sai số cho trước;
- viết một giao thức Sigma, trích xuất bí mật từ hai câu trả lời, và chứng minh rằng một trong hai mệnh đề là đúng;
- biến một giao thức Sigma thành một chứng minh không cần trao đổi, nhờ một hàm băm, và nói những gì phải đưa vào hàm băm;
- chứng minh một tích trong có độ dài $n$ bằng $2\log_2 n$ phần tử nhóm, và cam kết một đa thức bằng một phần tử nhóm.

## Kiến thức cần có

Từ D1 bạn cần các [[graph-isomorphism|đẳng cấu]] của đồ thị (@def:graph-isomorphism), các [[coloring|cách tô màu]] (@def:coloring) và [[petersen-graph|đồ thị Petersen]] (@def:graph-petersen). Từ P1 bạn cần cận hợp (@thm:union-bound), bất đẳng thức Jensen (@thm:jensen) và [[total-variation-distance|khoảng cách biến phân toàn phần]] (@def:total-variation). Từ A4 bạn cần cận trên cho số nghiệm của một đa thức (@prop:idom-roots). Từ Chương 1 bạn cần các trò chơi, lợi thế, các kẻ tấn công hiệu quả và các hàm không đáng kể (@def:secd-game, @def:secd-advantage, @def:secd-efficient, @def:secd-negligible), cùng với lập luận lai (@thm:secd-hybrid). Từ Chương 6 bạn cần nhóm mẫu cấp 1019, bài toán lôgarit rời rạc, bài toán Diffie-Hellman quyết định (@def:dlgc-ddh) và mã hóa ElGamal (@def:dlgc-elgamal). Mục 9.3 dùng một bộ sinh giả ngẫu nhiên an toàn, như ở Chương 2 (@def:owfn-prg). Mục 9.5 bắt đầu từ lược đồ định danh của Schnorr (@def:dsig-identification), Mục 9.6 cần mô hình tiên tri ngẫu nhiên (@def:hmsg-random-oracle), và Mục 9.8 cần cặp ghép trên nhóm cấp 17 (@prop:eccp-modified-pairing).
