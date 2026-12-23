---
title: "Các định lý ergodic trung bình và từng điểm"
source: content/N16-ergodic-theory/03-ergodic-theorems/index.md
source_hash: "33c5dd08"
translator: agent
reviewed_by: ""
---

Hãy viết một số nằm giữa $0$ và $1$ trong cơ số $2$ rồi đếm. Trong $N$ chữ số đầu tiên, tỉ lệ các chữ số bằng $1$ là bao nhiêu? Với $\frac13 = 0.010101\ldots$ tỉ lệ này dần tới $\frac12$, còn với $\frac17 = 0.001001\ldots$ nó dần tới $\frac13$. @fig:bkh-opening cho thấy thêm hai số nữa. Với các chữ số của $\sqrt2 - 1$, tỉ lệ dường như ổn định gần $\frac12$. Số thứ tư có các khối gồm toàn số một và các khối gồm toàn số không, với độ dài tăng gấp đôi, và tỉ lệ của nó lên xuống mãi mãi. Trường hợp nào trong số này là trường hợp thường gặp? Nếu bạn chọn ngẫu nhiên một số thì tỉ lệ có giới hạn không, và giới hạn đó là gì?

::: figure fig:bkh-opening {fig=n16-bkh-opening width=0.95}
Tỉ lệ của chữ số $1$ trong $N$ chữ số nhị phân đầu tiên của bốn số, với $N$ tới $10^4$ trên thang lôgarit.
:::

Ánh xạ nhân đôi đọc ra các chữ số, và tỉ lệ là một trung bình dọc theo một quỹ đạo. Vậy đây là câu hỏi về một hệ và một hàm. Các định lý ergodic trả lời câu hỏi này cho mỗi hệ và mỗi hàm khả tích. Với hầu mọi điểm, trung bình có giới hạn, và giới hạn là kỳ vọng có điều kiện theo các tập bất biến. Trong một hệ ergodic, giới hạn này là tích phân, với hầu mọi điểm xuất phát.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh định lý ergodic trung bình cho một toán tử co của một không gian Hilbert, và dùng nó để tìm nhiều lần quay lại lớn;
- chứng minh định lý ergodic cực đại và định lý ergodic từng điểm;
- tìm giới hạn của các trung bình của một hệ không ergodic;
- chứng minh rằng hầu mọi số là chuẩn tắc, và tìm số mũ của ánh xạ logistic;
- chứng minh định lý ergodic dưới cộng tính và áp dụng nó cho tích các ma trận ngẫu nhiên;
- nói các trung bình hội tụ nhanh đến đâu, và với những hàm nào thì tốc độ là $\frac1N$;
- tính các trung bình và một số mũ Lyapunov lớn nhất, và nói những gì các con số không cho thấy.

## Kiến thức cần có

Từ Chương 1 bạn cần các hệ, toán tử $U_T f = f \circ T$ và tính ergodic (@def:mps-system, @def:mps-koopman, @thm:mps-ergodic-forms), và từ Chương 2 các tập syndetic (@def:prc-syndetic). Từ N6 bạn cần các định lý hội tụ (@thm:mct-monotone, @thm:mct-fatou, @thm:mct-dominated). Từ N7 bạn cần phân tích trực giao của một không gian Hilbert (@thm:hilb-decomposition), toán tử liên hợp (@def:sptr-hilbert-adjoint) và các dãy con hội tụ yếu (@prop:wtop-sequential). Từ P3 bạn cần kỳ vọng có điều kiện $\mathbb{E}[f \mid \mathcal{G}]$ và các quy tắc của nó (@thm:cexp-properties).

Trong chương này $(X, \mathcal{B}, \mu, T)$ là một hệ, nên $\mu(X) = 1$. Hệ này không nhất thiết khả nghịch, chuẩn hay ergodic. Ta nói rõ ở chỗ nào một mệnh đề cần thêm điều kiện. Các hàm là thực hoặc phức. Với $f$ phức, kỳ vọng có điều kiện được lấy cho phần thực và phần ảo.
