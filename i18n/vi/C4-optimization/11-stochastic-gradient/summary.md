---
title: "Tóm tắt"
source: content/C4-optimization/11-stochastic-gradient/summary.md
source_hash: "82d2892d"
translator: agent
reviewed_by: ""
---

- Một tổng hữu hạn $f = \frac1n \sum_i f_i$ có gradient tốn $n$ gradient của các số hạng. Gradient của một số hạng chọn ngẫu nhiên đều là không chệch, với phương sai $\sigma^2(x)$ mà nói chung dương tại $x^*$. Bình phương tối thiểu và hồi quy logistic là các tổng hữu hạn (@def:sgd-finite-sum, @def:sgd-stochastic-gradient, @prop:sgd-unbiased, @def:sgd-logistic-loss, @prop:sgd-logistic-gradient, @prop:sgd-logistic-convex).
- SGD bước theo gradient của một số hạng ngẫu nhiên. Trên trung bình của $n$ số, các bước $1/(k + 1)$ cho sai số $\sigma^2/k$, và một cỡ bước hằng $\alpha$ giảm tuyến tính xuống mức nền $\alpha\sigma^2/(2 - \alpha)$. Các bước thỏa mãn điều kiện Robbins-Monro quên được điểm xuất phát và nhiễu (@def:sgd-method, @alg:sgd-basic, @prop:sgd-mean-example, @def:sgd-robbins-monro).
- Theo trung bình, một bước thỏa mãn bất đẳng thức của phương pháp dưới gradient. Điều này cho $RG/\sqrt{K}$ với $f$ lồi, tốc độ $1/k$ với $f$ lồi mạnh, và một tốc độ tuyến tính xuống tới mức nền $\alpha G^2/(2\mu)$ với một cỡ bước hằng (@prop:sgd-one-step, @thm:sgd-convex-rate, @thm:sgd-strong-rate, @thm:sgd-constant-step).
- Một lô nhỏ cỡ $b$ chia phương sai cho $b$, hoặc hơn một chút khi lấy mẫu không hoàn lại. Lấy trung bình các điểm lặp của một cỡ bước hằng đạt sai số $\sigma^2/k$ trên ví dụ trung bình (@def:sgd-minibatch, @prop:sgd-minibatch-variance, @def:sgd-average).
- SVRG hiệu chỉnh gradient ngẫu nhiên bằng một điểm chụp và gradient đầy đủ tại đó. Nhiễu của nó triệt tiêu tại $x^*$, nên một cỡ bước hằng hội tụ tuyến tính, với chi phí $O((n + \kappa) \log(1/\varepsilon))$ so với $O(n\kappa \log(1/\varepsilon))$ của phương pháp hạ gradient (@def:sgd-svrg, @alg:sgd-svrg, @prop:sgd-svrg-variance, @thm:sgd-svrg-rate, @cor:sgd-total-cost).
- AdaGrad chia bước của mỗi tọa độ cho căn của tổng các bình phương gradient của tọa độ đó. Adam dùng các trung bình có trọng số mũ của các gradient và của bình phương của chúng, và có thể thất bại trên các bài toán lồi (@def:sgd-adagrad, @thm:sgd-adagrad-rate, @def:sgd-adam, @alg:sgd-adam).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f_i$ | số hạng $f_i$ của một tổng hữu hạn $f = \frac1n \sum_i f_i$ | @sec:sgd-finite-sums |
| $\sigma^2(x)$ | phương sai của gradient ngẫu nhiên tại $x$, và $\sigma^2$ là phương sai của các số trong ví dụ trung bình | @sec:sgd-finite-sums |
| $\bar a$ | trung bình của các số $a_1, \dots, a_n$ trong ví dụ trung bình | @sec:sgd-finite-sums |
| $\ell(m)$ | hàm mất mát logistic $\log(1 + e^{-m})$ của lề $m$ | @sec:sgd-finite-sums |
| $L_{\max}$ | hằng số trơn chung của mọi số hạng $f_i$ của một tổng hữu hạn | @sec:sgd-finite-sums |
| $i_k$ | chỉ số ngẫu nhiên của SGD ở bước $k$ | @sec:sgd-method |
| $\alpha_k$ | cỡ bước của SGD ở bước $k$ | @sec:sgd-method |
| $e_0$ | sai số ban đầu $(x_0 - \bar a)^2$ của SGD trên ví dụ trung bình | @sec:sgd-method |
| $F$ | mức nền $\alpha\sigma^2/(2 - \alpha)$ của một cỡ bước hằng trên ví dụ trung bình | @sec:sgd-method |
| $G$ | một cận cho căn trung bình bình phương của các gradient ngẫu nhiên | @sec:sgd-rates |
| $b$ | cỡ của một lô nhỏ | @sec:sgd-minibatch |
| $\bar x_k$ | trung bình của các điểm lặp $x_1, \dots, x_k$ | @sec:sgd-minibatch |
| $\tilde x$ | điểm chụp của SVRG | @sec:sgd-variance-reduction |
| $\eta$ | cỡ bước của SVRG và của AdaGrad | @sec:sgd-variance-reduction |
| $\rho$ | hệ số của SVRG cho một epoch | @sec:sgd-variance-reduction |
| $\kappa$ | tỉ số $L/\mu$ với hằng số $L$ của các số hạng | @sec:sgd-variance-reduction |
| $G_{k,j}$ | tổng bình phương của các thành phần thứ $j$ của $k + 1$ gradient ngẫu nhiên đầu tiên, trong AdaGrad | @sec:sgd-adaptive |
| $m_k$, $v_k$ | các trung bình có trọng số mũ của các gradient và của bình phương của chúng trong Adam | @sec:sgd-adaptive |
| $\beta_1$, $\beta_2$ | các trọng số của các trung bình trong Adam | @sec:sgd-adaptive |
