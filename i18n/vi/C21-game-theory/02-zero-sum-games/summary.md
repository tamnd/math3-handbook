---
title: "Tóm tắt"
source: content/C21-game-theory/02-zero-sum-games/summary.md
source_hash: "66a3cdad"
translator: agent
reviewed_by: ""
---

- Một trò chơi tổng bằng không có một giá trị dưới $\underline{v}$ và một giá trị trên $\overline{v}$, và luôn có $\underline{v} \le \overline{v}$ (@def:zsum-lower-upper-value). Một điểm yên ngựa tồn tại khi và chỉ khi trò chơi có giá trị và cả hai người chơi đều có chiến lược tối ưu, và các điểm yên ngựa lập thành tích $X^* \times Y^*$ (@prop:zsum-saddle).
- Mọi trò chơi ma trận đều có giá trị trong các chiến lược hỗn hợp, và cả hai người chơi đều có chiến lược tối ưu (@thm:zsum-minimax). Chứng minh tách gốc tọa độ khỏi một tập lồi đóng, không dùng quy hoạch tuyến tính.
- Các chiến lược tối ưu lập thành các đa diện lồi. Trước một chiến lược tối ưu của một người chơi, mọi chiến lược thuần trong giá của một chiến lược tối ưu của người kia cho đúng bằng giá trị, và các chiến lược san bằng tại cùng một số là tối ưu (@prop:zsum-equalizer). Một trò chơi với $A^{\mathsf T} = -A$ có giá trị $0$ (@prop:zsum-symmetric). Các trò chơi có hai hàng được giải bằng bao dưới của các đường thẳng (@sec:zsum-solving).
- Định lý Sion cho đẳng thức minimax với một tập lồi compact $X$, một tập lồi $Y$ và một lợi ích nửa liên tục trên và tựa lõm theo $x$, nửa liên tục dưới và tựa lồi theo $y$ (@thm:zsum-sion).
- Một trò chơi liên tục trên hình vuông có giá trị và có các phân phối tối ưu, và các trò chơi lưới tiến dần đến giá trị đó (@thm:zsum-square-minimax). Trên một tập không compact, hai giá trị có thể khác nhau, như trong trò chơi của Wald (@prop:zsum-wald).
- Giá trị của một trò chơi ma trận là $1$-Lipschitz theo các phần tử của ma trận (@prop:zsum-value-lipschitz). Trong một trò chơi ngẫu nhiên có chiết khấu, toán tử Shapley là một ánh xạ co, điểm bất động của nó cho các giá trị, và các chiến lược dừng là tối ưu (@thm:zsum-shapley-stochastic).
- Trong chơi giả tưởng, các lợi ích của các hỗn hợp thực nghiệm hội tụ đến giá trị (@prop:zsum-robinson), nhưng tốc độ có thể chậm đến $t^{-1/n}$ khi các lựa chọn ngang nhau bị phân xử một cách tồi (@sec:zsum-next).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\underline{v}$, $\overline{v}$ | giá trị dưới và giá trị trên của một trò chơi tổng bằng không | @sec:zsum-saddle |
| $X^*$ | các chiến lược tối ưu của người chơi 1; $Y^*$ là tập đó của người chơi 2 | @sec:zsum-saddle |
| $\mathrm{val}(A)$ | giá trị của trò chơi hỗn hợp của ma trận $A$ | @sec:zsum-minimax |
| $U(\mu, \nu)$, $G_\mu$, $H_\nu$ | lợi ích của hai phân phối trên $[0, 1]$, và phần mà một phân phối nhận được trước các chiến lược thuần | @sec:zsum-square |
| $\omega$, $A_k$ | môđun liên tục của $u$, và trò chơi lưới có độ mịn $k$ | @sec:zsum-square |
| $\Psi$, $w^*$ | toán tử Shapley và điểm bất động của nó | @sec:zsum-stochastic |
| $f_A(t)$ | khoảng cách của các hỗn hợp thực nghiệm $x(t)$ và $y(t)$ của chơi giả tưởng sau $t$ bước | @sec:zsum-next |
