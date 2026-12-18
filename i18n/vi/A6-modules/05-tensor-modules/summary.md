---
title: Tóm tắt
source: content/A6-modules/05-tensor-modules/summary.md
source_hash: "94f52150"
translator: agent
reviewed_by: ""
---

- Một ánh xạ cân bằng $M \times N \to A$, với $M$ là một môđun phải và $N$ là một môđun trái trên $R$, là cộng tính theo từng biến và chuyển vô hướng qua lại: $\beta(mr, n) = \beta(m, rn)$ (@def:tnsm-balanced-map). Với hai môđun trái trên một vành không giao hoán, các ánh xạ như vậy có thể đều bằng $0$.
- $M \otimes_R N$ là nhóm abel tự do trên $M \times N$ modulo các quan hệ của một ánh xạ cân bằng (@def:tnsm-tensor-product). Mỗi ánh xạ cân bằng phân tích qua nó bởi đúng một đồng cấu (@thm:tnsm-universal). Trên một vành giao hoán, nó là một $R$-môđun, và các song môđun cho các môđun (@prop:tnsm-commutative, @prop:tnsm-bimodule). $R \otimes_R N \cong N$ (@prop:tnsm-unit).
- Trên $\mathbb{Z}$: $\mathbb{Z}/m \otimes \mathbb{Z}/n \cong \mathbb{Z}/\gcd(m, n)$, $\mathbb{Q} \otimes T = 0$ với một nhóm xoắn $T$, và $\mathbb{Q} \otimes \mathbb{Q} \cong \mathbb{Q}$. Tổng quát, $R/I \otimes_R M \cong M/IM$ (@thm:tnsm-quotient). Các nhân tử bất biến của $A \otimes B$ đến từ các số $\gcd(a_i, b_j)$ (@alg:tnsm-groups).
- Phép lấy tích tensor là khớp phải nhưng không khớp trái: $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ trở thành $0$ sau khi lấy tích tensor với $\mathbb{Z}/2$ (@thm:tnsm-right-exact). Nó giữ tổng trực tiếp, và $R^m \otimes R^n \cong R^{mn}$ trên một vành giao hoán (@prop:tnsm-direct-sums, @thm:tnsm-free).
- Mở rộng vô hướng $S \otimes_R M$ chuyển một môđun sang một vành lớn hơn. Trên các môđun tự do, nó áp dụng $R \to S$ cho các phần tử của một ma trận, và nó giữ đối hạt nhân nhưng không giữ hạt nhân (@def:tnsm-extension-of-scalars).
- Tích tensor của hai $R$-đại số là một đại số với $(a \otimes b)(a' \otimes b') = aa' \otimes bb'$ (@thm:tnsm-algebra). $k[x] \otimes k[y] \cong k[x, y]$, $M_m(k) \otimes M_n(k) \cong M_{mn}(k)$ và $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} \cong \mathbb{C} \times \mathbb{C}$ (@prop:tnsm-matrix-algebras, @prop:tnsm-cc).
- $k[x]/(f) \otimes_k L \cong L[x]/(f)$, một tích các vành $L[x]/(g_i^{e_i})$ ứng với các nhân tử của $f$ trên $L$ (@thm:tnsm-fields). Nó là một tích các trường khi các $e_i$ đều bằng $1$, và có phần tử lũy linh trong trường hợp ngược lại. Trên $\mathbb{Q}$, các nhân tử đến từ một đa thức, đó là đa thức đặc trưng của một tổng Kronecker (@lem:tnsm-kronecker-sum, @alg:tnsm-fields).
