---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/12-convolution-theorem/summary.md
source_hash: "98e26b4d"
translator: agent
reviewed_by: ""
---

- Trong giới hạn, ước lượng Hodges tốt hơn trung bình mẫu tại một điểm, nhưng rủi ro lớn nhất của nó ít nhất bằng $\frac12(\sqrt n + 1)$ lần rủi ro lớn nhất của trung bình mẫu (@prop:cvlm-hodges).
- Một ước lượng là chính quy nếu sai số đã nhân với $\sqrt n$ của nó có cùng một phân phối giới hạn dưới mọi $\theta_0 + h/\sqrt n$ (@def:cvlm-regular). Một ước lượng tuyến tính tiệm cận là chính quy khi và chỉ khi $E_{\theta_0} [a \, s^{\mathsf T}] = \dot\psi$ (@prop:cvlm-linear-regular).
- Phân phối giới hạn của một ước lượng chính quy là $N(0, \Sigma) * M$ với $\Sigma = \dot\psi I^{-1} \dot\psi^{\mathsf T}$ (@thm:cvlm-convolution). Vậy hiệp phương sai của phân phối này ít nhất bằng $\Sigma$ (@cor:cvlm-covariance).
- Nhiễu độc lập không bao giờ làm giảm kỳ vọng của một hàm tổn thất hình bát của một vectơ chuẩn có kỳ vọng $0$ (@lem:cvlm-anderson). Chứng minh dùng một bất đẳng thức tích phân (@lem:cvlm-prekopa-leindler).
- Với một quan sát từ $N(h, I^{-1})$, rủi ro minimax là $E \, \ell(Z)$ với $Z \sim N(0, \Sigma)$ (@thm:cvlm-gaussian-minimax).
- Với mọi dãy ước lượng, rủi ro giới hạn lớn nhất ở gần $\theta_0$ ít nhất bằng $E \, \ell(Z)$ (@thm:cvlm-minimax).
- Một ước lượng hiệu quả tiệm cận khi và chỉ khi nó tuyến tính tiệm cận với $a = \dot\psi I^{-1} s$ (@thm:cvlm-best-regular). Dưới các điều kiện cổ điển, một không điểm vững của phương trình hợp lý là một ước lượng như vậy (@thm:cvlm-mle-efficient).
- Một rủi ro tiến tới $0$ tại một điểm có một cái giá không bị chặn ở gần điểm đó (@prop:cvlm-price).
- Đối với kỳ vọng của một phân phối có dạng chưa biết, cận là phương sai (@thm:cvlm-mean).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_n$ | $\sqrt n \, (T_n - \psi(\theta_0))$ | @sec:cvlm-regular |
| $E_{n,h}$ | kỳ vọng dưới $\theta_0 + h/\sqrt n$ | @sec:cvlm-regular |
| $\Sigma$ | $\dot\psi I^{-1} \dot\psi^{\mathsf T}$ | @sec:cvlm-convolution |
| $L_1 * L_2$ | tích chập của hai phân phối | @sec:cvlm-convolution |
| $V_\tau$ | hiệp phương sai của phân phối hậu nghiệm | @sec:cvlm-gaussian-minimax |
| $\Lambda(h)$ | giới hạn của các tỉ số hợp lý của $h$ đối với $0$ | @sec:cvlm-local-minimax |
| $\ell_\varepsilon$ | bao dưới của $\ell$ | @sec:cvlm-local-minimax |
| $\tilde s_1$ | hàm điểm hiệu quả | @sec:cvlm-efficient |
| $P_{t,g}$ | phân phối $(1 + tg) \, dP$ | @sec:cvlm-beyond |
