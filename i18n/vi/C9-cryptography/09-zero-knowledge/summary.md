---
title: "Tóm tắt"
source: content/C9-cryptography/09-zero-knowledge/summary.md
source_hash: "0805d5ee"
translator: agent
reviewed_by: ""
---

- Một chứng minh tương tác có tính đầy đủ, và mọi bên chứng minh, kể cả khi thời gian không bị giới hạn, chỉ làm cho một mệnh đề sai qua được với xác suất không vượt quá sai số đúng đắn (@def:zkpf-interactive-proof). Với $k$ vòng nối tiếp nhau, sai số là $\varepsilon^k$.
- Với hai đồ thị không đẳng cấu, bên kiểm chứng giấu một bit trong một bản sao, và bên chứng minh tìm ra bit đó (@prop:zkpf-non-isomorphism).
- Một chứng minh không tiết lộ tri thức nếu một bộ mô phỏng, là thuật toán không có nhân chứng, làm ra được khung nhìn của mỗi bên kiểm chứng hiệu quả, theo nghĩa hoàn hảo, thống kê hoặc tính toán (@def:zkpf-zero-knowledge).
- Chứng minh cho đẳng cấu đồ thị không tiết lộ tri thức hoàn hảo. Bộ mô phỏng của nó đoán câu thách đấu và thử lại khi đoán sai, trung bình 2 lần thử cho một vòng (@alg:zkpf-isomorphism, @thm:zkpf-graph-isomorphism).
- Một lược đồ cam kết che giấu thông điệp và ràng buộc bên cam kết với thông điệp đó (@def:zkpf-commitment). Chiếc hộp $g^m h^r$ của Pedersen che giấu hoàn hảo và ràng buộc nếu bài toán lôgarit rời rạc là khó (@thm:zkpf-pedersen). Chiếc hộp của Naor, lấy từ một bộ sinh, ràng buộc thống kê và che giấu tính toán (@prop:zkpf-naor). Không lược đồ nào vừa che giấu hoàn hảo vừa ràng buộc hoàn hảo (@prop:zkpf-not-both).
- Với các chiếc hộp có tính ràng buộc, một chứng minh cho một cách tô 3 màu có sai số đúng đắn $1 - 1/\lvert E \rvert$ trong một vòng, và chứng minh này không tiết lộ tri thức tính toán (@alg:zkpf-coloring, @thm:zkpf-coloring). Mọi mệnh đề có một phép kiểm tra hiệu quả đều quy dẫn được về bài toán tô 3 màu.
- Một giao thức Sigma có ba lượt, một bộ trích xuất từ hai câu trả lời cho cùng một thông điệp đầu, và một bộ mô phỏng cho bên kiểm chứng trung thực (@def:zkpf-sigma). Giao thức của Schnorr là mẫu hình.
- Với $N$ câu thách đấu, nếu một bên chứng minh qua được với xác suất $\varepsilon$, thì một bộ trích xuất dùng phép tua lại tìm ra nhân chứng với xác suất ít nhất là $\varepsilon^2 - \varepsilon/N$ (@def:zkpf-knowledge, @thm:zkpf-knowledge).
- Khi dùng chung một số dùng một lần và một câu thách đấu cho hai cơ sở, ta chứng minh được rằng hai lôgarit bằng nhau (@eq:zkpf-dleq). Tách câu thách đấu thành $e_0 + e_1 = e$ chứng minh rằng một trong hai mệnh đề là đúng, và che giấu đó là mệnh đề nào (@alg:zkpf-or, @prop:zkpf-or).
- Phép biến đổi Fiat-Shamir đặt $e = H(x, a)$ (@eq:zkpf-fiat-shamir). Trong mô hình tiên tri ngẫu nhiên, phép biến đổi này cho một chứng minh không tương tác với sai số đúng đắn $(Q + 1)/2^\ell$ (@def:zkpf-nizk, @thm:zkpf-fiat-shamir). Hàm băm phải nhận mệnh đề và mọi dữ liệu công khai, nếu không thì một mệnh đề sai sẽ qua được (@ex:zkpf-weak-fs).
- Một chiếc hộp ElGamal của một lá phiếu, cùng một chứng minh rằng lá phiếu là 0 hoặc 1, có thể được bất kỳ ai kiểm tra, và tích của các chiếc hộp chứa tổng các lá phiếu (@eq:zkpf-vote, @prop:zkpf-vote).
- Một đa thức khác $0$ có bậc $d$ bằng 0 tại một điểm có phân phối đều của $S^m$ với xác suất không vượt quá $d/\lvert S \rvert$ (@lem:zkpf-schwartz-zippel).
- Lập luận tích trong gập hai vectơ độ dài $n$ trong $\log_2 n$ vòng và gửi $2 \log_2 n$ phần tử nhóm (@eq:zkpf-fold, @alg:zkpf-inner-product, @thm:zkpf-inner-product).
- Một cặp ghép chuyển một tích lên số mũ (@eq:zkpf-pairing). Cam kết của Kate, Zaverucha và Goldberg là một điểm $f(s)P$, và một giá trị mở tại $z$ là một điểm $q(s)P$ với $f - f(z) = (X - z) q$ (@eq:zkpf-kzg). Cam kết này ràng buộc dưới giả thiết Diffie-Hellman mạnh bậc $d$ (@prop:zkpf-kzg).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{P}$, $\mathcal{V}$ | bên chứng minh trung thực và bên kiểm chứng trung thực | @sec:zkpf-opening |
| $\mathcal{P}^*$, $\mathcal{V}^*$ | một bên chứng minh hoặc một bên kiểm chứng có thể gian lận | @sec:zkpf-opening |
| $\langle \mathcal{P}, \mathcal{V} \rangle(x)$ | đầu ra của $\mathcal{V}$ sau một lần chạy với $\mathcal{P}$ trên đầu vào $x$ | @sec:zkpf-opening |
| $L$, $R$ | một tập các mệnh đề đúng, và một quan hệ giữa các mệnh đề và các nhân chứng | @sec:zkpf-opening |
| $\varepsilon$ | sai số đúng đắn | @sec:zkpf-opening |
| $\pi(G)$ | đồ thị có các đỉnh của $G$ được đổi tên bởi hoán vị $\pi$ | @sec:zkpf-opening |
| $\mathrm{View}_{\mathcal{V}^*}(x, w, z)$ | đầu vào, lời khuyên, các lựa chọn ngẫu nhiên và các thông điệp nhận được của $\mathcal{V}^*$ | @sec:zkpf-simulator |
| $\mathcal{S}$ | một bộ mô phỏng | @sec:zkpf-simulator |
| $\mathrm{Com}_{pk}(m; r)$ | chiếc hộp của thông điệp $m$ với xâu ngẫu nhiên $r$ | @sec:zkpf-commitments |
| $G : \{0, 1\}^n \to \{0, 1\}^{3n}$ | một bộ sinh giả ngẫu nhiên | @sec:zkpf-commitments |
| $\chi$ | một cách tô 3 màu của một đồ thị | @sec:zkpf-coloring |
| $\tau$ | một phép đổi tên ba màu | @sec:zkpf-coloring |
| $(a, e, z)$ | một bản ghi của một giao thức Sigma: thông điệp đầu, câu thách đấu, câu trả lời | @sec:zkpf-sigma |
| $\mathcal{E}$, $\mathcal{K}$ | bộ trích xuất từ hai bản ghi, và bộ trích xuất tri thức | @sec:zkpf-sigma |
| $H(x, a)$ | giá trị băm thay cho câu thách đấu | @sec:zkpf-fiat-shamir |
| $Q$ | số truy vấn tới $H$ | @sec:zkpf-fiat-shamir |
| $Q_P$ | số chứng minh được yêu cầu | @sec:zkpf-fiat-shamir |
| $\langle \mathbf{a}, \mathbf{b} \rangle$ | tích trong $\sum_i a_i b_i$ của hai vectơ | @sec:zkpf-short |
| $\mathbf{g}^{\mathbf{a}}$ | tích $g_1^{a_1} \cdots g_n^{a_n}$ | @sec:zkpf-short |
| $\hat{e}$ | một cặp ghép với $\hat{e}(aP, bP) = \hat{e}(P, P)^{ab}$ | @sec:zkpf-kzg |
| $s$ | điểm bí mật của bước thiết lập, phải bị hủy | @sec:zkpf-kzg |
