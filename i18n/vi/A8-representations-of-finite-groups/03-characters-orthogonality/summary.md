---
title: "Tóm tắt"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/summary.md
source_hash: "3951a23d"
translator: agent
reviewed_by: ""
---

- Đặc trưng $\chi_\rho(g) = \operatorname{tr}\rho(g)$ là một hàm lớp với $\chi(1) = \dim V$ và $\chi(g^{-1}) = \overline{\chi(g)}$, và các giá trị của nó là tổng của các căn của đơn vị (@prop:chor-basic).
- Các đặc trưng biến tổng, đối ngẫu, tích tensor và không gian các ánh xạ thành tổng, liên hợp và tích, và các bình phương cho $(\chi(g)^2 \pm \chi(g^2))/2$ (@prop:chor-constructions, @prop:chor-sym-alt).
- Các đặc trưng bất khả quy là trực chuẩn đối với $\langle \varphi, \psi \rangle = \frac{1}{|G|}\sum_g \varphi(g)\overline{\psi(g)}$ (@thm:chor-orthogonality).
- Các bội là các tích trong, một biểu diễn được xác định bởi đặc trưng của nó, và $\langle \chi, \chi \rangle = 1$ kiểm tra tính bất khả quy (@cor:chor-multiplicity, @cor:chor-determines, @thm:chor-irreducibility).
- Các đặc trưng bất khả quy là một cơ sở của các hàm lớp, nên số của chúng bằng số lớp liên hợp, và $|G| = \sum \chi(1)^2$ (@thm:chor-basis, @cor:chor-sum-squares).
- Một hàm trên $G$ được khôi phục từ các hệ số Fourier $\hat{f}(\rho)$ của nó (@thm:chor-fourier-inversion).
- Các tổng lớp là một cơ sở của tâm của $\mathbb{C}[G]$, và các phần tử lũy đẳng tâm $e_\chi$ chiếu lên các thành phần đẳng hình (@prop:chor-class-sums, @thm:chor-central-idempotents).
- Một đặc trưng ảo có chuẩn $1$ và bậc dương thì bất khả quy (@prop:chor-virtual-irreducible).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\chi_V$ | đặc trưng của một biểu diễn $V$ hay $\rho$, với $\chi_V(g) = \operatorname{tr} \rho(g)$ | @sec:chor-opening |
| $\operatorname{Irr}(G)$ | tập các đặc trưng bất khả quy của $G$ | @sec:chor-opening |
| $\mathcal{C}(G)$ | không gian các hàm lớp trên $G$ | @sec:chor-constructions |
| $\langle \varphi, \psi \rangle$ | tích trong của các hàm lớp, tuyến tính theo biến thứ nhất | @sec:chor-orthogonality |
| $\chi_{\mathrm{reg}}$ | đặc trưng của biểu diễn chính quy | @sec:chor-decompose |
| $\hat{f}$ | hệ số Fourier của $f$ tại $\rho$, ký hiệu $\hat f(\rho)$, tổng của các $f(g) \rho(g)$ | @sec:chor-basis |
| $z_C$ | tổng lớp của một lớp $C$ trong đại số nhóm | @sec:chor-centre |
| $Z(\mathbb{C}[G])$ | tâm của đại số nhóm | @sec:chor-centre |
| $e_\chi$ | phần tử lũy đẳng tâm của một đặc trưng bất khả quy $\chi$ | @sec:chor-centre |
| $\omega_\chi$ | đặc trưng trung tâm của một đặc trưng bất khả quy $\chi$ | @sec:chor-centre |
| $R(G)$ | vành các đặc trưng ảo của $G$ | @sec:chor-virtual |
