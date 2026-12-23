---
title: "Tóm tắt"
source: content/N13-harmonic-analysis/08-hardy-spaces/summary.md
source_hash: "89f7d614"
translator: agent
reviewed_by: ""
---

- Một nguyên tử $H^1$ sống trên một hình lập phương $Q$, có tích phân $0$ và thỏa mãn $|a| \le \frac{1}{|Q|}$ (@def:hhs-atom). Không gian $H^1$ gồm các tổng $\sum_j c_j a_j$ với $\sum_j |c_j| < \infty$. Chuẩn của nó là cận dưới đúng trên mọi tổng như vậy (@def:hhs-hardy-space), và nó là một không gian Banach (@prop:hhs-complete).
- Với $1 < q \le \infty$, các nguyên tử $L^q$ cho cùng một không gian (@prop:hhs-l2-atoms).
- Cho $T$ bị chặn trên $L^2$, với một nhân thỏa mãn điều kiện Hörmander. Khi đó $T$ ánh xạ $H^1$ vào $L^1$ (@thm:hhs-singular).
- Với $f \in L^1$, mỗi điều kiện sau tương đương với $f \in H^1$: $M_\Phi f \in L^1$, $\mathcal{G} f \in L^1$ (@thm:hhs-maximal), và $R_j f \in L^1$ với mọi $j$ (@thm:hhs-riesz). Trên đường thẳng, điều kiện cuối là $Hf \in L^1$.
- Không gian đối ngẫu của $H^1$ là BMO. Phiếm hàm là $\int fb$ nếu $fb \in L^1$, và là $\sum_j c_j \int a_j b$ trong trường hợp tổng quát (@thm:hhs-duality).
- Cho $n \ge 2$, $1 < p < \infty$, $E \in L^p$, $B \in L^{p'}$, $\operatorname{div} E = 0$ và $\operatorname{curl} B = 0$. Khi đó $E \cdot B \in H^1$ (@thm:hhs-div-curl). Vậy $\det Du \in H^1$ với các hàm thực $u_i \in W^{1,n}$ (@cor:hhs-jacobian).
- Một toán tử tuyến tính bị chặn trên $L^2$ và bị chặn từ $H^1$ vào $L^1$ thì bị chặn trên $L^p$ với $1 < p < 2$ (@thm:hhs-interpolation).
- @alg:hhs-hilbert-l1 tính $\lVert Hf \rVert_1$ cho một hàm bậc thang, và @alg:hhs-atoms tính các nguyên tử nhị phân của một bảng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H^1(\mathbb{R}^n)$ | không gian Hardy thực | @sec:hhs-atoms |
| $\lVert f \rVert_{H^1}$ | cận dưới đúng của $\sum_j \lvert c_j \rvert$ trên mọi phân tích nguyên tử của $f$ | @sec:hhs-atoms |
| $\mathcal{G} f$ | hàm cực đại lớn | @sec:hhs-maximal |
| $M_\Phi f$ | hàm cực đại của một nhân $\Phi$ | @sec:hhs-maximal |
| $\ell_b$ | phiếm hàm trên $H^1$ của một hàm $b \in \mathrm{BMO}$ | @sec:hhs-duality |
