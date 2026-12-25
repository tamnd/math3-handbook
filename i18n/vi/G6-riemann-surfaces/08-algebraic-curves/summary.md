---
title: "Tóm tắt"
source: content/G6-riemann-surfaces/08-algebraic-curves/summary.md
source_hash: "b81c4a9b"
translator: agent
reviewed_by: ""
---

- Các hàm phân hình trên một mặt Riemann compact $X$ lập thành một trường $\mathcal{M}(X)$. Nếu $f$ có bậc $n \geq 1$ thì $\mathcal{M}(X)$ là một mở rộng bậc $n$ của $\mathbb{C}(f)$, và nó bằng $\mathbb{C}(x)[y]/(P)$ với một đa thức bất khả quy $P$ (@def:acrv-function-field, @lem:acrv-symmetric, @lem:acrv-values, @thm:acrv-finite-extension, @thm:acrv-primitive). Với hai hàm có chung một cực điểm duy nhất, đại số tuyến tính tìm ra phương trình (@alg:acrv-relation).
- Một ước $D$ là rất dồi dào khi và chỉ khi $l(D - p - q) = l(D) - 2$ với mọi $p, q$. Điều này đúng nếu $\deg D \geq 2g + 1$, nên $X$ có một phép nhúng vào $\mathbb{P}^{g + 1}$ (@def:acrv-very-ample, @prop:acrv-separate, @thm:acrv-very-ample).
- Ảnh của một phép nhúng vào $\mathbb{P}^n$ là một đường cong đại số xạ ảnh trơn. Vậy mỗi mặt Riemann compact là đại số, và các hàm phân hình của nó là các hàm hữu tỉ của các tọa độ (@def:acrv-projective-curve, @lem:acrv-projection, @thm:acrv-algebraic, @cor:acrv-rational-functions).
- Các ánh xạ chỉnh hình khác hằng $X \to Y$ tương ứng với các đồng cấu $\mathcal{M}(Y) \to \mathcal{M}(X)$ trên $\mathbb{C}$. Hai mặt song chỉnh hình khi và chỉ khi các trường hàm của chúng đẳng cấu trên $\mathbb{C}$ (@prop:acrv-field-maps, @thm:acrv-equivalence). Một mặt có một hàm bậc $2$ có một phương trình $y^2 = h(x)$, trong đó $h$ có các nghiệm phân biệt (@prop:acrv-hyperelliptic-equation).
- Với $g \geq 2$, ánh xạ chính tắc là một phép nhúng khi và chỉ khi $X$ không siêu eliptic. Trong trường hợp siêu eliptic, nó là hàm bậc $2$ theo sau bởi một đường cong hữu tỉ chuẩn tắc. Các mặt giống $3$ không siêu eliptic chính là các đường bậc bốn phẳng trơn (@def:acrv-canonical-map, @thm:acrv-canonical, @prop:acrv-hyperelliptic-canonical, @prop:acrv-genus-three).
- Trên một đường cong phẳng trơn bậc $d$, ước $(d - 3) H$ là chính tắc, và giống bằng $(d - 1)(d - 2)/2$. Giống này không bao giờ bằng $2$ (@prop:acrv-plane-genus, @prop:acrv-not-plane). Một điểm nút làm giống giảm đi $1$. Bao đóng của $y^2 = x^5 - 1$ có một điểm kỳ dị, với $\delta = 4$ (@def:acrv-delta, @prop:acrv-nodes, @prop:acrv-hyperelliptic-closure, @alg:acrv-genus).
- Các mặt giống $1$ chính là các đường bậc ba phẳng trơn. Nếu gốc là một điểm uốn, thì ba điểm có tổng $0$ khi và chỉ khi chúng là các giao điểm của một đường thẳng với đường bậc ba (@prop:acrv-cubic, @prop:acrv-group-law).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{M}(X)$ | trường các hàm phân hình trên $X$ | @sec:acrv-function-field |
| $\varphi_D$ | ánh xạ vào một không gian xạ ảnh cho bởi một cơ sở của $L(D)$ | @sec:acrv-embedding |
| $F^*$ | đồng cấu $h \mapsto h \circ F$ giữa các trường hàm | @sec:acrv-equivalence |
| $\varphi_K$ | ánh xạ chính tắc, cho bởi một cơ sở của $\Omega(X)$ | @sec:acrv-canonical |
| $\delta_q$ | số đo mức độ kỳ dị của một đường cong phẳng tại $q$ | @sec:acrv-canonical |
