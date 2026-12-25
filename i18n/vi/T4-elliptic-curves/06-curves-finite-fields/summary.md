---
title: Tóm tắt
source: content/T4-elliptic-curves/06-curves-finite-fields/summary.md
source_hash: "445c39cd"
translator: agent
reviewed_by: ""
---

- Với $p$ lẻ, $\#E(\mathbb{F}_p) = p + 1 + \sum_x \left(\frac{f(x)}{p}\right)$, công thức này đếm các điểm trong khoảng $p$ bước (@prop:ecff-legendre-count, @alg:ecff-count).
- Tự đồng cấu Frobenius $\varphi(x, y) = (x^q, y^q)$ là một đồng cấu, và $E(\mathbb{F}_{q^n})$ là hạt nhân của $\varphi^n - 1$ (@def:ecff-frobenius, @prop:ecff-frobenius-hom). Vết Frobenius là $a = q + 1 - \#E(\mathbb{F}_q)$ (@def:ecff-trace).
- Bậc là một dạng toàn phương xác định dương trên các tự đồng cấu, và $\#E(\mathbb{F}_q) = \deg(\varphi - 1)$. Điều này cho cận Hasse $|a| \le 2\sqrt{q}$ và $\varphi^2 - a\varphi + q = 0$ (@thm:ecff-hasse, @lem:ecff-char-poly).
- $E(\mathbb{F}_q) \cong \mathbb{Z}/n_1 \times \mathbb{Z}/n_2$ với $n_1 \mid n_2$ và $n_1 \mid q - 1$ (@thm:ecff-structure). Các bước nhỏ và bước lớn trong khoảng Hasse tìm cấp của một điểm trong khoảng $4q^{1/4}$ bước (@prop:ecff-bsgs-order).
- $E$ siêu kỳ dị khi $p \mid a$; với $q = p \ge 5$, điều này nghĩa là $\#E(\mathbb{F}_p) = p + 1$. Các ví dụ là $y^2 = x^3 - x$ với $p \equiv 3 \pmod 4$ và $y^2 = x^3 + 1$ với $p \equiv 2 \pmod 3$. Mọi $a$ với $|a| \le 2\sqrt{p}$ đều xuất hiện (@def:ecff-supersingular, @prop:ecff-x3-minus-x, @prop:ecff-x3-plus-1, @thm:ecff-deuring).
- $\#E(\mathbb{F}_{q^n}) = q^n + 1 - \alpha^n - \bar{\alpha}^n$, và hàm zeta là $(1 - aT + qT^2)/((1 - T)(1 - qT))$. Các không điểm của nó nằm trên $\operatorname{Re} s = \tfrac12$, và đó lại chính là cận Hasse (@thm:ecff-extension-count, @def:ecff-zeta, @thm:ecff-zeta-rational).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E(\mathbb{F}_q)$ | nhóm các điểm của $E$ có tọa độ trong $\mathbb{F}_q$, cùng với $O$ | @sec:ecff-counting |
| $a_p$ | vết Frobenius $p + 1 - \#E(\mathbb{F}_p)$ của một đường cong eliptic trên $\mathbb{F}_p$ | @sec:ecff-counting |
| $\varphi$ | tự đồng cấu Frobenius $(x, y) \mapsto (x^q, y^q)$ của một đường cong eliptic trên $\mathbb{F}_q$ | @sec:ecff-frobenius |
| $\deg(\psi)$ | bậc của một tự đồng cấu $\psi$, với $\#\ker(\psi) = \deg(\psi)$ khi $\psi$ tách được | @sec:ecff-hasse |
| $\alpha$ | một nghiệm của $T^2 - aT + q$, đa thức của tự đồng cấu Frobenius của một đường cong trên $\mathbb{F}_q$ | @sec:ecff-zeta |
| $Z(E/\mathbb{F}_q, T)$ | hàm zeta $\exp\bigl(\sum_{n \ge 1} N_n T^n/n\bigr)$ của $E$ trên $\mathbb{F}_q$, với $N_n = \#E(\mathbb{F}_{q^n})$ | @sec:ecff-zeta |
