---
title: "Tóm tắt"
source: content/A9-lie-algebras/12-weyl-character-formula/summary.md
source_hash: "a948fee9"
translator: agent
reviewed_by: ""
---

- Đặc trưng hình thức $\operatorname{ch} V$ ghi lại các trọng của $V$ cùng các bội của chúng. Nó biến các tổng trực tiếp thành các tổng và các tích tensor thành các tích (@prop:wchf-character-ring), và nó xác định $V$ sai khác một đẳng cấu (@prop:wchf-character-determines).
- Vectơ Weyl $\rho$ là một nửa tổng của các nghiệm dương, và nó là tổng của các trọng cơ bản (@prop:wchf-rho).
- Đồng nhất thức mẫu thức nói rằng $\prod_{\alpha \in \Phi^+} (e^{\alpha/2} - e^{-\alpha/2}) = \sum_{w \in W} \varepsilon(w)e^{w\rho}$ (@prop:wchf-denominator).
- Tâm của $U(\mathfrak{g})$ tác động lên một môđun trọng cao nhất bằng các vô hướng (@prop:wchf-center-scalar). Theo định lý Harish-Chandra, $\chi_\lambda = \chi_\mu$ khi và chỉ khi $\lambda + \rho$ và $\mu + \rho$ thuộc cùng một quỹ đạo của $W$ (@thm:wchf-harish-chandra). Chúng tôi đã phát biểu điều này mà không chứng minh.
- Phần tử Casimir của dạng Killing tác động như $\lvert\lambda + \rho\rvert^2 - \lvert\rho\rvert^2$ (@prop:wchf-casimir-value).
- Công thức Freudenthal cho các bội từ trên xuống (@thm:wchf-freudenthal, @alg:wchf-freudenthal).
- Công thức đặc trưng Weyl là $\operatorname{ch} L(\lambda) = A_{\lambda + \rho}/A_\rho$ (@thm:wchf-character-formula). Giới hạn của nó là công thức số chiều $\dim L(\lambda) = \prod_{\alpha \in \Phi^+} (\lambda + \rho, \alpha)/(\rho, \alpha)$ (@thm:wchf-dimension, @alg:wchf-dimension).
- Công thức Kostant viết một bội thành một tổng đan dấu của các giá trị của $p$ (@prop:wchf-kostant).
- Với một tích tensor, cộng các trọng của một thừa số vào $\mu + \rho$ và phản xạ các điểm vào buồng cơ bản kèm theo dấu (@lem:wchf-tensor, @prop:wchf-tensor-sl3).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{Z}[\Lambda]$, $e^\mu$ | vành nhóm của dàn trọng, và phần tử cơ sở của nó ứng với trọng $\mu$ | @sec:wchf-characters |
| $\operatorname{ch} V$ | đặc trưng hình thức của môđun $V$ | @sec:wchf-characters |
| $m_\lambda(\mu)$ | bội của trọng $\mu$ trong $L(\lambda)$ | @sec:wchf-characters |
| $\rho$ | vectơ Weyl, một nửa tổng của các nghiệm dương | @sec:wchf-denominator |
| $\varepsilon(w)$ | dấu của $w$, định thức của nó trên $E$ | @sec:wchf-denominator |
| $A_\nu$ | tổng đan dấu của các số hạng $\varepsilon(w) e^{w \nu}$ trên nhóm Weyl | @sec:wchf-denominator |
| $D$ | mẫu thức Weyl | @sec:wchf-denominator |
| $Z(\mathfrak{g})$ | tâm của đại số bao của $\mathfrak{g}$ | @sec:wchf-infinitesimal |
| $\chi_\lambda$ | đặc trưng vô cùng bé của một môđun trọng cao nhất có trọng cao nhất $\lambda$ | @sec:wchf-infinitesimal |
| $\mathcal{E}$ | vành các tổng hình thức của $e^\mu$ với các trọng bị chặn trên | @sec:wchf-character-formula |
