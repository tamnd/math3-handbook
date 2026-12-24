---
title: Tóm tắt
source: content/A5-galois-theory/02-splitting-fields/summary.md
source_hash: "75aaece0"
translator: agent
reviewed_by: ""
---

- Một đa thức $f \in K[x]$ bậc $n$ tách được hoàn toàn trên $L$ khi nó bằng một hằng số nhân với $n$ nhân tử bậc nhất trên $L$ (@def:splf-splits). Một trường phân rã của $f$ là một mở rộng mà trên đó $f$ tách được hoàn toàn và được sinh bởi các nghiệm của nó (@def:splf-splitting-field).
- Phép dựng Kronecker ghép thêm mỗi lần một nghiệm, dưới dạng một lớp trong $K_{i-1}[x]/(p)$. Vậy mọi đa thức đều có một trường phân rã, có bậc không quá $n!$ (@thm:splf-existence); bậc đó thậm chí chia hết $n!$. Một trường phân rã là một mở rộng hữu hạn, và do đó là mở rộng đại số.
- Trên $\mathbb{Q}$: $x^3 - 2$ cho $\mathbb{Q}(\sqrt[3]{2}, \omega)$ bậc 6, $x^4 - 2$ cho $\mathbb{Q}(\sqrt[4]{2}, i)$ bậc 8, $x^p - 1$ cho $\mathbb{Q}(\zeta_p)$ bậc $p - 1$, $x^4 + 1$ cho $\mathbb{Q}(\zeta_8) = \mathbb{Q}(i, \sqrt 2)$ bậc 4, và $x^3 - 3x + 1$ cho $\mathbb{Q}(2\cos\frac{2\pi}{9})$ bậc 3.
- Một đẳng cấu $\sigma \colon K \to K'$ mở rộng thành $K(\alpha) \to K'(\alpha')$ khi và chỉ khi $\alpha'$ là một nghiệm của $m_\alpha^\sigma$, theo một cách cho mỗi nghiệm như vậy (@thm:splf-extension). Bằng quy nạp, nó mở rộng lên các trường phân rã, theo không quá $[L : K]$ cách, và theo đúng $[L : K]$ cách khi các nghiệm phân biệt (@thm:splf-uniqueness). Vậy trường phân rã là duy nhất sai khác một đẳng cấu.
- Một K-tự đẳng cấu của $L$ hoán vị các nghiệm trong $L$ của mỗi đa thức trên $K$, và trên một trường phân rã nó được xác định bởi hoán vị đó (@prop:splf-roots-permuted). Với một trường phân rã, $\lvert\operatorname{Aut}(L/K)\rvert \le [L : K]$, với dấu bằng khi các nghiệm phân biệt (@thm:splf-aut-bound).
- $\operatorname{Aut}(\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}) \cong V_4$ qua các phép đổi dấu, $\operatorname{Aut}(\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}) = 1$, và $\operatorname{Aut}(\mathbb{Q}(\sqrt[3]{2}, \omega)/\mathbb{Q}) \cong S_3$, nhóm các phép đối xứng của tam giác các căn bậc ba (@prop:splf-cbrt2-s3).
- Mọi đa thức đối xứng là một đa thức duy nhất theo các đa thức đối xứng sơ cấp $e_1, \dots, e_n$ (@thm:splf-symmetric-fundamental). Chứng minh loại bỏ hạng tử cao nhất bằng $c\,e_1^{a_1 - a_2}\cdots e_n^{a_n}$. Vậy một biểu thức đối xứng theo các nghiệm của $f \in K[x]$ nằm trong $K$; chẳng hạn $x^3 + y^3 + z^3 = e_1^3 - 3e_1e_2 + 3e_3$.
- Các hằng đẳng thức Newton $p_m - e_1p_{m-1} + \dots + (-1)^m m\,e_m = 0$ cho các tổng lũy thừa từ các $e_k$ và theo chiều ngược lại (@prop:splf-newton-identities).
- Kết thức $\operatorname{Res}(f, g) = a^n\prod g(\alpha_i)$ bằng 0 khi và chỉ khi $f$ và $g$ có một nghiệm chung, và nó là định thức của ma trận Sylvester. $\operatorname{Res}_x(f(x), g(y - x)) = \prod(y - \alpha_i - \beta_j)$ (@prop:splf-resultant-sum), và điều này cho $y^6 - 6y^4 - 6y^3 + 12y^2 - 36y + 1$ với $\sqrt 2 + \sqrt[3]{3}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f^\sigma$ | đa thức $f$ với $\sigma$ áp dụng cho từng hệ số | @sec:splf-extend |
| $\operatorname{Aut}(L/K)$ | nhóm các K-tự đẳng cấu của một mở rộng trường $L/K$ | @sec:splf-automorphisms |
| $e_k$ | đa thức đối xứng sơ cấp thứ $k$ theo $x_1, \dots, x_n$ | @sec:splf-symmetric |
| $p_k$ | tổng lũy thừa $x_1^k + \dots + x_n^k$ | @sec:splf-symmetric |
| $\operatorname{Res}(f, g)$ | kết thức của hai đa thức $f$ và $g$ | @sec:splf-symmetric |
| $S(f, g)$ | ma trận Sylvester của hai đa thức $f$ và $g$ | @sec:splf-symmetric |
