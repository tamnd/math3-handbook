---
title: Tóm tắt
source: content/N5-complex-analysis/09-conformal/summary.md
source_hash: "f3a85eb1"
translator: agent
reviewed_by: ""
---

- Một ánh xạ là bảo giác tại $a$ nếu đạo hàm của nó bảo toàn góc và hướng của góc (@def:conf-conformal). Một ánh xạ có đạo hàm khả nghịch là bảo giác đúng khi nó khả vi phức, với $f'(a) \ne 0$ (@thm:conf-holomorphic-conformal).
- Hai miền là tương đương bảo giác nếu có một ánh xạ chỉnh hình song ánh nối chúng (@def:conf-equivalent), và ánh xạ ngược của nó chỉnh hình (@prop:conf-inverse). Mặt phẳng không tương đương bảo giác với đĩa.
- Một ánh xạ Möbius $\frac{az + b}{cz + d}$ là một song ánh của $\hat{\mathbb{C}}$, ma trận của nó được xác định sai khác một thừa số, và phép hợp là tích ma trận (@def:conf-mobius, @thm:conf-mobius-group). Nó ánh xạ các đường tròn trong $\hat{\mathbb{C}}$ thành các đường tròn trong $\hat{\mathbb{C}}$ (@thm:conf-circles).
- Có một ánh xạ Möbius gửi ba điểm cho trước tới ba điểm cho trước (@prop:conf-three-points, @alg:conf-three-points). Tỉ số kép là bất biến, và nó là số thực đúng khi bốn điểm nằm trên một đường tròn (@def:conf-cross-ratio, @thm:conf-cross-ratio). Các ánh xạ Möbius bảo toàn các điểm đối xứng (@def:conf-symmetric-points, @thm:conf-symmetry).
- Phép biến đổi Cayley $\frac{z - i}{z + i}$ ánh xạ $\mathbb{H}$ lên $\mathbb{D}$ (@def:conf-cayley). Các tự đẳng cấu của $\mathbb{D}$ là $e^{i\theta} \frac{z - a}{1 - \bar a z}$ (@thm:conf-disc-automorphisms), và các tự đẳng cấu của $\mathbb{H}$ là các ma trận thực có định thức $1$ (@prop:conf-half-plane-automorphisms).
- Bổ đề Schwarz: một hàm chỉnh hình $f \colon \mathbb{D} \to \mathbb{D}$ với $f(0) = 0$ có $|f(z)| \le |z|$ và $|f'(0)| \le 1$, với đẳng thức chỉ cho các phép quay (@thm:conf-schwarz-lemma). Bổ đề Schwarz-Pick bỏ điều kiện $f(0) = 0$ (@thm:conf-schwarz-pick), và các ánh xạ chỉnh hình của đĩa không làm tăng khoảng cách hyperbolic (@def:conf-hyperbolic-distance, @cor:conf-hyperbolic-contraction).
- Một ánh xạ Möbius khác ánh xạ đồng nhất có một hoặc hai điểm bất động, và vết quyết định kiểu của nó: parabolic, eliptic, hyperbolic hoặc loxodromic (@thm:conf-types).
- Lũy thừa ánh xạ hình quạt lên hình quạt, hàm mũ ánh xạ dải lên nửa mặt phẳng, hàm sin ánh xạ một nửa dải lên $\mathbb{H}$. Ánh xạ Joukowski $z + \frac1z$ biến phần ngoài của đĩa lên mặt phẳng bỏ đi $[-2, 2]$ (@prop:conf-joukowski).
- Một ánh xạ bảo giác từ $\mathbb{H}$ lên một đa giác có đạo hàm $A \prod (z - x_k)^{-\alpha_k}$ (@thm:conf-schwarz-christoffel). Với một hình chữ nhật, các cạnh là các tích phân eliptic, mà chương trình tính được (@alg:conf-schwarz-christoffel).
- Các hàm điều hòa vẫn điều hòa qua các ánh xạ chỉnh hình (@prop:conf-harmonic-composition), nên các ánh xạ bảo giác chuyển các bài toán Dirichlet từ một miền sang miền khác (@cor:conf-dirichlet-transfer).
