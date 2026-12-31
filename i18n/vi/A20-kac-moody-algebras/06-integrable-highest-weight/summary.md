---
title: "Tóm tắt"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/summary.md
source_hash: "5216df44"
translator: agent
reviewed_by: ""
---

- Phạm trù $\mathcal{O}$ gồm các môđun có một phân tích trọng, các không gian trọng có chiều hữu hạn, và các trọng nằm trong hữu hạn nón $D(\lambda)$ (@def:ihwm-category-o). Các môđun của nó là môđun hạn chế, nên $\Omega$ tác động lên chúng khi $A$ đối xứng hóa được.
- $M(\Lambda)$ là môđun tự do hạng $1$ trên $U(\mathfrak{n}_-)$, và các $L(\Lambda)$ là các môđun bất khả quy của $\mathcal{O}$ (@prop:ihwm-verma). Các tự đồng cấu của $L(\Lambda)$ là các vô hướng, và các vectơ của nó bị mọi $e_i$ triệt tiêu chỉ là các bội của $v$ (@prop:ihwm-schur).
- Đặc trưng là các tổng hình thức trong $\mathcal{E}$, không phải là hàm. $\operatorname{ch} M(\Lambda) = e^\Lambda \prod_{\alpha > 0} (1 - e^{-\alpha})^{-\operatorname{mult}\alpha}$ (@prop:ihwm-verma-character). Xuống đến một trọng bất kỳ, một môđun thuộc $\mathcal{O}$ có một bộ lọc với các nhân tử $L(\mu)$, và các bội $[V : L(\mu)]$ được xác định tốt (@lem:ihwm-local-series).
- Một môđun là khả tích nếu $\mathfrak{h}$ tác động qua các trọng và mọi $e_i$, $f_i$ tác động lũy linh địa phương (@def:ihwm-integrable). Khi đó các trọng nằm trong $P$, và $W$ giữ nguyên các bội (@prop:ihwm-weyl-invariance).
- Với mọi ma trận Cartan suy rộng, $L(\Lambda)$ khả tích khi và chỉ khi $\Lambda \in P_+$, khi và chỉ khi $f_i^{\langle \Lambda, \alpha_i^\vee \rangle + 1} v = 0$ với mọi $i$ (@thm:ihwm-integrable).
- Với $A$ afin và $\Lambda \in P_+$ ở mức $k > 0$, các trọng của $L(\Lambda)$ là các $w\lambda$ với $\lambda \in P_+$, $\lambda \le \Lambda$. Chúng nằm trên các dây $\lambda - n\delta$ đi xuống không có điểm dừng, và $|\lambda|^2 \le |\Lambda|^2$ (@prop:ihwm-weights). Ở mức $0$ các môđun khả tích $L(\Lambda)$ có chiều $1$.
- Với $A$ đối xứng hóa được, một môđun khả tích thuộc $\mathcal{O}$ là một tổng trực tiếp của các môđun $L(\mu)$ với $\mu \in P_+$ (@thm:ihwm-complete-reducibility). Chứng minh dùng toán tử Casimir và @lem:ihwm-dominant-length. Vậy $L(\Lambda) \otimes L(\Lambda')$ là một tổng như vậy với các bội hữu hạn (@prop:ihwm-tensor).
- Phép đối hợp $\omega_0$ cho một dạng Hermite phản biến trên $L(\Lambda)$ với $\Lambda$ thực (@prop:ihwm-contravariant). Với $A$ đối xứng hóa được, dạng $-(\omega_0 x \mid y)$ xác định dương trên $\mathfrak{n}_-$ (@prop:ihwm-lower). Dạng trên $L(\Lambda)$ xác định dương khi và chỉ khi $\Lambda \in P_+$ là thực (@thm:ihwm-unitary).
- Với $\widehat{\mathfrak{sl}}_2$, chương trình `examples/A20/hwmodule` cho các bội $1, 1, 2, 3, 5, 7, 11, 15$ trên dây của $\Lambda_0$ (@sec:ihwm-examples). Chương 7 giải thích chúng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lambda \ge \mu$ | thứ tự với $\lambda - \mu \in Q_+$ | @sec:ihwm-verma |
| $D(\lambda)$ | nón gồm các $\mu \le \lambda$ | @sec:ihwm-verma |
| $\mathcal{O}$ | phạm trù O gồm các môđun có các trọng nằm trong hữu hạn nón | @sec:ihwm-verma |
| $M(\Lambda)$, $v_\Lambda$ | môđun Verma và vectơ trọng cao nhất của nó | @sec:ihwm-verma |
| $M'(\Lambda)$ | môđun con thực sự lớn nhất của $M(\Lambda)$ | @sec:ihwm-verma |
| $L(\Lambda)$, $v$ | thương bất khả quy của $M(\Lambda)$ và ảnh của $v_\Lambda$ | @sec:ihwm-verma |
| $\mathcal{E}$ | vành các tổng hình thức có giá nằm trong hữu hạn nón | @sec:ihwm-characters |
| $\operatorname{ch} V$ | đặc trưng của một môđun thuộc $\mathcal{O}$ | @sec:ihwm-characters |
| $K(\beta)$ | hàm phân hoạch có tính đến các bội | @sec:ihwm-characters |
| $[V : L(\mu)]$ | bội của nhân tử $L(\mu)$ | @sec:ihwm-characters |
| $\mathfrak{s}_i$ | bản sao của $\mathfrak{sl}_2$ là bao tuyến tính của $e_i$, $\alpha_i^\vee$, $f_i$ | @sec:ihwm-integrable |
| $P$, $P_+$ | các trọng nguyên và các trọng trội | @sec:ihwm-integrable |
| $P(\Lambda)$ | tập các trọng của $L(\Lambda)$ | @sec:ihwm-dominant |
| $S_\mu$ | các vectơ có trọng $\mu$ bị mọi $e_i$ triệt tiêu | @sec:ihwm-reducibility |
| $\mathfrak{h}_{\mathbb{R}}$, $\mathfrak{h}^*_{\mathbb{R}}$ | các dạng thực của $\mathfrak{h}$ và $\mathfrak{h}^*$ | @sec:ihwm-unitary |
| $\omega_0$ | phép đối hợp phản tuyến tính với $\omega_0(e_i) = -f_i$ | @sec:ihwm-unitary |
| $H$ | dạng Hermite phản biến với $H(v, v) = 1$ | @sec:ihwm-unitary |
| $B$ | dạng $-(\omega_0 x \mid y)$ trên $\mathfrak{n}_-$ | @sec:ihwm-unitary |
| $c_\alpha$ | hằng số $2(\rho \mid \alpha) - (\alpha \mid \alpha)$ | @sec:ihwm-unitary |
