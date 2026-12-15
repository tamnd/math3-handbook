---
title: Nhìn về phía trước
source: content/P1-probability/09-generating-functions-and-transforms/06-gf-forward.md
source_hash: "55ca40eb"
translator: agent
reviewed_by: ""
---

Hàm sinh mômen cũng chặn các đuôi của một phân phối. Cho $t > 0$. Biến cố $\{X \ge a\}$ chính là biến cố $\{e^{tX} \ge e^{ta}\}$, và @thm:markov-inequality áp dụng cho biến dương $e^{tX}$ cho
$$ \mathbb{P}(X \ge a) \le e^{-ta} M_X(t) , \qquad t > 0 . $$
Cận này đúng với mọi $t > 0$, nên ta có thể chọn $t$ làm cho nó nhỏ nhất. Đây là cận Chernoff, và Chương 10 nghiên cứu nó.

::: example ex:gf-chernoff (Ví dụ: một đuôi của phân phối nhị thức)
Cho $X \sim \operatorname{Bin}(100, \frac12)$, số lần mặt ngửa trong 100 lần tung một đồng xu cân đối, và lấy $a = 75$. Ở đây $M_X(t) = \big( \frac{1 + e^t}{2} \big)^{100}$. Đạo hàm của $\log\big( e^{-75 t} M_X(t) \big)$ bằng không tại nơi $e^t = 3$, và $t$ này cho cận $2^{100} / 3^{75} \approx 2.08 \times 10^{-6}$. Để so sánh, @thm:chebyshev-inequality cho $\mathbb{P}(|X - 50| \ge 25) \le 25 / 25^2 = 0.04$, và giá trị chính xác của $\mathbb{P}(X \ge 75)$ vào khoảng $2.82 \times 10^{-7}$.
:::

Cận Chebyshev chỉ dùng phương sai, và nó giảm như $1/a^2$. Cận Chernoff dùng mọi mômen thông qua hàm sinh mômen, và với phân phối nhị thức nó giảm theo hàm mũ của $a$.

Hàm sinh mômen có một khuyết điểm: nó có thể vô hạn, như với phân phối Cauchy. Tập P3 Chương 6 thay số thực $t$ bằng số ảo $it$ và nghiên cứu $\mathbb{E}[e^{itX}]$, hàm đặc trưng. Vì $|e^{itx}| = 1$, nó hữu hạn với mọi phân phối, nó xác định phân phối, và nó biến tổng của các biến độc lập thành tích. Chương 11 dùng hàm sinh mômen để chứng minh định lý giới hạn trung tâm cho các phân phối có hàm sinh mômen gần 0, và Tập P3 dùng hàm đặc trưng để chứng minh nó cho mọi phân phối có phương sai hữu hạn.

::: check chk:gf-forward
1. Cho $X \sim \operatorname{Poisson}(1)$. Hãy dùng cận với $t = \log 4$ để chứng minh rằng $\mathbb{P}(X \ge 4) \le e^3 / 256 \approx 0.078$.
2. Vì sao không thể dùng cận Chernoff cho phân phối Cauchy?
:::
