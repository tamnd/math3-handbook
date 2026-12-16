---
title: Tóm tắt
source: content/N3-real-analysis/13-lebesgue/summary.md
source_hash: "605dd40e"
translator: agent
reviewed_by: ""
---

- Một tập có độ đo không khi đếm được các khoảng mở có tổng độ dài nhỏ tùy ý phủ được nó (@def:leb-measure-zero). Hợp đếm được của các tập như vậy có độ đo không (@prop:leb-countable-union), nên các tập đếm được có độ đo không, và tập Cantor cũng vậy (@ex:leb-cantor-null). Nhờ tính compact, một khoảng $[a, b]$ không có độ đo không (@thm:leb-interval-not-null).
- Dao độ $\omega_f(x)$ là giới hạn của các dao độ của $f$ trên các khoảng nhỏ quanh $x$ (@def:leb-oscillation). Nó bằng $0$ đúng tại các điểm liên tục (@prop:leb-oscillation-continuity), và các tập $D_\varepsilon$ nơi nó ít nhất bằng $\varepsilon$ là đóng (@prop:leb-oscillation-closed).
- Tiêu chuẩn Lebesgue: một hàm bị chặn trên $[a, b]$ khả tích Riemann khi và chỉ khi tập các điểm gián đoạn của nó có độ đo không (@thm:leb-criterion). Tương đương, tổng độ dài của các ô mà dao độ ít nhất bằng $\varepsilon$ tiến tới $0$ (@prop:leb-bad-length, @alg:leb-bad-intervals).
- Tổng, tích, giá trị tuyệt đối và hàm liên tục của các hàm khả tích là khả tích (@prop:leb-compositions). Các hàm đơn điệu và hàm Thomae khả tích. Tập Cantor béo đóng, không chứa khoảng nào và không có độ đo không, nên hàm chỉ tiêu của nó không khả tích (@prop:leb-fat-cantor). Hàm Volterra có một đạo hàm bị chặn không khả tích (@rem:leb-volterra).
- Một tính chất đúng hầu khắp nơi khi nó chỉ sai trên một tập có độ đo không (@def:leb-almost-everywhere). Một hàm khả tích bằng $0$ hầu khắp nơi có tích phân $0$ (@prop:leb-ae-zero-integral). Các hàm bậc thang trên một khoảng (@def:leb-step-function) và các hàm khả tích Riemann không đầy đủ đối với khoảng cách $d_1(f, g) = \int |f - g|$ (@prop:leb-l1-not-complete).
- Các dãy giảm của hàm bậc thang có giới hạn $0$ hầu khắp nơi có tích phân tiến tới $0$, và các dãy tăng có tích phân bị chặn hội tụ hầu khắp nơi (@thm:leb-monotone-lemmas). Giới hạn của chúng là các hàm trên (@def:leb-upper-function), có tích phân được định nghĩa tốt (@thm:leb-well-defined). Hiệu của các hàm trên là các hàm khả tích Lebesgue, với tích phân Lebesgue (@def:leb-integrable, @def:leb-integral).
- Mỗi hàm khả tích Riemann là khả tích Lebesgue, với cùng tích phân (@thm:leb-riemann-agree). Tích phân mới cũng xử lý được $x^{-1/2}$ trên $[0, 1]$, với tích phân $2$ (@ex:leb-unbounded), và hàm chỉ tiêu của tập Cantor béo, với tích phân $\frac12$.
- Được phát biểu cho N6: các định lý hội tụ đơn điệu và hội tụ bị chặn (@thm:leb-monotone-convergence, @thm:leb-dominated-convergence), và tính đầy đủ của $L^1$, là bổ sung đầy đủ của các hàm bậc thang (@thm:leb-l1-complete). Độ đo Lebesgue của một tập là tích phân của hàm chỉ tiêu của nó.
