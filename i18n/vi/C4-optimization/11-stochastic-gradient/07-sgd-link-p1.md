---
title: "Liên hệ: SGD và các kỳ vọng của P1"
source: content/C4-optimization/11-stochastic-gradient/07-sgd-link-p1.md
source_hash: "1c4caedb"
translator: agent
reviewed_by: ""
---

Chương này tính các trung bình của nó như những tổng hữu hạn trên các dãy chỉ số. Mục này phát biểu lại các lập luận đó bằng ngôn ngữ của P1. Các chương sau không phụ thuộc vào mục này.

## Trung bình có điều kiện và các luật số lớn {#sec:sgd-link-expectation link=P1}

*Chỉ số cuối.* Điểm lặp $x_k$ là một hàm của các chỉ số $i_0, \dots, i_{k-1}$, và chỉ số $i_k$ độc lập với chúng. Vậy [[conditional-expectation|kỳ vọng có điều kiện]] (@def:conditional-expectation) của gradient ngẫu nhiên khi biết $x_k$ là gradient đầy đủ:
$$ \mathbb{E} \big[ \nabla f_{i_k}(x_k) \,\big|\, i_0, \dots, i_{k-1} \big] = \nabla f(x_k) . $$ {#eq:sgd-conditional}
Tổng theo chỉ số cuối trong @eq:sgd-last-index chính là trung bình có điều kiện này, và việc lấy trung bình theo các chỉ số còn lại tiếp theo đó là quy tắc tháp (@thm:tower-rule): trung bình của một trung bình có điều kiện là trung bình. Mọi chứng minh về tốc độ đều dùng hai bước này.

*Ví dụ trung bình và các luật số lớn.* Với các bước $1/(k + 1)$, điểm lặp $x_k$ trên ví dụ trung bình là [[sample-mean|trung bình mẫu]] của $k$ [[independent-random-variables|biến ngẫu nhiên độc lập]] $a_{i_0}, \dots, a_{i_{k-1}}$. Mỗi biến có trung bình $\bar a$ và [[variance|phương sai]] $\sigma^2$ (@def:variance). Công thức $\sigma^2/k$ của @prop:sgd-mean-example là phương sai của một tổng (@thm:variance-of-sum) cho các số hạng độc lập, khi các hiệp phương sai bằng $0$. Bất đẳng thức Chebyshev (@thm:chebyshev-inequality) khi đó cho
$$ \mathbb{P} \big( \lvert x_k - \bar a \rvert \ge t \big) \le \frac{\sigma^2}{k t^2} \qquad \text{for each } t > 0 , $$
và đây là chứng minh của luật yếu số lớn (@thm:weak-law) trong trường hợp này. Luật mạnh (@thm:strong-law) nói nhiều hơn: $x_k \to \bar a$ với xác suất $1$. Vậy SGD với các bước $1/(k + 1)$ hội tụ trên ví dụ trung bình với hầu như mọi lần chạy, chứ không chỉ theo trung bình. Một cỡ bước hằng không hội tụ theo nghĩa này: theo @eq:sgd-mean-floor sai số trung bình dần tới $F > 0$, và điểm lặp tiếp tục di chuyển.

*Các lô nhỏ và việc lấy mẫu.* Gradient lô nhỏ @eq:sgd-minibatch là trung bình mẫu của $b$ gradient ngẫu nhiên. Khi lấy mẫu có hoàn lại, chúng độc lập, và phương sai $\sigma^2/b$ của @eq:sgd-minibatch-variance lại là phương sai của một tổng. Khi lấy mẫu không hoàn lại, chúng phụ thuộc nhau, với hiệp phương sai âm $-\sigma^2/(n - 1)$ cho mỗi cặp. Thừa số $(n - b)/(n - 1)$ của @eq:sgd-minibatch-without là hệ số hiệu chỉnh cho tổng thể hữu hạn trong lý thuyết chọn mẫu. Theo ngôn ngữ của P2, các gradient này là các ước lượng không chệch của $\nabla f(x)$ với các phương sai khác nhau.

*Hội tụ hầu chắc chắn.* Với một hàm $f$ lồi tổng quát, các cận của @sec:sgd-rates đúng theo trung bình. Dạng hầu chắc chắn cần đến martingale, mà P3 trình bày. Đặt $E_k = \lVert x_k - x^* \rVert^2$. Giả sử dạng có điều kiện $\mathbb{E} [ \lVert g_k \rVert^2 \mid i_0, \dots, i_{k-1} ] \le G^2$ của @eq:sgd-bounded. Khi đó chứng minh của @eq:sgd-one-step, với trung bình có điều kiện thay cho trung bình, cho
$$ \mathbb{E} \big[ E_{k+1} \,\big|\, i_0, \dots, i_{k-1} \big] \le E_k - 2\alpha_k \big( f(x_k) - f^* \big) + \alpha_k^2 G^2 . $$
Một dãy loại này được gọi là một dãy gần martingale trên. Một định lý của H. Robbins và D. Siegmund (1971) nói rằng: nếu $\sum \alpha_k^2 < \infty$, thì với xác suất $1$ số $E_k$ có giới hạn và $\sum_k \alpha_k (f(x_k) - f^*) < \infty$. Cùng với $\sum \alpha_k = \infty$, điều này buộc $f(x_k) - f^*$ có giới hạn dưới bằng $0$. Đây là hai điều kiện Robbins-Monro của @def:sgd-robbins-monro, và với nhiều công sức hơn ta chứng minh được rằng $x_k$ hội tụ tới một điểm cực tiểu với xác suất $1$.
