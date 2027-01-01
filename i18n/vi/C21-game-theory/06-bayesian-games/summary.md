---
title: "Tóm tắt"
source: content/C21-game-theory/06-bayesian-games/summary.md
source_hash: "d62b2159"
translator: agent
reviewed_by: ""
---

- Một trò chơi Bayes hữu hạn cho mỗi người chơi một tập các kiểu và một lợi ích phụ thuộc vào các hành động và các kiểu, cùng với một tiên nghiệm chung $p$ trên các bộ kiểu. Một kiểu tin vào phân phối có điều kiện @eq:bayg-belief của các kiểu khác (@def:bayg-bayesian-game). Một chiến lược cho mỗi kiểu một hành động hỗn hợp.
- Một cân bằng Bayes-Nash là một cân bằng Nash đối với các lợi ích tiên nghiệm (@def:bayg-bayes-nash-equilibrium). Một cách tương đương, mọi kiểu có xác suất dương đều phản ứng tốt nhất với niềm tin của mình (@prop:bayg-interim). Qua dạng tác nhân, định lý Nash cho mọi trò chơi Bayes hữu hạn một cân bằng (@prop:bayg-existence). Dạng tiên nghiệm là một trò chơi dạng chiến lược, mà phép liệt kê giá giải được trong các trường hợp nhỏ (@ex:bayg-two-types).
- Với các phân hoạch của một tập hữu hạn các trạng thái, các toán tử tri thức $K_i$ và phân hoạch thô chung mô tả điều mà những người chơi biết. Một biến cố là tri thức chung tại $\omega$ khi và chỉ khi nó chứa lớp $\mathcal{M}(\omega)$ của phân hoạch thô chung (@def:bayg-knowledge, @prop:bayg-common-knowledge). Với một tiên nghiệm chung, các hậu nghiệm là tri thức chung thì bằng nhau (@thm:bayg-aumann-agreement), và chỉ riêng thông tin riêng không tạo ra giao dịch (@prop:bayg-no-trade). Các hệ phân cấp niềm tin ở mọi bậc có một mô hình dưới dạng các kiểu (@thm:bayg-mertens-zamir).
- Trong đấu giá giá thứ hai với giá trị riêng, việc đặt giá bằng giá trị là trội yếu, dù phân phối của các giá trị là gì (@prop:bayg-second-price).
- Trong đấu giá giá thứ nhất với các giá trị độc lập có mật độ $f$, giá đặt cân bằng đối xứng là $\beta(v) = \mathbb{E}[Y_i \mid Y_i < v]$, trung bình của giá trị khác cao nhất ở dưới $v$. Đó là cân bằng đối xứng duy nhất có giá đặt liên tục, tăng ngặt và khả vi, và hai cuộc đấu giá cho mọi giá trị cùng một khoản trả trung bình và cho người bán cùng một doanh thu kỳ vọng (@thm:bayg-first-price). Với các giá trị đều, $\beta(v) = (n - 1)v/n$, và doanh thu là $(n - 1)/(n + 1)$ (@ex:bayg-first-price-uniform).
- Trong trò khớp đồng xu với các cú sốc riêng nhỏ về lợi ích, cân bằng duy nhất dùng các chiến lược ngưỡng, và phân phối của lối chơi thuần dần tới cân bằng hỗn hợp (@prop:bayg-purified-pennies). Định lý của Harsanyi nói rằng điều này xảy ra "hầu như luôn luôn" (@thm:bayg-harsanyi-purification).
- Trong trò chơi đầu tư với các tín hiệu có nhiễu, phép loại bỏ lặp các chiến lược bị trội ngặt chỉ để lại ngưỡng $\frac12$, với mọi độ lớn của nhiễu (@thm:bayg-global-games). Đây là cân bằng trội về rủi ro, phù hợp với định lý của Carlsson và van Damme cho các trò chơi có hai người chơi và hai hành động (@prop:bayg-carlsson-van-damme).
- Trong một trò chơi phát tín hiệu, người gửi đi trước, và một cân bằng Bayes hoàn hảo đòi hỏi các phản ứng tốt nhất của mọi kiểu và sau mọi thông điệp, với các niềm tin từ quy tắc Bayes trên đường đi (@def:bayg-signaling-game, @def:bayg-perfect-bayesian-equilibrium). Thị trường lao động có các cân bằng tách với $e_2 \in [1, 2]$ và các cân bằng gộp với $e_p \in [0, \frac12]$ (@prop:bayg-spence); tiêu chuẩn trực giác chỉ giữ lại cân bằng tách với $e_2 = 1$ (@prop:bayg-intuitive).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_i$ | tập các kiểu của người chơi $i$ | @sec:bayg-games |
| $p$ | tiên nghiệm chung trên các bộ kiểu | @sec:bayg-games |
| $p(t_{-i} \mid t_i)$ | niềm tin của kiểu $t_i$ về các kiểu của những người khác | @sec:bayg-games |
| $U_i(\sigma)$ | lợi ích tiên nghiệm của người chơi $i$ | @sec:bayg-games |
| $V_i(\alpha, \sigma_{-i} \mid t_i)$ | lợi ích trung gian của kiểu $t_i$ | @sec:bayg-games |
| $\Pi_i$, $\Pi_i(\omega)$ | phân hoạch của người chơi $i$ và ô của nó chứa $\omega$ | @sec:bayg-knowledge |
| $K_i(E)$, $K(E)$ | biến cố người chơi $i$ biết $E$, và biến cố mọi người đều biết $E$ | @sec:bayg-knowledge |
| $\mathcal{M}(\omega)$ | lớp của phân hoạch thô chung chứa $\omega$ | @sec:bayg-knowledge |
| $F$, $G$ | hàm phân phối của một giá trị, và $G = F^{n - 1}$ | @sec:bayg-second-price |
| $Y_i$ | giá trị cao nhất của những người đấu giá khác $i$ | @sec:bayg-second-price |
| $V_{(2)}$ | giá trị cao thứ hai | @sec:bayg-second-price |
| $\beta$ | hàm đặt giá của một cân bằng đối xứng | @sec:bayg-first-price |
| $c_1$, $c_2$ | các ngưỡng trong trò khớp đồng xu với các cú sốc | @sec:bayg-purification |
| $h(x, k)$, $b(k)$ | phần lợi thêm của đầu tư khi đối đầu với ngưỡng $k$, và không điểm của nó | @sec:bayg-global-games |
| $\mu(t \mid m)$ | niềm tin của người nhận về kiểu sau thông điệp $m$ | @sec:bayg-signaling |
