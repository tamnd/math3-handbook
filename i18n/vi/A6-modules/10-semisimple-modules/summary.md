---
title: Tóm tắt
source: content/A6-modules/10-semisimple-modules/summary.md
source_hash: "b03b89b9"
translator: agent
reviewed_by: ""
---

- Một môđun là đơn khi nó khác $0$ và không có môđun con nào ngoài $0$ và chính nó (@def:ssm-simple-module). Các môđun đơn là các $R/\mathfrak{m}$ với $\mathfrak{m}$ là một iđêan trái tối đại (@prop:ssm-simple-cyclic): $\mathbb{Z}/p$ trên $\mathbb{Z}$, $k[x]/(p)$ trên $k[x]$, và $D^n$ trên $M_n(D)$ (@prop:ssm-matrix-simple). Mỗi môđun cyclic khác không có một môđun thương đơn (@cor:ssm-simple-quotient).
- Một ánh xạ giữa các môđun đơn hoặc bằng $0$ hoặc là một đẳng cấu, nên vành tự đồng cấu của một môđun đơn là một vành chia (@thm:ssm-schur). Trên một trường đóng đại số, trong trường hợp hữu hạn chiều, vành này chính là trường đó (@prop:ssm-schur-closed). Trên $\mathbb{R}$ nó có thể là $\mathbb{C}$.
- Một môđun là nửa đơn khi nó là tổng của các môđun con đơn. Điều này đúng khi và chỉ khi nó là tổng trực tiếp của các môđun con đơn, và khi và chỉ khi mỗi môđun con có một phần bù (@thm:ssm-equivalent). Các môđun con, môđun thương và tổng trực tiếp của các môđun nửa đơn là nửa đơn (@prop:ssm-sub-quotient).
- Môđun $V_A$ của một toán tử là nửa đơn đúng khi đa thức tối tiểu không có nhân tử bình phương (@thm:ssm-operator). @alg:ssm-test quyết định điều này trên $\mathbb{Q}$ bằng $\gcd(m_A, m_A')$. Một khối Jordan cỡ ít nhất $2$ không nửa đơn.
- $k[C_n] \cong k[x]/(x^n - 1)$ là nửa đơn đúng khi $\operatorname{char} k \nmid n$. Trên $\mathbb{Q}$, các hạng tử đơn của nó là các trường $\mathbb{Q}[x]/(\Phi_d)$, $d \mid n$, có số chiều $\varphi(d)$ (@thm:ssm-cyclic-group, @alg:ssm-cyclic). $\mathbb{F}_2[C_2]$ có ba môđun con và không nửa đơn (@prop:ssm-f2-c2).
- Một môđun nửa đơn là tổng trực tiếp của các thành phần đẳng hình của nó (@prop:ssm-isotypic), và $\operatorname{End}(S_1^{n_1} \oplus \dots \oplus S_r^{n_r}) \cong \prod M_{n_i}(D_i)$ (@thm:ssm-end-isotypic). Bội của $S$ là $\dim_D \operatorname{Hom}_R(S, M)$ (@prop:ssm-multiplicity). Đế là môđun con nửa đơn lớn nhất (@def:ssm-socle). Đế của $\mathbb{Z}/n$ là nhóm cyclic có cấp bằng tích các số nguyên tố chia hết $n$ (@prop:ssm-socle-zn).
- Một vành là nửa đơn khi nó nửa đơn như một môđun trái trên chính nó (@def:ssm-semisimple-ring). Khi đó mọi môđun đều nửa đơn và xạ ảnh (@thm:ssm-ring-modules), vành là tổng hữu hạn của các iđêan trái đơn, và nó chỉ có hữu hạn môđun đơn (@cor:ssm-ring-finite). Các vành ma trận trên các vành chia và các tích hữu hạn của chúng là nửa đơn (@prop:ssm-matrix-ring), còn $\mathbb{Z}$ và $k[x]$ thì không.
