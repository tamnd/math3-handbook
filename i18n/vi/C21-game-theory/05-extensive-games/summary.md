---
title: "Tóm tắt"
source: content/C21-game-theory/05-extensive-games/summary.md
source_hash: "c0068306"
translator: agent
reviewed_by: ""
---

- Một trò chơi dạng mở rộng là một cây các lịch sử, với một người chơi hoặc may rủi tại mỗi nút và các lợi ích tại các lịch sử kết thúc (@def:exgm-extensive-game). Một chiến lược thuần là một kế hoạch đầy đủ, và số chiến lược thuần của một người chơi là tích của các số nước đi tại các lịch sử mà cô đi (@prop:exgm-strategic-form).
- Một bộ chiến lược là hoàn hảo trò chơi con nếu nó là một cân bằng Nash trong mọi trò chơi con (@def:exgm-subgame-perfect). Một số cân bằng Nash dựa trên các lời đe dọa mà người chơi sẽ không thực hiện, như trong trò chơi gia nhập (@sec:exgm-opening).
- Mọi trò chơi hữu hạn có thông tin hoàn hảo đều có một cân bằng hoàn hảo trò chơi con trong các chiến lược thuần, và các cân bằng hoàn hảo trò chơi con là các bộ chiến lược quy nạp lùi; khi không có may rủi và các lợi ích là đơn ánh, cân bằng này là duy nhất (@thm:exgm-zermelo).
- Lấy một trò chơi hữu hạn, hoặc một trò chơi không có may rủi và liên tục tại vô cùng. Trong trò chơi đó, một bộ chiến lược là hoàn hảo trò chơi con khi và chỉ khi không người chơi nào được lợi khi chỉ đổi nước đi của cô tại một lịch sử (@prop:exgm-one-shot). Điều kiện tại vô cùng là cần thiết (@exr:exgm-never-stop).
- Trong trò chơi con rết và trò chơi tối hậu thư, quy nạp lùi cho các câu trả lời sắc nét (@ex:exgm-centipede, @ex:exgm-ultimatum). Trong trò chơi con rết, nó kết thúc ván ở nước đi đầu tiên, nhưng trong các thí nghiệm hầu như không ai lấy ngay (@sec:exgm-paradoxes).
- Các tập thông tin gom các lịch sử mà một người chơi không phân biệt được (@def:exgm-information-set). Khi có nhớ hoàn hảo, các chiến lược hỗn hợp và các chiến lược hành vi là tương đương (@def:exgm-perfect-recall, @def:exgm-behavior-strategy, @thm:exgm-kuhn). Người lái xe đãng trí cho thấy điều gì không còn đúng khi không có nhớ hoàn hảo (@ex:exgm-absent-minded).
- Các kế hoạch hiện thực hóa mô tả các chiến lược hành vi bằng các ràng buộc tuyến tính có cỡ bằng cỡ của cây (@def:exgm-realization-plan). Một trò chơi tổng bằng không có nhớ hoàn hảo được giải bằng một quy hoạch tuyến tính ở dạng dãy (@prop:exgm-sequence-form); poker của Kuhn có giá trị $-\frac{1}{18}$ (@ex:exgm-kuhn-poker).
- Trong mặc cả bằng đề nghị luân phiên với các hệ số chiết khấu $\delta_1$ và $\delta_2$, có đúng một cân bằng hoàn hảo trò chơi con, và người chơi 1 nhận $(1 - \delta_2)/(1 - \delta_1 \delta_2)$ ngay (@thm:exgm-rubinstein). Khi các kỳ ngắn đi, cách chia tiến tới một nghiệm mặc cả Nash (@prop:exgm-brw).
- Các cân bằng hoàn hảo là các phản ứng tốt nhất với các sai lầm nhỏ của những người khác. Chúng tồn tại, chúng là các cân bằng Nash, và chúng không dùng các chiến lược bị trội yếu (@def:exgm-perfect-equilibrium, @thm:exgm-perfect-exists). Trong các trò chơi dạng mở rộng, người ta áp dụng chúng cho dạng tác nhân (@ex:exgm-agent-form).
- Một cân bằng tuần tự là một bộ đánh giá gồm các chiến lược và các niềm tin, có tính hợp lý tuần tự và tính nhất quán (@def:exgm-sequential-equilibrium). Nó thử các nước đi tại các tập thông tin không được đi đến.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H$, $Z$ | các lịch sử và các lịch sử kết thúc của một trò chơi dạng mở rộng | @sec:exgm-trees |
| $A(h)$ | tập các nước đi sau lịch sử $h$ | @sec:exgm-trees |
| $P(h)$ | người chơi đi sau $h$, hoặc may rủi $c$ | @sec:exgm-trees |
| $H_i$ | các lịch sử mà sau đó người chơi $i$ đi | @sec:exgm-trees |
| $p_c(a \mid h)$, $p_c(z)$ | xác suất của một nước đi may rủi, và tích của các xác suất này dọc theo $z$ | @sec:exgm-trees |
| $\mathbb{P}_s(z)$ | xác suất để bộ chiến lược $s$ đi đến $z$ | @sec:exgm-trees |
| $G(\Gamma)$ | dạng chiến lược của trò chơi dạng mở rộng $\Gamma$ | @sec:exgm-trees |
| $\Gamma(h)$ | trò chơi con bắt đầu tại lịch sử $h$ | @sec:exgm-backward |
| $s \vert_h$ | bộ chiến lược mà $s$ cho trong $\Gamma(h)$ | @sec:exgm-backward |
| $v^s(h)$ | vectơ các lợi ích kỳ vọng của $s \vert_h$ trong $\Gamma(h)$ | @sec:exgm-backward |
| $w_i(T)$ | thay đổi lớn nhất của $u_i$ giữa các ván trùng nhau trong $T$ nước đi | @sec:exgm-backward |
| $\mathcal{I}_i$ | các tập thông tin của người chơi $i$ | @sec:exgm-information |
| $A(I)$ | tập các nước đi tại tập thông tin $I$ | @sec:exgm-information |
| $X_i(h)$, $X_i(I)$ | kinh nghiệm của người chơi $i$ tại một lịch sử hoặc một tập thông tin | @sec:exgm-information |
| $\beta_i$ | một chiến lược hành vi của người chơi $i$ | @sec:exgm-information |
| $\rho_i(\tau_i, z)$ | xác suất hiện thực hóa của $z$ đối với chiến lược $\tau_i$ | @sec:exgm-information |
| $Q_i$ | các dãy của người chơi $i$ | @sec:exgm-sequence-form |
| $E$, $e$ | ma trận ràng buộc và vế phải cho các kế hoạch hiện thực hóa của người chơi 1 | @sec:exgm-sequence-form |
| $F$, $f$ | ma trận ràng buộc và vế phải cho các kế hoạch hiện thực hóa của người chơi 2 | @sec:exgm-sequence-form |
| $A$ | ma trận lợi ích của dạng dãy, với các phần tử $A(\sigma, \tau)$ | @sec:exgm-sequence-form |
| $\delta_i$ | hệ số chiết khấu của người chơi $i$ | @sec:exgm-bargaining |
| $x_i^*$ | phần cân bằng của người chơi $i$ khi cô đề nghị trước | @sec:exgm-bargaining |
| $M_i$, $m_i$ | cận trên đúng và cận dưới đúng của các lợi ích cân bằng của người chơi $i$ | @sec:exgm-bargaining |
| $(\beta, \mu)$ | một bộ đánh giá: một bộ các chiến lược hành vi và các niềm tin | @sec:exgm-perfect |
| $\mathbb{P}_\beta(z \mid h)$ | xác suất đi đến $z$ từ $h$ theo $\beta$ | @sec:exgm-perfect |
