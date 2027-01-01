---
title: "Tóm tắt"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/summary.md
source_hash: "32560e9e"
translator: agent
reviewed_by: ""
---

- Với $\widehat{\mathfrak{sl}}_2$, tích $\prod_{\alpha > 0}(1 - e^{-\alpha})$ là một tổng trên nhóm nhị diện vô hạn, với các số mũ $\rho - w\rho$ nằm trên một parabol (@eq:wkch-opening).
- $W$ tác động lên mọi tổng hình thức, và $w(fg) = (wf)(wg)$ khi $fg$ được xác định (@lem:wkch-action). Dấu $\varepsilon(w) = (-1)^{\ell(w)}$ bằng $\det w$ (@lem:wkch-sign), và $w(e^\rho R) = \varepsilon(w) e^\rho R$ với mọi $A$ (@lem:wkch-antisymmetric). Ngoài ra $e^\rho R \operatorname{ch} M(\lambda) = e^{\lambda + \rho}$ (@eq:wkch-verma).
- Với $A$ đối xứng hóa được, toán tử Casimir buộc các nhân tử $L(\mu)$ của một thương của $M(\Lambda)$ phải nằm trên tập $S(\Lambda)$ (@lem:wkch-factors). Vậy $e^\rho R \operatorname{ch} V$ là một tổng với hệ số nguyên trên $S(\Lambda)$, trong đó $c_\Lambda = 1$ (@prop:wkch-linkage).
- Tính phản đối xứng và mặt cầu cho công thức đặc trưng Weyl-Kac $e^\rho R \operatorname{ch} V = \sum_w \varepsilon(w) e^{w(\Lambda + \rho)}$ với mọi thương khả tích $V$ của $M(\Lambda)$, $\Lambda \in P_+$ (@thm:wkch-character-formula). Mỗi $V$ như vậy là $L(\Lambda)$ (@cor:wkch-irreducible).
- Với $\Lambda = 0$, công thức là đồng nhất thức mẫu thức (@thm:wkch-denominator). Đồng nhất thức này cho các bội của nghiệm bằng một công thức truy hồi (@eq:wkch-recursion) và các bội của trọng bằng một công thức kiểu Kostant (@eq:wkch-kostant).
- Cho $A$ đối xứng hóa được. Khi đó $\mathfrak{r}_-/[\mathfrak{r}_-, \mathfrak{r}_-]$ nhúng vào một tổng các môđun Verma, nên các trọng thấp nhất $-\alpha$ của $\mathfrak{r}_-$ có $|\alpha|^2 = 2(\rho \mid \alpha)$ (@lem:wkch-radical-verma, @lem:wkch-radical-weights). Cùng với $W$, điều này chỉ ra rằng các phần tử Serre sinh ra căn $\mathfrak{r}$ (@thm:wkch-gabber-kac). Trong kiểu hữu hạn, đây là định lý Serre (@cor:wkch-serre).
- Với $A$ đối xứng hóa được, $L(\Lambda) = M(\Lambda)/J$, trong đó $J$ sinh bởi các $f_i^{m_i + 1} v_\Lambda$ (@prop:wkch-relations), và các phần tử sinh này đến từ các môđun Verma $M(r_i(\Lambda + \rho) - \rho)$ (@eq:wkch-resolution).
- Với $e^{-\alpha_i} \mapsto q$, đặc trưng trở thành một tích trên các nghiệm dương của $A^T$ (@prop:wkch-principal). Với $\Lambda_0$ của $\widehat{\mathfrak{sl}}_2$, nó đếm các phân hoạch thành các phần lẻ (@eq:wkch-odd-parts).
- Với mọi $A$, công thức đúng cho $\mathfrak{g}^1 = \tilde{\mathfrak{g}}/\mathfrak{s}$ và $L^{\max}(\Lambda)$ (@thm:wkch-kumar-mathieu). Khi $A$ không đối xứng hóa được, câu hỏi $L^{\max}(\Lambda)$ có đơn không và câu hỏi có $\mathfrak{s} = \mathfrak{r}$ không vẫn còn mở.
- Chương trình `examples/A20/character` tính các chuỗi, các bội, các đặc trưng và các sự chuyên biệt hóa chính của chương này.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varepsilon(w)$ | dấu $(-1)^{\ell(w)} = \det w$ của $w \in W$ | @sec:wkch-opening |
| $R$ | tích $\prod_{\alpha \in \Delta_+}(1 - e^{-\alpha})^{\operatorname{mult}\alpha}$ | @sec:wkch-algebra |
| $S(\Lambda)$ | các $\lambda \le \Lambda$ sao cho $\lvert\lambda + \rho\rvert^2 = \lvert\Lambda + \rho\rvert^2$ | @sec:wkch-linkage |
| $m(\beta)$ | bội của $\beta$ trong công thức truy hồi | @sec:wkch-denominator |
| $\mathfrak{r}_\pm$ | các phần $\mathfrak{r} \cap \tilde{\mathfrak{n}}_\pm$ của căn | @sec:wkch-serre |
| $\mathfrak{s}$ | iđêan của $\tilde{\mathfrak{g}}$ sinh bởi các phần tử Serre | @sec:wkch-serre |
| $\mathfrak{g}^1$ | thương $\tilde{\mathfrak{g}}/\mathfrak{s}$ | @sec:wkch-serre |
| $J$ | môđun con của $M(\Lambda)$ sinh bởi các $f_i^{m_i + 1} v_\Lambda$ | @sec:wkch-relations |
| $F$, $F_\Lambda(q)$ | sự chuyên biệt hóa chính và giá trị của nó tại $e^{-\Lambda}\operatorname{ch} L(\Lambda)$ | @sec:wkch-principal |
| $\rho^\vee$ | phần tử của $\mathfrak{h}$ sao cho $\langle \alpha_i, \rho^\vee \rangle = 1$ với mọi $i$ | @sec:wkch-principal |
| $\Delta^\vee_+$ | các nghiệm dương của $\mathfrak{g}(A^T)$ | @sec:wkch-principal |
| $L^{\max}(\Lambda)$, $R^1$ | môđun trọng cao nhất khả tích lớn nhất của $\mathfrak{g}^1$, và tích ứng với $\mathfrak{g}^1$ | @sec:wkch-next |
