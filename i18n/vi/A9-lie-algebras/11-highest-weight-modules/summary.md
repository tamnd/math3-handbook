---
title: "Tóm tắt"
source: content/A9-lie-algebras/11-highest-weight-modules/summary.md
source_hash: "6d866e9c"
translator: agent
reviewed_by: ""
---

- Các trọng có giá trị nguyên trên mọi đối nghiệm tạo thành dàn trọng $\Lambda$, với các trọng cơ bản làm cơ sở (@prop:hwm-lattice-basis). Chỉ số của $Q$ trong $\Lambda$ là định thức của ma trận $(\langle\alpha_i, \alpha_j\rangle)$ (@prop:hwm-index).
- Các trọng của một môđun hữu hạn chiều nằm trong $\Lambda$, và $W$ hoán vị chúng cùng các bội của chúng (@prop:hwm-weights-integral). Mọi quỹ đạo trong $\Lambda$ có một trọng trội, và @alg:hwm-orbit liệt kê quỹ đạo.
- Một vectơ trọng cao nhất là một vectơ trọng mà $\mathfrak{n}^+$ triệt tiêu. Một môđun mà nó sinh ra có mọi trọng $\leq \lambda$, các không gian trọng hữu hạn chiều, và một môđun con tối đại (@thm:hwm-structure).
- Môđun Verma $M(\lambda)$ có cơ sở $y^av_\lambda$ (@prop:hwm-verma-free), và nó ánh xạ lên mọi môđun trọng cao nhất với trọng cao nhất $\lambda$ (@prop:hwm-verma-universal). Các bội của nó là các số $p(\lambda - \mu)$ (@cor:hwm-verma-dims, @alg:hwm-verma-dims).
- Với mỗi $\lambda \in H^*$, sai khác một đẳng cấu, có đúng một môđun bất khả quy $L(\lambda)$ với trọng cao nhất $\lambda$ (@thm:hwm-classification).
- $\dim L(\lambda)$ hữu hạn khi và chỉ khi $\lambda$ là trội (@thm:hwm-dominant-finite). Các môđun $L(\lambda)$ với $\lambda \in \Lambda^+$, sai khác đẳng cấu, là mọi môđun bất khả quy hữu hạn chiều (@cor:hwm-finite-classification).
- Các trọng của $L(\lambda)$ với $\lambda \in \Lambda^+$ là các quỹ đạo của các $\mu \leq \lambda$ trội (@prop:hwm-weight-set, @alg:hwm-dominant).
- Với $\mathfrak{sl}_n$, $L(\omega_k) \cong \Lambda^k\mathbb{C}^n$ (@prop:hwm-sl-n-fundamental). Đối ngẫu của $L(\lambda)$ là $L(-w_0\lambda)$ (@prop:hwm-dual).
- Với $\mathfrak{sl}_2$, $M(\lambda)$ bất khả quy trừ khi $\lambda$ là một số nguyên $\geq 0$ (@prop:hwm-sl2-verma). Trong trường hợp tổng quát, các đồng cấu giữa các môđun Verma là đơn ánh (@prop:hwm-verma-injective), và các xích $\mu \preceq \lambda$ quyết định những đồng cấu nào tồn tại (@sec:hwm-limits).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V_\mu$ | không gian trọng của $\mu$ trong môđun $V$ | @sec:hwm-highest |
| $\mathfrak{n}^+$, $\mathfrak{n}^-$ | tổng các không gian nghiệm của các nghiệm dương, và của các nghiệm âm | @sec:hwm-highest |
| $\mu \leq \lambda$ | $\lambda - \mu$ là một tổng của các nghiệm đơn | @sec:hwm-highest |
| $\Lambda$ | dàn trọng | @sec:hwm-weights |
| $\omega_i$ | trọng cơ bản có giá trị 1 trên đối nghiệm của $\alpha_i$ và 0 trên đối nghiệm của các nghiệm đơn khác | @sec:hwm-weights |
| $\Lambda^+$ | tập các trọng trội | @sec:hwm-weights |
| $M(\lambda)$, $v_\lambda$ | môđun Verma của $\lambda$ và phần tử sinh của nó | @sec:hwm-verma |
| $p(\gamma)$ | hàm phân hoạch Kostant | @sec:hwm-verma |
| $N(\lambda)$, $L(\lambda)$ | môđun con thực sự lớn nhất của $M(\lambda)$, và thương bất khả quy | @sec:hwm-verma |
| $L(a, b)$ | môđun $L(\lambda)$ ứng với trọng $a \omega_1 + b \omega_2$ trong hạng hai | @sec:hwm-examples |
| $\rho$ | một nửa tổng các nghiệm dương | @sec:hwm-limits |
| $\mu \preceq \lambda$ | một xích các bước dẫn từ $\lambda$ xuống $\mu$ | @sec:hwm-limits |
