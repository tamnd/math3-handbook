---
title: "Tóm tắt"
source: content/C6-signal-processing/04-filters/summary.md
source_hash: "b3ebcbed"
translator: agent
reviewed_by: ""
---

- Một yêu cầu nêu một dải thông, một dải chắn, một dải chuyển tiếp và các sai số cho phép (@def:fltr-specification).
- Bộ lọc thông thấp lý tưởng có các hệ số $\frac{\sin \omega_c n}{\pi n}$, không nhân quả và cũng không ổn định (@prop:fltr-ideal). Một bộ lọc nhân quả ổn định không bằng $0$ trên bất kỳ khoảng tần số nào, trừ khi mọi hệ số của nó bằng $0$ (@thm:fltr-causal-gap).
- Bộ lọc lý tưởng bị cắt có phần vọt lố khoảng 9 phần trăm tại bước nhảy, với mọi số hệ số (@ex:fltr-gibbs).
- Các hệ số đối xứng và phản đối xứng làm trễ mọi tần số $\frac M2$. Biên độ của loại I là một đa thức theo $\cos \omega$. Các loại II, III và IV có các không điểm bắt buộc lần lượt tại $\pi$, tại $0$ và $\pi$, và tại $0$ (@prop:fltr-four-types).
- Một cửa sổ làm nhòe đáp ứng lý tưởng (@prop:fltr-window). Quy tắc của Kaiser chọn cửa sổ và độ dài (@alg:fltr-kaiser).
- Sai số bình phương trung bình có trọng số nhỏ nhất đến từ một hệ tuyến tính (@prop:fltr-least-squares). Với trọng số như nhau ở mọi nơi, nó cho bộ lọc lý tưởng bị cắt.
- Sai số lớn nhất nhỏ nhất đạt được đúng khi sai số có trọng số luân phiên tại $r + 1$ điểm (@thm:fltr-alternation). Mọi sai số luân phiên đều cho một cận dưới (@prop:fltr-lower-bound), và phương pháp trao đổi tìm bộ lọc tốt nhất trên một lưới (@alg:fltr-exchange).
- Với các dải của ta và 60 dB, ba phương pháp cần 75, 83 và 67 hệ số (@ex:fltr-three-methods).
- Một bộ lọc nhân mật độ phổ công suất với bình phương độ lợi của nó, như trong @eq:fltr-filtered-density. Bộ lọc tốt nhất chống nhiễu với các hệ số cho trước thỏa mãn các phương trình $\sum_j c_y[k-j]\, h[j] = g[k]$ (@thm:fltr-wiener). Với mọi hệ số, đáp ứng của nó là $\frac{S_x}{S_x + S_w}$ (@prop:fltr-wiener-infinite).
- Thuật toán bình phương trung bình nhỏ nhất đi một bước cho mỗi mẫu (@alg:fltr-lms). Trung bình của các hệ số hội tụ với $0 < \mu < \frac{2}{\lambda_{\max}}$ (@prop:fltr-lms-mean), nhưng bình phương trung bình cần một bước nhỏ hơn, như @eq:fltr-lms-square cho thấy.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\omega_p, \omega_s$ | điểm cuối của dải thông và điểm đầu của dải chắn | @sec:fltr-opening |
| $\delta_p, \delta_s$ | các sai số lớn nhất trong dải thông và trong dải chắn | @sec:fltr-opening |
| $\omega_c$ | tần số cắt của bộ lọc thông thấp lý tưởng | @sec:fltr-ideal |
| $A(\omega)$ | biên độ của một bộ lọc pha tuyến tính, một hàm thực có độ lớn là độ lợi | @sec:fltr-linear-phase |
| $W$ | trọng số của một sai số khi thiết kế một bộ lọc | @sec:fltr-least-squares |
| $E$ | sai số lớn nhất nhỏ nhất trên một tập compact | @sec:fltr-equiripple |
| $c_x[k]$ | tự hiệp phương sai của một dãy $x$ dừng theo nghĩa rộng | @sec:fltr-wiener |
| $S_x(\omega)$ | mật độ phổ công suất của một dãy $x$ dừng theo nghĩa rộng | @sec:fltr-wiener |
| $h_n$ | các hệ số của bộ lọc biết học trước mẫu $n$ | @sec:fltr-lms |
